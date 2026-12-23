from .db_connector import DatabaseConnector
from .serializable import Serializable

class Reservation(Serializable): 
    db_connector = DatabaseConnector().get_table("reservations")

    def __init__(self, device_id, user_id, start_date, end_date,
                 creation_date=None, last_update=None):
        super().__init__(f"{device_id}_{start_date}", creation_date, last_update)
        self.device_id = device_id
        self.user_id = user_id
        self.start_date= start_date
        self.end_date = end_date

    @classmethod
    def instantiate_from_dict(cls, data):
        return cls(data["device_id"], data["user_id"], data["start_date"], data["end_date"],
                   data.get("creation_date"), data.get("last_update"))

    def __str__(self):
        return f"Reservation {self.device_id}: {self.start_date} – {self.end_date}"