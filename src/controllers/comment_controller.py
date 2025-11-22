from exceptions.app_exceptions import *

from .issue_report_controller import IssueReport
from models.dao.comment_dao import CommentDao
from models.entities.comment import Comment
from datetime import datetime
from controllers.authorization_controller import AuthorizationController
from controllers.session_controller import SessionController

class CommentController:
    def create_comment(issue_report : IssueReport, content : str) -> Comment:
        # Memproses pembuatan comment

        AuthorizationController.require_role("citizen")
        if issue_report.is_closed():
            raise BusinessLogicError("Laporan masalah telah ditutup, tidak dapat menambahkan komentar")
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
        CommentDao().create(new_comment)
        return new_comment
        

    def delete_comment(issue_report : IssueReport, comment : Comment):
        # Memproses penghapusan comment
        AuthorizationController.require_role("citizen")
        if issue_report.is_closed():
            raise BusinessLogicError("Laporan masalah telah ditutup, tidak dapat menambahkan komentar")
        user = SessionController.get_user()
        if comment.get_user_id() != user.get_id():
            raise BusinessLogicError("Bukan comment user terkait")
        CommentDao().delete(comment.get_id(), user.get_id())

    def get_all_comment_by_issue_report_id(issue_report_id : int) -> list[Comment]:
        # Mengambil semua comments yang ada di suatu issue report
        return CommentDao().get_all_comment_by_issue_report_id(issue_report_id)
        
    def get_all_comment_by_current_user() -> list[Comment]:
        # Mengambil semua comments yang pernah diunggah oleh user tertentu
        AuthorizationController.require_role("citizen")
        user = SessionController.get_user()
        return CommentDao().get_all_comment_by_current_user(user.get_id())
    
    def get_comment_by_id(comment_id : int) -> Comment:
        return CommentDao().get_comment_by_id(comment_id)