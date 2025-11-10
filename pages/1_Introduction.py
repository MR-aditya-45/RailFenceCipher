import streamlit as st

# -------------------- Page Background -------------------- #
st.markdown(
    """
    <style>
    /* Dark gradient background */
    .stApp {
        background: linear-gradient(135deg, #0f0f0f, #1e1e2f);
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Page Header -------------------- #
st.markdown(
    """
    <h1 style='
        color:#FFD700; 
        text-align:center; 
        font-family:Trebuchet MS, sans-serif; 
        text-shadow: 2px 2px 6px #000;
        padding:15px;
        background-color:rgba(255, 255, 255, 0.05);
        border-radius:15px;
        '>📖 Introduction</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr style='border:2px solid #FFD700; margin-top:0px'>", unsafe_allow_html=True)

# -------------------- What is Rail Fence Cipher -------------------- #
st.markdown("""
<div style='
    background: linear-gradient(135deg, #2a2a40, #1f1f2f); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 0 0 20px rgba(255,255,255,0.1);
    margin-top:15px;
'>
<h3 style='color:#FFDE59;'>What is Rail Fence Cipher?</h3>
<p style='color:#DDDDDD; font-size:16px; line-height:1.8;'>
The <b>Rail Fence Cipher</b> is a classical transposition cipher that rearranges the letters 
of the plaintext into a zigzag pattern across multiple "rails" (rows) and then reads them 
row by row to produce the ciphertext. It is one of the simplest methods of transposition encryption.
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- Key Characteristics -------------------- #
st.markdown("""
<div style='
    background: linear-gradient(135deg, #1f1f2f, #2a2a40); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 0 0 20px rgba(255,255,255,0.1);
    margin-top:20px;
'>
<h3 style='color:#FFDE59;'>Key Characteristics:</h3>
<ul style='color:#CCCCCC; font-size:16px; line-height:1.8;'>
<li><b>Deterministic:</b> Same plaintext with same number of rails produces same ciphertext.</li>
<li><b>Simple Pattern:</b> Characters are written diagonally and read row-wise.</li>
<li><b>Transposition Based:</b> Does not substitute letters but rearranges them.</li>
<li><b>Manual or Automated:</b> Can be implemented by hand or using Python code.</li>
</ul>
</div>
""", unsafe_allow_html=True)

# -------------------- Where is Rail Fence Cipher Used -------------------- #
st.markdown("""
<div style='
    background: linear-gradient(135deg, #2a2a40, #1f1f2f); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 0 0 20px rgba(255,255,255,0.1);
    margin-top:20px;
'>
<h3 style='color:#FFDE59;'>Where is Rail Fence Cipher Used?</h3>
<ul style='color:#CCCCCC; font-size:16px; line-height:1.8;'>
<li>Educational Purposes: Demonstrating basic encryption and transposition concepts.</li>
<li>Simple Message Obfuscation: Low-security requirement scenarios.</li>
<li>Historical or Academic Examples: Studying classical cryptography methods.</li>
<li>Algorithm Learning: Practicing encryption/decryption coding in Python.</li>
</ul>
</div>
""", unsafe_allow_html=True)
