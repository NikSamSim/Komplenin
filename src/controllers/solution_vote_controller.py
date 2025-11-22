from exceptions.app_exceptions import *

from models.dao.solution_vote_dao import SolutionVoteDao
from models.entities.solution_vote import SolutionVote
from models.entities.issue_report import IssueReport

from controllers.session_controller import SessionController
from controllers.authorization_controller import AuthorizationController

class SolutionVoteController:
    def solution_vote_toggle(issue_report : IssueReport, clicked_vote_type : int) -> IssueReport:
        # Mengatur proses pemberian ataupun pembatalan solution vote
        AuthorizationController.require_role("citizen") # bisa raise authorization error

        if not issue_report.is_solution_vote_open():
            raise BusinessLogicError("Vote solusi belum dibuka")

        if issue_report.is_closed():
            raise BusinessLogicError("Issue report telah ditutup")
        
        current_user = SessionController.get_user()

        previous_vote = issue_report.get_current_user_solution_vote_type()

        solution_vote_dictionary = {
            "user_id" : current_user.get_id(),
            "issue_report_id" : issue_report.get_id(),
            "vote_type" : clicked_vote_type
        }

        if previous_vote == clicked_vote_type:
            # kalo sama lgsg delte
            SolutionVoteDao.delete(current_user.get_id(), issue_report.get_id())
            issue_report.set_current_user_solution_vote_type(0) # delete
            if clicked_vote_type == 1:
                issue_report.set_solution_up_vote_count(issue_report.get_solution_up_vote_count() - 1)
            else:
                issue_report.set_solution_down_vote_count(issue_report.get_solution_down_vote_count() - 1)

        elif previous_vote in (1, -1):
            SolutionVoteDao.update(SolutionVote(solution_vote_dictionary))
            issue_report.set_current_user_solution_vote_type(clicked_vote_type)
            if clicked_vote_type == 1:
                issue_report.set_solution_up_vote_count(issue_report.get_solution_up_vote_count() + 1)
                issue_report.set_solution_down_vote_count(issue_report.get_solution_down_vote_count() - 1)
            else:
                issue_report.set_solution_up_vote_count(issue_report.get_solution_up_vote_count() - 1)
                issue_report.set_solution_down_vote_count(issue_report.get_solution_down_vote_count() + 1)
        else: # belum pernah vote
            SolutionVoteDao.create(SolutionVote(solution_vote_dictionary))
            issue_report.set_current_user_solution_vote_type(clicked_vote_type)
            if clicked_vote_type == 1:
                issue_report.set_solution_up_vote_count(issue_report.get_solution_up_vote_count() + 1)
            else:
                issue_report.set_solution_down_vote_count(issue_report.get_solution_down_vote_count() + 1)

        return issue_report