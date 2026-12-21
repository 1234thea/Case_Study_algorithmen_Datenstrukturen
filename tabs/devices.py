import streamlit as st
from objects.devices_class import Device as dev
from objects.user_class import User


def run():
    st.header("Geräte-Verwaltung")
    user_ids = [user.id for user in User.find_all()]

    aktion = st.selectbox(
    "Gerät auswählen",
    ["Neues anlegen", "Vorhandenes bearbeiten"],
    )
    if aktion == "Neues anlegen":
        st.subheader("Gerätedaten eingeben")
        id = st.number_input("Inventarnummer (ID)", step=1)
        name = st.text_input("Names des Gerätes")

        if user_ids:
            managed_by_user_id = st.selectbox(
                "Verantwortliche Person",
                options=user_ids,
            )
        else:
            managed_by_user_id = None
            st.warning("Lege zuerst mindestens einen Nutzer an.")

        if st.button("Bestätigen"):
            if managed_by_user_id is None:
                st.warning("Es muss ein Nutzer als verantwortlich ausgewählt sein.")
            else:
                device = dev(name, managed_by_user_id, device_id=int(id))
                if device.store_data():
                    st.success(f"Gerät {name} mit ID {id} wurde erfolgreich gespeichert.")
                else:
                    st.warning("Device exist already")


    elif aktion == "Vorhandenes bearbeiten":   

        st.subheader("Gerät bearbeiten")
        stored_devices = dev.db_connector.all()

        if not stored_devices:
            st.info("Noch keine Geräte in der Datenbank.")
        else:
            devices_by_id = {document.doc_id: document for document in stored_devices}

            selected_id = st.selectbox(
                "Gerät bearbeiten",
                options=list(devices_by_id),
                format_func=lambda doc_id: (
                    f"{devices_by_id[doc_id]['device_name']} "
                    f"(ID {doc_id})"
                ),
            )

            document = devices_by_id[selected_id]
            current = dev(
                document["device_name"],
                document["managed_by_user_id"],
                device_id=selected_id,
            )

            available_user_ids = user_ids.copy()
            if current.managed_by_user_id not in available_user_ids:
                available_user_ids.append(current.managed_by_user_id)
            verantwortlich = st.selectbox(
                "Verantwortliche Person",
                available_user_ids,
                index=available_user_ids.index(current.managed_by_user_id),
            )

            col1, col2 = st.columns(2)
            if col1.button("Speichern"):
                if verantwortlich is None:
                    st.warning("Bitte eine verantwortliche Person auswählen.")
                else:
                    current.set_managed_by_user_id(verantwortlich)
                    st.success("Gespeichert")
            if col2.button("Löschen"):
                current.delete()
                st.success("Gelöscht.")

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