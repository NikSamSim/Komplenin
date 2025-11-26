from datetime import datetime
from .base_entity import BaseEntity
class IssueReportStatus(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record)
        self.__id = record.get("id")
        self.__issue_report_id = record.get("issue_report_id")
        update_time_value = record.get("update_time")
        if isinstance(update_time_value, datetime):
            self.__update_time = update_time_value
        elif update_time_value:
            self.__update_time = datetime.fromisoformat(update_time_value)
        else:
            self.__update_time = datetime.now()
        self.__status = record.get("status")

    def validate(self):
        if not self.__issue_report_id:
            raise ValueError("Issue report id is required")
        
        if not self.__update_time:
            raise ValueError("Update time is required")
        
        if not self.__status or self.__status not in ['diterima', 'sedang diverifikasi',
                                'terverifikasi tidak Valid', 'diteruskan ke dinas terkait',
                                'dalam pengerjaan', 'solusi telah diimplementasikan', 'laporan berakhir tidak memuaskan',
                                'laporan berakhir memuaskan', 'laporan ditutup otomatis']:
            raise ValueError("Status is not valid")
        
        if isinstance(self.__update_time, datetime):
            self.__update_time = self.__update_time.isoformat()
    
    def to_record(self):
        return {
            "issue_report_id" : self.__issue_report_id,
            "update_time" : self.__update_time,
            "status" : self.__status,
        }
    
    # Getter
    def get_id(self):
        return self.__id
    
    def get_issue_report_id(self):
        return self.__issue_report_id
    
    def get_update_time(self):
        return self.__update_time
    
    def get_status(self):
        return self.__status
    
    # Setter
    def set_issue_report_id(self, issue_report_id: int):
        self.__issue_report_id = issue_report_id

    def set_update_time(self, update_time):
        if isinstance(update_time, datetime):
            update_time = update_time.isoformat()
        self.__update_time = update_time

    def set_status(self, status: str):
        valid_status = [
            'diterima', 'sedang diverifikasi',
            'terverifikasi tidak Valid', 'diteruskan ke dinas terkait',
            'dalam pengerjaan', 'solusi telah diimplementasikan',
            'laporan berakhir tidak memuaskan',
            'laporan berakhir memuaskan',
            'laporan ditutup otomatis'
        ]

        if status not in valid_status:
            raise ValueError("Status is not valid")

        self.__status = status