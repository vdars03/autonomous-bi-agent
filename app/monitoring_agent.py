import json
from datetime import datetime


def log_execution(state):

    log = {
        "timestamp": str(datetime.now()),
        "question": state["question"],
        "sql": state["sql"],
        "statistics": state["statistics"],
        "visualization": state["visualization"],
        "report_path": state["report_path"]
    }

    with open(
        "logs/agent_logs.jsonl",
        "a"
    ) as f:
        f.write(
            json.dumps(log) + "\n"
        )

    return "logged"