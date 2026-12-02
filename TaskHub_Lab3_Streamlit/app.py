import streamlit as st
from web.controller import load_tasks, count_todos

st.set_page_config(page_title="TaskHub", page_icon="📝", layout="centered")
if "todos" not in st.session_state:
    st.session_state.todos = load_tasks()

st.title("📝 TaskHub")
st.subheader("Вебзастосунок для керування списком завдань")
st.write("Для роботи зі списком використовуйте сторінки в меню зліва.")

total, completed, active = count_todos(st.session_state.todos)
c1, c2, c3 = st.columns(3)
c1.metric("Усього", total)
c2.metric("Виконано", completed)
c3.metric("Активні", active)

st.divider()
if not st.session_state.todos:
    st.info("Список поки порожній. Перейдіть на сторінку «Додати завдання».")
else:
    st.subheader("Останні завдання")
    start = max(0, len(st.session_state.todos) - 5)
    for i in range(start, len(st.session_state.todos)):
        todo = st.session_state.todos[i]
        status = "✅" if todo["completed"] else "⏳"
        deadline = f" — до {todo['deadline']}" if todo.get("deadline") else ""
        st.write(f"{i + 1}. {status} **{todo['text']}**{deadline}")
st.caption("Дані зберігаються у файлі data/todos.json.")


# Назви сторінок задаємо тут, а не беремо з назв файлів.
pages = [
    st.Page("pages/list_tasks.py", title="Список завдань", icon="📋", default=True),
    st.Page("pages/add_task.py", title="Додати завдання", icon="➕"),
    st.Page("pages/edit_task.py", title="Редагувати завдання", icon="✏️"),
    st.Page("pages/print_pdf.py", title="Друк PDF", icon="📄"),
]
navigation = st.navigation(pages)
navigation.run()
