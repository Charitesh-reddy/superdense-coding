"""D. Automatic test of all four messages."""

import streamlit as st

from modules.constants import DEFAULT_SHOTS, MAX_SHOTS, MIN_SHOTS
from modules.experiments import overall_success_percentage, run_test_bench, test_bench_rows
from modules.simulation import SimulationError
from modules.visualization import histogram_figure

from .components import figure, hero


def render() -> None:
    hero("All-Four-Message Test Bench", "Run 00, 01, 10 and 11 through the circuit at once")
    shots = st.number_input("Shots per message", MIN_SHOTS, MAX_SHOTS, DEFAULT_SHOTS, step=100)
    if st.button("▶ Run all four tests", type="primary"):
        try:
            st.session_state.bench = run_test_bench(int(shots))
        except (ValueError, SimulationError) as error:
            st.session_state.pop("bench", None)
            st.error(str(error))

    results = st.session_state.get("bench")
    if results is None:
        st.info("Press the button to run the test bench.")
        return

    passed = sum(r.passed for r in results)
    left, right = st.columns(2)
    left.metric("Overall success", f"{overall_success_percentage(results):.1f}%")
    right.metric("Messages passed", f"{passed} / {len(results)}")
    st.table(test_bench_rows(results))

    columns = st.columns(2)
    for index, result in enumerate(results):
        with columns[index % 2]:
            figure(histogram_figure(result.counts, result.message))
