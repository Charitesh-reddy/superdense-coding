"""Alice's side of the protocol: gates applied to her qubit only."""

from dataclasses import dataclass

from qiskit import QuantumCircuit

from .constants import ALICE_QUBIT, MESSAGES


@dataclass(frozen=True)
class Encoding:
    """How one two-bit message is encoded."""

    message: str
    gates: tuple          # applied left to right (time order)
    label: str
    bell_name: str
    bell_latex: str       # state as listed in the project's Bell-state table


ENCODINGS = {
    "00": Encoding("00", ("i",), "I", "Φ+",
                   r"\tfrac{1}{\sqrt{2}}\left(|00\rangle+|11\rangle\right)"),
    "01": Encoding("01", ("x",), "X", "Ψ+",
                   r"\tfrac{1}{\sqrt{2}}\left(|01\rangle+|10\rangle\right)"),
    "10": Encoding("10", ("z",), "Z", "Φ−",
                   r"\tfrac{1}{\sqrt{2}}\left(|00\rangle-|11\rangle\right)"),
    # Z first, then X (operator XZ). On |Φ+> this gives -|Ψ->; the overall
    # minus sign is a global phase and cannot be observed.
    "11": Encoding("11", ("z", "x"), "Z then X", "Ψ−",
                   r"\tfrac{1}{\sqrt{2}}\left(|01\rangle-|10\rangle\right)"),
}


def validate_message(message: str) -> str:
    """Return the message unchanged, or raise ValueError if it is not two bits."""
    if message not in MESSAGES:
        raise ValueError(f"Message must be one of {', '.join(MESSAGES)}; got {message!r}.")
    return message


def get_encoding(message: str) -> Encoding:
    return ENCODINGS[validate_message(message)]


def apply_encoding(circuit: QuantumCircuit, message: str) -> None:
    """Apply the message's gates to Alice's qubit only."""
    operations = {"i": circuit.id, "x": circuit.x, "z": circuit.z}
    for gate in get_encoding(message).gates:
        operations[gate](ALICE_QUBIT)
