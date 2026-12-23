"""Run the protocol on Qiskit Aer and compute exact theoretical values."""

from dataclasses import dataclass

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
from qiskit_aer import AerSimulator

from .constants import ALICE_QUBIT, BOB_QUBIT, DEFAULT_SHOTS, MAX_SHOTS, MESSAGES, MIN_SHOTS
from .encoding import get_encoding
from .quantum_circuit import build_protocol_circuit

TOLERANCE = 1e-9


class SimulationError(RuntimeError):
    """Raised when the simulator cannot execute a circuit."""


@dataclass(frozen=True)
class SimulationResult:
    message: str
    entangled: bool
    shots: int
    counts: dict            # all four outcomes, zeros included
    probabilities: dict     # exact theoretical probabilities

    @property
    def success_frequency(self) -> float:
        """Fraction of shots that returned Alice's message."""
        return self.counts[self.message] / self.shots

    @property
    def success_probability(self) -> float:
        """Theoretical probability of returning Alice's message."""
        return self.probabilities[self.message]

    @property
    def is_deterministic(self) -> bool:
        return max(self.probabilities.values()) > 1 - TOLERANCE

    @property
    def decoded(self) -> str:
        """Most frequent measured outcome (ties broken by message order)."""
        return max(MESSAGES, key=lambda outcome: self.counts[outcome])

    @property
    def passed(self) -> bool:
        """True only if every shot recovered the message and theory agrees."""
        return (
            self.counts[self.message] == self.shots
            and self.success_probability > 1 - TOLERANCE
        )


def validate_shots(shots: int) -> int:
    if isinstance(shots, bool) or not isinstance(shots, (int, np.integer)):
        raise ValueError("Shots must be a whole number.")
    if not MIN_SHOTS <= shots <= MAX_SHOTS:
        raise ValueError(f"Shots must be between {MIN_SHOTS} and {MAX_SHOTS}.")
    return int(shots)


def statevector_of(circuit: QuantumCircuit) -> Statevector:
    """State of a circuit before any measurement."""
    unitary_part = circuit.remove_final_measurements(inplace=False)
    return Statevector.from_instruction(unitary_part)


def amplitude(state: Statevector, alice: int, bob: int) -> complex:
    """Amplitude of |alice bob> (Qiskit's internal index is bob*2 + alice)."""
    return complex(state.data[(bob << BOB_QUBIT) | (alice << ALICE_QUBIT)])


def exact_probabilities(circuit: QuantumCircuit) -> dict:
    """Theoretical outcome probabilities keyed by message ("Alice Bob")."""
    state = statevector_of(circuit)
    return {m: abs(amplitude(state, int(m[0]), int(m[1]))) ** 2 for m in MESSAGES}


def alice_reduced_state(state: Statevector) -> np.ndarray:
    """Density matrix of Alice's qubit alone (Bob's qubit traced out)."""
    return np.asarray(partial_trace(state, [BOB_QUBIT]).data)


def run_simulation(
    message: str,
    shots: int = DEFAULT_SHOTS,
    entangled: bool = True,
    seed: int | None = None,
) -> SimulationResult:
    """Execute the protocol for one message on the noiseless Aer simulator."""
    get_encoding(message)
    shots = validate_shots(shots)
    circuit = build_protocol_circuit(message, entangled)

    try:
        options = {} if seed is None else {"seed_simulator": seed}
        job = AerSimulator().run(circuit, shots=shots, **options)
        raw_counts = job.result().get_counts()
    except Exception as error:  # Aer raises several unrelated exception types
        raise SimulationError(f"Simulation failed: {error}") from error

    # Counts keys are "c1 c0", which is the message order (see constants.py).
    counts = {outcome: int(raw_counts.get(outcome, 0)) for outcome in MESSAGES}
    return SimulationResult(message, entangled, shots, counts, exact_probabilities(circuit))
