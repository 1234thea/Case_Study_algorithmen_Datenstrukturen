import streamlit as st
from objects.devices_class import Device as dev

def run():
    st.header("Geräte-Verwaltung")
    st.selectbox("Gerät auswählen", ["Neues anlegen", "Vorhandenes berarbeiten"])
    st.subheader("Gerätedaten eingeben")
    id =st.number_input("Inventarnummer (ID)", step=1)
    name = st.text_input("Names des Gerätes")
    managed_by_user_id = st.text_input("Verwaltet von (User ID)")
    if st.button("Bestätigen"):
        device = dev(name, id, managed_by_user_id)
        device.store_data()
        st.success(f"Gerät {name} mit ID {id} wurde erfolgreich gespeichert.")
        

        