import re
from collections import Counter
SSH_PATTERN = re.compile(
    r"(?P<time>\w{3} +\d+ [\d:]+) \S+ sshd\[\d+\]: "
    r"(?P<status>Failed|Accepted) password for (?:invalid user )?"
    r"(?P<user>\S+) from (?P<ip>[\d.]+)" 
)

failed_by_ip = Counter()

with open("data/sample.log") as f :
    for line in f:
        match = SSH_PATTERN.search (line)
        if match :
            event = match.groupdict()
            print(event)
            if event["status"] == "Failed":
                failed_by_ip[event["ip"]]+=1
print("\nFailed login count:",failed_by_ip)