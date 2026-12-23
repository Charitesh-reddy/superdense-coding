"""Shared conventions: qubit indices, classical-bit indices and message order.

A message is written "b1 b0" (for example "10": b1 = 1, b0 = 0).

    Qubit q0 (Alice) is measured into classical bit c1  -> gives b1 (left bit)
    Qubit q1 (Bob)   is measured into classical bit c0  -> gives b0 (right bit)

Qiskit is little-endian: a counts key is printed as "c1 c0" (highest index on
the left). With the wiring above, a counts key therefore reads exactly like the
message, and no string reversal is needed anywhere.

Kets written in this project use the textbook order |Alice Bob>.
"""

ALICE_QUBIT = 0
BOB_QUBIT = 1

ALICE_CLBIT = 1  # left character of the message
BOB_CLBIT = 0    # right character of the message

MESSAGES = ("00", "01", "10", "11")

MIN_SHOTS = 1
MAX_SHOTS = 100_000
DEFAULT_SHOTS = 1024
