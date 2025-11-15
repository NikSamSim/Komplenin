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
        self.execute(query, (record["user_id"],record["issue_report_id"], record["upload_time"], record["content"],))

    # delete a comment
    def delete(self, comment_id :int, current_user_id : int):
        query = """
                DELETE FROM "comments"
                WHERE "id" = ?
                AND "user_id" = ?
                """
        self.execute(query, (comment_id, current_user_id,))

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
                """
        try:
            rows = self.fetch_all(query, (issue_report_id,))
        except Exception as e:
            print(f"[DB ERROR] Failed to fetch comments for issue report {issue_report_id}: {e}")
            return []
        
        try:
            return [Comment(row) for row in rows]
        except Exception as e:
            print(f"[MODEL ERROR] Failed to create Comment objects: {e}")
            return []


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
                """
        try:
            rows = self.fetch_all(query, (current_user_id,))
        except Exception as e:
            print(f"[DB ERROR] Failed to fetch comments for issue report {current_user_id}: {e}")
            return []
        
        try:
            return [Comment(row) for row in rows]
        except Exception as e:
            print(f"[MODEL ERROR] Failed to create Comment objects: {e}")
            return []
    
        