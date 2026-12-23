"""Circuit construction for every stage of the protocol."""

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister

from .constants import ALICE_QUBIT, BOB_QUBIT
from .decoding import apply_decoding, apply_measurement
from .encoding import apply_encoding, validate_message

STAGE_NAMES = (
    "1. Initial state",
    "2. Bell pair generation",
    "3. Alice's encoding",
    "4. Bob's decoding",
    "5. Final measurement",
)


def new_circuit() -> QuantumCircuit:
    """An empty two-qubit circuit with named Alice and Bob wires."""
    return QuantumCircuit(
        QuantumRegister(1, "Alice"), QuantumRegister(1, "Bob"), ClassicalRegister(2, "c")
    )


def apply_bell_pair(circuit: QuantumCircuit) -> None:
    """Create |Φ+> = (|00> + |11>)/√2 from |00>."""
    circuit.h(ALICE_QUBIT)               # superposition on Alice's qubit
    circuit.cx(ALICE_QUBIT, BOB_QUBIT)   # correlate Bob's qubit with Alice's


def build_stage_circuits(message: str, entangled: bool = True) -> dict:
    """Return {stage name: cumulative circuit up to the end of that stage}.

    With entangled=False the Bell-pair step is skipped, so both qubits are
    independent when Alice encodes. Everything else is identical.
    """
    validate_message(message)
    circuit = new_circuit()
    stages = {STAGE_NAMES[0]: circuit.copy()}

    if entangled:
        apply_bell_pair(circuit)
    stages[STAGE_NAMES[1]] = circuit.copy()

    circuit.barrier()
    apply_encoding(circuit, message)
    stages[STAGE_NAMES[2]] = circuit.copy()

    circuit.barrier()  # Alice's qubit travels to Bob here
    apply_decoding(circuit)
    stages[STAGE_NAMES[3]] = circuit.copy()

    circuit.barrier()
    apply_measurement(circuit)
    stages[STAGE_NAMES[4]] = circuit.copy()
    return stages


def build_protocol_circuit(message: str, entangled: bool = True) -> QuantumCircuit:
    """The complete circuit, including measurement."""
    return build_stage_circuits(message, entangled)[STAGE_NAMES[-1]]
