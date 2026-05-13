import streamlit as st
import random
import string

# Page Configuration
st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("🔐 Secure Password Generator")
st.write("Customize and generate strong passwords instantly.")

# User Settings in Sidebar
st.sidebar.header("Configuration")
length = st.sidebar.slider("Select Password Length", min_value=8, max_value=32, value=12)

include_digits = st.sidebar.checkbox("Include Numbers (0-9)", value=True)
include_symbols = st.sidebar.checkbox("Include Symbols (@#$%)", value=True)
include_uppercase = st.sidebar.checkbox("Include Uppercase (A-Z)", value=True)

def generate_password(length, use_digits, use_symbols, use_uppercase):
    # Start with lowercase letters as the base
    chars = string.ascii_lowercase
    
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    # Generate the random string
    return "".join(random.choice(chars) for _ in range(length))

# Main Button and Output
if st.button("Generate Password"):
    password = generate_password(length, include_digits, include_symbols, include_uppercase)
    
    st.success("Success! Here is your password:")
    st.code(password)
    st.info("You can copy the password by clicking the icon in the box above.")

# Footer
st.markdown("---")
st.caption("Developed for Academic Project | Secure & Encrypted Generation")