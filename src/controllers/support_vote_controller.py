from models.dao.support_vote_dao import SupportVoteDao
from models.entities.support_vote import SupportVote
from models.entities.issue_report import IssueReport
from session_controller import SessionController
from authorization_controller import AuthorizationController

class SupportVoteController:
    def create_support_vote(issue_report : IssueReport):
        """
        Memberikan support vote

        TODO:
        1. Validasi role yang boleh pakai ini (pakai authorization controller)
        2. Ambil current user dari session
        3. Buat object supportvote, set current_user_id sama issue_report_id
        4. create di database
        """
    def delete_support_vote (issue_report_id : IssueReport):
        """
        Menghapus support vote

        TODO:
        1. Cek dia udah pernah vote atau engga
        2. validasi role yang boleh pakai ini
        3. Ambil current user dari session
        4. delete di database parameternya ambil user id dari poin 2 dan issue_report_id
        """