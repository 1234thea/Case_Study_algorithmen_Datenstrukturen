from datetime import date

import streamlit as st

from objects.devices_class import Device
from objects.maintenanance_class import MaintenancePlan
from objects.maintenance_service import MaintenanceService


def run():
    st.header("Wartungsmanagement")
    devices = Device.find_all()
    if not devices:
        st.info("Lege zuerst ein Gerät an, bevor du einen Wartungsplan erstellst.")
        return

    plans = MaintenancePlan.find_all()
    devices_by_id = {device.id: device for device in devices}
    device_id = st.selectbox(
        "Gerät auswählen",
        options=list(devices_by_id),
        format_func=lambda selected_id: (
            f"{devices_by_id[selected_id].device_name} (ID {selected_id})"
        ),
    )
    existing_plan = next(
        (plan for plan in plans if plan.id == device_id),
        None,
    )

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
        save_plan = st.form_submit_button("Wartungsplan speichern")

    if save_plan:
        MaintenancePlan(
            id=device_id,
            first_maintenance=first_maintenance,
            interval_days=int(interval_days),
            cost=cost,
        ).store_data()
        st.success("Wartungsplan gespeichert.")

    if existing_plan and st.button("Wartungsplan löschen"):
        existing_plan.delete()
        st.success("Wartungsplan gelöscht.")

    plans = MaintenancePlan.find_all()
    if plans:
        st.subheader("Gespeicherte Wartungspläne")
        st.dataframe(
            [
                {
                    "Gerät": (
                        devices_by_id[plan.id].device_name
                        if plan.id in devices_by_id
                        else "Unbekanntes Gerät"
                    ),
                    "ID": plan.id,
                    "Erste Wartung": plan.first_maintenance,
                    "Intervall (Tage)": plan.interval_days,
                    "Kosten pro Wartung (€)": plan.cost,
                }
                for plan in plans
            ],
            hide_index=True,
        )

    next_due = MaintenanceService.next_maintenance()
    if next_due is None:
        st.metric("Nächste Wartung", "Keine geplant")
    else:
        device_id, due_date = next_due
        st.metric(
            "Nächste Wartung",
            f"{due_date:%d.%m.%Y} (Gerät {device_id})",
        )

    year = date.today().year
    costs = MaintenanceService.cost_per_quarter()
    st.subheader(f"Geplante Kosten pro Quartal ({year})")
    st.dataframe(
        [
            {
                "Quartal": f"Q{quarter}",
                "Kosten (€)": f"{costs.get((year, quarter), 0.0):.2f}",
            }
            for quarter in range(1, 5)
        ],
        hide_index=True,
    )
