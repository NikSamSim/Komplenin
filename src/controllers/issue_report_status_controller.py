from models.dao.issue_report_status_dao import IssueReportStatusDao
from models.entities.issue_report_status import IssueReportStatus
from models.entities.issue_report import IssueReport
from datetime import datetime
from authorization_controller import AuthorizationController

class IssueReportStatusController():
    def create_initial_status(issue_report : IssueReport):
        """
        default ketika issue report pertama kali dibuat
        TODO:
        1. buat object issue report status
        2. create ke database

        NOTES:
        default status : "diterima"
        """
        issue_report_status_dictionary = {
            "issue_report_id" : issue_report.get_id(),
            "update_time" : datetime.now(),
            "status" : "diterima"
        }
        IssueReportStatusDao.create(IssueReportStatus(issue_report_status_dictionary))
        
    def create_issue_report_status(issue_report : IssueReport, status : str) -> IssueReport:
        """
        Membuat create issue_report_status
        TODO:

        1. validasi role yang boleh pake ini (cuma pemerintah)
        2. validasi status apakah yang dapat diubah atau engga
        3. buat objek issue report status
        4. create ke database
        """
        AuthorizationController.require_role("government")
        if not issue_report.is_updateable_by_government():
            raise ValueError("Status sudah tidak dapat diubah oleh pemerintah")
        update_time = datetime.now()
        issue_report_status_dictionary = {
            "issue_report_id" : issue_report.get_id(),
            "update_time" : update_time,
            "status" : status
        }
        IssueReportStatusDao.create(IssueReportStatus(issue_report_status_dictionary))
        issue_report.set_latest_status(status)
        issue_report.set_latest_status_update_time(update_time)
        return issue_report