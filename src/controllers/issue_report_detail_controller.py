# Entities
from models.entities.issue_report import IssueReport
from models.entities.comment import Comment
# Other controllers
from comment_controller import CommentController
from issue_report_controller import IssueReportController
from issue_report_status_controller import IssueReportStatusController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

def IssueReportDetailController():

    def government_update_status_options():
        """
        Mengembalikan pilihan update status oleh pemerintah

        TODO:
        return ['sedang diverifikasi', 'terverifikasi tidak valid', 'diteruskan ke dinas terkait',
                'dalam pengerjaan', 'solusi telah diimplementasikan']
        """
    
    def get_issue_report_detail(issue_report_id :int) -> IssueReport:
        """
        Mengambil detail suatu issue report secara lengkap

        TODO:
        1. panggil dari issue report controller bagian detail
        """
    
    def get_comments(issue_report_id : int) -> list[Comment]:
        """
        Mengambil semua comment dari suatu issue_report

        TODO:
        1. panggil dari comment_controller get_allcomment_by_issue_report_id
        """
    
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

    def change_issue_report_status(issue_report : IssueReport):
        """
        Mengubah status
        TODO:
        1. panggil create_issue_report_status
        """