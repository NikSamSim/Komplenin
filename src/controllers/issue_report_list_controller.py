# Entities
from models.entities.issue_report import IssueReport
# Other controllers
from issue_report_controller import IssueReportController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

class IssueReportListController():

    def get_all_issue_reports() -> list[IssueReport]:
        """
        Mengambil semua issue report
        TODO:
        1. panggil get all issue report di bagian issue report controller
        """
        return IssueReportController.get_all_issue_reports()
    
    def toggle_support_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button support vote ditekan

        TODO:
        1. panggil dari support vote controller dan langsung return hasilnya
        """
        return SupportVoteController.support_vote_toggle()
    
    def up_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, 1)

        NOTES:
        1 berarti pengguna menekan up vote
        """
        return SolutionVoteController.solution_vote_toggle(issue_report, 1) # 1 artinya upvote

    def down_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, -1)

        NOTES:
        1 berarti pengguna menekan down vote
        """
        return SolutionVoteController.solution_vote_toggle(issue_report, -1) # -1 artinya downvote

    
    def remove_issue_report(issue_report : IssueReport):
        """
        Menghapus Issue Report

        TODO:
        1. panggil delete issue report di issue_report_controller
        """
        IssueReportController.delete_issue_report(issue_report.get_id())