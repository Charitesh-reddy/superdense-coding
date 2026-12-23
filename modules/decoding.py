"""Bob's side of the protocol: Bell-basis decoding and measurement."""

from qiskit import QuantumCircuit

from .constants import ALICE_CLBIT, ALICE_QUBIT, BOB_CLBIT, BOB_QUBIT

DECODING_DESCRIPTION = "CNOT (control: Alice, target: Bob), then H on Alice's qubit"


def apply_decoding(circuit: QuantumCircuit) -> None:
    """Map the four Bell states back to the four computational basis states."""
    circuit.cx(ALICE_QUBIT, BOB_QUBIT)  # disentangles: Bob's qubit now holds b0
    circuit.h(ALICE_QUBIT)              # interference: Alice's qubit now holds b1


def apply_measurement(circuit: QuantumCircuit) -> None:
    """Measure both qubits using the mapping documented in constants.py."""
    circuit.measure(ALICE_QUBIT, ALICE_CLBIT)
    circuit.measure(BOB_QUBIT, BOB_CLBIT)
