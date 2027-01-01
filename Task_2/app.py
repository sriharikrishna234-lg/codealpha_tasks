import streamlit as st

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖"
)

st.title("🤖 FAQ Chatbot")
st.write("Welcome! Ask me any question.")

faqs = {
    "what is python": "Python is a popular programming language.",
    "what is artificial intelligence": "Artificial Intelligence is the ability of machines to perform tasks that usually require human intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI that helps computers learn from data.",
    "what is streamlit": "Streamlit is a Python library used to create web applications.",
    "what is chatbot": "A chatbot is a software application that can communicate with users.",
    "who developed python": "Python was developed by Guido van Rossum.",
    "what is html": "HTML is used to create the structure of web pages.",
    "what is css": "CSS is used to style web pages.",
    "what is java": "Java is a popular programming language.",
    "what is data science": "Data Science involves collecting and analyzing data."
}

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question.strip():
        answer = faqs.get(question.lower().strip())

        if answer:
            st.success("Answer:")
            st.write(answer)
        else:
            st.warning("Sorry! I don't know the answer to this question.")
    else:
        st.warning("Please enter a question.")

st.markdown("---")
st.caption("CodeAlpha Artificial Intelligence Internship - Task 2")