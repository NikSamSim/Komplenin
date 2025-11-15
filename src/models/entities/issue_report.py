from datetime import datetime
from .base_entity import BaseEntity
class IssueReport(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record) # Prevent possible empty value
        self.__id = record.get("id")
        self.__user_id = record.get("user_id")
        self.__title = record.get("title")
        self.__description = record.get("description")
        self.__category = record.get("category")
        self.__location = record.get("location")
        self.__upload_time = datetime.fromisoformat(record.get("upload_time"))
        self.__image_path = record.get("image_path")

        # Extra -- detail
        self.__issue_reporter_name = record.get("issue_reporter_name")
        self.__comment_count = record.get("comment_count")
        self.__support_vote_count = record.get("support_vote_count")
        self.__solution_up_vote_count = record.get("solution_up_vote_count")
        self.__solution_down_vote_count = record.get("solution_down_vote_count")
        self.__latest_status = record.get("latest_status")
        self.__latest_status_update_time = datetime.fromisoformat(record.get("latest_status_update_time"))

        # Extra -- based on current user
        self.__current_user_solution_vote_type = record.get("current_user_solution_vote_type")
        self.__current_user_support_voted = record.get("current_user_support_voted")

    def validate_create(self):
        if self.__user_id is None:
            raise ValueError("IssueReport must have a user_id")

        if not self.__title or self.__title.strip() == "":
            raise ValueError("Title cannot be empty")

        if not self.__description or self.__description.strip() == "":
            raise ValueError("Description cannot be empty")

        if not self.__category or self.__category not in ['fasilitas umum', 'lingkungan', 'lalu lintas',
                                    'transportasi', 'administrasi', 'lainnya']:
            raise ValueError("Category is not valid")

        if self.__upload_time is None:
            raise ValueError("upload_time cannot be None")
        
        if self.__image_path is None:
            raise ValueError("image cannot be empty")

        # make sure in string format 
        if isinstance(self.__upload_time, datetime):
            self.__upload_time = self.__upload_time.isoformat()

    def validate_update(self):
        if self.__id is None:
            raise ValueError("New issue report must have the same id as the old")
        
        if self.__user_id is None:
            raise ValueError("IssueReport must have a user_id")

        if not self.__title or self.__title.strip() == "":
            raise ValueError("Title cannot be empty")

        if not self.__description or self.__description.strip() == "":
            raise ValueError("Description cannot be empty")

        if not self.__category or self.__category not in ['fasilitas umum', 'lingkungan', 'lalu lintas',
                                    'transportasi', 'administrasi', 'lainnya']:
            raise ValueError("Category is not valid")

        if self.__upload_time is None:
            raise ValueError("upload_time cannot be None")
        
        if self.__image_path is None:
            raise ValueError("image cannot be empty")

        # make sure in string format
        if isinstance(self.__upload_time, datetime):
            self.__upload_time = self.__upload_time.isoformat()

    # converting into dictionary
    def to_record(self) -> dict:
        return {
            "user_id" : self.__user_id,
            "title" : self.__title,
            "description" : self.__description,
            "category" : self.__category,
            "location" : self.__location,
            "upload_time" : self.__upload_time,
            "image_path" : self.__image_path
        }

    
    # getters
    
    def get_id(self):
        return self.__id
    
    def get_user_id(self):
        return self.__user_id
    
    def get_title(self):
        return self.__title
    
    def get_description(self):
        return self.__description
    
    def get_category(self):
        return self.__category
    
    def get_location(self):
        return self.__location
    
    def get_upload_time(self):
        return self.__upload_time
    
    def get_image_path(self):
        return self.__image_path
    
    # getters - extra -- detail
    def get_issue_reporter_name(self):
        return self.__issue_reporter_name
    
    def get_comment_count(self):
        return self.__comment_count
    
    def get_support_vote_count(self):
        return self.__support_vote_count
    
    def get_solution_up_vote_count(self):
        return self.__solution_up_vote_count
    
    def get_solution_down_vote_count(self):
        return self.__solution_down_vote_count
    
    def get_latest_status(self):
        return self.__latest_status
    
    def get_latest_status_update_time(self):
        return self.__latest_status_update_time
    
    # getters - extra -- based on current user
    def get_current_user_solution_vote_type(self):
        return self.__current_user_solution_vote_type
    
    def get_current_user_support_vote_type(self):
        return self.__current_user_support_voted
