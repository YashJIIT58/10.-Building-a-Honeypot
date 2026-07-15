from pathlib import Path

log=Path("logs/connections.log")
if not log.exists():
    print("No log file found.")
else:
    print(log.read_text())
