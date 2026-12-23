"""Automated tests for the protocol and a smoke test of every page."""

from pathlib import Path

import numpy as np
import pytest
from qiskit.quantum_info import Statevector
from streamlit.testing.v1 import AppTest

from modules.constants import ALICE_QUBIT, MESSAGES
from modules.education import build_steps
from modules.experiments import (overall_success_percentage, run_entanglement_comparison,
                                 run_test_bench, test_bench_rows as bench_rows)
from modules.quantum_circuit import STAGE_NAMES, build_stage_circuits
from modules.simulation import (alice_reduced_state, exact_probabilities, run_simulation,
                                statevector_of)

APP = str(Path(__file__).resolve().parents[1] / "app.py")

# Amplitudes in |Alice Bob> order: 00, 01, 10, 11
EXPECTED_BELL = {
    "00": np.array([1, 0, 0, 1]) / np.sqrt(2),
    "01": np.array([0, 1, 1, 0]) / np.sqrt(2),
    "10": np.array([1, 0, 0, -1]) / np.sqrt(2),
    "11": np.array([0, 1, -1, 0]) / np.sqrt(2),
}


@pytest.mark.parametrize("message", MESSAGES)
def test_message_is_recovered_in_every_shot(message):
    result = run_simulation(message, shots=2000)
    assert result.decoded == message
    assert result.counts[message] == 2000
    assert result.success_probability == pytest.approx(1.0)
    assert result.passed


@pytest.mark.parametrize("message", MESSAGES)
def test_encoded_state_matches_bell_table_up_to_global_phase(message):
    state = statevector_of(build_stage_circuits(message)[STAGE_NAMES[2]])
    # reorder from Qiskit's (Bob, Alice) indexing to |Alice Bob>
    ours = state.data[[0, 2, 1, 3]]
    assert abs(np.vdot(EXPECTED_BELL[message], ours)) == pytest.approx(1.0)


@pytest.mark.parametrize("message", MESSAGES)
def test_alice_only_touches_her_own_qubit(message):
    stages = build_stage_circuits(message)
    added = stages[STAGE_NAMES[2]].data[len(stages[STAGE_NAMES[1]].data):]
    for instruction in added:
        if instruction.operation.name != "barrier":
            indices = [stages[STAGE_NAMES[2]].find_bit(q).index for q in instruction.qubits]
            assert indices == [ALICE_QUBIT]


@pytest.mark.parametrize("message", MESSAGES)
def test_travelling_qubit_alone_reveals_nothing(message):
    state = statevector_of(build_stage_circuits(message)[STAGE_NAMES[2]])
    assert np.allclose(alice_reduced_state(state), np.eye(2) / 2)


def test_without_entanglement_success_is_half():
    data = run_entanglement_comparison(shots=4000, seed=7)
    for result in data["separable"]:
        assert result.success_probability == pytest.approx(0.5)
        assert 0.45 < result.success_frequency < 0.55
        assert not result.passed
    assert overall_success_percentage(data["entangled"]) == 100.0


def test_without_entanglement_messages_collapse_into_pairs():
    probabilities = {m: exact_probabilities(build_stage_circuits(m, False)[STAGE_NAMES[-1]])
                     for m in MESSAGES}
    for first, second in (("00", "10"), ("01", "11")):
        assert probabilities[first] == pytest.approx(probabilities[second])


def test_test_bench_reports_all_pass():
    results = run_test_bench(shots=500)
    rows = bench_rows(results)
    assert [row["Decoded Output"] for row in rows] == list(MESSAGES)
    assert all("PASS" in row["Status"] for row in rows)
    assert overall_success_percentage(results) == 100.0


@pytest.mark.parametrize("message", MESSAGES)
def test_walkthrough_final_state_is_the_message(message):
    steps = build_steps(message)
    assert len(steps) == 8
    assert steps[-2].after.lstrip("-") == rf"|{message}\rangle"


@pytest.mark.parametrize("message", ["", "2", "000", "ab"])
def test_invalid_message_rejected(message):
    with pytest.raises(ValueError):
        run_simulation(message)


@pytest.mark.parametrize("shots", [0, -5, 100_001, 1.5, True])
def test_invalid_shots_rejected(shots):
    with pytest.raises(ValueError):
        run_simulation("00", shots=shots)


@pytest.mark.parametrize("page,button", [
    (0, None), (1, None), (2, "Run simulation"), (3, "Next"),
    (4, "Run all four"), (5, "Run comparison"),
])
def test_every_page_renders(page, button):
    app = AppTest.from_file(APP, default_timeout=90).run()
    app.sidebar.radio[0].set_value(app.sidebar.radio[0].options[page]).run()
    if button:
        next(b for b in app.button if button in b.label).click().run()
    assert not app.exception
    assert not app.error
