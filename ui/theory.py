"""B. Quantum theory."""

import streamlit as st

from modules.constants import MESSAGES
from modules.encoding import ENCODINGS

from .components import hero


def render() -> None:
    hero("Quantum Theory", "The ideas and mathematics behind superdense coding")
    tabs = st.tabs(["Classical vs quantum", "Qubits & superposition", "Entanglement & Bell states",
                    "Quantum gates", "The mathematics"])

    with tabs[0]:
        st.markdown(
            """
| | Classical communication | Quantum communication |
|---|---|---|
| Carrier | Bit (0 or 1) | Qubit (a state vector) |
| Copying | Bits can be copied freely | An unknown qubit cannot be cloned |
| Reading | Does not disturb the bit | Measurement generally changes the state |
| Capacity of one carrier | 1 bit | 1 bit alone; 2 bits with prior entanglement |
"""
        )
        st.write("The **Holevo bound** says one qubit on its own can deliver at most one "
                 "classical bit. Superdense coding delivers two because Bob already holds "
                 "the other half of an entangled pair.")

    with tabs[1]:
        st.write("A **qubit** is a two-level quantum system. Its state is a combination of "
                 "the basis states:")
        st.latex(r"|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad |\alpha|^2+|\beta|^2=1")
        st.write("**Superposition** means both amplitudes can be non-zero. A measurement "
                 "returns 0 with probability |α|² and 1 with probability |β|². The relative "
                 "sign between α and β matters: H can turn it into a different outcome.")
        st.latex(r"|+\rangle=\tfrac{1}{\sqrt2}(|0\rangle+|1\rangle),\qquad "
                 r"|-\rangle=\tfrac{1}{\sqrt2}(|0\rangle-|1\rangle)")

    with tabs[2]:
        st.write("A state is **entangled** if it cannot be factored into "
                 "(Alice's state) ⊗ (Bob's state). The four **Bell states** are maximally "
                 "entangled and mutually orthogonal, so a measurement can tell them apart "
                 "with certainty. Kets are written |Alice Bob⟩.")
        rows = "\n".join(
            f"| {m} | {ENCODINGS[m].bell_name} | ${ENCODINGS[m].bell_latex}$ |" for m in MESSAGES
        )
        st.markdown("| Message | Name | Bell state |\n|---|---|---|\n" + rows)

    with tabs[3]:
        st.write("Quantum gates are reversible (unitary) operations.")
        columns = st.columns(3)
        for column, name, matrix in (
            (columns[0], "Identity I", r"\begin{pmatrix}1&0\\0&1\end{pmatrix}"),
            (columns[1], "Pauli X (bit flip)", r"\begin{pmatrix}0&1\\1&0\end{pmatrix}"),
            (columns[2], "Pauli Z (phase flip)", r"\begin{pmatrix}1&0\\0&-1\end{pmatrix}"),
        ):
            column.markdown(f"**{name}**")
            column.latex(matrix)
        left, right = st.columns(2)
        left.markdown("**Hadamard H** (creates superposition)")
        left.latex(r"\tfrac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}")
        right.markdown("**CNOT** (flips the target if the control is 1)")
        right.latex(r"|a,b\rangle\mapsto|a,\;a\oplus b\rangle")

    with tabs[4]:
        st.markdown("**1. Shared pair**")
        st.latex(r"|\Phi^+\rangle=\mathrm{CNOT}\,(H\otimes I)|00\rangle="
                 r"\tfrac{1}{\sqrt2}(|00\rangle+|11\rangle)")
        st.markdown("**2. Alice encodes on her qubit only**")
        st.latex(r"\begin{aligned}"
                 r"(I\otimes I)|\Phi^+\rangle&=|\Phi^+\rangle &&(00)\\"
                 r"(X\otimes I)|\Phi^+\rangle&=|\Psi^+\rangle &&(01)\\"
                 r"(Z\otimes I)|\Phi^+\rangle&=|\Phi^-\rangle &&(10)\\"
                 r"(XZ\otimes I)|\Phi^+\rangle&=-|\Psi^-\rangle &&(11)"
                 r"\end{aligned}")
        st.caption("XZ means Z is applied first, then X. The minus sign in the last line is a "
                   "global phase: it changes no measurement probability.")
        st.markdown("**3. Bob decodes** with CNOT followed by H on Alice's qubit")
        st.latex(r"|\Phi^+\rangle\to|00\rangle,\;\;|\Psi^+\rangle\to|01\rangle,\;\;"
                 r"|\Phi^-\rangle\to|10\rangle,\;\;-|\Psi^-\rangle\to|11\rangle")
        st.markdown("**Why an eavesdropper learns nothing from the travelling qubit alone**")
        st.latex(r"\rho_A=\mathrm{Tr}_B\,|\beta\rangle\langle\beta|=\tfrac{I}{2}"
                 r"\quad\text{for every Bell state } |\beta\rangle")
