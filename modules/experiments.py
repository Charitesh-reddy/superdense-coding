"""The all-message test bench and the with/without-entanglement comparison."""

from .constants import DEFAULT_SHOTS, MESSAGES
from .encoding import get_encoding
from .simulation import run_simulation


def run_test_bench(shots: int = DEFAULT_SHOTS, seed: int | None = None) -> list:
    """Run all four messages through the normal protocol."""
    return [run_simulation(message, shots, True, seed) for message in MESSAGES]


def test_bench_rows(results: list) -> list:
    return [
        {
            "Input": r.message,
            "Gate": get_encoding(r.message).label,
            "Decoded Output": r.decoded,
            "Status": "✅ PASS" if r.passed else "❌ FAIL",
        }
        for r in results
    ]


def overall_success_percentage(results: list) -> float:
    """Percentage of all shots, over all messages, that recovered the message."""
    total = sum(r.shots for r in results)
    correct = sum(r.counts[r.message] for r in results)
    return 100.0 * correct / total


def run_entanglement_comparison(shots: int = DEFAULT_SHOTS, seed: int | None = None) -> dict:
    """Run every message with and without the shared Bell pair."""
    return {
        "entangled": [run_simulation(m, shots, True, seed) for m in MESSAGES],
        "separable": [run_simulation(m, shots, False, seed) for m in MESSAGES],
    }
