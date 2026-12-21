from tinydb import Query
from .db_connector import DatabaseConnector
from .serializable import Serializable

class User(Serializable):
    db_connector = DatabaseConnector().get_table("users")

    def __init__(self, id: str, name: str, creation_date=None, last_update=None):
        super().__init__(id, creation_date, last_update)         
        self.name = name

    @classmethod
    def instantiate_from_dict(cls, data):
        return cls(data["id"], data["name"],
                   data.get("creation_date"), data.get("last_update"))

    def __str__(self):
        return f"{self.name} ({self.id})"