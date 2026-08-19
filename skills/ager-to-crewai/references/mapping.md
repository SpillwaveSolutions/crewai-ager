# CrewAI mapping

| AGER | CrewAI |
| --- | --- |
| AgentGraph | Crew(process=hierarchical) |
| OrchestratorAgent | manager_agent |
| Worker / Judge / Synthesizer | Agent + Task |
| LoopPolicy.max_turns | Crew.max_iter |
| ScratchPad | Crew memory=True |
| Tool + ToolRule | Agent tools + documented guards |
