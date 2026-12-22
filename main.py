import streamlit as st
from tabs import users, devices, reservations, maintenance
from objects.user_class import User
from objects.devices_class import Device

if "users" not in st.session_state:
    st.session_state.users = [
        User("thea@uni.de", "Thea"),
        User("tim@uni.de", "Tim"),
    ]

if "devices" not in st.session_state:
    st.session_state.devices = [
        Device("Laserdrucker", "thea@uni.de", id=1),
        Device("3D-Drucker", "tim@uni.de", id=2),
    ]

if "current_device" not in st.session_state:
    st.session_state.current_device = st.session_state.devices[0]


st.title("Geräteverwaltung")
t1, t2, t3, t4 = st.tabs(["Nutzer", "Geräte", "Reservierungen", "Wartung"])
with t1:
    users.run()
with t2:
    devices.run()
with t3:
    reservations.run()
with t4:
    maintenance.run()

