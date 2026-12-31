#!/usr/bin/env python3
"""kstack guard — a PreToolUse Bash hook that blocks catastrophic commands.

Reads the hook JSON on stdin. Exit 2 + a reason on stderr blocks the command and
tells the agent why; exit 0 allows it. Anything that isn't a Bash tool call, or
isn't the shape we expect, is allowed untouched — a guard that breaks the session
is worse than no guard.

Scope is deliberately narrow: only the unrecoverable (wiping a disk, nuking the
firewall, rm -rf of a root or system directory, a force-push to main). It is not a
linter or a style cop, and not a sandbox: a determined command can get past it. Add
your own footguns to CMD_DENY.

Known ceiling: it reads text, so a heredoc or a multi-line string that has one of these
commands at the start of a line is blocked too. Write that file with an edit tool.

Bypass when you mean it: set KSTACK_GUARD_OFF=1, or put `# kstack:allow` in the
command.

Install: the kstack plugin runs it through hooks/hooks.json; `init` adds it to a repo's
.claude/settings.json.

    guards/guard-bash.py --selftest    # no stdin; proves the patterns
"""
import sys, os, json, re

# Command position: start of the string or just after a shell separator, past
# any sudo/doas/env/time prefix. Anchoring here is what stops a false positive
# when a dangerous verb only appears inside an argument or a quoted string
# (echo, git commit -m, grep) — common in a repo that documents these commands.
CMD = r'(?:^|[\n;&|(`])\s*(?:(?:sudo|doas|env|time)\s+)*'

# (pattern, why). CMD_DENY patterns are verb-initial, so they get the CMD anchor;
# RAW_DENY patterns (a redirect, a fork bomb) are matched anywhere.
CMD_DENY = [
    (r'nft\s+flush\b',
     "nft flush wipes tables other tools own (Tailscale, Docker), not just your ruleset"),
    (r'mkfs\b', "mkfs formats a filesystem"),
    (r'dd\b[^|&;]*\bof=/dev/(?!null\b)', "dd writing to a raw device"),
    (r'chmod\s+-R\s+0*777\s+/', "chmod -R 777 on /"),
    (r'iptables\s+-F\b', "iptables -F flushes every firewall rule"),
]
RAW_DENY = [
    (r':\(\)\s*\{\s*:\s*\|\s*:\s*&\s*\}\s*;\s*:', "fork bomb"),
    (r'>\s*/dev/(sd[a-z]|nvme\d|disk\d)', "overwriting a raw disk"),
]
DENY = [(CMD + p, why) for p, why in CMD_DENY] + RAW_DENY

# A target that IS a root, a home or a system directory (or everything in one), not a path below it.
ROOTS = re.compile(r'(~|\$HOME|\$\{HOME\}|/(etc|usr|var|bin|sbin|lib|boot|home|root|opt|Users|System'
                   r'|Library|Applications)?)/?\*?')

def calls(verb, cmd):
    """The argument list of each `verb ...` in command position."""
    for m in re.finditer(CMD + verb + r'\s+([^\n;&|]*)', cmd):
        yield [a.strip('"\'`)') for a in m.group(1).split()]

def check_rm(cmd):
    for args in calls("rm", cmd):
        short = "".join(a[1:] for a in args if re.fullmatch(r'-[a-zA-Z]+', a)).lower()
        if (("r" in short or "--recursive" in args) and ("f" in short or "--force" in args)
                and any(ROOTS.fullmatch(a) for a in args)):
            return "rm -rf of a root, home or system directory"

def check_push(cmd):
    for args in calls(r"git\s+push", cmd):
        forced = "--force" in args or any(re.fullmatch(r'-[a-zA-Z]*f[a-zA-Z]*', a) for a in args)
        for a in args:
            if a.lstrip("+").split(":")[-1].split("/")[-1] in ("main", "master") and (forced or a[0] == "+"):
                return "force-push to main/master"

def check(cmd):
    """Return the reason this command is blocked, or None to allow it."""
    if "# kstack:allow" in cmd:
        return None
    if check_rm(cmd) or check_push(cmd):
        return check_rm(cmd) or check_push(cmd)
    for pat, why in DENY:
        if re.search(pat, cmd):
            return why
    return None

def main():
    if os.environ.get("KSTACK_GUARD_OFF") == "1":
        sys.exit(0)
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)                       # not our shape -> don't interfere
    if data.get("tool_name") != "Bash":
        sys.exit(0)
    cmd = (data.get("tool_input") or {}).get("command", "")
    why = check(cmd)
    if why:
        print(f"kstack guard blocked this command: {why}.\n"
              f"If you are certain, add '# kstack:allow' to the command "
              f"or set KSTACK_GUARD_OFF=1.", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)

def selftest():
    bad = ["sudo nft flush ruleset", "rm -rf /", "rm -fr ~", "rm -rf /*",
           "rm -rf $HOME", ":(){ :|:& };:", "git push --force origin main",
           "dd if=/dev/zero of=/dev/sda", "mkfs.ext4 /dev/sdb",
           "chmod -R 777 /", "iptables -F", "cat x > /dev/nvme0",
           "rm -r -f /", "rm --recursive --force ~", "rm -Rf /etc", 'rm -rf "$HOME"', "rm -rf ~/",
           "rm -rf build /", "rm -rf --no-preserve-root /", "rm -rf /Users/*", "(rm -rf /)",
           "git push -f origin main", "git push origin main --force", "git push origin +main",
           "git push -f origin HEAD:main", "git push -f origin HEAD:refs/heads/main"]
    ok = ["git status", "rm -rf ./build", "rm -rf node_modules", "nft list ruleset",
          "dd if=a of=b.img", "echo sudo nft flush ruleset # kstack:allow",
          "git push origin feature", "chmod 755 run",
          # false positives the command-position anchor must NOT block:
          'git commit -m "note: nft flush wipes the tables"',
          "echo rm -rf /", 'grep -rn "iptables -F" .',
          "git push origin main", "echo 'never run mkfs'",
          "rm -rf /etc/myapp/cache", "rm -rf ~/project/dist", "rm -f /tmp/x", "rm -r ./a; ls /",
          "rm -rf /tmp/build", "dd if=x of=/dev/null", "git push --force-with-lease origin main",
          "git push -f origin fix-main-menu", "git push --force origin main-redesign",
          "git push -f origin feature; git checkout main"]
    # true positives still caught after a separator:
    assert check("ls && rm -rf /"), "should block after &&"
    assert check("cd x; sudo nft flush ruleset"), "should block after ;"
    for c in bad:
        assert check(c), f"should block: {c}"
    for c in ok:
        assert check(c) is None, f"should allow: {c}"
    print(f"selftest ok ({len(bad)} blocked, {len(ok)} allowed)")

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main()
