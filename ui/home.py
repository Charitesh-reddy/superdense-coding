"""A. Home dashboard."""

import streamlit as st

from modules.visualization import protocol_diagram

from .components import card, figure, hero


def render() -> None:
    hero("Superdense Coding Protocol",
         "Quantum Communication Using Entanglement: send two classical bits with one qubit")

    cols = st.columns(3)
    card(cols[0], "Classical bits delivered", "2 bits", "Any of 00, 01, 10, 11")
    card(cols[1], "Qubits transmitted", "1 qubit", "Only Alice's half travels", "blue")
    card(cols[2], "Resource required", "1 Bell pair", "Shared before the message exists", "purple")

    st.subheader("Introduction")
    st.write(
        "Superdense coding, proposed by Charles Bennett and Stephen Wiesner in 1992, lets "
        "Alice send Bob two classical bits by transmitting a single qubit, provided the two "
        "already share an entangled pair."
    )
    left, right = st.columns(2)
    with left:
        st.subheader("Objective")
        st.write(
            "Demonstrate, with real quantum circuits, how Bell-pair preparation, local "
            "encoding, transmission and Bell-basis measurement recover a two-bit message."
        )
    with right:
        st.subheader("Significance")
        st.write(
            "It shows that entanglement is a usable communication resource and doubles the "
            "classical capacity of a transmitted qubit. It underpins ideas used in quantum "
            "networks and is the counterpart of quantum teleportation."
        )

    st.subheader("Alice-to-Bob communication")
    figure(protocol_diagram())

    st.subheader("What is quantum entanglement?")
    st.info(
        "Two qubits are entangled when their joint state cannot be written as one state for "
        "each qubit. Measuring a Φ+ pair gives random but always matching results. These "
        "correlations alone cannot send a message: Alice's qubit still has to travel to Bob."
    )

    st.subheader("Protocol overview")
    steps = [
        ("Step 1", "Create the pair", "H then CNOT turns |00⟩ into Φ+."),
        ("Step 2", "Encode", "Alice applies I, X, Z, or Z then X."),
        ("Step 3", "Transmit", "Alice sends her one qubit to Bob."),
        ("Step 4", "Decode", "Bob applies CNOT then H."),
        ("Step 5", "Measure", "Bob reads the two-bit message."),
    ]
    for column, (label, value, note) in zip(st.columns(5), steps):
        card(column, label, value, note)
