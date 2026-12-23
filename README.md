# Superdense Coding Protocol: Quantum Communication Using Entanglement

An interactive Qiskit + Streamlit simulator showing how Alice sends **two classical bits** to Bob
by transmitting **one qubit**, given that they already share an entangled Bell pair.

![Home dashboard](assets/project_images/home.png)

## Contents
[Introduction](#introduction) · [Problem statement](#problem-statement) · [Objectives](#objectives) ·
[Requirements](#software-requirements) · [Installation](#installation) · [Running](#how-to-run) ·
[Architecture](#project-architecture) · [Theory](#quantum-theory) · [Methodology](#implementation-methodology) ·
[Output](#expected-output) · [Results](#experimental-results) · [Troubleshooting](#troubleshooting) ·
[Conclusion](#conclusion) · [Future work](#future-enhancements)

## Introduction
Superdense coding was proposed by Bennett and Wiesner in 1992. It uses entanglement shared in
advance to double the number of classical bits that one transmitted qubit can carry.

## Problem statement
A single qubit sent on its own can deliver at most one classical bit (Holevo bound). The project
shows, by simulation, how pre-shared entanglement raises this to two bits, and what happens when
that entanglement is missing.

## Objectives
- Generate a Bell pair and explain entanglement.
- Encode 00, 01, 10 and 11 using gates on Alice's qubit only.
- Decode with a Bell-basis measurement and recover the message.
- Compare the protocol with and without the shared Bell pair.
- Present each step visually and mathematically.

## Software requirements
| Item | Version |
|---|---|
| Python | 3.10 or newer |
| Qiskit | 2.1 or newer (below 3) |
| Qiskit Aer | 0.17 or 0.18 |
| Streamlit | 1.50 or newer (below 2) |
| Matplotlib, NumPy, pylatexenc, pytest | see `requirements.txt` |

Any modern browser; Windows, macOS or Linux. An internet connection is needed only for installation.

## Quick start
Windows: double-click `run_windows.bat`. macOS/Linux: run `bash run_mac_linux.sh`.
The manual steps are below.

## Installation
Open a terminal inside the `Superdense_Coding` folder.

**1. Create a virtual environment**
```bash
python -m venv venv          # use python3 on macOS/Linux if "python" is not found
```

**2. Activate it**
```bash
venv\Scripts\Activate.ps1    # Windows PowerShell
venv\Scripts\activate.bat    # Windows Command Prompt
source venv/bin/activate     # macOS / Linux
```
If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first.

**3. Install dependencies**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## How to run
**4. Start the application**
```bash
streamlit run app.py
```
It opens at http://localhost:8501. Press `Ctrl+C` in the terminal to stop it.

**5. Run the automated tests**
```bash
python -m pytest -v
```

## Project architecture
```
Superdense_Coding/
├── app.py                  Entry point and navigation
├── requirements.txt
├── pytest.ini
├── .streamlit/config.toml  Dark theme
├── modules/                Quantum logic (no Streamlit code)
│   ├── constants.py        Qubit and bit-order conventions
│   ├── encoding.py         Alice's gates
│   ├── decoding.py         Bob's gates and measurement
│   ├── quantum_circuit.py  Bell pair and stage-by-stage circuits
│   ├── simulation.py       Aer execution and exact probabilities
│   ├── experiments.py      Test bench and entanglement comparison
│   ├── education.py        Step-by-step text and states
│   ├── visualization.py    Matplotlib figures
│   └── native_guard.py     Qiskit/Streamlit crash workaround
├── ui/                     One file per page, plus shared styling
├── tests/                  Protocol, page and thread-safety tests
├── docs/                   Report and presentation outlines
└── assets/project_images/  Screenshots
```
Data flows one way: `ui/` calls `modules/`, and `modules/` never imports `ui/`.

## Quantum theory
**Qubit:** `|ψ> = α|0> + β|1>` with `|α|² + |β|² = 1`.

**Entanglement:** a joint state that cannot be written as (Alice's state) ⊗ (Bob's state).

**Gates:** H creates superposition, X flips the bit, Z flips the sign of `|1>`, CNOT flips the
target when the control is 1.

Kets are written `|Alice Bob>`:

| Message | Alice's gate | State after encoding | Name | After Bob's decoding |
|---|---|---|---|---|
| 00 | I | (\|00> + \|11>)/√2 | Φ+ | \|00> |
| 01 | X | (\|01> + \|10>)/√2 | Ψ+ | \|01> |
| 10 | Z | (\|00> − \|11>)/√2 | Φ− | \|10> |
| 11 | Z then X | (\|01> − \|10>)/√2 | Ψ− | \|11> |

**A note on message 11.** Applying Z first and then X to Φ+ gives `(|10> − |01>)/√2`, which is
**minus** the Ψ− in the table. An overall sign (global phase) changes no measurement probability,
so the two describe the same physical state. The tests compare states up to global phase.

## Implementation methodology
1. **Bell pair:** H on q0, then CNOT (q0 → q1).
2. **Encoding:** I, X, Z, or Z then X on q0 only.
3. **Transmission:** q0 passes to Bob (no gate; shown as a barrier).
4. **Decoding:** CNOT (q0 → q1), then H on q0.
5. **Measurement:** run on `AerSimulator` for the chosen number of shots.

### Bit-order mapping
| Item | Index | Meaning |
|---|---|---|
| Alice's qubit | q0 | measured into classical bit **c1** |
| Bob's qubit | q1 | measured into classical bit **c0** |
| Message `b1 b0` | c1 c0 | b1 is the left character, b0 the right |

Qiskit is little-endian and prints counts as `c1 c0`. With the wiring above, the printed key reads
exactly like the message, so no string reversal is needed. Qiskit's internal statevector index is
`q1 q0`; `simulation.amplitude()` converts it to `|Alice Bob>`.

## Expected output
For message `10` with 1024 shots: gate **Z**, state **Φ−**, counts `{10: 1024}`, decoded **10**,
recovery **100%**, status **SUCCESS**.

![Test bench](assets/project_images/test_bench.png)

## Experimental results
| Message | With Bell pair | Without entanglement (theory) |
|---|---|---|
| 00 | 100% | 50% (outcomes 00 or 10) |
| 01 | 100% | 50% (outcomes 01 or 11) |
| 10 | 100% | 50% (outcomes 00 or 10) |
| 11 | 100% | 50% (outcomes 01 or 11) |

Sampled percentages without entanglement vary a little around 50% from run to run. A single shot
can still be correct by chance. The point is that the four messages cannot be told apart reliably:
without prior entanglement the best possible average success for four equally likely messages sent
with one qubit is 50%.

![Comparison](assets/project_images/no_entanglement.png)

## Troubleshooting
| Problem | Fix |
|---|---|
| `streamlit` not found | Activate the virtual environment, or run `python -m streamlit run app.py` |
| Port 8501 in use | `streamlit run app.py --server.port 8502` |
| Circuit drawing mentions `pylatexenc` | `pip install -r requirements.txt` |
| Server exits with "Segmentation fault" or closes silently | Keep `modules/native_guard.py` in place (below) |

**Why `native_guard.py` exists.** During testing with Qiskit 2.6.3, the Streamlit server crashed
repeatedly. Qiskit's bundled memory allocator (mimalloc 3.3.x,
[issue 1287](https://github.com/microsoft/mimalloc/issues/1287)) can fail when the thread that
first loaded it has ended, and Streamlit uses a new thread for every interaction. Loading Qiskit on
a thread that never ends prevents this. `tests/test_thread_safety.py` guards the fix. Do not add an
`import qiskit` to `app.py` above the project imports.

## Conclusion
With one shared Bell pair, transmitting one qubit delivers two classical bits with certainty in an
ideal simulator. Without that pair, the same operations deliver no more than one bit. Entanglement
is therefore the resource that makes the protocol work. It does not send information by itself.

## Future enhancements
- Noise models (depolarizing, amplitude damping) and error-rate graphs.
- Running on real quantum hardware.
- Eavesdropper (intercept-and-resend) experiment.
- Encoding a text message two bits at a time.
- Higher-dimensional (qudit) superdense coding.
