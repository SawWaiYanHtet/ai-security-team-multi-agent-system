"""_summary_
    test.log
   ↓  (စာသား)
[Log Reader]      → events   (ကတ်ပြား list)
   ↓
[Threat Analyst]  → findings (တွေ့ရှိချက် list)
   ↓
[Reporter]        → report   (Markdown စာ)
"""

def log_reader(log_path: str) -> list[dict]:
    return[
        {"line": 4, "time": "Dec 12 03:00:03", "type": "ssh_login",
         "status":"Failed","user":"admin","ip":"45.33.12.8"},
    ]
    
def threat_analyst(events: list[dict]) -> list[dict]:
    # TODO Week 2: rules + LLM
    return [
        {"threat": "brute_force", "ip": "45.33.12.8", "count": 20,
         "severity": "high", "evidence_lines": [4, 23]},
    ]
    
def reporter(findings: list[dict]) -> str:
    lines = ["#Security Report\n"]
    for finding in findings:
        lines.append(f"- 🚨 {finding['threat']} from {finding['ip']} ({finding['count']} times)")
    return "".join(lines)

def orchestrator(log_path: str)-> str:
    state = {"log_path": log_path}
    state["events"] = log_reader(state["log_path"])
    state["findings"] = threat_analyst(state["events"])
    state["report"] = reporter(state["findings"])
    return state

if __name__ == "__main__":
    result = orchestrator("data/test.log")
    print(result["report"])