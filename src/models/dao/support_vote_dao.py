from .base_dao import BaseDao
from ..entities.support_vote import SupportVote

class SupportVoteDao(BaseDao):
    # creat a new issue report status
    def create(self, support_vote : SupportVote):
        support_vote.validate()
        record = support_vote.to_record()
        query = """
                INSERT INTO "support_votes"
                            (user_id, issue_report_id)
                VALUES
                            (?, ?)
                """
        self.execute(query, (record["user_id"], record["issue_report_id"],))
    
    def delete(self, user_id : int, issue_report_id : int):
        query = """
                DELETE FROM "support_votes"
                WHERE       "user_id" = ?
                AND         "issue_report_id" = ?
                """
        self.execute(query, (user_id, issue_report_id,))
        