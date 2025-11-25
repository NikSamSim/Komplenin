from exceptions.app_exceptions import *
from models.dao.support_vote_dao import SupportVoteDao

from models.entities.support_vote import SupportVote
from models.entities.issue_report import IssueReport

from controllers.session_controller import SessionController
from controllers.authorization_controller import AuthorizationController

class SupportVoteController:
    def support_vote_toggle(issue_report : IssueReport) -> IssueReport:
        AuthorizationController.require_role("citizen") # bisa raise authorization error

        # Mengatur proses pemberian ataupun pembatalan support vote
        if issue_report.is_closed():
            raise BusinessLogicError("Issue report telah ditutup")
        
        current_user = SessionController.get_user()

        dao = SupportVoteDao()
        if issue_report.get_current_user_support_vote_type() == 1:
            dao.delete(current_user.get_id(), issue_report.get_id())
            issue_report.set_current_user_support_voted(0)
            issue_report.set_support_vote_count(issue_report.get_support_vote_count() - 1)
        else:
            support_vote_dictionary = {
                "user_id" : current_user.get_id(),
                "issue_report_id" : issue_report.get_id()
            }
            dao.create(SupportVote(support_vote_dictionary))
            issue_report.set_current_user_support_voted(1)
            issue_report.set_support_vote_count(issue_report.get_support_vote_count() + 1)
        return issue_report