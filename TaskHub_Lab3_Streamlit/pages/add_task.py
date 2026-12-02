import streamlit as st
from web.controller import load_tasks, add_task

if "todos" not in st.session_state:
    st.session_state.todos = load_tasks()

st.title("➕ Додати завдання")
st.write("Назва обов'язкова, дату завершення можна не вказувати.")
with st.form("add_form", clear_on_submit=True):
    text = st.text_input("Назва завдання", placeholder="Наприклад, виконати лабораторну")
    deadline = st.text_input("Дата завершення (необов'язково)", placeholder="РРРР-ММ-ДД")
    submitted = st.form_submit_button("Додати завдання", use_container_width=True)
if submitted:
    ok, message = add_task(st.session_state.todos, text, deadline)
    (st.success if ok else st.error)(message)
