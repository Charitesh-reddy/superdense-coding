"""Quantum logic for the Superdense Coding simulator (no user-interface code here).

Importing this package first applies a crash workaround, see native_guard.py.
"""

from .native_guard import import_qiskit_on_permanent_thread

import_qiskit_on_permanent_thread()
