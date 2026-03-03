import streamlit as st
from evaluator import evaluate_answer

st.title("🧠 AI System Design Interviewer")

question = st.text_area("Enter System Design Question")
answer = st.text_area("Your Architecture Solution")

if st.button("Evaluate"):
    result = evaluate_answer(question, answer)
    
    st.subheader("📊 Scores")
    for k, v in result.items():
        st.write(f"**{k}**: {v}")