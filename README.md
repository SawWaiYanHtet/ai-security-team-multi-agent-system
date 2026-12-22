# 🛡️ Local AI Security Analyst Team

A **multi-agent AI system** that reads server logs, detects attacks, and writes a security report — running **100% locally** with [Ollama](https://ollama.com), so log data never leaves your machine.

> 🚧 **Work in progress** — built step by step as a learning project (Dec 2026 – Feb 2027).

---

## 🧠 How it works

```
test.log → [Log Reader] → events → [Threat Analyst] → findings → [Reporter] → report.md
                  ↑__________ Orchestrator + Reviewer __________↑
```

| Agent | Role | Method |
|---|---|---|
| **Log Reader** | Turns raw log lines into structured events | Regex (deterministic) |
| **Threat Analyst** | Finds attacks in the events | Detection rules + LLM |
| **Reporter** | Writes a human-readable report | LLM |
| **Orchestrator** | Passes shared state between agents | Python → LangGraph |

**Design principle:** use code for what must be exact (parsing, counting), and the LLM for what needs language and judgment (explaining, reporting).

## 🎯 Attacks detected

- **SSH brute-force** — many failed logins from one IP in a short time
- **Port scan** — one IP probing many ports
- **Suspicious sudo** — privileged access to sensitive files (e.g. `/etc/shadow`)

## ✅ Success criteria

- Detect all 3 attack types with **≥ 80% detection rate** on test data
- Generate a report in **under 1 minute**
- Run fully **offline / local**

---

## 📂 Project structure

```
ai-security-team/
├── agents/
│   └── log_reader.py     # Agent 1: parses SSH / UFW / sudo logs
├── data/
│   ├── test.log          # synthetic logs (normal + attacks)
│   └── answers.json      # ground truth for evaluation
├── tests/                # pytest tests
├── pipeline.py           # orchestrator
└── generate_logs.py      # synthetic attack log generator
```

## 🚀 Quick start

```bash
git clone https://github.com/SawWaiYanHtet/ai-security-team-multi-agent-system.git
cd ai-security-team-multi-agent-system
python3 -m venv .venv
source .venv/bin/activate
pip install ollama pytest
ollama pull qwen2.5:7b

python generate_logs.py      # create test logs
python pipeline.py           # run the agent pipeline
python -m pytest -v          # run tests
```

---

## 🗺️ Roadmap

- [x] **Week 0** — Setup, log basics, synthetic data, agent design
- [x] **Week 1** — Agent 1: Log Reader (81/81 events parsed, 6 tests passing)
- [ ] **Week 2** — Agent 2: Threat Analyst
- [ ] **Week 3** — Agent 3: Reporter
- [ ] **Week 4** — Orchestrator + shared state
- [ ] **Week 5** — Reviewer loop + error handling
- [ ] **Week 6** — Migrate to LangGraph
- [ ] **Week 7** — Streamlit UI + evaluation
- [ ] **Week 8** — Demo video + write-up

## ⚠️ Ethics

All logs in this repo are **synthetic**. This tool is for analyzing **your own systems only**.

## 🛠️ Tech stack

Python · Ollama (qwen2.5) · Regex · pytest · LangGraph (planned) · Streamlit (planned)

---

👤 **Saw Wai Yan Htet** — [LinkedIn](https://www.linkedin.com/in/saw-wai-yan-htet)