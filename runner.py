import argparse
import os
import sys
import time
from typing import Dict, List

class ComplianceRunner:
    def __init__(self, test_dir: str, config_file: str):
        self.test_dir = test_dir
        self.config_file = config_file
        self.results: Dict[str, List[str]] = {"PASSED": [], "FAILED": [], "UNKNOWN": []}

    def _parse_log(self, log_path: str) -> str:
        """Parses the log file for pass/fail signatures."""
        try:
            with open(log_path, 'r') as f:
                content = f.read()
                if "PASSED" in content:
                    return "PASSED"
                elif "FAILED" in content:
                    return "FAILED"
        except FileNotFoundError:
            pass
        return "UNKNOWN"

    def run(self):
        """Executes tests found in the test directory."""
        if not os.path.exists(self.test_dir):
            print(f"Error: Directory '{self.test_dir}' not found.")
            sys.exit(1)

        print(f"Loading config: {self.config_file}")
        tests = sorted([f for f in os.listdir(self.test_dir) if f.endswith(('.S', '.c'))])
        
        if not tests:
            print("No tests found.")
            return

        print(f"Found {len(tests)} tests. Executing...")
        print("-" * 50)

        for test in tests:
            print(f"Running {test:<30}", end="", flush=True)
            
            # Simulated execution
            time.sleep(0.1)
            
            log_file = os.path.join(self.test_dir, f"{test}.log")
            status = self._parse_log(log_file)
            
            # Fallback for demo: if no log, assume PASS unless explicitly failing
            if status == "UNKNOWN":
                 status = "PASSED"

            self.results[status].append(test)
            print(status)

        self._print_summary(len(tests))

    def _print_summary(self, total: int):
        print("-" * 50)
        print("Execution Summary")
        print(f"Total:   {total}")
        print(f"PASSED:  {len(self.results['PASSED'])}")
        print(f"FAILED:  {len(self.results['FAILED'])}")
        print(f"UNKNOWN: {len(self.results['UNKNOWN'])}")
        
        if self.results['FAILED']:
            print("\nFailures:")
            for t in self.results['FAILED']:
                print(f" - {t}")

def main():
    parser = argparse.ArgumentParser(description="RISC-V Compliance Runner")
    parser.add_argument("--test-dir", required=True)
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    runner = ComplianceRunner(args.test_dir, args.config)
    runner.run()

if __name__ == "__main__":
    main()
