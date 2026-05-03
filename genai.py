import streamlit as st
from openai import OpenAI

# 1. Setup the Page Layout
st.set_page_config(page_title="Email Polisher", page_icon="📧")
st.title("📧 Professional Email Polisher")
st.write("Turn your rough notes into a polished, ready-to-send business email.")

# 2. Configure the AI 
# (Remember to use st.secrets if you are deploying to the web!)
API_KEY = "AIzaSyApeTfURkTp6WgfvHGy5rcYGNNXX6QTF80"
MODEL_NAME = "gemini-2.5-flash"

client = OpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# 3. Create the UI (Text Input)
st.subheader("1. Enter Your Notes")
user_input = st.text_area(
    "Type your rough draft here:", 
    height=150, 
    placeholder="e.g., sorry for the delay, was sick. here is the quarterly report. let me know if u need changes."
)

# 4. Handle the Button Click and Call the LLM
if st.button("Polish My Email ✨"):
    if user_input:
        with st.spinner("Drafting your email..."):
            
            try:
                # THE MAGIC: OpenAI uses a "system" message for instructions 
                # and a "user" message for the actual input.
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "system", 
                            "content": "You are an expert executive assistant. Take the user's rough notes and rewrite them into a polite, professional, and clear business email. Do not include placeholders like [Your Name], just write the body of the email."
                        },
                        {
                            "role": "user", 
                            "content": f"Rough Notes: {user_input}"
                        }
                    ]
                )
                
                # 5. Create the UI (Text Output)
                # OpenAI hides the text output deep inside the response object
                final_email = response.choices[0].message.content
                
                st.subheader("2. Your Polished Email")
                st.info(final_email)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
                
    else:
        st.warning("Please type your rough notes first!")