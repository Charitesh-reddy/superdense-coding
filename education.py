"""Step-by-step narrative with the exact quantum state before and after each step."""

from dataclasses import dataclass

import numpy as np
from qiskit.quantum_info import Statevector

from .constants import ALICE_QUBIT, BOB_QUBIT, MESSAGES
from .encoding import get_encoding
from .quantum_circuit import new_circuit
from .simulation import amplitude, statevector_of


@dataclass(frozen=True)
class Step:
    title: str
    what: str
    gate: str
    why: str
    before: str  # LaTeX
    after: str   # LaTeX


def ket_latex(state: Statevector) -> str:
    """Format a two-qubit state with real amplitudes, in |Alice Bob> order."""
    terms = []
    for label in MESSAGES:
        value = amplitude(state, int(label[0]), int(label[1])).real
        if abs(value) > 1e-9:
            terms.append((value, rf"|{label}\rangle"))

    magnitudes = [abs(value) for value, _ in terms]
    if np.allclose(magnitudes, 1.0):
        prefix = ""
    elif np.allclose(magnitudes, 1 / np.sqrt(2)):
        prefix = r"\tfrac{1}{\sqrt{2}}"
    elif np.allclose(magnitudes, 0.5):
        prefix = r"\tfrac{1}{2}"
    else:
        return " ".join(f"{value:+.3f}{ket}" for value, ket in terms)

    body = ""
    for index, (value, ket) in enumerate(terms):
        sign = "-" if value < 0 else ("+" if index else "")
        body += sign + ket
    if prefix and len(terms) > 1:
        return rf"{prefix}\left({body}\right)"
    return prefix + body


def build_steps(message: str) -> list:
    """All protocol steps for one message, with states computed by Qiskit."""
    encoding = get_encoding(message)
    circuit = new_circuit()
    states = [statevector_of(circuit)]

    def record() -> None:
        states.append(statevector_of(circuit))

    circuit.h(ALICE_QUBIT)
    record()
    circuit.cx(ALICE_QUBIT, BOB_QUBIT)
    record()
    for gate in encoding.gates:
        {"i": circuit.id, "x": circuit.x, "z": circuit.z}[gate](ALICE_QUBIT)
    record()
    record()  # transmission changes who holds the qubit, not the state
    circuit.cx(ALICE_QUBIT, BOB_QUBIT)
    record()
    circuit.h(ALICE_QUBIT)
    record()

    encoding_why = {
        "00": "Doing nothing keeps the pair in Φ+, which stands for 00.",
        "01": "X swaps |0⟩ and |1⟩ on Alice's side, turning Φ+ into Ψ+.",
        "10": "Z flips the sign of Alice's |1⟩ part, turning Φ+ into Φ−.",
        "11": "Z then X both flips the sign and swaps the bits, giving Ψ− (up to an "
              "overall minus sign, which no measurement can detect).",
    }[message]

    text = [
        ("Start: two qubits in |00⟩",
         "Alice and Bob each have a qubit prepared in state 0.",
         "None", "A known starting point is needed before entanglement can be built."),
        ("Hadamard on Alice's qubit",
         "Alice's qubit is put into an equal superposition of 0 and 1.",
         "H on q0", "The superposition is what the CNOT will spread across both qubits."),
        ("CNOT creates the Bell pair",
         "Bob's qubit is flipped only in the branch where Alice's qubit is 1.",
         "CNOT (control q0, target q1)",
         "The two qubits become entangled: neither has a definite state on its own. "
         "One qubit goes to Alice and the other to Bob."),
        (f"Alice encodes the message {message}",
         "Alice acts on her own qubit only. Bob's qubit is not touched.",
         f"{encoding.label} on q0", encoding_why),
        ("Alice sends her qubit to Bob",
         "One physical qubit travels over a quantum channel. Bob now holds both.",
         "None (transmission)",
         "Bob needs both qubits to read the message. The state itself is unchanged."),
        ("Bob applies CNOT",
         "Bob flips his original qubit when the received qubit is 1.",
         "CNOT (control q0, target q1)",
         "This removes the entanglement and leaves the second message bit on q1."),
        ("Bob applies Hadamard",
         "Bob applies H to the qubit he received from Alice.",
         "H on q0",
         "Interference turns the + or − sign into a definite 0 or 1: the first message bit."),
    ]

    steps = [
        Step(title, what, gate, why,
             ket_latex(states[max(index - 1, 0)]), ket_latex(states[index]))
        for index, (title, what, gate, why) in enumerate(text)
    ]
    steps.append(Step(
        "Measurement",
        "Bob measures both qubits and reads two classical bits.",
        "Measure q0 → c1, q1 → c0",
        "Measurement turns the quantum state into the classical message.",
        ket_latex(states[-1]),
        rf"\text{{classical bits }} c_1c_0 = {message}",
    ))
    return steps
