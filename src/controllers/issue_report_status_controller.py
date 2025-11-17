from models.dao.issue_report_status_dao import IssueReportStatusDao
from models.entities.issue_report_status import IssueReportStatus
from models.entities.issue_report import IssueReport

class IssueReportStatusController():
    def create_issue_report_status(issue_report : IssueReport, status : str, note : str):
        """
        Membuat create issue_report_status
        TODO:

        1. validasi role yang boleh pake ini (cuma pemerintah)
        2. validasi status apakah yang dapat diubah atau engga
        3. buat objek issue report status
        4. create ke database
        """
    