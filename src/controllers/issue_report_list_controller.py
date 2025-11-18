# Entities
from models.entities.issue_report import IssueReport
from models.entities.comment import Comment
# Other controllers
from comment_controller import CommentController
from issue_report_controller import IssueReportController
from issue_report_status_controller import IssueReportStatusController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

def IssueReportListController():

    def get_all_issue_reports() -> list[IssueReport]:
        """
        Mengambil semua issue report
        TODO:
        1. panggil get all issue report di bagian issue report controller
        """
    
    def toggle_support_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button support vote ditekan

        TODO:
        1. panggil dari support vote controller dan langsung return hasilnya
        """
    
    def up_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, 1)

        NOTES:
        1 berarti pengguna menekan up vote
        """

    def down_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, -1)

        NOTES:
        1 berarti pengguna menekan down vote
        """
    
    def remove_issue_report(issue_report : IssueReport):
        """
        Menghapus Issue Report

        TODO:
        1. panggil delete issue report di issue_report_controller
        """