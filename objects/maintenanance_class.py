from collections.abc import Sequence
from datetime import date, datetime
from tinydb import Query
from .db_connector import DatabaseConnector
from .serializable import Serializable


class MaintenancePlan(Serializable):
    db_connector = DatabaseConnector().get_table("maintenance_plans")

    def __init__(self,id: int,first_maintenance: date | str,interval_days: int,cost: float,creation_date: datetime | None = None,last_update: datetime | None = None):
        super().__init__(id, creation_date=creation_date, last_update=last_update)
        self.first_maintenance = (
            first_maintenance.isoformat()
            if isinstance(first_maintenance, date)
            else first_maintenance
        )
        self.interval_days = interval_days
        self.cost = cost

    @classmethod
    def instantiate_from_dict(cls, data) -> "MaintenancePlan":
        plan_id = data.get("id", data.get("device_id"))
        if plan_id is None:
            raise ValueError("Wartungsplan enthält keine Geräte-ID.")

        if "id" not in data or "device_id" in data:
            document_id = getattr(data, "doc_id", None)
            if document_id is not None:
                def migrate(document):
                    document["id"] = plan_id
                    document.pop("device_id", None)

                cls.db_connector.update(migrate, doc_ids=[document_id])
            else:
                cls.db_connector.update(
                    {"id": plan_id},
                    Query().device_id == plan_id,
                )

        return cls(
            id=plan_id,
            first_maintenance=data["first_maintenance"],
            interval_days=data["interval_days"],
            cost=data["cost"],
            creation_date=data.get("creation_date"),
            last_update=data.get("last_update"),
        )

    @classmethod
    def find_all(cls) -> Sequence["MaintenancePlan"]:
        return [cls.instantiate_from_dict(data) for data in cls.db_connector.all()]

    @classmethod
    def find_for_device(cls, device_id: int) -> "MaintenancePlan | None":
        cls.find_all()
        documents = cls.db_connector.search(Query().id == device_id)
        return cls.instantiate_from_dict(documents[0]) if documents else None

    def __str__(self):
        return f"MaintenancePlan (Object) for device {self.id}"
