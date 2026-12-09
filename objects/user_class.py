class User:
    db_connector = None

    def __init__(self, id: str, name: str):
        self.id = id          
        self.name = name

    def store_data(self):
        return {"id": self.id, "name": self.name}

    def delete(self):
        pass

    @classmethod
    def find_by_attribute(cls):
        pass

    @classmethod
    def find_all(cls):
        pass

    def __str__(self):
        return f"User (Object) {self.name} ({self.id})"

    def __repr__(self):
        return self.__str__()