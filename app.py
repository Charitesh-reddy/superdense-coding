"""Superdense Coding Protocol: Quantum Communication Using Entanglement.

Run with:  streamlit run app.py
"""

import streamlit as st

from ui import home, no_entanglement, simulator, test_bench, theory, walkthrough
from ui.components import apply_theme

PAGES = {
    "🏠 Home Dashboard": home.render,
    "📘 Quantum Theory": theory.render,
    "⚛️ Simulator": simulator.render,
    "🪜 Step-by-Step": walkthrough.render,
    "🧪 Test Bench": test_bench.render,
    "🔗 Without Entanglement": no_entanglement.render,
}


def main() -> None:
    st.set_page_config(page_title="Superdense Coding Simulator", page_icon="⚛️", layout="wide")
    apply_theme()
    st.sidebar.title("⚛️ Superdense Coding")
    st.sidebar.caption("Quantum Communication Using Entanglement")
    choice = st.sidebar.radio("Navigation", list(PAGES), label_visibility="collapsed")
    st.sidebar.divider()
    st.sidebar.caption("Noiseless simulation with Qiskit Aer")
    PAGES[choice]()


main()
