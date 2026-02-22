import streamlit as st
from datetime import datetime

# Set page config
st.set_page_config(page_title="השעון הצבעוני שלי", layout="centered")

# Custom CSS for RTL and styling
st.markdown("""
<style>
    /* Global RTL configuration */
    .stApp {
        direction: rtl;
        font-family: 'Assistant', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Custom Title */
    .custom-title {
        text-align: center;
        font-size: 3.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 2rem;
    }
    
    /* Huge prominent clock text */
    .clock-text {
        font-size: 8rem;
        font-weight: 900;
        text-align: center;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.2);
        margin: 2rem 0;
        direction: ltr; /* Keeps time string formatting LTR */
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="custom-title">השעון הצבעוני שלי ⏱️</div>', unsafe_allow_html=True)

st.write("### בחר צבע עבור השעון:")

# Initialize selected color in session state
if 'clock_color' not in st.session_state:
    st.session_state.clock_color = "#333333"

# Create layout for buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔴 אדום", use_container_width=True):
        st.session_state.clock_color = "#e74c3c"
with col2:
    if st.button("🟢 ירוק", use_container_width=True):
        st.session_state.clock_color = "#2ecc71"
with col3:
    if st.button("🔵 כחול", use_container_width=True):
        st.session_state.clock_color = "#3498db"

# Get the current time
now = datetime.now()
formatted_time = now.strftime("%H:%M:%S")

# Display the huge clock
st.markdown(f'<div class="clock-text" style="color: {st.session_state.clock_color};">{formatted_time}</div>', unsafe_allow_html=True)
