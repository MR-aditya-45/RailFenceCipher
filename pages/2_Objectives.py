import streamlit as st

# -------------------- Page Background -------------------- #
st.markdown(
    """
    <style>
    /* Dark gradient background for better contrast */
    .stApp {
        background: linear-gradient(135deg, #1A1A2E, #16213E);
        color: #FFFFFF;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Page Header -------------------- #
st.markdown(
    """
    <h1 style='
        color:#7FFFD4; 
        text-align:center; 
        font-family:Verdana, Geneva, sans-serif; 
        text-shadow: 2px 2px 6px #000000;
        padding:15px;
        background-color:rgba(255,255,255,0.08);
        border-radius:15px;
        '>🎯 Objective</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr style='border:3px solid #7FFFD4; margin-top:0px'>", unsafe_allow_html=True)

# -------------------- Objective Statement -------------------- #
st.markdown("""
<div style='
    background: linear-gradient(135deg, #0F3460, #1B1B3A); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.6);
'>
<p style='color:#EAEAEA; font-size:16px; line-height:1.8;'>
The goal of this assignment is to implement and demonstrate the <b>Rail Fence Cipher</b>, 
a classical transposition cipher, for educational and practical understanding.
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- Key Points -------------------- #
st.markdown("""
<div style='
    background: linear-gradient(135deg, #1B1B3A, #0F3460); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.6);
    margin-top:20px;
'>
<h3 style='color:#FFD700;'>Key Points:</h3>
<ul style='color:#EAEAEA; font-size:16px; line-height:1.8;'>
<li>Understand the concept of <b>transposition ciphers</b> and zigzag encryption.</li>
<li>Implement encryption and decryption using Python.</li>
<li>Visualize how plaintext is rearranged across multiple rails.</li>
<li>Explore how the number of rails affects ciphertext complexity.</li>
<li>Build a simple interactive demonstration for learning purposes.</li>
</ul>
</div>
""", unsafe_allow_html=True)
