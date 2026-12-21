from tinydb import Query
from .db_connector import DatabaseConnector

class User:
    db_connector = DatabaseConnector().get_table("users")

    def __init__(self, id: str, name: str):
        self.id = id          
        self.name = name

    def store_data(self):
        q = Query()                             #Suchobjekt anlegen 
        data = {"id": self.id, "name": self.name}
        if self.db_connector.search(q.id == self.id):       # in der user Tabelle wird nach Einträgen mit der gleichen id gesucht
            self.db_connector.update(data, q.id == self.id)
        else: 
            self.db_connector.insert(data)              #wenn etwas gefunden wird, wird die Liste geupdated und sonst ein neuer Eintrag angelegt

    def delete(self):
        self.db_connector.remove(Query().id == self.id)

    @classmethod
    def find_by_attribute(cls, attr, value):
        r = cls.db_connector.search(Query()[attr] == value)
        return cls(r[0]["id"], r[0]["name"]) if r else None

    @classmethod
    def find_all(cls):
        return [cls(d["id"], d["name"]) for d in cls.db_connector.all()]

    def __str__(self):
        return f"User (Object) {self.name} ({self.id})"

    def __repr__(self):
        return self.__str__()