"""A separate process that tries to create one identity; used by the race test.

Usage: population_create_worker.py <database file> <creation as JSON>
Prints "ready", waits for a line on standard input, then prints the outcome.
"""

import json
import sys

from concord.population import PopulationRegistry


def main() -> None:
    registry = PopulationRegistry(sys.argv[1])
    creation = json.loads(sys.argv[2])
    print("ready", flush=True)
    sys.stdin.readline()
    try:
        registry.create_identity(creation)
        print(json.dumps({"status": "created"}), flush=True)
    except Exception as error:  # noqa: BLE001 - every refusal is reported to the test
        print(json.dumps({"status": "rejected", "message": str(error)}), flush=True)
    finally:
        registry.close()


if __name__ == "__main__":
    main()
