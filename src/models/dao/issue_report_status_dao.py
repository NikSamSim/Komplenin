from .base_dao import BaseDao
from ..entities.issue_report_status import IssueReportStatus

class IssueReportStatusDao(BaseDao):
    # creat a new issue report status
    def create(self, issue_report_status : IssueReportStatus):
        issue_report_status.validate()
        record = issue_report_status.to_record()
        query = """
                INSERT INTO "issue_report_statuses"
                            (issue_report_id, update_time, status)
                VALUES
                            (?, ?, ?)
                """
        try:
            self.execute(query, (record["issue_report_id"], record["update_time"],
                                record["status"],))
        except Exception as e:
            raise RuntimeError("Failed to create issue report status") from e
        