from datetime import datetime, timezone
from collections.abc import Sequence
from tinydb import Query
from .db_connector import DatabaseConnector
from .serializable import Serializable


class Device(Serializable):
    db_connector = DatabaseConnector().get_table("devices")

    def __init__(
        self,
        device_name: str,
        managed_by_user_id: str,
        id: int,
        creation_date: datetime | None = None,
        last_update: datetime | None = None,
        is_active: bool = True,
        end_of_life: datetime | None = None,
    ):
        now = datetime.now(timezone.utc)
        super().__init__(
            id,
            creation_date=creation_date if creation_date is not None else now,
            last_update=last_update if last_update is not None else now,
        )
        self.id: int = id
        self.device_name = device_name
        self.managed_by_user_id = managed_by_user_id
        self.is_active = is_active
        self.end_of_life = end_of_life

    def store_data(self) -> bool:
        self.find_all()
        if self.find_by_attribute("id", self.id) is not None:
            return False

        super().store_data()
        return True

    def set_managed_by_user_id(self, managed_by_user_id: str) -> None:
        self.managed_by_user_id = managed_by_user_id
        super().store_data()

    def delete(self) -> None:
        from .maintenanance_class import MaintenancePlan

        plan = MaintenancePlan.find_for_device(self.id)
        if plan is not None:
            plan.delete()
        super().delete()

    @classmethod
    def instantiate_from_dict(cls, data) -> "Device":
        device_id = data.get("id", data.get("device_id", getattr(data, "doc_id", None)))
        if device_id is None:
            raise ValueError("Gerätedatensatz enthält keine ID.")

        if "id" not in data or "device_id" in data:
            document_id = getattr(data, "doc_id", None)
            if document_id is not None:
                def migrate(document):
                    document["id"] = device_id
                    document.pop("device_id", None)

                cls.db_connector.update(migrate, doc_ids=[document_id])
            else:
                cls.db_connector.update(
                    {"id": device_id},
                    Query().device_id == device_id,
                )

        return cls(
            device_name=data["device_name"],
            managed_by_user_id=data["managed_by_user_id"],
            id=device_id,
            creation_date=data.get("creation_date"),
            last_update=data.get("last_update"),
            is_active=data.get("is_active", True),
            end_of_life=data.get("end_of_life"),
        )

    @classmethod
    def find_all(cls) -> Sequence["Device"]:
        return [cls.instantiate_from_dict(data) for data in cls.db_connector.all()]

    def __str__(self):
        return f"Device (Object) {self.device_name} ({self.id})"
