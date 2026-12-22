from agents.log_reader import parse_ssh, parse_ufw, parse_sudo, read_log

SSH_LINE = "Dec 12 03:00:03 server sshd[2040]: Failed password for admin from 45.33.12.8 port 29216 ssh2"
INVALID_USER_LINE = "Dec 12 03:14:05 server sshd[1203]: Failed password for invalid user admin from 45.33.12.8 port 52205 ssh2"
UFW_LINE = "Dec 12 05:00:02 server kernel: [UFW BLOCK] IN=eth0 SRC=103.21.44.7 DST=192.168.1.5 PROTO=TCP DPT=22"
SUDO_LINE = "Dec 12 09:00:00 server sudo: saw : TTY=pts/0 ; PWD=/home/saw ; USER=root ; COMMAND=/bin/cat /etc/shadow"

def test_parse_ssh_failed():
    event = parse_ssh(SSH_LINE,4)
    assert event["status"] == 'Failed'
    assert event["ip"]== "45.33.12.8"
    assert event["port"] == 29216
    assert event["line"] == 4
    assert event['type'] == 'ssh_login'
    
def test_parse_ssh_invalid_user():
    event = parse_ssh(INVALID_USER_LINE,1)
    assert event["user"]=="admin"
def test_parse_ssh_ignore_other_logs():
    assert parse_ssh(SUDO_LINE,1) is None
def test_parse_ufw():
    event = parse_ufw(UFW_LINE,27)
    assert event["ip"]=="103.21.44.7"
    assert event["dst_port"]==22
    assert event["type"]=="firewall_block"
def test_parse_sudo():
    event = parse_sudo(SUDO_LINE,44)
    assert event["user"] == "saw"
    assert event["run_as"] == "root"
    assert event["command"] == "/bin/cat /etc/shadow"
def test_read_log_full_file():
    events, unknown = read_log("data/test.log")
    assert len(events) == 81
    assert unknown == []
    