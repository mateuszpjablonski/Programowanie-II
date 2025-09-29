import streamlit as st
from database import Database

db = Database()

st.set_page_config(page_title="Lista zadań", layout="centered")
st.title("Lista zadań")
st.write("Dodaj zadania, oznaczaj jako wykonane, usuwaj.")

with st.form("add_task"):
    title = st.text_input("Tytuł zadania")
    description = st.text_area("Opis (opcjonalnie)")
    submitted = st.form_submit_button("Dodaj zadanie")
    if submitted:
        if not title.strip():
            st.warning("Podaj tytuł zadania.")
        else:
            db.add_task(title.strip(), description.strip())
            st.success(f"Dodano zadanie: {title}")

st.markdown("---")
show_completed = st.checkbox("Pokaż wykonane zadania", value=True)
tasks = db.list_tasks(include_completed=show_completed)

if not tasks:
    st.info("Brak zadań. Dodaj pierwsze zadanie.")
else:
    for task in tasks:
        cols = st.columns([0.7, 0.15, 0.15])
        left, mid, right = cols
        left.markdown(f"**{task.title}**  \n{task.description}  \n*Dodano: {task.created_at}*")
        if mid.button("✔️" if not task.completed else "↺", key=f"toggle-{task.id}"):
            db.set_completed(task.id, not task.completed)
            st.experimental_rerun()
        if right.button("🗑️ Usuń", key=f"del-{task.id}"):
            db.delete_task(task.id)
            st.experimental_rerun()
