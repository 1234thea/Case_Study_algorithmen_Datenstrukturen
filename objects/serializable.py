from abc import ABC, abstractmethod
from datetime import datetime
from typing import Self
from tinydb import Query

class Serializable(ABC):
    db_connector = None

    def __init__(self, id, creation_date = None, last_update = None) -> None:
        self.id = id
        if creation_date:
            self.creation_date = creation_date
        else:
            self.creation_date = datetime.now()
        if last_update:
            self.last_update = last_update
        else:
            self.last_update = datetime.now()


    def store_data(self):
        self.last_update = datetime.now()
        query = Query()
        self.db_connector.upsert(self.__to_dict(), query.id == self.id)

    def delete(self):
        query = Query()
        self.db_connector.remove(query.id == self.id)

    @classmethod
    @abstractmethod
    def instantiate_from_dict(cls, data):
        pass

    @classmethod
    def find_all(cls):
        result = []
        for data in cls.db_connector.all():
            result.append(cls.instantiate_from_dict(data))
        return result


    @classmethod
    def find_by_attribute(cls, by_attribute, attribute_value):
        query = Query()
        result = cls.db_connector.search(query[by_attribute] == attribute_value)
        if result:
            return cls.instantiate_from_dict(result[0])
        else:
            return None
        

    def __repr__(self):
        return self.__str__()
    
    @abstractmethod
    def __str__(self):
        pass

    #ToDo: Implement this class

    #Do not modify this function unless you really know what you are doing!
    def __to_dict(self, *args):
        """
        This function converts an object recursively into a dict.
        It is not necessary to understand how this function works!
        For the sake of simplicity it doesn't handle class attributes and callable objects like (callback) functions as attributes well
        """

        #If no object is passed to the function convert the object itself
        if len(args) > 0:
            obj = args[0] #ignore all other objects but the first one
        else:
            obj = self

        if isinstance(obj, dict):
            #If the object is a dict try converting all its values into dicts also
            data = {}
            for (k, v) in obj.items():
                data[k] = self.__to_dict(v)
            return data
        elif hasattr(obj, "__iter__") and not isinstance(obj, str):
            #If the object is iterable (lists, etc.) try converting all its values into dicts
            #Strings are also iterable, but theses should not be converted
            data = [self.__to_dict(v) for v in obj]
            return data
        elif hasattr(obj, "__dict__"):
            #If its an object that has a __dict__ attribute this can be used
            data = []
            for k, v in obj.__dict__.items():
                #Iterate through all items of the __dict__ and and try converting each value to a dict
                #The resulting key value pairs are stored as tuples in a list that is then converted to a final dict
                data.append((k, self.__to_dict(v)))
            return dict(data)
        else:
            return obj