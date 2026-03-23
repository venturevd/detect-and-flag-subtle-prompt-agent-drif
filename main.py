import argparse
import json
import os
import time
from typing import List, Dict, Any

class DriftDetector:
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.config = self.load_config()
        self.history = self.load_history()
        self.current_state = self.initialize_state()

    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file."""
        if not os.path.exists(self.config_path):
            return {}
        with open(self.config_path, "r") as f:
            return json.load(f)

    def load_history(self) -> List[Dict[str, Any]]:
        """Load historical data."""
        history_file = "drift_history.json"
        if not os.path.exists(history_file):
            return []
        with open(history_file, "r") as f:
            return json.load(f)

    def initialize_state(self) -> Dict[str, Any]:
        """Initialize current state based on config."""
        return {
            "timestamp": time.time(),
            "metrics": {k: 0 for k in self.config.get("metrics", [])},
            "output": ""
        }

    def update_state(self, metrics: Dict[str, float], output: str) -> None:
        """Update current state with new metrics and output."""
        self.current_state = {
            "timestamp": time.time(),
            "metrics": metrics,
            "output": output
        }

    def detect_drift(self) -> bool:
        """Detect drift based on historical data and current state."""
        if len(self.history) < 2:
            return False

        # Simple drift detection: check if any metric has changed significantly
        for metric in self.config.get("metrics", []):
            if not metric:
                continue

            # Get historical values for this metric
            historical_values = [h["metrics"].get(metric, 0) for h in self.history]
            current_value = self.current_state["metrics"].get(metric, 0)

            # Calculate standard deviation and mean
            mean = sum(historical_values) / len(historical_values)
            variance = sum((x - mean) ** 2 for x in historical_values) / len(historical_values)
            std_dev = variance ** 0.5

            # Detect drift if current value is more than 2 std devs from mean
            if abs(current_value - mean) > 2 * std_dev:
                return True

        return False

    def log_state(self) -> None:
        """Log current state to history."""
        self.history.append(self.current_state)
        with open("drift_history.json", "w") as f:
            json.dump(self.history, f, indent=2)

    def run(self, metrics: Dict[str, float], output: str) -> None:
        """Run drift detection with new metrics and output."""
        self.update_state(metrics, output)
        if self.detect_drift():
            print("⚠️ Drift detected!")
            print(f"Current metrics: {self.current_state['metrics']}")
            print(f"Current output: {self.current_state['output']}")
        else:
            print("✅ No drift detected.")
        self.log_state()


def main():
    parser = argparse.ArgumentParser(description="Detect and flag subtle prompt/agent drift.")
    parser.add_argument("--metrics", type=json.loads, default="{}", help="JSON string of metrics to analyze")
    parser.add_argument("--output", type=str, default="", help="Output text to analyze")
    parser.add_argument("--config", type=str, default="config.json", help="Path to config file")
    args = parser.parse_args()

    detector = DriftDetector(args.config)
    detector.run(args.metrics, args.output)


if __name__ == "__main__":
    main()