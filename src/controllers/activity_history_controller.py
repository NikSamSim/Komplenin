from exceptions.app_exceptions import *

# Entities
from models.entities.issue_report import IssueReport
from models.entities.comment import Comment
# Other controllers
from controllers.comment_controller import CommentController
from controllers.issue_report_controller import IssueReportController
from controllers.support_vote_controller import SupportVoteController
from controllers.solution_vote_controller import SolutionVoteController

class ActivityHistoryController():

    def activity_history_by_uploaded_issue_reports_by_current_user() -> dict:
        try:
            issue_reports = IssueReportController.get_all_uploaded_issue_reports_by_current_user()
            return {"ok" : True, "status": 200, "issue_reports" : [issue_report.to_api_dict() for issue_report in issue_reports]}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}

    
    def activity_history_by_commented_issue_reports_by_current_user() -> dict:
        try:
            comments = CommentController.get_all_comment_by_current_user()
            return {"ok" : True, "status" : 200, "comments" : [comment.to_api_dict() for comment in comments]}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
        
    def activity_history_by_support_voted_issue_reports_by_current_user() -> dict:
        try:
            issue_reports = IssueReportController.get_all_support_voted_issue_reports_by_current_user()
            return {"ok" : True, "status" : 200, "issue_reports" : [issue_report.to_api_dict() for issue_report in issue_reports]}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
        
    def activity_history_by_solution_voted_by_current_user() -> dict:
        try:
            issue_reports = IssueReportController.get_all_solution_voted_by_current_user()
            return {"ok" : True, "status" : 200, "issue_reports" : [issue_report.to_api_dict() for issue_report in issue_reports]}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
    
    def toggle_support_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button support vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SupportVoteController.support_vote_toggle(current_issue_report).to_api_dict()}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
    def up_vote_solution_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button up vote solution vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SolutionVoteController.solution_vote_toggle(current_issue_report, 1).to_api_dict()}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}

    def down_vote_solution_vote(issue_report_id : int) -> dict:
        # Memproses perubahan setelah button up vote solution vote ditekan
        try:
            current_issue_report = IssueReportController.get_issue_report_detail(issue_report_id)
            return {"ok" : True, "status" : 200, "issue_report" : SolutionVoteController.solution_vote_toggle(current_issue_report, -1).to_api_dict()}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
    
    def remove_comment(comment_id : int) -> dict:
        try:
            comment = CommentController.get_comment_by_id(comment_id)
            issue_report = IssueReportController.get_issue_report_detail(comment.get_issue_report_id())
            CommentController.delete_comment(issue_report, comment)
            return {"ok" : True, "status" : 200, "message" : "Komentar berhasil dihapus!"}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}

    def remove_issue_report(issue_report_id : int) -> dict:
        # Menghapus Issue Report
        try:
            IssueReportController.delete_issue_report(issue_report_id)
            return {"ok" : True, "status" : 200, "message" : "Laporan masalah berhasil dihapus!"}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
        
    def edit_issue_report(issue_report_id : int, **new_value):
        try:
            issue_report = IssueReportController.update_issue_report(issue_report, new_value)
            return {"ok": True, "status": 200, "issue_report" : issue_report.to_api_dict(),"message": "Laporan berhasil diperbarui"}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except BusinessLogicError as e:
            return {"ok": False, "status": 422, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}