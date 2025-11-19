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
        """
        Mengembalikan pilihan update status oleh pemerintah

        TODO:
        return ['sedang diverifikasi', 'terverifikasi tidak valid', 'diteruskan ke dinas terkait',
                'dalam pengerjaan', 'solusi telah diimplementasikan']
        """
        return ['sedang diverifikasi', 'terverifikasi tidak valid', 'diteruskan ke dinas terkait',
                'dalam pengerjaan', 'solusi telah diimplementasikan']
    
    def get_issue_report_detail(issue_report_id :int) -> IssueReport:
        """
        Mengambil detail suatu issue report secara lengkap

        TODO:
        1. panggil dari issue report controller bagian detail
        """
        return IssueReportController.get_issue_report_detail()

    
    def get_comments(issue_report_id : int) -> list[Comment]:
        """
        Mengambil semua comment dari suatu issue_report

        TODO:
        1. panggil dari comment_controller get_allcomment_by_issue_report_id
        """
        return CommentController.get_all_comment_by_issue_report_id()
    
    def submit_comment(issue_report : IssueReport, content :str) -> dict:
        """
        Menambahkan comment

        TODO:
        1. panggil dari commennt controller create_comment
        2. perbarui attribut issue report bagian jumlah komen apakah jadi bertambah atau tidak
        3. return {
            issue_report : issue_report
            new_comment : object comment yang udah dibuat
            }

        NOTES:
        fungsi ini mengembalikan comment agar nanti bisa langsung ditambahin
        di view tanpa harus query ulang seluruhnya
        """
        new_comment = CommentController.create_comment(issue_report, content)
        
        issue_report.set_comment_count(issue_report.get_comment_count() + 1)

        return {
            "issue_report" : issue_report,
            "new_comment" : new_comment
        }


    
    def remove_comment(issue_report : IssueReport, comment : Comment) -> dict:
        """
        Menghapus comment
        TODO:
        1. panggil dari comment controller delete_comment
        2. perbarui attribut issue report jumlah komen apakah berhasil delete atau engga
        3. return {
            issue_report setelah upaya hapus comment
            sukses/ga remove comment (boolean)
            }

        NOTES:
        """
    
    def toggle_support_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button support vote ditekan

        TODO:
        1. panggil dari support vote controller dan langsung return hasilnya
        """
        return SupportVoteController.support_vote_toggle(issue_report)
    
    def up_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, 1)

        NOTES:
        1 berarti pengguna menekan up vote
        """
        return SolutionVoteController.solution_vote_toggle(issue_report, 1) # 1 : upvote

    def down_vote_solution_vote(issue_report : IssueReport) -> IssueReport:
        """
        Memproses perubahan setelah button up vote solution vote ditekan

        TODO:
        1. panggil solution vote controller solution_vote_toggle(issue_report, -1)

        NOTES:
        1 berarti pengguna menekan down vote
        """
        return SolutionVoteController.solution_vote_toggle(issue_report, -1) # -1 : downvote
    
    def remove_issue_report(issue_report : IssueReport):
        """
        Menghapus Issue Report

        TODO:
        1. panggil delete issue report di issue_report_controller
        """
        return IssueReportController.delete_issue_report(issue_report.get_id())

    def change_issue_report_status(issue_report : IssueReport, status : str) -> IssueReport:
        """
        Mengubah status
        TODO:
        1. panggil create_issue_report_status
        """
        return IssueReportStatusController.create_issue_report_status(issue_report, status)