from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "08-simulated-automation-flow"
sys.path.insert(0, str(PROJECT))

from automation_flow import AutomationRequest, SimulationPolicy, StepName, run_automation

request = AutomationRequest("DEMO-001", ("north", "south", "west", "east"))

result = run_automation(request)
evidence = {item.key: item.value for item in result.evidence}
print("input_count:", evidence["input_count"])
print("processed_count:", evidence["processed_count"])
print("Output:", result.output_items)
print("Events:", len(result.events))

failed = run_automation(request, policy=SimulationPolicy(fail_at=StepName.PROCESS))
for step in failed.steps:
    print(step.step, step.status)
print("Evidence that remains:", [item.key for item in failed.evidence])
print("Output:", failed.output_items, "| events:", len(failed.events))
