import streamlit as st

# -------------------- Page Background and Styling -------------------- #
st.markdown(
    """
    <style>
    /* Modern gradient background */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
        color: white !important;
    }

    /* Header glow */
    h1 {
        text-shadow: 0px 0px 10px #ff9800, 0px 0px 20px #ff5722;
    }

    /* Input boxes */
    div.stTextInput>div>input, div.stNumberInput>div>input {
        background-color: rgba(255, 255, 255, 0.15) !important;
        color: #ffffff !important;
        font-weight: bold;
        border: 2px solid #ff9800 !important;
        border-radius: 8px;
        padding: 10px;
    }

    /* Button style */
    div.stButton>button {
        background: linear-gradient(45deg, #ff9800, #ff5722) !important;
        color: white !important;
        font-weight: bold;
        border-radius: 8px;
        padding: 10px 25px;
        transition: all 0.3s ease-in-out;
        box-shadow: 0px 0px 8px rgba(255,87,34,0.6);
    }
    div.stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0px 0px 20px rgba(255,152,0,0.9);
        background: linear-gradient(45deg, #ffb74d, #ff7043) !important;
    }

    /* Result boxes */
    .stSuccess {
        background-color: rgba(0, 255, 0, 0.15) !important;
        color: #90EE90 !important;
        border-left: 5px solid #00FF00;
    }
    .stInfo {
        background-color: rgba(0, 191, 255, 0.15) !important;
        color: #87CEFA !important;
        border-left: 5px solid #00BFFF;
    }
    .stWarning {
        background-color: rgba(255, 215, 0, 0.15) !important;
        color: #FFD700 !important;
        border-left: 5px solid #FFA500;
    }

    /* Panels */
    .custom-box {
        background: rgba(255, 255, 255, 0.05);
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0px 0px 15px rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease-in-out;
    }
    .custom-box:hover {
        box-shadow: 0px 0px 25px rgba(255, 152, 0, 0.3);
        transform: translateY(-3px);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Cipher Functions -------------------- #
def encrypt_rail_fence(text, key):
    rail = [['\n' for _ in range(len(text))] for _ in range(key)]
    dir_down = False
    row, col = 0, 0
    for char in text:
        rail[row][col] = char
        col += 1
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        row += 1 if dir_down else -1
    return ''.join(''.join(r) for r in rail).replace('\n', '')

def decrypt_rail_fence(cipher, key):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]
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

# -------------------- Page Header -------------------- #
st.markdown(
    """
    <h1 style='
        color:#ffb74d; 
        text-align:center; 
        font-family:Trebuchet MS, sans-serif; 
        font-weight:bold;
        padding:15px;
        border-radius:15px;
        background-color:rgba(255,255,255,0.1);
        box-shadow: 0px 0px 15px rgba(255,255,255,0.2);
    '>🔹 Simulation</h1>
    """,
    unsafe_allow_html=True
)
st.markdown("<hr style='border:2px solid #ff9800; margin-top:0px'>", unsafe_allow_html=True)

# -------------------- Instruction Panel -------------------- #
st.markdown(
    """
    <div class='custom-box'>
    <p style='color:#f0f0f0; font-size:17px; line-height:1.8;'>
    🔍 <b>Instructions:</b><br>
    Enter your text and select the number of rails (key) below to perform
    <b>Encryption</b> or <b>Decryption</b> using the Rail Fence Cipher.
    </p>
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------- Input Panel -------------------- #
st.markdown("<div class='custom-box' style='margin-top:20px;'>", unsafe_allow_html=True)
st.markdown("<h3 style='color:#ffb74d;'>✏️ Enter Your Data</h3>", unsafe_allow_html=True)

plaintext = st.text_input("📄 Plain Text:", "")
key = st.number_input("🔑 Number of Rails (Key):", min_value=2, max_value=10, step=1)

col1, col2 = st.columns(2)
if col1.button("Encrypt"):
    if plaintext.strip() == "":
        st.warning("⚠️ Please enter some text to encrypt.")
    else:
        encrypted = encrypt_rail_fence(plaintext.upper().replace(" ", ""), int(key))
        st.success(f"🔒 Encrypted Text: {encrypted}")

if col2.button("Decrypt"):
    if plaintext.strip() == "":
        st.warning("⚠️ Please enter some text to decrypt.")
    else:
        decrypted = decrypt_rail_fence(plaintext.upper().replace(" ", ""), int(key))
        st.info(f"🔓 Decrypted Text: {decrypted}")

st.markdown("</div>", unsafe_allow_html=True)

# -------------------- Tip Box -------------------- #
st.markdown(
    """
    <div class='custom-box' style='margin-top:25px; border:1px solid #ff9800;'>
    <p style='color:#ffffff; font-size:15px;'>
    💡 <b>Tip:</b> Always use the same key value for encryption and decryption to correctly retrieve the original message.
    </p>
    </div>
    """,
    unsafe_allow_html=True
)
