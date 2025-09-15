import streamlit as st
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("Health Helper App 🏥💪")
st.write("Type your symptom and get AI-powered information about it.")

symptom = st.text_input("Enter your symptom:")

if st.button("Check"):
    if symptom.strip() == "":
        st.warning("Please enter a symptom first.")
    else:
        st.info("AI is thinking... 🤖")
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful medical assistant. Provide general health info only. Do not give a diagnosis."},
                    {"role": "user", "content": f"I have this symptom: {symptom}. What can you tell me about it?"}
                ],
                max_tokens=300
            )

            # NEW CORRECT ACCESS
            answer = response.choices[0].message.content
            st.success(answer)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.header("Daily Health Tip 💡")
st.write("Drink plenty of water, exercise 30 minutes a day, and get enough sleep.")
