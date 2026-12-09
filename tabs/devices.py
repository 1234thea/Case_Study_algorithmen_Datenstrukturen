import streamlit as st
from objects.devices_class import Device as dev

def run():
    st.header("Geräteverwaltung")
    devices = st.session_state.devices
    current = st.selectbox(
        "Gerät auswählen",
        devices,
        format_func=lambda d: d.device_name,
    )
    st.session_state.current_device = current

    st.subheader("Gerät bearbeiten")
    name = st.text_input("Gerätename", value=current.device_name)

    user_ids = [u.id for u in st.session_state.users]
    verantwortlich = st.selectbox(
        "Verantwortliche Person",
        user_ids,
        index=user_ids.index(current.managed_by_user_id),
    )

    #Buttons haben bisher noch keine Funktion --> nur fürs Mock-up
    col1, col2 = st.columns(2)
    if col1.button("Speichern"):
        st.info("Gespeichert")
    if col2.button("Löschen"):
        st.info("Gelöscht.")