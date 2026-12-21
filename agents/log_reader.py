import re
from collections import Counter

SSH_PATTERN = re.compile(
        r"(?P<time>\w{3} +\d+ [\d:]+) \S+ sshd\[\d+\]: "
    r"(?P<status>Failed|Accepted) password for (?:invalid user )?"
    r"(?P<user>\S+) from (?P<ip>[\d.]+) port (?P<port>\d+)"
)
UFW_PATTERN = re.compile(
    r"(?P<time>\w{3} +\d+ [\d:]+) \S+ kernel: \[UFW BLOCK\] .*?"
    r"SRC=(?P<ip>[\d.]+) DST=(?P<dst>[\d.]+) PROTO=(?P<proto>\w+) DPT=(?P<dst_port>\d+)"
)

SUDO_PATTERN = re.compile(
    r"(?P<time>\w{3} +\d+ [\d:]+) \S+ sudo: +(?P<user>\S+) : .*?"
    r"USER=(?P<run_as>\S+) ; COMMAND=(?P<command>.+)"
)


def parse_ssh(line:str, line_no: int) -> dict:
    
    match = SSH_PATTERN.search(line)
    if not match:
        return None
    event = match.groupdict()
    event["port"] = int(event["port"])
    event["line"] = line_no
    event["type"] = "ssh_login"
    return event

def parse_ufw(line: str, line_no: int) -> dict | None:
    match = UFW_PATTERN.search(line)
    if not match:
        return None
    event = match.groupdict()
    event["dst_port"] = int(event["dst_port"])
    event["line"] = line_no
    event["type"] = "firewall_block"
    return event


def parse_sudo(line: str, line_no: int) -> dict | None:
    match = SUDO_PATTERN.search(line)
    if not match:
        return None
    event = match.groupdict()
    event["command"] = event["command"].strip()   # အဆုံးက space/newline ဖယ်
    event["line"] = line_no
    event["type"] = "sudo"
    return event

PARSERS = [parse_ssh, parse_ufw, parse_sudo]


def read_log(log_path: str) -> tuple[list[dict], list[int]]:
    """Log file ကိုဖတ်ပြီး (events, မသိတဲ့ line နံပါတ်များ) ပြန်ပေး"""
    events = []
    unknown_lines = []
    with open(log_path) as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():          # line အလွတ် ကျော်
                continue
            event = None
            for parser in PARSERS:        # parser ၃ ခုကို တစ်ခုချင်း စမ်း
                event = parser(line, line_no)
                if event:
                    break                 # ကိုက်တာတွေ့ရင် ရပ်
            if event:
                events.append(event)
            else:
                unknown_lines.append(line_no)
    return events, unknown_lines


if __name__ == "__main__":
    events, unknown = read_log("data/test.log")
    print(f"Parsed {len(events)} events")
    print(Counter(e["type"] for e in events))
    print(f"Unknown lines: {unknown}")
