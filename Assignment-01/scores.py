import requests
import matplotlib.pyplot as plt
from statistics import mean, median
from pathlib import Path

API_URL = "http://127.0.0.1:8000/api/students"

output = Path("output")
output.mkdir(exist_ok=True)

try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    data = response.json()
    students = data["students"]

    if not students:
        raise ValueError("No student records found")

    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    average = mean(scores)

    print("\nSTUDENT PERFORMANCE REPORT")
    print("-" * 40)

    print("Total students:", len(students))
    print(f"Average score: {average:.2f}")
    print("Median score:", median(scores))
    print("Highest score:", max(scores))
    print("Lowest score:", min(scores))

    colors = [
        "steelblue" if score >= average else "orange"
        for score in scores
    ]

    plt.figure(figsize=(10, 6))

    bars = plt.bar(names, scores, color=colors)

    plt.bar_label(bars, padding=3)

    plt.axhline(
        average,
        color="red",
        linestyle="--",
        label=f"Average: {average:.2f}"
    )

    plt.title("Student Test Score Analysis")
    plt.xlabel("Student Name")
    plt.ylabel("Test Score")
    plt.ylim(0, 110)
    plt.legend()
    plt.tight_layout()

    chart = output / "student_performance.png"

    plt.savefig(chart, dpi=200)
    plt.close()

    print("\nChart saved:", chart)

except (requests.RequestException, ValueError, KeyError) as error:
    print("Operation failed:", error)