# crewai-ager

Translate a validated AGER/OKF AgentGraph into a CrewAI hierarchical Crew (manager_agent, max_iter, tasks).

Author graphs with [`okf-agent-graph`](https://github.com/SpillwaveSolutions/okf-agent-graph).
This plugin only compiles.

A host gets a manifest, never a fork. See [docs/HOSTS.md](docs/HOSTS.md).

| Host | Reads |
| --- | --- |
| **Agent Plugins 1.0** | [`plugin.json`](plugin.json) + `skills/` |
| **Claude Code** | `.claude-plugin/` |
| **Grok Build** | Claude layout + `.grok-plugin/` |
| **Codex** | `.codex-plugin/` |
| **Cursor** | `.cursor-plugin/` + [hosts/cursor/SKILL.md](hosts/cursor/SKILL.md) |

## Install

```bash
claude plugin marketplace add SpillwaveSolutions/crewai-ager
claude plugin install crewai-ager@crewai-ager-marketplace

codex plugin marketplace add SpillwaveSolutions/crewai-ager
```

Cursor: `/plugin install crewai-ager` — [docs/CURSOR.md](docs/CURSOR.md).

## Use

```
/ager-to-crewai
```

```bash
python3 scripts/emit.py --bundle path/to/sample-ager --out ./generated
```

## License

MIT
