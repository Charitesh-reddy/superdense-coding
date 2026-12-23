"""Workaround for a segmentation fault when Qiskit runs inside Streamlit.

Qiskit's compiled extension bundles the mimalloc memory allocator. In the
affected versions (mimalloc 3.3.x, see microsoft/mimalloc issue 1287) the
thread that first loads it is treated as the main thread; if that thread ends,
a later thread can crash the whole Python process.

Streamlit runs every page refresh on a new, short-lived thread. To stay safe we
load Qiskit on a background thread that never exits.

Do not import Qiskit above the call to this function anywhere in the project.
"""

import importlib
import sys
import threading

_lock = threading.Lock()


def import_qiskit_on_permanent_thread() -> None:
    with _lock:
        if "qiskit" in sys.modules:
            return  # already loaded, for example by a test runner's main thread

        finished = threading.Event()
        failure = []

        def load_and_stay_alive() -> None:
            try:
                importlib.import_module("qiskit")
            except BaseException as error:  # re-raised in the calling thread
                failure.append(error)
            finally:
                finished.set()
            threading.Event().wait()  # never returns; daemon thread ends with the process

        threading.Thread(target=load_and_stay_alive, name="qiskit-owner", daemon=True).start()
        finished.wait()
        if failure:
            raise failure[0]
