# Presentation Outline and Demonstration Guide

## Slides (about 10 minutes)
| # | Slide | Key point |
|---|---|---|
| 1 | Title and team | Two bits, one qubit |
| 2 | Problem | One qubit alone carries at most one bit |
| 3 | Qubits and superposition | α\|0> + β\|1> |
| 4 | Entanglement and Bell states | Four orthogonal, distinguishable states |
| 5 | Protocol diagram | Share, encode, send, decode |
| 6 | Encoding and decoding | Gate table and circuit |
| 7 | Software architecture | Qiskit logic separate from Streamlit UI |
| 8 | Live demonstration | See script below |
| 9 | Results and comparison | 100% versus 50% |
| 10 | Conclusion, future work, questions | Entanglement is a resource |

## Live demonstration (about 4 minutes)
Start `streamlit run app.py` before you begin, and set browser zoom so the back row can read it.

1. **Home** (30 s): point at the diagram. "Only one qubit travels."
2. **Step-by-Step** (90 s): choose `11` and click through all eight steps. Mention the minus sign is a global phase.
3. **Simulator** (60 s): ask an examiner to pick a message, run it, open the final circuit tab.
4. **Test Bench** (30 s): run all four: 4/4 pass.
5. **Without Entanglement** (30 s): run it. "Same gates, no Bell pair, only half right."

Backup: the screenshots in `assets/project_images/`.

## Likely questions
**Are we really getting two bits from one qubit?**
Two qubits are used in total. One was shared earlier, before Alice chose the message. Only one is sent after.

**Does entanglement send information faster than light?**
No. Bob learns nothing until Alice's qubit physically arrives.

**Why CNOT then H?**
It reverses the Bell-pair circuit, turning the four Bell states into the four basis states.

**Can an eavesdropper read the travelling qubit?**
Not by itself: its state is I/2 for every message. An attacker with access to both qubits could.

**Why is 11 written as Z then X, giving a minus sign?**
The sign is a global phase with no measurable effect.

**Would it be 100% on real hardware?**
No. Gate, measurement and channel noise would cause errors.

**Why can't a run without entanglement always fail?**
Bob still gets one bit's worth of information, so he is right half the time.
