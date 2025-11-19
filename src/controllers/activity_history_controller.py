# Entities
from models.entities.issue_report import IssueReport
from models.entities.comment import Comment
# Other controllers
from comment_controller import CommentController
from issue_report_controller import IssueReportController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

class ActivityHistoryController():

    def activity_history_by_uploaded_issue_reports_by_current_user() -> list[IssueReport]:
        return IssueReportController.get_all_uploaded_issue_reports_by_current_user()
    
    def activity_history_by_commented_issue_reports_by_current_user() -> list[Comment]:
        return CommentController.get_all_comment_by_current_user()

    def activity_history_by_support_voted_issue_reports_by_current_user() -> list[IssueReport]:
        return IssueReportController.get_all_support_voted_issue_reports_by_current_user()

    def activity_history_by_solution_voted_by_current_user() -> list[IssueReport]:
        return IssueReportController.get_all_solution_voted_by_current_user()
    
    def toggle_support_vote(issue_report : IssueReport) -> IssueReport:
        return SupportVoteController.support_vote_toggle(issue_report)

    def up_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        return SolutionVoteController.solution_vote_toggle(issue_report, 1) # 1 artinya upvote

    def down_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        return SolutionVoteController.solution_vote_toggle(issue_report, -1) # -1 artinya downvote
    
    def remove_comment(comment : Comment):
        issue_report = IssueReportController.get_issue_report_detail(comment.get_issue_report_id())
        return CommentController.delete_comment(issue_report, comment)

    def remove_issue_report(issue_report : IssueReport):
        return IssueReportController.delete_issue_report(issue_report.get_id())