"""Regression test for the Streamlit + Qiskit segmentation fault."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Runs in a fresh interpreter so that Qiskit is not already loaded.
SCRIPT = """
import threading

def in_new_thread(function):
    thread = threading.Thread(target=function)
    thread.start()
    thread.join()

def first_page_load():
    from modules.quantum_circuit import new_circuit
    new_circuit()

def later_click():
    from modules.education import build_steps
    build_steps("11")

in_new_thread(first_page_load)
for _ in range(50):
    in_new_thread(later_click)
print("survived")
"""


def test_qiskit_survives_short_lived_threads():
    completed = subprocess.run(
        [sys.executable, "-c", SCRIPT], cwd=ROOT, capture_output=True, text=True, timeout=120
    )
    assert completed.returncode == 0, completed.stderr
    assert "survived" in completed.stdout
