import pandas as pd
import streamlit as st

from agent import answer

st.set_page_config(page_title="Lok Sabha Analyst", page_icon="🗳️")
st.title("Ask the Lok Sabha results")
st.write("542 constituencies. Every answer shows the SQL behind it, so you can check it.")

examples = [
    "How many total seats?",
    "Which party won the most seats in Maharashtra?",
    "Show the top 10 parties by seats",
    "Which constituency had the closest fight?",
]
clicked = None
for example in examples:
    if st.button(example):
        clicked = example

with st.form("ask"):
    typed = st.text_input("Your question")
    submitted = st.form_submit_button("Ask")

question = clicked or (typed.strip() if submitted else "")

if question:
    with st.spinner("Writing and running the query..."):
        sql, result = answer(question)
    st.subheader(question)
    if isinstance(result, str):
        st.error(result)
    elif result.empty:
        st.info("No matching rows. Check the spelling of the state or party.")
    else:
        st.dataframe(result, hide_index=True)
        if (len(result) > 1 and result.shape[1] == 2
                and pd.api.types.is_numeric_dtype(result.iloc[:, 1])):
            st.bar_chart(result, x=result.columns[0], y=result.columns[1])
    if sql:
        st.code(sql, language="sql")
