from datetime import date
from tinydb import Query
from .db_connector import DatabaseConnector


class MaintenancePlan:
    db_connector = DatabaseConnector().get_table("maintenance_plans")

    def __init__(self,device_id: int,first_maintenance: date | str,interval_days: int,cost: float):

        self.device_id = device_id
        self.first_maintenance = (
            first_maintenance.isoformat()
            if isinstance(first_maintenance, date)
            else first_maintenance
            )
        
        self.interval_days = interval_days
        self.cost = cost

    def store_data(self) -> None:
        data = {
            "device_id": self.device_id,
            "first_maintenance": self.first_maintenance,
            "interval_days": self.interval_days,
            "cost": self.cost,
        }
        query = Query()
        if self.db_connector.search(query.device_id == self.device_id):
            self.db_connector.update(data, query.device_id == self.device_id)
        else:
            self.db_connector.insert(data)

    def delete(self) -> None:
        self.db_connector.remove(Query().device_id == self.device_id)

    @classmethod
    def find_by_device_id(cls, device_id: int) -> "MaintenancePlan | None":
        docs = cls.db_connector.search(Query().device_id == device_id)
        if not docs:
            return None

        d = docs[0]
        return cls(device_id=d["device_id"],first_maintenance=d["first_maintenance"],interval_days=d["interval_days"],
                   cost=d["cost"])

    @classmethod
    def find_all(cls) -> list["MaintenancePlan"]:
        return [cls(device_id=d["device_id"],first_maintenance=d["first_maintenance"],interval_days=d["interval_days"],
                cost=d["cost"],)
            for d in cls.db_connector.all()]
