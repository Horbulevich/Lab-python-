import streamlit as st
from web.controller import load_tasks, toggle_task, remove_task, clear_all, create_backup, count_todos

if "todos" not in st.session_state:
    st.session_state.todos = load_tasks()
todos = st.session_state.todos

st.title("📋 Список завдань")
if not todos:
    st.info("Завдань поки немає. Додайте перше завдання.")
else:
    for i, todo in enumerate(todos):
        a, b, c = st.columns([6, 1, 1])
        mark = "~~" if todo["completed"] else ""
        status = "✅" if todo["completed"] else "⬜"
        deadline = f" (до {todo['deadline']})" if todo.get("deadline") else ""
        a.markdown(f"{status} {mark}**{todo['text']}**{mark}{deadline}")
        if b.button("Статус", key=f"status_{i}"):
            toggle_task(todos, i)
            st.rerun()
        if c.button("Видалити", key=f"delete_{i}"):
            remove_task(todos, i)
            st.rerun()

total, done, active = count_todos(todos)
st.write(f"**Усього:** {total} · **Виконано:** {done} · **Активні:** {active}")
x, y = st.columns(2)
if x.button("Створити резервну копію", use_container_width=True):
    st.success(create_backup())
if y.button("Очистити весь список", use_container_width=True):
    st.session_state.confirm_clear = True
if st.session_state.get("confirm_clear", False):
    st.warning("Ви справді хочете видалити всі завдання?")
    yes, no = st.columns(2)
    if yes.button("Так, очистити"):
        clear_all(todos)
        st.session_state.confirm_clear = False
        st.rerun()
    if no.button("Скасувати"):
        st.session_state.confirm_clear = False
        st.rerun()
