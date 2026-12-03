from datetime import datetime, timezone

class Device:
    db_connector = None

    def __init__(self, device_name: str, managed_by_user_id: str, device_id: int | None = None ):
         now = datetime.now(timezone.utc)
         self.device_name = device_name
         self.device_id = device_id
         self.managed_by_user_id = managed_by_user_id
         self.creation_date = now
         self.last_update = now
         self.is_active = True
         self.end_of_life = None


    def store_data(self):
         local_store = {
             "device_name": self.device_name,
             "managed_by_user_id": self.managed_by_user_id,
             "creation_date": self.creation_date,
             "last_update": self.last_update,
             "is_active": self.is_active,
             "end_of_life": self.end_of_life
         }
         return local_store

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
         