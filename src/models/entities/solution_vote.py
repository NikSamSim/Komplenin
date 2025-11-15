from .base_entity import BaseEntity
class SolutionVote(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record) # Prevent possible empty value
        self.__id = record.get("id")
        self.__user_id = record.get("user_id")
        self.__issue_report_id = record.get("issue_report_id")
        self.__vote_type = record.get("vote_type")

    def to_record(self):
        return {
            "user_id" : self.__user_id,
            "issue_report_id" : self.__user_id,
            "vote_type" : self.__vote_type
        }
    
    def validate_create(self):
        if self.__user_id is None:
            raise ValueError("Solution vote must have user id")
        
        if self.__issue_report_id is None:
            raise ValueError("Solution vote must have issue report id")
        
        if self.__vote_type not in [-1, 1]:
            raise ValueError("Solution vote is not valid")
        
    def validate_update(self):
        if self.__id is None:
            raise ValueError("Solution vote must have id to update")
        
        if self.__user_id is None:
            raise ValueError("Solution vote must have user id")
        
        if self.__issue_report_id is None:
            raise ValueError("Solution vote must have issue report id")
        
        if not self.__vote_type or self.__vote_type not in [-1, 1]:
            raise ValueError("Solution vote is not valid")


    # Getter
    def get_id(self):
        return self.__id

    def get_user_id(self):
        return self.__user_id
    
    def get_issue_report_id(self):
        return self.__issue_report_id

    def get_vote_type(self):
        return self.__vote_type
        