import streamlit as st

# -------------------- Page Config -------------------- #
st.set_page_config(
    page_title="Rail Fence Cipher",
    page_icon="🔐",
    layout="wide"
)

# -------------------- Page Background & Global Styles -------------------- #
st.markdown(
    """
    <style>
    /* Dark gradient background for entire app */
    .stApp {
        background: linear-gradient(135deg, #0f1724, #0b1220);
        color: #ffffff;
    }

    /* Make main text white by default where possible */
    .stApp * {
        color: #ffffff !important;
    }

    /* Make header & panels slightly translucent */
    .custom-panel {
        background: rgba(255,255,255,0.03);
        border-radius: 14px;
        padding: 22px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.5);
        border: 1px solid rgba(255,255,255,0.06);
    }

    /* Accent header style */
    .page-title {
        color: #00e5ff;
        text-shadow: 0 2px 6px rgba(0,0,0,0.7);
        padding: 14px;
        border-radius: 12px;
        background: rgba(0,0,0,0.45);
        display: inline-block;
    }

    /* Info box (custom) */
    .custom-info {
        background: rgba(0,0,0,0.35);
        color: #f8fafc;
        padding: 12px 16px;
        border-radius: 10px;
        border: 1px solid rgba(255,255,255,0.05);
    }

    /* Make links and bullets more visible */
    ul, li {
        color: #e6eef8 !important;
    }

    /* Improve readability for captions and small text */
    .small-text {
        color: #dbeafe !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Home Page Header -------------------- #
st.markdown(
    "<h1 class='page-title' style='text-align:center; font-family:Verdana, Geneva, sans-serif;'>🔐 Welcome to Rail Fence Cipher Project</h1>",
    unsafe_allow_html=True
)
st.markdown("<hr style='border:2px solid rgba(255,255,255,0.06); margin-top:10px'>", unsafe_allow_html=True)

# -------------------- Welcome Message -------------------- #
st.markdown(
    """
    <div class="custom-panel" style="margin-top:18px;">
    <p style='font-size:16px; line-height:1.7; margin:0 0 12px 0;'>
    Welcome to the <b>Rail Fence Cipher</b> project! This interactive web application demonstrates 
    the working of a classical <b>transposition cipher</b>, where plaintext is rearranged in a zigzag 
    pattern across multiple rails to form ciphertext.
    </p>

    <p style='font-size:16px; line-height:1.7; margin:0 0 12px 0;'>
    Use the <b>left sidebar</b> to navigate through the sections sequentially:
    </p>

    <ul style='font-size:16px; line-height:1.7; margin-left:18px;'>
    <li>Introduction</li>
    <li>Objective</li>
    <li>Theory</li>
    <li>Procedure</li>
    <li>Simulation</li>
    <li>Conclusion</li>
    </ul>
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------- Info Box (custom styled to match dark theme) -------------------- #
st.markdown(
    """
    <div class="custom-info" style="margin-top:16px;">
    💡 Follow the sidebar sequentially to explore the Rail Fence Cipher step by step and try out the interactive simulation.
    </div>
    """,
    unsafe_allow_html=True
)
