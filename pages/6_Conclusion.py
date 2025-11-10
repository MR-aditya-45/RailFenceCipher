import streamlit as st

# -------------------- Page Background & Styling -------------------- #
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #1E1E2F, #2C3E50);
        color: white;
    }

    /* Card styling */
    .card {
        background: rgba(255, 255, 255, 0.1);
        padding: 25px;
        border-radius: 15px;
        box-shadow: 3px 3px 15px rgba(0,0,0,0.3);
        margin-top: 15px;
    }

    /* Header styling */
    h1 {
        color: #FFD700;
    }

    h3 {
        color: #87CEFA;
    }

    /* Horizontal line */
    hr {
        border: 2px solid #FFD700;
    }

    /* Text formatting */
    p, li {
        color: #F5F5F5;
        font-size: 16px;
        line-height: 1.8;
    }

    ul {
        padding-left: 25px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Page Header -------------------- #
st.markdown(
    """
    <h1 style='
        text-align:center;
        font-family:Verdana, Geneva, sans-serif;
        text-shadow: 2px 2px 6px #000;
        padding:15px;
        background-color:rgba(255,255,255,0.1);
        border-radius:15px;
        '>📌 Conclusion</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr>", unsafe_allow_html=True)

# -------------------- Summary -------------------- #
st.markdown("""
<div class='card'>
<h3>📄 Summary</h3>
<p>
In this assignment, we implemented the <b>Rail Fence Cipher</b> for both encryption and decryption. 
Through this exercise, we gained practical understanding of transposition ciphers, 
how text can be rearranged in a zigzag pattern, and how the key (number of rails) affects encryption.
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- Key Points -------------------- #
st.markdown("""
<div class='card'>
<h3>📌 Key Points</h3>
<ul>
<li>The Rail Fence Cipher is a simple transposition cipher that rearranges letters without substitution.</li>
<li>Encryption and decryption involve writing text diagonally across multiple rails and reading row-wise.</li>
<li>Increasing the number of rails increases complexity but doesn’t make it highly secure compared to modern ciphers.</li>
<li>This exercise helps understand basic cryptography, structure, and pattern-based encryption methods.</li>
<li>Practical implementation in Python reinforces coding and algorithmic understanding of ciphers.</li>
</ul>
</div>
""", unsafe_allow_html=True)

# -------------------- Footer -------------------- #
st.markdown("""
<div class='card' style='text-align:center; background: rgba(255, 215, 0, 0.15);'>
<p style='color:#FFD700; font-size:17px; font-weight:bold;'>✨ End of Experiment 🔐</p>
</div>
""", unsafe_allow_html=True)
