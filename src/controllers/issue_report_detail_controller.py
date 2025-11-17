from comment_controller import CommentController
from issue_report_controller import IssueReportController
from issue_report_status_controller import IssueReportStatusController
from support_vote_controller import SupportVoteController
from solution_vote_controller import SolutionVoteController

def IssueReportDetailController():
    # pertanyaan : bakal make id atau commentnya?
    # load pilihan status
    def get_detail_and_comments():
        """
        Mengambil detail suatu issue report dan juga comment yang berkaitan
        dan juga opsi status buat yg pemerintah

        TODO:
        1. panggil dari issue report controller bagian detail
        2. panggil dari comment controller bagian get all comment by issue report id
        3. validasi apakah government atau bukan, kalo iya, tampilin pilihan status

        'diterima', 'sedang diverifikasi',
        'terverifikasi tidak Valid', 'diteruskan ke dinas terkait',
        'dalam pengerjaan', 'solusi telah diimplementasikan', 'laporan berakhir tidak memuaskan',
        'laporan berakhir memuaskan', 'laporan ditutup otomatis'
        """
    
    def submit_comment():
        """
        Menambahkan comment

        TODO:
        1. panggil dari commennt controller
        """
    
    def delete_comment():
        """
        Menghapus comment
        TODO:
        1. panggil dari comment controller
        """
    
    def change_issue_report_status():
        """
        Mengubah status
        TODO:
        1. panggil dari issue report status controller
        """