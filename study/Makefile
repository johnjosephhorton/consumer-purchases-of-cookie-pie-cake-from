results.json.gz: create_results.py study_survey.py study_scenario_list.py study_agent_list.py study_model_list.py
	python create_results.py

analyze: results.csv analyze_conjoint.py design_spec.json
	python analyze_conjoint.py

results.csv: results.json.gz
	@echo "results.csv is produced alongside results.json.gz"
