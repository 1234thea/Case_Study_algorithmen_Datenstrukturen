import streamlit as st
from objects.devices_class import Device
from objects.user_class import User


def run():
    st.header("Geräte-Verwaltung")
    user_ids = [user.id for user in User.find_all()]
    devices = Device.find_all()

    aktion = st.selectbox(
        "Gerät auswählen",
        ["Neues anlegen", "Vorhandenes bearbeiten"],
    )
    if aktion == "Neues anlegen":
        st.subheader("Gerätedaten eingeben")
        inventory_id = st.number_input(
            "Inventarnummer (ID)",
            min_value=1,
            value=1,
            step=1,
        )
        name = st.text_input("Name des Gerätes")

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
            elif not name:
                st.warning("Bitte gib einen Gerätenamen ein.")
            else:
                device = Device(name, managed_by_user_id, id=int(inventory_id))
                if device.store_data():
                    st.success(
                        f"Gerät {name} mit ID {inventory_id} wurde erfolgreich gespeichert."
                    )
                else:
                    st.warning("Ein Gerät mit dieser ID existiert bereits.")

    elif aktion == "Vorhandenes bearbeiten":
        st.subheader("Gerät bearbeiten")

        if not devices:
            st.info("Noch keine Geräte in der Datenbank.")
        else:
            devices_by_id = {device.id: device for device in devices}
            selected_id = st.selectbox(
                "Gerät bearbeiten",
                options=list(devices_by_id),
                format_func=lambda device_id: (
                    f"{devices_by_id[device_id].device_name} (ID {device_id})"
                ),
            )
            current = devices_by_id[selected_id]

            available_user_ids = user_ids.copy()
            if current.managed_by_user_id not in available_user_ids:
                available_user_ids.append(current.managed_by_user_id)
            responsible_user_id = st.selectbox(
                "Verantwortliche Person",
                available_user_ids,
                index=available_user_ids.index(current.managed_by_user_id),
            )

            col1, col2 = st.columns(2)
            if col1.button("Speichern"):
                current.set_managed_by_user_id(responsible_user_id)
                st.success("Gespeichert.")
            if col2.button("Löschen"):
                current.delete()
                st.success("Gelöscht.")

    devices = Device.find_all()
    if devices:
        st.dataframe(
            [
                {
                    "ID": device.id,
                    "Gerät": device.device_name,
                    "Verantwortliche Person": device.managed_by_user_id,
                    "Aktiv": device.is_active,
                }
                for device in devices
            ],
            hide_index=True,
        )
    else:
        st.info("Noch keine Geräte gespeichert.")
