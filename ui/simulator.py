"""C. Interactive simulator: the main feature."""

import streamlit as st

from modules.constants import DEFAULT_SHOTS, MAX_SHOTS, MESSAGES, MIN_SHOTS
from modules.decoding import DECODING_DESCRIPTION
from modules.encoding import get_encoding
from modules.quantum_circuit import STAGE_NAMES, build_stage_circuits
from modules.simulation import SimulationError, run_simulation
from modules.visualization import circuit_figure, histogram_figure

from .components import card, circuit, figure, hero

STAGE_NOTES = (
    "Both qubits start in |0⟩.",
    "H on Alice's qubit, then CNOT from Alice to Bob, creates Φ+.",
    "Alice applies her gate to her qubit only. The barrier separates the stages.",
    "After the barrier Alice's qubit is with Bob, who applies CNOT and then H.",
    "Alice's qubit is read into c1 (left bit) and Bob's into c0 (right bit).",
)


def render() -> None:
    hero("Superdense Coding Simulator",
         "Choose a message, run it on Qiskit Aer and follow every stage of the circuit")

    with st.form("simulator"):
        left, right = st.columns(2)
        message = left.radio("Alice's classical message", MESSAGES, horizontal=True)
        shots = right.number_input("Number of shots", MIN_SHOTS, MAX_SHOTS, DEFAULT_SHOTS,
                                   step=100)
        submitted = st.form_submit_button("▶ Run simulation", type="primary")

    if submitted:
        try:
            st.session_state.simulation = run_simulation(message, int(shots))
        except (ValueError, SimulationError) as error:
            st.session_state.pop("simulation", None)
            st.error(str(error))

    result = st.session_state.get("simulation")
    if result is None:
        st.info("Pick a message and press **Run simulation**.")
        return

    encoding = get_encoding(result.message)
    if result.passed:
        st.success(f"SUCCESS: Bob decoded **{result.decoded}**, matching Alice's message "
                   f"in all {result.shots} shots.")
    else:
        st.error(f"FAILURE: expected {result.message}, most frequent result {result.decoded}.")

    cols = st.columns(4)
    card(cols[0], "Selected message", result.message, "Alice's two classical bits")
    card(cols[1], "Encoding gate", encoding.label, "Applied to Alice's qubit", "blue")
    card(cols[2], "Decoded message", result.decoded, "Read by Bob", "purple")
    card(cols[3], "Correct recovery", f"{100 * result.success_frequency:.1f}%",
         f"Theory: {100 * result.success_probability:.1f}%")

    left, right = st.columns([2, 3])
    with left:
        st.markdown(f"**Bell state generated:** Φ+, then encoded to {encoding.bell_name}")
        st.latex(encoding.bell_latex)
        st.markdown(f"**Decoding:** {DECODING_DESCRIPTION}")
        st.markdown("**Measurement counts**")
        st.table([{"Outcome (c1 c0)": m, "Counts": result.counts[m]} for m in MESSAGES])
    with right:
        figure(histogram_figure(result.counts, result.message))

    st.subheader("Circuit at every stage")
    st.caption("Top wire: Alice's qubit (q0). Bottom wire: Bob's qubit (q1).")
    stages = build_stage_circuits(result.message)
    for tab, name, note in zip(st.tabs(list(STAGE_NAMES)), STAGE_NAMES, STAGE_NOTES):
        with tab:
            st.write(note)
            circuit(circuit_figure(stages[name]))
