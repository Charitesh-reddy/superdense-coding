"""Step-by-step educational explanation."""

import streamlit as st

from modules.constants import MESSAGES
from modules.education import build_steps

from .components import card, hero


def render() -> None:
    hero("Step-by-Step Walkthrough", "The exact quantum state before and after every operation")
    message = st.radio("Message to follow", MESSAGES, horizontal=True, key="walk_message")
    steps = build_steps(message)
    st.session_state.setdefault("step", 0)

    def move(delta: int) -> None:
        st.session_state.step = min(max(st.session_state.step + delta, 0), len(steps) - 1)

    previous, position, following = st.columns([1, 4, 1])
    previous.button("← Previous", on_click=move, args=(-1,), width="stretch",
                    disabled=st.session_state.step == 0)
    following.button("Next →", on_click=move, args=(1,), width="stretch",
                     disabled=st.session_state.step == len(steps) - 1)
    index = st.session_state.step
    position.progress((index + 1) / len(steps), text=f"Step {index + 1} of {len(steps)}")

    step = steps[index]
    st.subheader(step.title)
    cols = st.columns(3)
    card(cols[0], "What is happening", "", step.what)
    card(cols[1], "Quantum gate", step.gate, "", "blue")
    card(cols[2], "Why it is needed", "", step.why, "purple")

    left, right = st.columns(2)
    left.markdown("**State before**")
    left.latex(step.before)
    right.markdown("**State after**")
    right.latex(step.after)
    st.caption("Kets are written |Alice Bob⟩.")
