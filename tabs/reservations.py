from datetime import datetime, time
import streamlit as st
from objects.devices_class import Device
from objects.user_class import User
from objects.reservation_class import Reservation
from objects.reservation_service import ReservationService


def run():
    st.header("Reservierungen")
    devices = Device.find_all()
    users = User.find_all()

    if not devices or not users:
        st.info("Lege zuerst mindestens ein Gerät und einen Nutzer an.")
        return

    device = st.selectbox("Gerät", devices, format_func=lambda d: d.device_name, key="res_device")
    user = st.selectbox("Person", users, format_func=lambda u: u.id, key="res_user")

    start_day = st.date_input("Starttag", key="res_start_day")
    start_time = st.time_input("Startzeit", time(10, 0), key="res_start_time")
    end_day = st.date_input("Endtag", key="res_end_day")
    end_time = st.time_input("Endzeit", time(12, 0), key="res_end_time")

    start_date = datetime.combine(start_day, start_time)
    end_date = datetime.combine(end_day, end_time)

    if st.button("Reservieren", key="res_save"):
        if end_date <= start_date:
            st.warning("Das Ende muss nach dem Start liegen.")
        elif ReservationService.check_conflict(device.id, start_date, end_date):
            st.error("Das Gerät ist in dieser Zeit schon reserviert.")
        else:
            Reservation(device.id, user.id, start_date, end_date).store_data()
            st.success("Reservierung gespeichert.")

    st.subheader("Alle Reservierungen")
    for reservation in Reservation.find_all():
        st.write(str(reservation))