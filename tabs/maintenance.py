from datetime import date

import streamlit as st

from objects.devices_class import Device
from objects.maintenance_class import MaintenancePlan


def run():
    st.header("Wartungsmanagement")

    devices = {
        document.get("device_id", document.doc_id): document
        for document in Device.db_connector.all()
    }
    if not devices:
        st.info("Lege zuerst ein Gerät an, bevor du einen Wartungsplan erstellst.")
        return

    device_id = st.selectbox(
        "Gerät auswählen",
        options=list(devices),
        format_func=lambda selected_id: (
            f"{devices[selected_id]['device_name']} (ID {selected_id})"
        ),
    )
    existing_plan = MaintenancePlan.find_by_device_id(device_id)

    if existing_plan:
        st.info("Für dieses Gerät gibt es bereits einen Wartungsplan. Änderungen werden gespeichert.")

    with st.form(key=f"maintenance_plan_{device_id}"):
        first_maintenance = st.date_input(
            "Erste Wartung",
            value=(
                date.fromisoformat(existing_plan.first_maintenance)
                if existing_plan
                else date.today()
            ),
        )
        interval_days = st.number_input(
            "Intervall (Tage)",
            min_value=1,
            step=1,
            value=existing_plan.interval_days if existing_plan else 365,
        )
        cost = st.number_input(
            "Kosten pro Wartung (€)",
            min_value=0.0,
            step=0.01,
            value=existing_plan.cost if existing_plan else 0.0,
            format="%.2f",
        )
        save_plan = st.form_submit_button("Speichern")

    if save_plan:
        MaintenancePlan(
            device_id=device_id,
            first_maintenance=first_maintenance,
            interval_days=int(interval_days),
            cost=cost,
        ).store_data()
        st.success("Gespeichert")

    if existing_plan and st.button("Löschen"):
        existing_plan.delete()
        st.success("Gelöscht.")

    plans = MaintenancePlan.find_all()
    if plans:
        device_names = {
            selected_id: document["device_name"]
            for selected_id, document in devices.items()
        }
        rows = [
            {
                "Gerät": device_names.get(plan.device_id, "Unbekanntes Gerät"),
                "Geräte-ID": plan.device_id,
                "Erste Wartung": plan.first_maintenance,
                "Intervall (Tage)": plan.interval_days,
                "Kosten pro Wartung (€)": plan.cost,
            }
            for plan in plans
        ]
        st.subheader("Gespeicherte Wartungspläne")
        st.dataframe(rows, hide_index=True)
