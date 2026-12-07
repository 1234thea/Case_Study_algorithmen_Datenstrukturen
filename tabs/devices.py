import streamlit as st
from objects.devices_class import Device as dev

def run():
    st.header("Geräte-Verwaltung")
    st.selectbox("Gerät auswählen", ["Neues anlegen", "Vorhandenes berarbeiten"])
    st.subheader("Gerätedaten eingeben")
    id = st.number_input("Inventarnummer (ID)", step=1)
    name = st.text_input("Names des Gerätes")
    managed_by_user_id = st.text_input("Verwaltet von (User ID)")
    if st.button("Bestätigen"):
        device = dev(name, managed_by_user_id, device_id=int(id))
        if device.store_data():
            st.success(f"Gerät {name} mit ID {id} wurde erfolgreich gespeichert.")
        else:
            st.warning("Device exist already")

    rows = []
    for document in dev.db_connector.all():
        row = dict(document)

        if row.get("device_id") is None:
            row["device_id"] = document.doc_id

        rows.append(row)

    if rows:
        st.dataframe(rows, hide_index=True)
    else:
        st.info("Noch keine Geräte gespeichert.")
        

        