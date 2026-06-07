import sys
import os
import json
import time

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from app.multi_agent import run_multi_agent


def evaluate():

    with open(
        "evaluation/benchmark_questions.json",
        "r"
    ) as f:

        questions = json.load(f)

    results = []

    success_count = 0

    for item in questions:

        question = item["question"]

        start = time.time()

        try:

            response = run_multi_agent(
                question
            )

            success = (
                response.get("error", "")
                == ""
            )

            if success:
                success_count += 1

        except Exception as e:

            success = False

            response = {
                "error": str(e)
            }

        end = time.time()

        results.append(
            {
                "question": question,
                "success": success,
                "latency_seconds": round(
                    end - start,
                    2
                ),
                "error": response.get(
                    "error",
                    ""
                )
            }
        )

    accuracy = round(
        success_count /
        len(questions) * 100,
        2
    )

    summary = {
        "accuracy": accuracy,
        "total_questions": len(
            questions
        ),
        "successful": success_count,
        "results": results
    }

    with open(
        "evaluation/results.json",
        "w"
    ) as f:

        json.dump(
            summary,
            f,
            indent=4
        )

    return summary


if __name__ == "__main__":

    result = evaluate()

    print(result)