from models.dao.support_vote_dao import SupportVoteDao
from models.entities.support_vote import SupportVote
from models.entities.issue_report import IssueReport
from session_controller import SessionController
from authorization_controller import AuthorizationController

class SolutionVoteController:
    def create_solution_vote(issue_report : IssueReport):
        """
        Memberikan solution vote

        TODO:
        1. Validasi role yang boleh pakai ini (pakai authorization controller)
        2. Ambil current user dari session
        3. Buat object supportvote, set current_user_id sama issue_report_id
        4. create di database
        """
    def update_solution_vote(issue_report : IssueReport):
        """
        Mengupdate solution vote

        TODO:
        1. validasi role yang mau ngelakuin ini
        2. cek vote solusi saat ini
        3. ambil current user dari session
        4. ubah votenya
        """
    def delete_solution_vote (issue_report_id : IssueReport):
        """
        Menghapus solution vote

        TODO:
        1. validasi role yang boleh pakai ini
        2. Cek dia udh pernah vote atau engga
        3. Ambil current user dari session
        4. delete di database parameternya ambil user id dari poin 2 dan issue_report_id
        """