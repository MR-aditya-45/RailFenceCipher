import streamlit as st

# -------------------- Page Background -------------------- #
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #1c1c1c, #2f2f2f);
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Page Header -------------------- #
st.markdown(
    """
    <h1 style='
        color:#00FFFF; 
        text-align:center; 
        font-family:Verdana, Geneva, sans-serif; 
        text-shadow: 2px 2px 6px #000000;
        padding:15px;
        background-color:rgba(0,0,0,0.5);
        border-radius:15px;
        '>📘 Theory</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr style='border:3px solid #00FFFF; margin-top:0px'>", unsafe_allow_html=True)

# -------------------- Working Principle -------------------- #
st.markdown("""
<div style='
    background: rgba(255,255,255,0.08); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.4);
'>
<h3 style='color:#FFD700;'>📘 Working Principle</h3>
<p style='color:#E0E0E0; font-size:16px; line-height:1.8;'>
The <b>Rail Fence Cipher</b> is a simple transposition cipher that encrypts text 
by writing characters diagonally across multiple "rails" (rows) and then reading them row-wise 
to create the ciphertext.
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- Example -------------------- #
st.markdown("""
<div style='
    background: rgba(255,255,255,0.08); 
    padding:20px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.4);
    margin-top:20px;
'>
<h3 style='color:#7FFFD4;'>🔹 Example</h3>
<ul style='color:#E0E0E0; font-size:16px; line-height:1.8;'>
<li>Plaintext: <b>INFORMATIONSECURITY</b></li>
<li>Number of Rails: <b>3</b></li>
<li>Ciphertext: <b>IOASCRTNFRMTONEUIY</b></li>
</ul>
</div>
""", unsafe_allow_html=True)

# -------------------- Algorithms -------------------- #
st.markdown("""
<div style='
    background: rgba(255,255,255,0.08); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.4);
    margin-top:20px;
'>
<h3 style='color:#87CEEB;'>⚙️ Encryption Algorithm</h3>
<ol style='color:#E0E0E0; font-size:16px; line-height:1.8;'>
<li>Choose the number of rails (key).</li>
<li>Write the message in a zigzag pattern down and up the rails.</li>
<li>Read each rail sequentially to form the ciphertext.</li>
</ol>

<h3 style='color:#87CEEB;'>🔄 Decryption Algorithm</h3>
<ol style='color:#E0E0E0; font-size:16px; line-height:1.8;'>
<li>Recreate the zigzag pattern using placeholders (*) to mark positions.</li>
<li>Fill ciphertext letters row by row.</li>
<li>Read diagonally (down-up) to reconstruct the original message.</li>
</ol>
</div>
""", unsafe_allow_html=True)

# -------------------- Python Code Section -------------------- #
st.markdown("<h3 style='color:#FFD700;'>💻 Python Implementation of Rail Fence Cipher</h3>", unsafe_allow_html=True)
with st.expander("🔍 Click to View Code"):
    code_example = '''# -------------------- Encryption -------------------- #
def encrypt_rail_fence(text, key):
    rail = [['\\n' for _ in range(len(text))] for _ in range(key)]
    dir_down = False
    row, col = 0, 0
    for char in text:
        rail[row][col] = char
        col += 1
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        row += 1 if dir_down else -1
    result = ''.join(''.join(r) for r in rail)
    return result.replace('\\n', '')

# -------------------- Decryption -------------------- #
def decrypt_rail_fence(cipher, key):
    rail = [['\\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0
    for _ in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1
    result = []
    row, col = 0, 0
    for _ in range(len(cipher)):
        if row == 0: dir_down = True
        if row == key - 1: dir_down = False
        result.append(rail[row][col])
        col += 1
        row += 1 if dir_down else -1
    return ''.join(result)
'''
    st.code(code_example, language='python')

# -------------------- Code Explanation -------------------- #
st.markdown("""
<div style='
    background: rgba(255,255,255,0.08); 
    padding:25px; 
    border-radius:15px; 
    box-shadow: 3px 3px 15px rgba(0,0,0,0.4);
    margin-top:20px;
'>
<h3 style='color:#00CED1;'>🧠 Code Explanation</h3>
<ul style='color:#E0E0E0; font-size:16px; line-height:1.8;'>
<li>The text is arranged in a <b>2D list (matrix)</b> representing the rails.</li>
<li>The <b>dir_down flag</b> controls the writing direction (down or up).</li>
<li>For <b>encryption</b>, characters are placed diagonally and read row-wise.</li>
<li>For <b>decryption</b>, placeholders (*) mark positions, then the zigzag is reconstructed to retrieve the original text.</li>
</ul>

<h3 style='color:#00CED1;'>🔍 Key Insight</h3>
<p style='color:#D3D3D3; font-size:16px; line-height:1.8;'>
The Rail Fence Cipher doesn’t substitute characters — it only <b>rearranges</b> them, 
which is why it’s called a <b>transposition cipher</b>.
</p>
</div>
""", unsafe_allow_html=True)
