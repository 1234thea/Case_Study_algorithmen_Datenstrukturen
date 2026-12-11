from datetime import datetime, timezone
from .db_connector import DatabaseConnector
from tinydb.table import Document
from typing import Any
from tinydb import where

class Device:
    db_connector = DatabaseConnector().get_table("devices")

    def __init__(self, device_name: str, managed_by_user_id: str, device_id: int | None = None ):
         now = datetime.now(timezone.utc)
         self.device_name = device_name
         self.device_id = device_id
         self.managed_by_user_id = managed_by_user_id
         self.creation_date = now
         self.last_update = now
         self.is_active = True
         self.end_of_life = None


    def store_data(self) -> bool:
        data = {
            "device_name": self.device_name,
            "managed_by_user_id": self.managed_by_user_id,
            "creation_date": self.creation_date,
            "last_update": self.last_update,
            "is_active": self.is_active,
            "end_of_life": self.end_of_life,
        }

        if self.device_id is not None:
            if self.db_connector.get(doc_id=self.device_id) is not None:
                return False

            data["device_id"] = self.device_id
            self.db_connector.insert(Document(data, doc_id=self.device_id))
        else:
            self.device_id = self.db_connector.insert(data)
            self.db_connector.update(
                {"device_id": self.device_id},
                doc_ids=[self.device_id],
            )

        return True

    def delete(self):
        if self.device_id is not None:
            self.db_connector.remove(doc_ids = [self.device_id])
            self.device_id = None


    def set_managed_by_user_id(self, managed_by_user_id: str):
        self.managed_by_user_id = managed_by_user_id
        self.last_update = datetime.now(timezone.utc)
        if self.device_id is not None:
            self.db_connector.update(
                {"managed_by_user_id": self.managed_by_user_id, "last_update": self.last_update},
                doc_ids = [self.device_id]
            )

    @classmethod
    def find_by_attribute(cls, attribute: str, value: Any) -> list["Device"]:
        allowed_attributes = {
            "device_name",
            "device_id",
            "managed_by_user_id",
            "is_active",
        }
        if attribute not in allowed_attributes:
            raise ValueError(f"Unbekanntes Suchattribut: {attribute}")

        matches = cls.db_connector.search(where(attribute) == value)

        return [
            cls(
                device_name=device["device_name"],
                managed_by_user_id=device["managed_by_user_id"],
                device_id=device.get("device_id", device.doc_id),
            )
            for device in matches
        ]
        

    @classmethod
    def find_all(cls) -> list:
        devices = []
        for device_data in Device.db_connector.all():
            devices.append(Device(device_data['device_name'], device_data['managed_by_user_id']))
        return devices


    def __str__(self):
        return f'Device (Object) {self.device_name} ({self.managed_by_user_id})'

    def __repr__(self):
        return self.__str__()
         