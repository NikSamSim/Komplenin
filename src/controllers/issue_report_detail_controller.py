from exceptions.app_exceptions import *

# Entities
from models.entities.issue_report import IssueReport
from models.entities.comment import Comment
# Other controllers
from comment_controller import CommentController
from issue_report_controller import IssueReportController
from issue_report_status_controller import IssueReportStatusController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

class IssueReportDetailController():

    def government_update_status_options():
        # Mengembalikan pilihan update status oleh pemerintah
        return ['sedang diverifikasi', 'terverifikasi tidak valid', 'diteruskan ke dinas terkait',
                'dalam pengerjaan', 'solusi telah diimplementasikan']
    
    def get_issue_report_detail(issue_report_id :int) -> dict:
        # Mengambil detail suatu issue report secara lengkap
        try:
            issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : issue_report.to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message": str(e)}

    
    def get_comments(issue_report_id : int) -> dict:
        # Mengambil semua comment dari suatu issue_report
        try:
            comments = CommentController.get_all_comment_by_issue_report_id(issue_report_id)
            return {"ok" : True, "status" : 200, "comments" : [comment.to_api_dict() for comment in comments]}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}

    
    def submit_comment(issue_report_id : int, content :str) -> dict:
        # Menambahkan comment
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            new_comment = CommentController.create_comment(current_issue_report, content)
            current_issue_report.set_comment_count(current_issue_report.get_comment_count() + 1)
            return {"ok" : True, "status" : 200, "issue_report" : current_issue_report.to_api_dict(), "new_comment" : new_comment.to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}

    
    def remove_comment(comment : Comment) -> dict:
        # Menghapus comment
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(comment.get_issue_report_id())
            CommentController.delete_comment(current_issue_report)
            current_issue_report.set_comment_count(current_issue_report.get_comment_count() - 1)
            return {"ok" : True, "status" : 200, "issue_report" : current_issue_report.to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}
    
    def toggle_support_vote(issue_report_id) -> dict:
        # Memproses perubahan setelah button support vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SupportVoteController.support_vote_toggle(current_issue_report).to_api_dict()}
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

    def change_issue_report_status(issue_report_id, status : str) -> dict:
        # Mengubah status
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : IssueReportStatusController.create_issue_report_status(current_issue_report, status).to_api_dict()}
        except Exception as e:
            return {"ok" : False, "message" : str(e)}


