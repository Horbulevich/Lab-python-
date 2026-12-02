import streamlit as st
from web.controller import load_tasks, print_tasks

if "todos" not in st.session_state:
    st.session_state.todos = load_tasks()

st.title("📄 Формування PDF-звіту")
st.write("Створіть PDF-файл зі списком завдань, їхнім статусом і QR-кодом.")

if st.button("Створити PDF", use_container_width=True):
    try:
        path = print_tasks(st.session_state.todos)
        with open(path, "rb") as file:
            st.session_state.pdf_data = file.read()
        st.success(f"PDF-файл створено: {path}")
    except Exception as error:
        st.error(f"Не вдалося створити PDF: {error}")

if "pdf_data" in st.session_state:
    st.download_button(
        "Завантажити PDF",
        data=st.session_state.pdf_data,
        file_name="taskhub_tasks.pdf",
        mime="application/pdf",
        use_container_width=True,
    )
