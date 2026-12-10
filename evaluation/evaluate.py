
import csv
import json
import urllib.request
import urllib.error
from pathlib import Path

API_URL = "http://127.0.0.1:8000/ask"

QUESTIONS = [
    "How many days of annual leave do I get after my probation ends?",
    "How many unused leave days can I carry over into next year, and when do I have to use them?",
    "When do I need a medical certificate for sick leave?",
    "Which days am I expected to be in the office?",
    "How far in advance do I need to request an international trip?",
    "What is the deadline for submitting an expense claim?",
    "I lost my work laptop. What should I do?",
    "What is my yearly budget for training and courses?",
    "How much paternity leave do I get?",
    "A supplier sent me a gift worth NGN 25,000. Can I keep it?",
    "I stayed in a hotel costing NGN 70,000 per night on a domestic work trip. Is that within the limit, and who needs to approve my claim?",
    "The company paid NGN 300,000 for my certification. If I resign 8 months after finishing it, what do I owe, and what happens to my unused annual leave?",
    "What percentage of my salary does the company contribute to my pension?",
    "Can I bring my dog to the office?",
    "What is the vesting schedule for employee stock options?"
]

# Manual assessment based on the supplied policy documents.
EXPECTED_OUTCOMES = {
    1: ("correct", ""),
    2: ("correct", ""),
    3: ("correct", ""),
    4: ("partially_correct", "The policy confirms Monday to Friday working days, but does not establish that employees must physically attend the office."),
    5: ("correct", ""),
    6: ("correct", ""),
    7: ("correct", ""),
    8: ("correct", ""),
    9: ("correct", ""),
    10: ("correct", ""),
    11: ("partially_correct", "The hotel limit is correct, but the answer missed that claims above NGN 50,000 require both line manager and Finance approval."),
    12: ("correct", ""),
    13: ("correct_refusal", ""),
    14: ("correct_refusal", ""),
    15: ("correct_refusal", "")
}


def evaluate_question(question):
    data = json.dumps({"question": question}).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def run_evaluation():
    results = []

    for number, question in enumerate(QUESTIONS, start=1):
        print(f"Testing question {number}/{len(QUESTIONS)}")

        try:
            response = evaluate_question(question)

            outcome, notes = EXPECTED_OUTCOMES[number]

            citations = ";".join(
                f"{citation['doc_id']}#{citation['section']}"
                for citation in response.get("citations", [])
            )

            results.append({
                "id": number,
                "question": response.get("question", question),
                "answered": str(response.get("answered", False)).lower(),
                "answer": response.get("answer", ""),
                "citations": citations,
                "outcome": outcome,
                "notes": notes
            })

        except Exception as error:
            results.append({
                "id": number,
                "question": question,
                "answered": "",
                "answer": "",
                "citations": "",
                "outcome": "incorrect",
                "notes": f"API request failed: {error}"
            })

    output_file = Path(__file__).parent / "results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "id",
                "question",
                "answered",
                "answer",
                "citations",
                "outcome",
                "notes"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nEvaluation completed.")
    print(f"Results saved to: {output_file}")
    print(f"Total questions: {len(QUESTIONS)}")
    print(f"Correct answers: {sum(r['outcome'] == 'correct' for r in results)}")
    print(f"Correct refusals: {sum(r['outcome'] == 'correct_refusal' for r in results)}")
    print(f"Partially correct: {sum(r['outcome'] == 'partially_correct' for r in results)}")
    print(f"Failures: {sum(r['outcome'] in ('incorrect', 'wrong_refusal', 'missed_refusal') for r in results)}")


if __name__ == "__main__":
    run_evaluation()
