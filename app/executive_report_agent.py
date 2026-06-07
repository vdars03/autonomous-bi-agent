from datetime import datetime


def build_report(state):

    report = f"""
EXECUTIVE REPORT
==============================

Generated:
{datetime.now()}

Question:
{state['question']}

Business Summary:
{state['answer']}

Statistics:
{state['statistics']}

Visualization:
{state['visualization']}

SQL Executed:
{state['sql']}
"""

    filename = (
        "reports/executive_report.txt"
    )

    with open(
        filename,
        "w"
    ) as f:
        f.write(report)

    return filename