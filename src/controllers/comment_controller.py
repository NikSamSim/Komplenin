from .issue_report_controller import IssueReport
from models.dao.comment_dao import CommentDao
from models.entities.comment import Comment
from .session_controller import SessionController

class CommentController:
    def create_comment(issue_report : IssueReport, content : str):
        """
        Memproses pembuatan comment

        TODO:
        1. Validasi yang mo make ini punya akses atau engga
        2. validasi content comment
        3. cari user yang mau ngelakuin dari session
        4. siapin waktu pake datetime
        5. update ke database
        """
    def delete_comment(comment : Comment):
        """
        Memproses penghapusan comment
        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. cek apakah punya current user atau bukan
        4. delete di database parameternya ambil user id dari poin 2 dan comment id
        """
    
    def get_all_comment_by_issue_report_id(issue_report_id : int):
        """
        Mengambil semua comments yang ada di suatu issue report

        TODO:
        1.Langsung ambil aja dari database parameter issue_report_id
        """
        
    def get_all_comment_by_current_user():
        """
        Mengambil semua comments yang pernah diunggah oleh user tertentu

        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. langsung ambil aja dari database parameter current_user_id dari poin 2
        """
        