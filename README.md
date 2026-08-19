# crewai-ager

AGER → **CrewAI** emitter.

Maps OrchestratorAgent → `manager_agent`, workers → `Agent`, LoopPolicy.max_turns → `Crew(max_iter=...)`.

```bash
pip install -e ../ager-translators
ager-compile --target crewai --out ./generated
```

Compiler: [ager-translators](https://github.com/SpillwaveSolutions/ager-translators).
