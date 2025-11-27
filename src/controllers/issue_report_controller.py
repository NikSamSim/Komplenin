from exceptions.app_exceptions import *
from controllers.issue_report_status_controller import IssueReportStatusController
from models.dao.issue_report_dao import IssueReportDao
from models.entities.issue_report import IssueReport
from controllers.session_controller import SessionController
from controllers.authorization_controller import AuthorizationController
import uuid
from PIL import Image
from datetime import datetime
from pathlib import Path
import os

class IssueReportController:

    def issue_report_category_options():
        # Mengembalikan pilihan category yang dapat dipilih oleh user
        return ['fasilitas umum', 'lingkungan', 'lalu lintas',
                'transportasi', 'administrasi', 'lainnya']

    def create_issue_report(title : str, category : str, description : str, location : str, selected_file) -> dict:
        try:
            AuthorizationController.require_role("citizen")
            if not title or not category or not description or not location or not selected_file:
                raise ValueError("Lengkapi seluruh data yang diminta")
            
            user = SessionController.get_user()
            now = datetime.now()

            with Image.open(selected_file) as img:
                img.load()

                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")

                img.thumbnail((1080, 1080), Image.Resampling.LANCZOS)
                current = Path(__file__).resolve()

                src_root = current.parent.parent

                issue_reports_images_dir = src_root / "database" / "images" / "issue_reports"
                if not os.path.exists(issue_reports_images_dir):
                    os.makedirs(issue_reports_images_dir)

                image_filename = f"{uuid.uuid4()}_{now.strftime('%Y%m%d_%H%M%S')}.jpg"
                img_path = issue_reports_images_dir / image_filename

                img.save(img_path, format="JPEG", quality=85, optimize=True)

            issue_report_dictionary = {
                "user_id" : user.get_id(),
                "title" : title,
                "description" : description,
                "category" : category,
                "location" : location,
                "upload_time" : now,
                "image_path" : str(img_path)
            }
            issue_report = IssueReport(issue_report_dictionary)
            # FIX: Menggunakan instance DAO
            issue_report_with_id = IssueReportDao().create(issue_report)
            IssueReportStatusController.create_initial_status(issue_report_with_id)
            return {"ok" : True, "status" : 200, "message" : "Laporan Berhasil Dibuat"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except AuthorizationError as e:
            return {"ok" : False, "status" : 403, "message" : str(e)}
        except BusinessLogicError as e:
            return {"ok" : False, "status" : 422, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
        

    def update_issue_report(issue_report_id : int, **new_value) -> IssueReport:
        # Mengubah issue report
        AuthorizationController.require_role("citizen")
        current_user = SessionController.get_user()
        # FIX: Menggunakan instance DAO
        dao = IssueReportDao()
        issue_report = dao.get_detail(issue_report_id, current_user.get_id())

        if current_user.get_id() != issue_report.get_user_id():
            raise AuthorizationError("Anda tidak memiliki hak mengubah laporan ini")
        
        if not issue_report.is_updateable_or_deletable_by_citizen():
            raise BusinessLogicError("Laporan tidak dapat diedit lagi")
        
        updated_fields = {}
        now = datetime.now()
        for key, value in new_value.items():
            if not value:
                continue
            
            if key == "selected_file":
                with Image.open(value) as img:
                    img.load()
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGB")
                    resized = img.resize((200, 200))
                    issue_reports_images_dir = Path("../database/images/issue_reports/")
                    if not os.path.exists(issue_reports_images_dir):
                        os.makedirs(issue_reports_images_dir)
                    image_filename = f"{uuid.uuid4()}_{now.strftime('%Y%m%d_%H%M%S')}.jpg"
                    img_path = issue_reports_images_dir / image_filename

                    resized.save(img_path, format="JPEG")
                updated_fields["image_path"] = str(img_path)
                continue
            
            getter_name = f"get_{key}"
            if not hasattr(issue_report, getter_name):
                continue

            getter = getattr(issue_report, getter_name)
            current_value = getter()
            if current_value != value:
                updated_fields[key] = value


        if not updated_fields:
            return issue_report

        for key, value in updated_fields.items():
            setter = getattr(issue_report, f"set_{key}")
            setter(value)
        
        dao.update(issue_report)
        return issue_report

    
    def delete_issue_report(issue_report_id : int):
        # Menghapus laporan
        # FIX: Typo Authorization diperbaiki (require_role)
        AuthorizationController.require_role("citizen")
        user = SessionController.get_user()
        dao = IssueReportDao()
        issue_report = dao.get_detail(issue_report_id, user.get_id())
        if user.get_id() != issue_report.get_user_id():
            raise BusinessLogicError("Anda hanya dapat menghapus laporan anda sendiri")
        if not issue_report.is_updateable_or_deletable_by_citizen():
            raise BusinessLogicError("Laporan sudah tidak dapat dihapus lagi")
        dao.delete(issue_report_id, user.get_id())

    def get_issue_report_detail(issue_report_id : int) -> IssueReport:
        # Mengambil detail issue_report
        user = SessionController.get_user()
        dao = IssueReportDao()
        if user is None:
            return dao.get_detail(issue_report_id, -1) # symbolize guest
        return dao.get_detail(issue_report_id, user.get_id())
    
    
    def get_all_issue_reports() -> list[IssueReport]:
        # Mengambil semua issue report
        user = SessionController.get_user()
        dao = IssueReportDao()
        if user is None:
            return dao.get_all(-1) # symbolize guest
        return dao.get_all(user.get_id())

    def get_all_issue_reports_filtered(search: str = None, sort: str = None, category: str = None, status: str = None) -> list[IssueReport]:
        # Mengambil semua issue report dengan opsi filter / sort
        user = SessionController.get_user()
        dao = IssueReportDao()
        uid = -1 if user is None else user.get_id()
        return dao.get_all_with_filters(uid, search=search, sort=sort, category=category, status=status)

    def get_all_uploaded_issue_reports_by_current_user() -> list[IssueReport]:
        # Mengambil semua issue report yang pernah di-upload user bersangkutan
        # FIX: Typo Authorization diperbaiki (require_role)
        AuthorizationController.require_role("citizen")
        # FIX: Instance DAO
        return IssueReportDao().get_all_uploaded_by_current_user(SessionController.get_user().get_id())

    def get_all_support_voted_issue_reports_by_current_user() -> list[IssueReport]:
        # Mengambil semua issue report yang pernah di-support vote user bersangkutan
        # FIX: Typo Authorization diperbaiki (require_role)
        AuthorizationController.require_role("citizen")
        # FIX: Instance DAO
        return IssueReportDao().get_all_support_voted_by_current_user(SessionController.get_user().get_id())

    def get_all_solution_voted_by_current_user() -> list[IssueReport]:
        # Mengambil semua issue report yang pernah di-solution vote user bersangkutan
        # FIX: Typo Authorization diperbaiki (require_role)
        AuthorizationController.require_role("citizen")
        # FIX: Instance DAO
        return IssueReportDao().get_all_solution_voted_by_current_user(SessionController.get_user().get_id())
