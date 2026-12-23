"""E. Why the shared Bell pair is essential."""

import streamlit as st

from modules.constants import DEFAULT_SHOTS, MAX_SHOTS, MESSAGES
from modules.experiments import overall_success_percentage, run_entanglement_comparison
from modules.quantum_circuit import build_protocol_circuit
from modules.simulation import SimulationError
from modules.visualization import circuit_figure, comparison_figure

from .components import circuit, figure, hero


def render() -> None:
    hero("Without-Entanglement Experiment",
         "Same encoding, same decoding, but no Bell pair shared in advance")

    shots = st.number_input("Shots per message", 100, MAX_SHOTS, DEFAULT_SHOTS, step=100)
    if st.button("▶ Run comparison", type="primary"):
        try:
            st.session_state.comparison = run_entanglement_comparison(int(shots))
        except (ValueError, SimulationError) as error:
            st.session_state.pop("comparison", None)
            st.error(str(error))

    data = st.session_state.get("comparison")
    if data is None:
        st.info("Press the button to compare the two protocols.")
    else:
        left, right = st.columns(2)
        left.metric("With Bell pair", f"{overall_success_percentage(data['entangled']):.1f}%")
        right.metric("Without entanglement",
                     f"{overall_success_percentage(data['separable']):.1f}%")
        figure(comparison_figure(data["entangled"], data["separable"]))

        st.markdown("**Theoretical outcome probabilities without entanglement**")
        st.table([
            {"Sent": r.message,
             **{f"P({m})": f"{100 * r.probabilities[m]:.0f}%" for m in MESSAGES}}
            for r in data["separable"]
        ])

    st.subheader("Why this happens")
    st.markdown(
        """
- Without the Bell pair, Alice's gates act on her own independent qubit in |0⟩. **I** and **Z**
  leave it as |0⟩ (up to phase); **X** and **Z then X** turn it into |1⟩ (up to phase). So 00
  and 10 reach Bob as the same state, and so do 01 and 11.
- Bob's decoder then gives one of **two** equally likely answers. A single run **can still be
  correct by chance**: here each message is recovered about half the time.
- A different starting state does not remove the limit. Without prior entanglement, one
  transmitted qubit carries at most **1 bit** (Holevo bound), so four equally likely messages
  can be identified with an average success of at most **50%**.
- Bob's own unentangled qubit never interacted with the message, so it adds no information.
"""
    )

    st.subheader("Circuits for one message")
    message = st.selectbox("Message", MESSAGES, index=2)
    left, right = st.columns(2)
    with left:
        st.markdown("**With Bell pair**")
        circuit(circuit_figure(build_protocol_circuit(message, True)))
    with right:
        st.markdown("**Without entanglement**")
        circuit(circuit_figure(build_protocol_circuit(message, False)))
