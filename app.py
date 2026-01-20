import time
import streamlit as st
from model import generate_response   # renamed for correctness

st.set_page_config(
    page_title='Explify',
    page_icon='🚀',
    layout='wide',
    initial_sidebar_state='expanded'
)

st.markdown(
    "<h1 style='text-align: center;'>🚀 Welcome to Explify! 🚀</h1>",
    unsafe_allow_html=True
)

# Initialize session state
if "output" not in st.session_state:
    st.session_state.output = ""

user_input = st.text_area(
    'Enter your content here:',
    height=200,
    placeholder='Type or paste your text...'
)

user_choice = st.selectbox(
    "Choose the way of explaining:",
    [
        'Simple Explanation',
        'Detailed Explanation',
        'Bullet Points Summary',
        'Analogies and Examples',
        'Visual Aids Description'
    ]
)

col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    explain_btn = st.button("🚀 Explain")

with col_btn2:
    clear_btn = st.button("🧹 Clear")

# Sidebar
with st.sidebar:
    st.header('About Explify')
    st.markdown(
        """
        Explify is an AI-powered tool designed to simplify complex information. 
        Whether you're a student, professional, or lifelong learner, Explify helps you understand difficult concepts with ease.

        **Features:**
        - Simple and detailed explanations
        - Bullet point summaries
        - Analogies and examples
        - Visual aids descriptions

        **How to Use:**
        1. Enter the content you want to understand.
        2. Select your preferred explanation style.
        3. Click **Explain**.

        **Note:** Educational use only.
        """
    )

# Clear button logic
if clear_btn:
    st.session_state.output = ""
    st.rerun()

# Explain button logic
if explain_btn:
    if not user_input.strip():
        st.warning("Please enter some content first!")
    else:
        with st.spinner('Generating explanation...'):
            try:
                time.sleep(1)
                result = generate_response(user_input, user_choice)
                st.session_state.output = result
                st.write(result)
                st.success("✅ Explanation Ready!")
            except Exception as e:
                st.error(f"Error generating response: {str(e)}")
                st.session_state.output = f"Error: {str(e)}"


    
