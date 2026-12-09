import streamlit as st

def run():
    st.header("Nutzerverwaltung")

    # Formular für neuen Nutzer
    st.subheader("Neuen Nutzer anlegen")
    name = st.text_input("Name")
    email = st.text_input("E-Mail")
    if st.button("Nutzer anlegen"):
        st.info("gespeichert")

    # Liste der Platzhalter-Nutzer
    st.subheader("Alle Nutzer")
    for user in st.session_state.users:
        st.write(f"{user.name} ({user.id})")
    