"""Milestone 4: Measure the five in-scope and five out-of-scope distances."""
import config
from questions import QUESTIONS, OUT_OF_SCOPE
from store import search


def measure(questions):
    distances = []
    for item in questions:
        question = item["question"] if isinstance(item, dict) else item
        results = search(question, top_k=config.TOP_K, corpus="city_guides")
        best = min((r.distance for r in results), default=float("inf"))
        distances.append(best)
        print(f"{best:.4f} | {question}")
    return distances


if __name__ == "__main__":
    print("IN CORPUS")
    inside = measure(QUESTIONS)
    print("OUT OF SCOPE")
    outside = measure(OUT_OF_SCOPE)
    if inside and outside and max(inside) < min(outside):
        print(f"Suggested cutoff: {(max(inside) + min(outside)) / 2:.4f}")
    else:
        print("No clean separation: review individual misses before setting a cutoff.")
