from models.dao.support_vote_dao import SupportVoteDao

from models.entities.support_vote import SupportVote
from models.entities.issue_report import IssueReport

from session_controller import SessionController
from authorization_controller import AuthorizationController

class SupportVoteController:
    def support_vote_toggle(issue_report : IssueReport) -> IssueReport:
        """
        Mengatur proses pemberian ataupun pembatalan support vote

        TODO:
        1. Validasi laporannya masih buka atau engga pake "is_closed" yang ada di issue_report
        2. Validasi role yang boleh pakai (pakai AuthorizationController), hanya citizen
        3. Cek attribut "current_user_support_vote"
            0 -> lagi ga vote sehingga pakai "create" dari support_vote_dao
            1 -> lagi vote sehingga pakai "delete" support_vote_dao
        4. Ambil current user dari session (pakai SessionController)
        5. proses ke database sesuai dengan poin 2
        6. update issue_report yang jadi parameter fungsi ini
            support_vote_count ditambah ataupun dikurangin 1
            current_user_support_vote disesuaikan dengan poin 2 state akhirnya gimana
        7. return kembali issue_report ke pemanggil

        NOTES:
        Penghapusan ketika citizen membatalkan vote akan dilakukan
        secara hard delete yang di mana berarti di database tabel
        support_votes hanya berisi vote yang terjadi

        Button hanya 1, jadi kalau fungsi ini dipanggil artinya akan ada perubahan
        baik dari 0 menjadi 1 ataupun 1 menjadi 0 di bagian current_user_support_vote
        """