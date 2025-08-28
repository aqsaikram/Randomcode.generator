import streamlit as st
import random
import string

st.set_page_config(page_title="Random Code Generator", page_icon="🔑")

st.title("🔑 Random Code Generator")

# Code length
length = st.slider("Select code length", 4, 32, 8)

# Character set options
include_digits = st.checkbox("Include digits (0-9)", True)
include_upper = st.checkbox("Include uppercase (A-Z)", True)
include_lower = st.checkbox("Include lowercase (a-z)", True)
include_symbols = st.checkbox("Include symbols (!@#$...)", False)

# Build character pool
characters = ""
if include_digits:
    characters += string.digits
if include_upper:
    characters += string.ascii_uppercase
if include_lower:
    characters += string.ascii_lowercase
if include_symbols:
    characters += string.punctuation

# Generate code
if st.button("Generate Code"):
    if characters:
        random_code = "".join(random.choice(characters) for _ in range(length))
        st.success(f"✅ Your random code: {random_code}")
    else:
        st.error("❌ Please select at least one character set")
