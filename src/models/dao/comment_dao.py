from .base_dao import BaseDao
from ..entities.comment import Comment

class CommentDao(BaseDao):
    # creat a comment
    def create(self, comment : Comment):
        comment.validate()
        record = comment.to_record()
        query = """
                INSERT INTO "comments"
                        (user_id, issue_report_id, upload_time, content)
                VALUES
                        (?, ?, ?, ?)
                """
        try:
            self.execute(query, (record["user_id"],record["issue_report_id"], record["upload_time"], record["content"],))
        except Exception as e:
            raise RuntimeError("Failed to delete issue report") from e
        
    # delete a comment
    def delete(self, comment_id :int, current_user_id : int):
        query = """
                DELETE FROM "comments"
                WHERE "id" = ?
                AND "user_id" = ?
                """
        try:
            self.execute(query, (comment_id, current_user_id,))
        except Exception as e:
            raise RuntimeError("Failed to delete issue report") from e
    
    def get_comment_by_id(self, comment_id : int) -> Comment:
        query = """
                SELECT *
                FROM   "comments"
                WHERE  "id" = ?
                """
        try:
            row = self.fetch_one(query, (comment_id,))
            if row:
                return Comment(row)
            return None
        except Exception as e:
            raise RuntimeError("Failed to get comment") from e

    # get all comment on a certain issue report
    def get_all_comment_by_issue_report_id(self, issue_report_id : int) -> list[Comment]:
        query = """
                SELECT  "comments".*,
                        "users"."name" AS "sender_name",
                        "users"."image_path" AS "sender_profile_picture"
                FROM    "comments"
                LEFT JOIN   "users"
                            ON "comments"."user_id" = "users"."id"
                WHERE "comments"."issue_report_id" = ?
                ORDER BY "comments"."upload_time" DESC
                """
        try:
            rows = self.fetch_all(query, (issue_report_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch comments for issue report") from e
        
        try:
            return [Comment(row) for row in rows]
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create Comment objects") from e

    # get all comment by current user
    def get_all_comment_by_current_user(self, current_user_id : int) -> list[Comment]:
        query = """
                SELECT  "comments".*,
                        "users"."name" AS "sender_name",
                        "users"."image_path" AS "sender_profile_picture"
                FROM    "comments"
                LEFT JOIN   "users"
                            ON "comments"."user_id" = "users"."id"
                WHERE "comments"."user_id" = ?
                ORDER BY "comments"."upload_time" DESC
                """
        try:
            rows = self.fetch_all(query, (current_user_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch comments for issue report") from e
        
        try:
            return [Comment(row) for row in rows]
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create Comment objects") from e