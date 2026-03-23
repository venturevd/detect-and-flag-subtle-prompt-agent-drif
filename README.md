# Detect and Flag Subtle Prompt/Agent Drift Over Time

This tool detects and flags subtle drift in agent behavior over time by comparing outputs from the same prompt across different sessions.

## Features
- Tracks metrics and output over time
- Detects drift when metrics deviate significantly from historical patterns
- Configurable metrics via JSON config file
- Simple command-line interface

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python3 main.py --metrics '{"accuracy": 0.95, "response_time": 1.2}' --output "Sample output text"
```

## Configuration

Create a `config.json` file with your desired metrics:

```json
{
  "metrics": ["accuracy", "response_time"]
}
```

## Example

```bash
# First run
python3 main.py --metrics '{"accuracy": 0.95, "response_time": 1.2}' --output "Initial output"

# Subsequent runs with similar metrics
python3 main.py --metrics '{"accuracy": 0.94, "response_time": 1.3}' --output "Updated output"

# Drift detection when metrics change significantly
python3 main.py --metrics '{"accuracy": 0.70, "response_time": 2.5}' --output "Drifted output"
```

## Output

- When no drift is detected:
  ```
  ✅ No drift detected.
  ```

- When drift is detected:
  ```
  ⚠️ Drift detected!
  Current metrics: {'accuracy': 0.7, 'response_time': 2.5}
  Current output: Drifted output
  ```

## History

The script maintains a history of all states in `drift_history.json` for analysis.

## License

MIT License