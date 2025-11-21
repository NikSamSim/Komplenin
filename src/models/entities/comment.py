from datetime import datetime
from .base_entity import BaseEntity
class Comment(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record)
        self.__id = record.get("id")
        self.__user_id = record.get("user_id")
        self.__issue_report_id = record.get("issue_report_id")
        self.__upload_time = datetime.fromisoformat(record.get("upload_time"))
        self.__content = record.get("content")

        # extra sender info
        self.__sender_name = record.get("sender_name")
        self.__sender_profile_picture = record.get("sender_profile_picture")
    
    def to_record(self) -> dict:
        return {
            "user_id" : self.__user_id,
            "issue_report_id" : self.__issue_report_id,
            "upload_time" : self.__upload_time,
            "content" : self.__content
        }
    
    def to_api_dict(self) -> dict:
        return {
            "id": self.__id,
            "user_id": self.__user_id,
            "issue_report_id": self.__issue_report_id,
            "upload_time": self.__upload_time.isoformat(),
            "content": self.__content,

            # extra
            "sender_name": self.__sender_name,
            "sender_profile_picture": self.__sender_profile_picture,
        }
    
    def validate(self):
        if self.__user_id is None:
            raise ValueError("Comment must have a user_id")

        if self.__issue_report_id is None:
            raise ValueError("Comment must have an issue_report_id")

        if not self.__content or self.__content.strip() == "":
            raise ValueError("Comment content cannot be empty")

        if self.__upload_time is None:
            raise ValueError("upload_time cannot be None")

        # make sure upload_time is string
        if isinstance(self.__upload_time, datetime):
            self.__upload_time = self.__upload_time.isoformat()
    
    # Getter
    def get_id(self):
        return self.__id
    
    def get_user_id(self):
        return self.__user_id
    
    def get_issue_report_id(self):
        return self.__issue_report_id
    
    def get_upload_time(self):
        return self.__upload_time
    
    def get_content(self):
        return self.__content
    
    # getter extras
    def get_sender_name(self):
        return self.__sender_name

    def get_sender_profile_picture(self):
        return self.__sender_profile_picture
    
    # setter
    def set_user_id(self, user_id: int):
        self.__user_id = user_id

    def set_issue_report_id(self, issue_report_id: int):
        self.__issue_report_id = issue_report_id

    def set_upload_time(self, upload_time):
        if isinstance(upload_time, datetime):
            upload_time = upload_time.isoformat()
        self.__upload_time = upload_time

    def set_content(self, content: str):
        if not content or content.strip() == "":
            raise ValueError("Comment content cannot be empty")
        self.__content = content

    def set_sender_name(self, name: str):
        self.__sender_name = name

    def set_sender_profile_picture(self, url: str):
        self.__sender_profile_picture = url
