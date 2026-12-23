"""Styling and small reusable interface pieces."""

from html import escape
from io import BytesIO

import streamlit as st

PIXELS_PER_INCH = 70

CSS = """
<style>
.stApp { background: radial-gradient(1200px 600px at 80% -10%, #1a1650 0%, #070b1d 55%) fixed; }
[data-testid="stSidebar"] { background: #0a1028; border-right: 1px solid #24305a; }
[data-testid="stHeader"] { background: transparent; }
h1, h2, h3 { letter-spacing: -0.01em; }
.hero { padding: 1.6rem 1.8rem; border-radius: 18px; border: 1px solid #2b3a72;
        background: linear-gradient(120deg, rgba(34,211,238,.12), rgba(168,85,247,.16));
        margin-bottom: 1.2rem; }
.hero .title { font-size: 2rem; font-weight: 750; line-height: 1.2; color: #e6edff; }
.hero .sub { color: #a9b8dd; margin-top: .5rem; }
.card { background: rgba(19,29,64,.85); border: 1px solid #24305a; border-top: 3px solid #22d3ee;
        border-radius: 14px; padding: 1rem 1.1rem; margin-bottom: .9rem; min-height: 8.5rem; }
.card.purple { border-top-color: #a855f7; }
.card.blue { border-top-color: #3b82f6; }
.card .label { color: #8fa0c8; font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; }
.card .value { color: #e6edff; font-size: 1.2rem; font-weight: 650; margin: .3rem 0; }
.card .note { color: #a9b8dd; font-size: .9rem; }
</style>
"""


def apply_theme() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="hero"><div class="title">{escape(title)}</div>'
        f'<div class="sub">{escape(subtitle)}</div></div>',
        unsafe_allow_html=True,
    )


def card(column, label: str, value: str, note: str = "", accent: str = "") -> None:
    column.markdown(
        f'<div class="card {accent}"><div class="label">{escape(label)}</div>'
        f'<div class="value">{escape(value)}</div>'
        f'<div class="note">{escape(note)}</div></div>',
        unsafe_allow_html=True,
    )


def figure(fig) -> None:
    st.pyplot(fig, width="stretch")


def circuit(fig) -> None:
    """Show a circuit at a size that matches its length (short ones stay small)."""
    image = BytesIO()
    fig.savefig(image, format="png", dpi=200, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    st.image(image.getvalue(), width=int(fig.get_size_inches()[0] * PIXELS_PER_INCH))
