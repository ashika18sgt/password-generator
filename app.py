import streamlit as st
import random
import string

# Page configuration for a modern look
st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("🔐 Secure Password Generator")
st.write("Generate a strong, random password instantly.")

# User inputs
length = st.slider("Select Password Length", min_value=8, max_value=32, value=12)
use_digits = st.checkbox("Include Numbers (0-9)", value=True)
use_symbols = st.checkbox("Include Symbols (!@#$%)", value=True)

# Generate Password Logic
if st.button("Generate Password"):
    # Start with standard letters
    characters = string.ascii_letters
    
    # Add numbers and symbols if checked
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
        
    # Create the password
    password = "".join(random.choice(characters) for _ in range(length))
    
    # Display the result in a nice box
    st.success(f"**Your new password:** {password}")
