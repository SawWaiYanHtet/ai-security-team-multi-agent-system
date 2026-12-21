"""_summary_
    test.log
   ↓  (စာသား)
[Log Reader]      → events   (ကတ်ပြား list)
   ↓
[Threat Analyst]  → findings (တွေ့ရှိချက် list)
   ↓
[Reporter]        → report   (Markdown စာ)
"""
from agents.log_reader import read_log

    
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

def orchestrator(log_path: str) -> dict:
    state = {"log_path": log_path}
    state["events"], state["unknown_lines"] = read_log(state["log_path"])   # ✨ အစစ်
    state["findings"] = threat_analyst(state["events"])                    # (Week 2 ထိ အတု)
    state["report"] = reporter(state["findings"])                          # (Week 3 ထိ အတု)
    return state

if __name__ == "__main__":
    result = orchestrator("data/test.log")
    print(f"📥 Events: {len(result['events'])}  |  ❓ Unknown: {len(result['unknown_lines'])}")
    print(result["report"])