from .base_dao import BaseDao
from ..entities.solution_vote import SolutionVote

class SolutionVoteDao(BaseDao):
    # creat a new issue report status
    def create(self, solution_vote : SolutionVote):
        solution_vote.validate_create()
        record = solution_vote.to_record()
        query = """
                INSERT INTO "solution_votes"
                            (user_id, issue_report_id, vote_type)
                VALUES
                            (?, ?, ?)
                """
        try:
            self.execute(query, (record["user_id"], record["issue_report_id"], record["vote_type"],))
        except Exception as e:
            raise RuntimeError("Failed to create solution vote") from e
    
    def update(self, solution_vote : SolutionVote):
        solution_vote.validate_update()
        record = solution_vote.to_record()
        query = """
                UPDATE "solution_votes"
                SET     "user_id" = ?, "issue_report_id" = ?, "vote_type" = ?
                WHERE  "user_id" = ?
                AND    "issue_report_id" = ?
                """
        try:
            self.execute(query, (record["user_id"], record["issue_report_id"],
                            record["vote_type"], record["user_id"], record["issue_report_id"]))
        except Exception as e:
            raise RuntimeError("Failed to update solution vote") from e


    def delete(self, user_id : int, issue_report_id : int):
        query = """
                DELETE FROM "solution_votes"
                WHERE       "user_id" = ?
                AND         "issue_report_id" = ?
                """
        try:
            self.execute(query, (user_id, issue_report_id,))
        except Exception as e:
            raise RuntimeError("Failed to delete solution vote") from e
        