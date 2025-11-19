from .issue_report_controller import IssueReport
from models.dao.comment_dao import CommentDao
from models.entities.comment import Comment
from datetime import datetime
from .authorization_controller import AuthorizationController
from .session_controller import SessionController

class CommentController:
    def create_comment(issue_report : IssueReport, content : str) -> Comment:
        """
        Memproses pembuatan comment

        TODO:
        1. Validasi role yang boleh pakai (hanya citizen), bisa pakai AuthorizationController
        2. Validasi laporannya masih buka atau engga pake "is_closed" yang ada di issue_report
        3. validasi content comment
        4. Ambil current_user dari comment
        5. siapin waktu pake datetime
        6. siapin object comment
        7. update ke database
        8. return comment yang telah dibuat agar nanti bisa langsung di-append tanpa perlu query ulang
        """
        AuthorizationController.require_role("citizen")
        if issue_report.is_closed():
            raise ValueError("Issue report telah ditutup, tidak dapat menambahkan komen lain")
        if not content:
            raise ValueError("Content comment tidak valid")
        user = SessionController.get_user()
        
        new_comment_dictionary = {
            "user_id" : user.get_id(),
            "issue_report_id" : issue_report.get_id(),
            "upload_time" : datetime.now(),
            "content" : content
        }

        new_comment = Comment(new_comment_dictionary)
        CommentDao.create(new_comment)
        return new_comment
        

    def delete_comment(issue_report : IssueReport, comment : Comment):
        """
        Memproses penghapusan comment
        TODO:
        1. Validasi laporannya masih buka atau engga pake "is_closed" yang ada di issue_report
        2. validasi role yang boleh pakai ini
        3. Ngambil current user dari session
        4. cek apakah punya current user atau bukan
        5. delete di database parameternya ambil user id dari poin 2 dan comment id
        """
        AuthorizationController.require_role("citizen")
        if issue_report.is_closed():
            raise ValueError("Issue report telah ditutup, tidak dapat menambahkan komen lain")
        user = SessionController.get_user()
        if comment.get_user_id() != user.get_id():
            raise ValueError("Bukan comment user terkait")
        CommentDao.delete(comment.get_id(), user.get_id())

    def get_all_comment_by_issue_report_id(issue_report_id : int) -> list[Comment]:
        """
        Mengambil semua comments yang ada di suatu issue report

        TODO:
        1.Langsung ambil aja dari database parameter issue_report_id
        """
        return CommentDao.get_all_comment_by_issue_report_id(issue_report_id)
        
    def get_all_comment_by_current_user() -> list[Comment]:
        """
        Mengambil semua comments yang pernah diunggah oleh user tertentu

        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. langsung ambil aja dari database parameter current_user_id dari poin 2
        """
        AuthorizationController.require_role("citizen")
        user = SessionController.get_user()
        return CommentDao.get_all_comment_by_current_user(user.get_id())
        