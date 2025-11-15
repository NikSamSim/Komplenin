from .base_entity import BaseEntity
class SupportVote(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record) # Prevent possible empty value
        self.__id = record.get("id")
        self.__user_id = record.get("user_id")
        self.__issue_report_id = record.get("issue_report_id")
    
    def to_record(self):
        return {
            "user_id" : self.__user_id,
            "issue_report_id" : self.__issue_report_id
        }
    
    def validate(self):
        if self.__user_id is None:
            raise ValueError("Support vote must have user id")
        
        if self.__issue_report_id is None:
            raise ValueError("Support vote must have issue report id")
    
    # Getter
    def get_id(self):
        return self.__id
    
    def get_user_id(self):
        return self.__user_id
    
    def get_issue_report_id(self):
        return self.__issue_report_id
    
        