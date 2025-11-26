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
        
        # --- PERBAIKAN 1: Logika upload_time ---
        upload_time_value = record.get("upload_time")
        if isinstance(upload_time_value, datetime):
            self.__upload_time = upload_time_value
        elif upload_time_value:
            self.__upload_time = datetime.fromisoformat(upload_time_value)
        else:
            self.__upload_time = datetime.now()
        # ----------------------------------------

        self.__image_path = record.get("image_path")

        # Extra -- detail
        self.__issue_reporter_name = record.get("issue_reporter_name")
        self.__comment_count = record.get("comment_count")
        self.__support_vote_count = record.get("support_vote_count")
        self.__solution_up_vote_count = record.get("solution_up_vote_count")
        self.__solution_down_vote_count = record.get("solution_down_vote_count")
        self.__latest_status = record.get("latest_status")
        
        # --- PERBAIKAN 2: Logika latest_status_update_time ---
        status_time_value = record.get("latest_status_update_time")
        if isinstance(status_time_value, datetime):
            self.__latest_status_update_time = status_time_value
        elif status_time_value:
            self.__latest_status_update_time = datetime.fromisoformat(status_time_value)
        else:
            self.__latest_status_update_time = None
        # -----------------------------------------------------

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

        # upload_time sudah dijamin ada oleh __init__
        
        if self.__image_path is None:
            raise ValueError("image cannot be empty")

        # Pastikan format string untuk penyimpanan DB (jika diperlukan validasi manual sebelum DAO)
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

        if isinstance(self.__upload_time, datetime):
            self.__upload_time = self.__upload_time.isoformat()

    # converting into dictionary
    def to_record(self) -> dict:
        return {
            "id": self.__id, # Sertakan ID untuk update query
            "user_id" : self.__user_id,
            "title" : self.__title,
            "description" : self.__description,
            "category" : self.__category,
            "location" : self.__location,
            "upload_time" : self.__upload_time,
            "image_path" : self.__image_path
        }
    
    def to_api_dict(self):
        # --- PERBAIKAN 3: Handle None pada latest_status_update_time ---
        latest_status_time_str = None
        if self.__latest_status_update_time:
            latest_status_time_str = self.__latest_status_update_time.isoformat()
            
        # upload_time dijamin ada (karena default datetime.now di init) tapi check untuk aman
        upload_time_str = self.__upload_time.isoformat() if isinstance(self.__upload_time, datetime) else self.__upload_time

        return {
            "id": self.__id,
            "user_id": self.__user_id,
            "title": self.__title,
            "description": self.__description,
            "category": self.__category,
            "location": self.__location,
            "upload_time": upload_time_str,
            "image_path": self.__image_path,

            "issue_reporter_name": self.__issue_reporter_name,
            "comment_count": self.__comment_count,
            "support_vote_count": self.__support_vote_count,
            "solution_up_vote_count": self.__solution_up_vote_count,
            "solution_down_vote_count": self.__solution_down_vote_count,
            "latest_status": self.__latest_status,
            "latest_status_update_time": latest_status_time_str, # Sudah aman dari error None
            "current_user_solution_vote_type": self.__current_user_solution_vote_type,
            "current_user_support_voted": self.__current_user_support_voted,
        }
    
    # check if is it still allowed to edit or delete by citizen
    def is_updateable_or_deletable_by_citizen(self):
        # Handle jika status belum ada
        if not self.__latest_status:
            return True 
        return self.__latest_status.lower() == "diterima"
    
    def is_solution_vote_open(self):
        if not self.__latest_status:
            return False
        return self.__latest_status.lower() == "solusi telah diimplementasikan"

    # end of issue report cycle (end if it has particular status)
    def is_closed(self):
        if not self.__latest_status:
            return False
        return self.__latest_status.lower() in ['terverifikasi tidak valid', 'laporan berakhir tidak memuaskan',
                'laporan berakhir memuaskan', 'laporan ditutup otomatis']
    
    # check if status is updateable by government
    def is_updateable_by_government(self):
        if not self.__latest_status:
            return True
        return self.__latest_status.lower() in ['diterima', 'sedang diverifikasi',
        'diteruskan ke dinas terkait', 'dalam pengerjaan', ]
    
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
    
    # setters
    def set_id(self, new_id: int):
        self.__id = new_id

    def set_user_id(self, user_id: int):
        self.__user_id = user_id

    def set_title(self, title: str):
        self.__title = title

    def set_description(self, description: str):
        self.__description = description

    def set_category(self, category: str):
        self.__category = category

    def set_location(self, location: str):
        self.__location = location

    def set_upload_time(self, upload_time):
        if isinstance(upload_time, datetime):
            upload_time = upload_time.isoformat()
        self.__upload_time = upload_time

    def set_image_path(self, image_path: str):
        self.__image_path = image_path

    # setters - extra detail
    def set_issue_reporter_name(self, name: str):
        self.__issue_reporter_name = name

    def set_comment_count(self, count: int):
        self.__comment_count = count

    def set_support_vote_count(self, count: int):
        self.__support_vote_count = count

    def set_solution_up_vote_count(self, count: int):
        self.__solution_up_vote_count = count

    def set_solution_down_vote_count(self, count: int):
        self.__solution_down_vote_count = count

    def set_latest_status(self, status: str):
        self.__latest_status = status

    def set_latest_status_update_time(self, t):
        if isinstance(t, datetime):
            t = t.isoformat()
        self.__latest_status_update_time = t

    # setters - based on current user
    def set_current_user_solution_vote_type(self, t):
        self.__current_user_solution_vote_type = t

    def set_current_user_support_voted(self, v):
        self.__current_user_support_voted = v