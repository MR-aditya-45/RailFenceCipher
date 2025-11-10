import streamlit as st

# -------------------- Page Background -------------------- #
st.markdown(
    """
    <style>
    /* Elegant gradient background */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f, #2a2a40, #3b3b5b);
        color: white;
    }

    /* Code block styling */
    pre {
        background-color: #282c34 !important;
        color: #f8f8f2 !important;
        border-radius: 10px;
        padding: 12px;
        font-size: 15px;
    }

    /* Box shadows and smooth card effects */
    .box {
        background: rgba(255, 255, 255, 0.08);
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s ease-in-out;
    }

    .box:hover {
        transform: scale(1.02);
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
        text-shadow: 3px 3px 6px #000;
        padding:15px;
        background-color:rgba(255,255,255,0.05);
        border-radius:15px;
        '>📝 Procedure</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr style='border:3px solid #FFD700; margin-top:0px;'>", unsafe_allow_html=True)

# -------------------- Step-by-Step Procedure -------------------- #
st.markdown("""
<div class='box'>
<h3 style='color:#7FFFD4;'>Step-by-Step Procedure to Implement Rail Fence Cipher ⚙️</h3>

<ol style='color:#F8F8F8; font-size:16px; line-height:1.8;'>
<li><b>Select Key (Number of Rails):</b> Choose a number of rails &gt; 1 (e.g., 3).</li>
<li><b>Prepare the Plain Text:</b> Remove spaces or special characters (optional).<br>
Example: <i>HELLO WORLD → HELLOWORLD</i></li>
<li><b>Write in Zigzag Pattern:</b> Write each character diagonally down and up across the rails.<br>
Example with 3 rails:<br>
<pre>H . . . L . . O
. E . L . W . R
. . L . . . O . D</pre>
</li>
<li><b>Read Row-Wise for Cipher Text:</b> Concatenate characters from each rail.<br>
Example: <i>HLOELWRLOD</i></li>
<li><b>Decrypt:</b> Reconstruct the zigzag pattern. Fill characters row-wise and read diagonally to retrieve plain text.</li>
<li><b>Implement in Python:</b> Use lists or matrices to store zigzag rails. Loop through text to fill rails. Concatenate for encryption or reconstruct for decryption.</li>
</ol>
</div>
""", unsafe_allow_html=True)

# -------------------- Note Box -------------------- #
st.markdown("""
<div class='box' style='margin-top:20px; border: 2px solid #FFD700;'>
<p style='color:#FFFAF0; font-size:15px; font-weight:bold;'>
⚠️ <u>Note:</u> Ensure that the number of rails is greater than 1 for meaningful encryption.
</p>
</div>
""", unsafe_allow_html=True)
