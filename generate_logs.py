import json
import random
from datetime import datetime, timedelta

random.seed(42)
START = datetime(2026, 12, 12,0, 0, 0 )    
lines = []

def ts(t):
    return t.strftime("%b %d %H:%M:%S")

def ssh(t,status,user,ip):
    pid = random.randint(1000, 9999)
    port = random.randint(4000, 65000)
    text = f"{ts(t)} server sshd[{pid}]: {status} password for {user} from {ip} port {port} ssh2"
    return (t,text)

for _ in range(30):
    t = START + timedelta(minutes=random.randint(0, 1439))
    status = "Accepted" if random.random() < 0.9 else "Failed"
    lines.append(ssh(t, status, "saw", "192.168.1.10"))
def brute_force (ip,start_hour,attempts=20):
    t = START + timedelta(hours = start_hour)
    for _ in range (attempts):
        t += timedelta(seconds = random.randint(1,3))
        lines.append(ssh(t, "Failed", random.choice(["root", "admin", "test"]), ip))
attacker = ["45.33.12.8", "185.220.101.4"]
brute_force(attacker[0], start_hour =3)
brute_force(attacker[1], start_hour =14)

scanner = "103.21.44.7"
t = START + timedelta(hours=5)
for port in [21, 22, 23, 25, 80, 110, 143, 443, 3306, 8080]:
    t += timedelta(seconds=1)
    text = f"{ts(t)} server kernel: [UFW BLOCK] IN=eth0 SRC={scanner} DST=192.168.1.5 PROTO=TCP DPT={port}"
    lines.append((t, text))

t = START + timedelta(hours=9)
text = f"{ts(t)} server sudo: saw : TTY=pts/0 ; PWD=/home/saw ; USER=root ; COMMAND=/bin/cat /etc/shadow"
lines.append((t, text))

lines.sort()
with open("data/test.log", "w") as f:
    for _, text in lines:
        f.write(text + "\n")

answers = {"brute_force": attacker, "port_scan": [scanner], "suspicious_sudo": ["saw"]}
with open("data/answers.json", "w") as f:
    json.dump(answers, f, indent=2)

print(f"✅ Wrote {len(lines)} lines to data/test.log")