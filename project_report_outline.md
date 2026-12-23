# College Project Report: Outline

**Title:** Superdense Coding Protocol: Quantum Communication Using Entanglement

## Front matter
Title page · Certificate · Declaration · Acknowledgement · Abstract (about 200 words: problem,
method, tools, result) · Table of contents · List of figures and tables · Abbreviations

## Chapter 1: Introduction
1.1 Classical communication and its limits
1.2 Quantum communication
1.3 Problem statement
1.4 Objectives
1.5 Scope and limitations (ideal, noiseless simulation; two qubits; no real hardware)

## Chapter 2: Literature survey
2.1 Bennett and Wiesner, "Communication via one- and two-particle operators on Einstein-Podolsky-Rosen states", Physical Review Letters 69, 2881 (1992)
2.2 Holevo, "Bounds for the quantity of information transmitted by a quantum communication channel", 1973
2.3 Mattle, Weinfurter, Kwiat and Zeilinger, "Dense coding in experimental quantum communication", Physical Review Letters 76, 4656 (1996)
2.4 Textbook background: Nielsen and Chuang, *Quantum Computation and Quantum Information*, sections 1.3 and 2.3

## Chapter 3: Theoretical background
Qubits · Superposition · Tensor products · Entanglement · Bell states · Gates (I, X, Z, H, CNOT) ·
Measurement · Mathematical derivation for all four messages

## Chapter 4: System design
Requirements · Architecture diagram (`app.py` → `ui/` → `modules/`) · Data flow · Bit-order
convention · Interface design

## Chapter 5: Implementation
Technology stack · Module descriptions · Key code excerpts (Bell pair, encoding, decoding,
simulation) · Streamlit thread-safety issue and its fix

## Chapter 6: Testing and results
Test cases table (input, expected, actual, status) · Screenshots from `assets/project_images/` ·
Circuit diagrams · Histograms · With/without entanglement comparison and discussion

## Chapter 7: Conclusion and future work

## References and appendices
Appendix A: source code · Appendix B: installation guide
