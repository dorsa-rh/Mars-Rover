import subprocess
import sys
from pathlib import Path

# Locate the project files
folder = Path(__file__).parent

# Read the commands and separate them into individual tests
tests = (folder / "commands.txt").read_text().strip().split("\n\n")

# Expected REPORT output for each test
expected_outputs = [
    "0,1,NORTH",
    "0,0,WEST",
    "3,3,NORTH",
    "1,1,NORTH",
    "4,4,NORTH",
    "0,1,NORTH"
]

if len(tests) != len(expected_outputs):
    raise ValueError("Each test must have an expected output.")

passed = 0

# Execute each test independently
for i, commands in enumerate(tests):

    # Start a new simulation and provide the commands
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(folder / "MarsRover.py")],
        input=commands + "\n",
        capture_output=True,
        encoding="utf-8",
        check=True
    )

    # Extract REPORT results and ignore the board visualisation
    reports = [
        line for line in result.stdout.splitlines()
        if "," in line
    ]

    # Compare the actual and expected results
    if reports == [expected_outputs[i]]:
        print(f"Test {i + 1}: PASSED")
        passed += 1

    else:
        print(f"Test {i + 1}: FAILED")
        print(f"Expected: {expected_outputs[i]}")
        print(f"Received: {reports}")

print(f"\n{passed}/{len(tests)} tests passed.")

if passed != len(tests):
    sys.exit(1)