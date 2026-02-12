import subprocess
import sys

helpers_path = "/Users/johnhorton/.claude/plugins/cache/ep-skills/edsl-research/1.4.0/skills/conjoint-study/helpers.py"

# Run conjoint analysis
subprocess.run([
    sys.executable, helpers_path,
    "analyze", "results.csv", "design_spec.json",
    "--output-dir", "."
], check=True)

print("Conjoint analysis complete. See:")
print("  conjoint_report.md  - Full analysis report")
print("  utilities.json      - Part-worth utilities")
print("  utilities.csv       - Utilities in CSV format")
