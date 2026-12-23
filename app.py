import streamlit as st
from workflow import run_workflow

st.set_page_config(
    page_title="Self-Healing Code Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Self-Healing Code Execution Agent")

st.write(
    "Generate Python code, execute it, and automatically "
    "fix errors with AI."
)

prompt = st.text_area(
    "Enter your coding requirement:",
    placeholder="Example: Write a Python program to check whether a number is prime."
)

if st.button("Generate and Execute Code"):

    if not prompt.strip():
        st.warning("Please enter a coding requirement.")

    else:
        with st.spinner("AI agent is working..."):

            try:
                result = run_workflow(prompt)

                st.subheader("Generated Python Code")
                st.code(result["code"], language="python")

                st.subheader("Execution Output")

                if result["success"]:
                    st.success("Code executed successfully!")
                    st.code(result["output"] or "No output produced.")
                else:
                    st.error("Execution failed after all retry attempts.")

                st.subheader("Debugging Logs")

                for log in result["logs"]:
                    st.write("•", log)

            except Exception as error:
                st.error(f"An error occurred: {error}")