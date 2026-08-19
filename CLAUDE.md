# CLAUDE.md — crewai-ager

A **translator** to **CrewAI**. Author graphs with `okf-agent-graph`.

Command: `/ager-to-crewai`

```bash
python3 scripts/emit.py --bundle <AGER> --out ./generated
```

See docs/HOSTS.md and docs/CURSOR.md.

- Do not invent agents
- LoopPolicy order: goal, deadline, price, max_turns, no_progress
- Never claim production-ready without tests
