import json
from edsl import Scenario, ScenarioList

with open("conjoint_choice_sets.json", "r") as f:
    design = json.load(f)

attributes = design["attributes"]
attr_names = list(attributes.keys())

scenarios = []
for version in design["versions"]:
    s = {"design_version": version["version"]}
    for t_idx, choice_set in enumerate(version["choice_sets"], 1):
        for p_idx, profile in enumerate(choice_set):
            opt_letter = chr(ord("a") + p_idx)
            # Formatted description for question text
            desc = ", ".join(f"{attr}: {profile[attr]}" for attr in attr_names)
            s[f"task_{t_idx}_opt_{opt_letter}"] = desc
            # Individual attributes for analysis
            for attr in attr_names:
                s[f"task_{t_idx}_opt_{opt_letter}_{attr}"] = profile[attr]
    scenarios.append(Scenario(s))

scenario_list = ScenarioList(scenarios)
