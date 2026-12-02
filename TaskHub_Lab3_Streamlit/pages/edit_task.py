import streamlit as st
from web.controller import load_tasks, edit_task

if "todos" not in st.session_state:
    st.session_state.todos = load_tasks()
todos = st.session_state.todos

st.title("✏️ Редагувати завдання")
if not todos:
    st.info("Немає завдань для редагування.")
else:
    labels = [f"{i + 1}. {t['text']}" for i, t in enumerate(todos)]
    selected = st.selectbox("Оберіть завдання", labels)
    index = labels.index(selected)
    current = todos[index]
    with st.form("edit_form"):
        text = st.text_input("Нова назва", value=current["text"])
        deadline = st.text_input("Дата завершення (РРРР-ММ-ДД)", value=current.get("deadline", ""))
        submitted = st.form_submit_button("Зберегти зміни", use_container_width=True)
    if submitted:
        ok, message = edit_task(todos, index, text, deadline)
        (st.success if ok else st.error)(message)
