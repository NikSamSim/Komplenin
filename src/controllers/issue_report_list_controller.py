from exceptions.app_exceptions import *

# Entities
from models.entities.issue_report import IssueReport
# Other controllers
from issue_report_controller import IssueReportController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

class IssueReportListController():

    def get_all_issue_reports() -> dict:
        # Mengambil semua issue report
        try:
            issue_reports = IssueReportController.get_all_issue_reports()
            return {"ok" : True, "status" : 200, "issue_reports" : [issue_report.to_api_dict() for issue_report in issue_reports]}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}
    
    def toggle_support_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button support vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status": 200, "issue_report" : SupportVoteController.support_vote_toggle(current_issue_report).to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}
    
    def up_vote_solution_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button up vote solution vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SolutionVoteController.solution_vote_toggle(current_issue_report, 1).to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}

    def down_vote_solution_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button up vote solution vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SolutionVoteController.solution_vote_toggle(current_issue_report, -1).to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}

    
    def remove_issue_report(issue_report_id : int):
        # Menghapus Issue Report
        try:
            IssueReportController.delete_issue_report(issue_report_id)
            return {"ok" : True, "status" : 200, "message" : "Laporan masalah berhasil dihapus!"}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}