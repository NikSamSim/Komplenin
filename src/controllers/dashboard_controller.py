from models.dao.issue_report_dao import IssueReportDao
from controllers.session_controller import SessionController
from datetime import datetime


class DashboardController:
    @staticmethod
    def get_dashboard_data(year: int = None, recent_limit: int = 5) -> dict:
        """
        Return a dict ready for dashboard view.
        Validates that user is government role before fetching data.
        """
        # Role validation
        user = SessionController.get_user()
        if not user:
            raise PermissionError("Harus login terlebih dahulu")
        
        user_role = user.get_role()
        if user_role != "government":
            raise PermissionError(f"Akses ditolak: role {user_role} tidak memiliki izin untuk akses dashboard")
        
        dao = IssueReportDao()
        if year is None:
            year = datetime.now().year
        try:
            total = dao.get_total_reports()
            status_dist = dao.get_status_distribution()
            category_dist = dao.get_category_distribution()
            monthly = dao.get_monthly_counts(year)
            recent = dao.get_recent_reports(recent_limit)

            return {
                "total_reports": total,
                "status_distribution": status_dist,
                "category_distribution": category_dist,
                "monthly_counts": monthly,
                "recent_reports": recent,
                "year": year
            }
        except PermissionError:
            raise
        except Exception as e:
            raise RuntimeError("[CONTROLLER ERROR] Failed to build dashboard data") from e
