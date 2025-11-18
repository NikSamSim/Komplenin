from models.dao.solution_vote_dao import SolutionVoteDao
from models.entities.solution_vote import SolutionVote
from models.entities.issue_report import IssueReport

from session_controller import SessionController
from authorization_controller import AuthorizationController

class SolutionVoteController:
    def solution_vote_toggle(issue_report : IssueReport, clicked_vote_type : int) -> IssueReport:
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