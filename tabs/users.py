import streamlit as st
from objects.user_class import User

def run():
    st.header("Nutzerverwaltung")

    st.subheader("Neuen Nutzer anlegen")
    name = st.text_input("Name")
    email = st.text_input("E-Mail")
    if st.button("Nutzer anlegen"):
        if not name or not email: 
            st.warning("Bitte Name und Email ausfüllen")
        elif User.find_by_attribute("id", email): 
            st.warning("Diese Email gibt es schon")
        else: 
            User(email, name). store_data()
            st.success(f"{name} wurde gespeichert")


    st.subheader("Alle Nutzer")
    for user in User.find_all():
        st.write(f"{user.name} ({user.id})")
        if st.button("Löschen", key=f"del_{user.id}"):
            user.delete()
            st.rerun()