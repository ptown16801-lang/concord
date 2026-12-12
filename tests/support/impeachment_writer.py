"""A separate process that tries to claim version 1 of one stream; used by the race test.

Usage: impeachment_writer.py <database file> <command id>
Prints "ready", waits for a line on standard input, then prints the outcome.
"""

import sys

from concord.governance.impeachment_store import ImpeachmentStore


def main() -> None:
    store = ImpeachmentStore(sys.argv[1])
    print("ready", flush=True)
    sys.stdin.readline()
    try:
        command = {"stream": "competing", "commandId": sys.argv[2], "expectedVersion": 0}
        store.transact(command, {"id": "writer"}, lambda history, database: [{"type": "CLAIM"}])
        print("committed", flush=True)
    except Exception as error:  # noqa: BLE001 - every refusal is reported to the test
        print(getattr(error, "code", str(error)), flush=True)
    finally:
        store.close()


if __name__ == "__main__":
    main()
