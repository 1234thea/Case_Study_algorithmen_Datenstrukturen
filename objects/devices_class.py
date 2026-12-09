from datetime import datetime, timezone
from .db_connector import DatabaseConnector
from tinydb.table import Document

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
        pass

    def set_managed_by_user_id(self, managed_by_user_id: str):
        pass

    @classmethod
    def find_by_attribute(cls):
        pass

    @classmethod
    def find_all(cls):
        pass

    def __str__(self):
        return f'Device (Object) {self.device_name} ({self.managed_by_user_id})'

    def __repr__(self):
        return self.__str__()
         