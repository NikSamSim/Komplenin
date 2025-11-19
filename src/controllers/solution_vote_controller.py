from models.dao.solution_vote_dao import SolutionVoteDao
from models.entities.solution_vote import SolutionVote
from models.entities.issue_report import IssueReport

from session_controller import SessionController
from authorization_controller import AuthorizationController

class SolutionVoteController:
    def solution_vote_toggle(issue_report : IssueReport, clicked_vote_type : int) -> IssueReport:
        if not issue_report.is_solution_vote_open():
            raise ValueError("Vote solusi belum dibuka")
        
        AuthorizationController.require_role("citizen")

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

        """
        Mengatur proses pemberian ataupun pembatalan solution vote

        TODO:
        1. Validasi laporannya udah open buat di-vote atau engga, pake yang ada di issue_report
        2. Validasi role yang boleh pakai (pakai AuthorizationController), hanya citizen
        3. Cek attribut
            "current_user_solution_vote_type"
                1 -> lagi vote "up_vote"
                -1 -> lagi vote "down_vote"
                selain itu, artinya lagi tidak ngevote keduanya

            Di lain sisi, berdasarkan button yang ditekan pengguna
            clicked_vote_type 1 -> up_vote
            clicked_vote_type -1 -> down_vote

            Notes : berbeda dengan support_vote yang button-nya cuma 1, karena ini ada
            2 button, jangan lupa bandingkan antara kondisi terakhir sebelum pengguna click salah
            satu button (up vote maupun down vote) dan button yang di click
        4. Ambil current user dari session (pakai SessionController)
        5. proses ke database sesuai dengan poin 2
        6. update issue_report yang jadi parameter fungsi ini
            solution_up_vote_count
            solution_down_vote_count
            current_user_solution_vote_type
            perlu disesuaikan dengan kondisi terakhir
        7. return kembali issue_report ke pemanggil

        NOTES:
        Di database, vote_type = 1 merepresentasikan user up vote solution,
        sedangkan vote_type = -1 merepresentasikan user down vote solution.
        """