from datetime import datetime
from .base_entity import BaseEntity
class IssueReportStatus(BaseEntity):
    def __init__(self, record : dict):
        record = dict(record) # Prevent possible empty value
        self.__id = record.get("id")
        self.__issue_report_id = record.get("issue_report_id")
        self.__update_time = datetime.fromisoformat(record.get("update_time"))
        self.__status = record.get("status")
        self.__note = record.get("note")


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
            self.__update_time = self.__upload_time.isoformat()
    
    def to_record(self):
        return {
            "issue_report_id" : self.__issue_report_id,
            "update_time" : self.__update_time,
            "status" : self.__status,
            "note" : self.__note
        }
    
    # Getter
    def get_id(self):
        return self.__id
    
    def get_issue_report_id(self):
        return self.__issue_report_id
    
    def get_update_time(self):
        return self.__update_time
    
    def status(self):
        return self.__status
    
    def status(self):
        return self.__note
        