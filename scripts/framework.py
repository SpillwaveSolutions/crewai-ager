"""CrewAI emitter."""

from __future__ import annotations

from ir import AgerGraph


def generate(graph: AgerGraph) -> dict[str, str]:
    lead = next(a for a in graph.agents if a.role == "orchestrator")
    agent_blocks = []
    task_blocks = []
    names = []
    for a in graph.agents:
        py = a.id.replace("-", "_")
        names.append(py)
        agent_blocks.append(
            f"{py} = Agent(\n"
            f"    role={a.title!r},\n"
            f"    goal={a.description!r},\n"
            f"    backstory={a.instructions!r},\n"
            f"    allow_delegation={a.role == 'orchestrator'},\n"
            f"    verbose=True,\n"
            f")"
        )
        task_blocks.append(
            f"task_{py} = Task(\n"
            f"    description={a.instructions!r},\n"
            f"    expected_output={('record ' + (a.record_key or a.id))!r},\n"
            f"    agent={py},\n"
            f")"
        )
    lead_py = lead.id.replace("-", "_")
    return {
        "pyproject.toml": f"""[project]
name = "{graph.id}-crewai"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["crewai>=0.80"]
""",
        "README.md": f"""# {graph.title} — CrewAI

Compiled from AGER {graph.ager_version}.

- manager_agent: `{lead.id}`
- max_iter: {graph.max_turns}  (AGER LoopPolicy.max_turns)
- price_budget: ${graph.price_budget} (documented, not metered)

```bash
pip install -e .
python crew.py
```
""",
        "crew.py": (
            f"# Generated from AGER {graph.ager_version}: {graph.title}\n"
            "from crewai import Agent, Crew, Process, Task\n\n"
            + "\n\n".join(agent_blocks)
            + "\n\n"
            + "\n\n".join(task_blocks)
            + f"""

crew = Crew(
    agents=[{", ".join(names)}],
    tasks=[{", ".join("task_" + n for n in names)}],
    process=Process.hierarchical,
    manager_agent={lead_py},
    max_iter={graph.max_turns},
    memory=True,
    verbose=True,
)


if __name__ == "__main__":
    print(crew.kickoff(inputs={{"query": "demo"}}))
"""
        ),
    }
