from exceptions.app_exceptions import *

from models.dao.issue_report_dao import IssueReportDao
from models.entities.issue_report import IssueReport
from session_controller import SessionController
import uuid


class IssueReportController:

    def issue_report_category_options():
        """
        Mengembalikan pilihan category yang dapat dipilih oleh user
        TODO:
        1. return ini
        return ['fasilitas umum', 'lingkungan', 'lalu lintas',
                'transportasi', 'administrasi', 'lainnya']
        """

    def create_issue_report(title : str, category : str, description : str, location : str, selected_file):
        """
        Memproses pembuatan issue report
        TODO:
        1. Validasi role yang boleh pakai ini (pakai authorization controller)
        2. validasi title, category, description, location
        3. validasi selected_file pakai fungsi validate_issue_report_image
        ----- ketika validasinya aman semua
        4. pakai session untuk dapat current_user
        5. siapin datetime (dipakai untuk penamaan file maupun perlu ketika create di database)
        6. siapin path image dan simpan image
            tempat penyimpanan   : database/images/issue_reports
            format               : <uuid>_<upload_time>.jpg
            contoh waktu seeding : image_filename = f"{uuid.uuid4()}_{upload_time.strftime("%Y%m%d_%H%M%S")}.jpg"
        7. create issue report di database
        8. panggil juga create_initial_status di issue_report_status_controller
        
        """

    def __validate_issue_report_image(selected_file):
        """
        Memproses validasi issue_report_image

        TODO:
        1. validasi ekstensi file
        2. validasi ukuran file
        """

    def update_issue_report(issue_report_id : int, **new_value):
        """
        Mengubah sejumlah detail dari laporan

        TODO:
        1. pakai session ambil current_user
        2. cek apakah user_id issue_report = current_user
        3. Validasi apakah status saat ini masih ngizinin ubah issue report atau engga (cuma bisa kalo status = 'diterima')
        4. cek bagian mana aja yang berubah
        5. update database

        NOTES:
        hati-hati kalo imagenya berubah, perlu divalidasi juga :)
        """
    
    def delete_issue_report(issue_report_id : int):
        """
        Menghapus laporan

        TODO:
        1. pakai session ambil current_user
        2. cek apakah user_id issue_report = current_user
        3. Validasi apakah status saat ini masih ngizinin delete issue report atau engga 
        4. delete di database
        """

    def get_issue_report_detail(issue_report_id : int) -> IssueReport:
        """
        Mengambil detail issue_report

        TODO:
        1. ambil current_user pakai session
        2. cari di database dengan parameter issue_report_id dan juga id dari current_user
        """
    
    def get_all_issue_reports() -> list[IssueReport]:
        """
        Mengambil semua issue report
        TODO:
        1. ambil current user pakai session
        2. cari di database dengan parameter current_user id
        """

    def get_all_uploaded_issue_reports_by_current_user() -> list[IssueReport]:
        """
        Mengambil semua issue report yang pernah di-upload user bersangkutan
        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. cari di database dengan parameter current_user id
        """

    def get_all_support_voted_issue_reports_by_current_user() -> list[IssueReport]:
        """
        Mengambil semua issue report yang pernah di-support vote user bersangkutan
        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. cari di database dengan parameter current_user id
        """

    def get_all_solution_voted_by_current_user() -> list[IssueReport]:
        """
        Mengambil semua issue report yang pernah di-solution vote user bersangkutan
        TODO:
        1. validasi role yang boleh pakai ini
        2. Ngambil current user dari session
        3. cari di database dengan parameter current_user id
        """