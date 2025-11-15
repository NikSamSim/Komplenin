from .base_entity import BaseEntity
class User(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record) # Prevent possible empty value
        self.__id = record.get("id")
        self.__national_id = record.get("national_id")
        self.__government_id = record.get("government_id")
        self.__mother_name = record.get("mother_name")
        self.__family_card_id = record.get("family_card_id")
        self.__name = record.get("name")
        self.__password = record.get("password")
        self.__role = record.get("role")
        self.__image_path = record.get("image_path")
        self.__is_registered = record.get("is_registered")

    def validate(self):
        if self.__id is None:
            raise ValueError("User id must not be empty")
        
        if not self.__name:
            raise ValueError("User must have name")

        if self.__is_registered not in [0, 1]:
            raise ValueError("User's registered status is not valid")
        
        if self.__is_registered and not self.__password:
            raise ValueError("Registered user must have password")
        
        if self.__role not in ['citizen', 'government']:
            raise ValueError("Role is not valid")
        else:
            if self.__role == "citizen":
                if not self.__national_id:
                    raise ValueError("Citizen must have national id")
                if self.__government_id:
                    raise ValueError("Citizen must not have government id")
                if not self.__mother_name:
                    raise ValueError("Citizen must have mother name")
                if not self.__family_card_id:
                    raise ValueError("Citizen must have family card id")
            else:
                if not self.__government_id:
                    raise ValueError("Government must have government id")
                if self.__national_id is not None:
                    raise ValueError("Government must not have national id")
                if self.__mother_name is not None:
                    raise ValueError("Government must not have mother name")
                if  self.__family_card_id is not None:
                    raise ValueError("Government must not have family card id")
    
    def to_record(self) -> dict:
        return {
            "national_id" : self.__national_id,
            "government_id": self.__government_id,
            "mother_name" : self.__mother_name,
            "family_card_id" : self.__family_card_id,
            "name" : self.__name,
            "password" : self.__password,
            "role" : self.__role,
            "image_path" : self.__image_path,
            "is_registered" : self.__is_registered
        }


    # Getter
    def get_id(self):
        return self.__id
    
    def get_national_id(self):
        return self.__national_id
    
    def get_government_id(self):
        return self.__government_id
    
    def get_mother_name(self):
        return self.__mother_name
    
    def get_family_card_id(self):
        return self.__family_card_id
    
    def get_name(self):
        return self.__name
    
    def get_password(self):
        return self.__password
    
    def get_role(self):
        return self.__role
    
    def get_image_path(self):
        return self.__image_path
    
    def get_is_registered(self):
        return self.__is_registered
    

    


