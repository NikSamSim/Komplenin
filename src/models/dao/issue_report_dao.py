from .base_dao import BaseDao
from ..entities.issue_report import IssueReport

class IssueReportDao(BaseDao):

    # create an issue_report
    def create(self, issue_report : IssueReport) -> IssueReport:
        issue_report.validate_create()
        record = issue_report.to_record()
        query = """
                INSERT INTO "issue_reports"
                        (user_id, title, description, category, location, upload_time, image_path)
                VALUES
                        (?, ?, ?, ?, ?, ?, ?)
                """
        try:
            self.execute(query, (record["user_id"], record["title"], record["description"], record["category"],
                        record["location"], record["upload_time"], record["image_path"],))
            
            new_id = self.cursor.lastrowid
            
            issue_report.set_id(new_id)
            return issue_report

        except Exception as e:
            # Print error agar terlihat di terminal jika ada masalah lain
            print(f"[DAO ERROR] Failed to create issue report: {e}") 
            raise RuntimeError("Failed to create issue report")
        
    
    # updating an issue_report
    def update(self, issue_report : IssueReport):
        issue_report.validate_update()
        record = issue_report.to_record()
        query = """
                UPDATE "issue_reports"
                SET    "user_id" = ?, "title" = ?, "description" = ?, "category" = ?,
                        "location" = ?, "upload_time" = ?, "image_path" = ?
                WHERE   "id" = ?
                """
        try:
            self.execute(query, (record["user_id"], record["title"], record["description"], record["category"],
                        record["location"], record["upload_time"], record["image_path"], record["id"],))
        except Exception as e:
            raise RuntimeError("Failed to update issue report") from e


    # delete an issue_report
    def delete(self, issue_report_id : int, current_user_id : int):
        query = """
                DELETE FROM "issue_reports"
                WHERE "id" = ?
                AND "user_id" = ?
                """
        try:
            self.execute(query, (issue_report_id, current_user_id,))
        except Exception as e:
            raise RuntimeError("Failed to delete issue report") from e

    # Getting a detail of a single issue report
    def get_detail(self, issue_report_id : int, current_user_id : int) -> IssueReport:

        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
                SELECT "issue_reports".*,
                        "solution_votes"."vote_type" AS "current_user_solution_vote_type",
                        CASE
                            WHEN "support_votes"."id" IS NOT NULL THEN 1
                            ELSE 0
                        END AS "current_user_support_voted",
                        "latest_status"."status" AS "latest_status",
                        "latest_status"."update_time" AS "latest_status_update_time",
                        "users"."name" AS "issue_reporter_name",

                        (
                            SELECT COUNT(*)
                            FROM    "comments"
                            WHERE   "issue_report_id" = ?
                        ) AS "comment_count",

                        (
                            SELECT COUNT(*)
                            FROM   "support_votes"
                            WHERE  "issue_report_id" = ?
                        ) AS "support_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "issue_report_id" = ?
                            AND    "vote_type" = 1
                        ) AS "solution_up_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "issue_report_id" = ?
                            AND    "vote_type" = -1
                        ) AS "solution_down_vote_count"

                FROM    "issue_reports"

                LEFT JOIN   "solution_votes"
                            ON "issue_reports"."id" = "solution_votes"."issue_report_id"
                            AND "solution_votes"."user_id" = ?

                LEFT JOIN   "support_votes"
                            ON "issue_reports"."id" = "support_votes"."issue_report_id"
                            AND "support_votes"."user_id" = ?

                LEFT JOIN   "users"
                            ON "issue_reports"."user_id" = "users"."id"

                LEFT JOIN (
                            SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                            FROM   "issue_report_statuses" st1
                            JOIN (
                                SELECT      "issue_report_id", MAX("update_time") as "latest_update"
                                FROM        "issue_report_statuses"
                                GROUP BY    "issue_report_id"
                            ) st2
                            ON  "st1"."issue_report_id" = "st2"."issue_report_id"
                            AND "st1"."update_time" = "st2"."latest_update"
                        ) "latest_status"
                        ON "issue_reports"."id" = "latest_status"."issue_report_id"
                WHERE   "issue_reports"."id" = ?
                """
        try:
            return IssueReport(self.fetch_one(query, (issue_report_id, issue_report_id, issue_report_id,
                                    issue_report_id, current_user_id, current_user_id, issue_report_id,)))
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create IssueReport objects") from e

    # get all issue report
    def get_all(self, current_user_id : int) -> list[IssueReport]:

        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
                SELECT "issue_reports".*,
                        "solution_votes"."vote_type" AS "current_user_solution_vote_type",
                        CASE
                            WHEN "support_votes"."id" IS NOT NULL THEN 1
                            ELSE 0
                        END AS "current_user_support_voted",
                        "latest_status"."status" AS "latest_status",
                        "latest_status"."update_time" AS "latest_status_update_time",
                        "users"."name" AS "issue_reporter_name",

                        (
                            SELECT COUNT(*)
                            FROM    "comments"
                            WHERE   "comments"."issue_report_id" = "issue_reports"."id"
                        ) AS "comment_count",

                        (
                            SELECT COUNT(*)
                            FROM   "support_votes"
                            WHERE   "support_votes"."issue_report_id" = "issue_reports"."id"
                        ) AS "support_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE   "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = 1
                        ) AS "solution_up_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = -1
                        ) AS "solution_down_vote_count"

                FROM    "issue_reports"

                LEFT JOIN   "solution_votes"
                            ON "issue_reports"."id" = "solution_votes"."issue_report_id"
                            AND "solution_votes"."user_id" = ?

                LEFT JOIN   "support_votes"
                            ON "issue_reports"."id" = "support_votes"."issue_report_id"
                            AND "support_votes"."user_id" = ?

                LEFT JOIN   "users"
                            ON "issue_reports"."user_id" = "users"."id"

                LEFT JOIN (
                            SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                            FROM   "issue_report_statuses" st1
                            JOIN (
                                SELECT      "issue_report_id", MAX("update_time") as "latest_update"
                                FROM        "issue_report_statuses"
                                GROUP BY    "issue_report_id"
                            ) st2
                            ON  "st1"."issue_report_id" = "st2"."issue_report_id"
                            AND "st1"."update_time" = "st2"."latest_update"
                        ) "latest_status"
                        ON "issue_reports"."id" = "latest_status"."issue_report_id"
                ORDER BY
                    (support_vote_count * 3) +
                    (comment_count * 2) +
                    (solution_up_vote_count * 4) -
                    solution_down_vote_count +
                    (strftime('%s','now') - strftime('%s', upload_time)) * -0.0001
                DESC
                """
        try:
            rows = self.fetch_all(query, (current_user_id, current_user_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch issue reports for user") from e
        
        try:
            return [IssueReport(row) for row in rows]
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] Failed to create IssueReport objects") from e
    
    # get all issue report uploaded by current user
    def get_all_uploaded_by_current_user(self, current_user_id : int) -> list[IssueReport]:

        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
                SELECT "issue_reports".*,
                        "solution_votes"."vote_type" AS "current_user_solution_vote_type",

                        CASE
                            WHEN "support_votes"."id" IS NOT NULL THEN 1
                            ELSE 0
                        END AS "current_user_support_voted",

                        "latest_status"."status" AS "latest_status",
                        "latest_status"."update_time" AS "latest_status_update_time",

                        "users"."name" AS "issue_reporter_name",

                        (
                            SELECT COUNT(*)
                            FROM    "comments"
                            WHERE   "comments"."issue_report_id" = "issue_reports"."id"
                        ) AS "comment_count",

                        (
                            SELECT COUNT(*)
                            FROM   "support_votes"
                            WHERE   "support_votes"."issue_report_id" = "issue_reports"."id"
                        ) AS "support_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE   "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = 1
                        ) AS "solution_up_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = -1
                        ) AS "solution_down_vote_count"

                FROM    "issue_reports"

                LEFT JOIN   "solution_votes"
                            ON "issue_reports"."id" = "solution_votes"."issue_report_id"
                            AND "solution_votes"."user_id" = ?

                LEFT JOIN   "support_votes"
                            ON "issue_reports"."id" = "support_votes"."issue_report_id"
                            AND "support_votes"."user_id" = ?

                LEFT JOIN   "users"
                            ON "issue_reports"."user_id" = "users"."id"

                LEFT JOIN (
                            SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                            FROM   "issue_report_statuses" st1
                            JOIN (
                                SELECT      "issue_report_id", MAX("update_time") as "latest_update"
                                FROM        "issue_report_statuses"
                                GROUP BY    "issue_report_id"
                            ) st2
                            ON  "st1"."issue_report_id" = "st2"."issue_report_id"
                            AND "st1"."update_time" = "st2"."latest_update"
                        ) "latest_status"
                        ON "issue_reports"."id" = "latest_status"."issue_report_id"
                WHERE   "issue_reports"."user_id" = ?
                """
        try:
            rows = self.fetch_all(query, (current_user_id, current_user_id, current_user_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch uploaded issue reports for user") from e
        
        try:
            return [IssueReport(row) for row in rows]
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create IssueReport objects") from e
            
    
    # get all issue reports that's supported by current user
    def get_all_support_voted_by_current_user(self, current_user_id : int) -> list[IssueReport]:

        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
                SELECT "issue_reports".*,
                        "solution_votes"."vote_type" AS "current_user_solution_vote_type",
                        CASE
                            WHEN "support_votes"."id" IS NOT NULL THEN 1
                            ELSE 0
                        END AS "current_user_support_voted",
                        "latest_status"."status" AS "latest_status",
                        "latest_status"."update_time" AS "latest_status_update_time",

                        "users"."name" AS "issue_reporter_name",

                        (
                            SELECT COUNT(*)
                            FROM    "comments"
                            WHERE   "comments"."issue_report_id" = "issue_reports"."id"
                        ) AS "comment_count",

                        (
                            SELECT COUNT(*)
                            FROM   "support_votes"
                            WHERE   "support_votes"."issue_report_id" = "issue_reports"."id"
                        ) AS "support_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE   "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = 1
                        ) AS "solution_up_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = -1
                        ) AS "solution_down_vote_count"

                FROM    "support_votes"
                LEFT JOIN   "issue_reports"
                            ON "issue_reports"."id" = "support_votes"."issue_report_id"

                LEFT JOIN   "solution_votes"
                            ON "issue_reports"."id" = "solution_votes"."issue_report_id"
                            AND "solution_votes"."user_id" = ?

                LEFT JOIN   "users"
                            ON "issue_reports"."user_id" = "users"."id"

                LEFT JOIN (
                            SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                            FROM   "issue_report_statuses" st1
                            JOIN (
                                SELECT      "issue_report_id", MAX("update_time") as "latest_update"
                                FROM        "issue_report_statuses"
                                GROUP BY    "issue_report_id"
                            ) st2
                            ON  "st1"."issue_report_id" = "st2"."issue_report_id"
                            AND "st1"."update_time" = "st2"."latest_update"
                        ) "latest_status"
                        ON "issue_reports"."id" = "latest_status"."issue_report_id"
                WHERE   "support_votes"."user_id" = ?
                """
        try:
            rows = self.fetch_all(query, (current_user_id, current_user_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch support voted issue reports for user") from e
        try:
            return [IssueReport(row) for row in rows]
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] Failed to create IssueReport objects") from e
    
    # get all issue reports that's solution voted by current user
    def get_all_solution_voted_by_current_user(self, current_user_id : int) -> list[IssueReport]:
        # auto update dulu
        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
                SELECT "issue_reports".*,
                        "solution_votes"."vote_type" AS "current_user_solution_vote_type",

                        CASE
                            WHEN "support_votes"."id" IS NOT NULL THEN 1
                            ELSE 0
                        END AS "current_user_support_voted",

                        "latest_status"."status" AS "latest_status",
                        "latest_status"."update_time" AS "latest_status_update_time",

                        "users"."name" AS "issue_reporter_name",

                        (
                            SELECT COUNT(*)
                            FROM    "comments"
                            WHERE   "comments"."issue_report_id" = "issue_reports"."id"
                        ) AS "comment_count",

                        (
                            SELECT COUNT(*)
                            FROM   "support_votes"
                            WHERE   "support_votes"."issue_report_id" = "issue_reports"."id"
                        ) AS "support_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE   "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = 1
                        ) AS "solution_up_vote_count",

                        (
                            SELECT COUNT(*)
                            FROM   "solution_votes"
                            WHERE  "solution_votes"."issue_report_id" = "issue_reports"."id"
                            AND    "vote_type" = -1
                        ) AS "solution_down_vote_count"

                FROM    "solution_votes"

                LEFT JOIN   "issue_reports"
                            ON "issue_reports"."id" = "solution_votes"."issue_report_id"

                LEFT JOIN   "support_votes"
                            ON "issue_reports"."id" = "support_votes"."issue_report_id"
                            AND "support_votes"."user_id" = ?
                
                LEFT JOIN   "users"
                            ON "issue_reports"."user_id" = "users"."id"

                LEFT JOIN (
                            SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                            FROM   "issue_report_statuses" st1
                            JOIN (
                                SELECT      "issue_report_id", MAX("update_time") as "latest_update"
                                FROM        "issue_report_statuses"
                                GROUP BY    "issue_report_id"
                            ) st2
                            ON  "st1"."issue_report_id" = "st2"."issue_report_id"
                            AND "st1"."update_time" = "st2"."latest_update"
                        ) "latest_status"
                        ON "issue_reports"."id" = "latest_status"."issue_report_id"
                WHERE   "solution_votes"."user_id" = ?
                """
        try:
            rows = self.fetch_all(query, (current_user_id, current_user_id,))
        except Exception as e:
            raise RuntimeError ("[DB ERROR] Failed to fetch solution voted issue reports for user") from e
        try:
            return [IssueReport(row) for row in rows]
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] Failed to create IssueReport objects") from e

    # --- Dashboard
    def get_total_reports(self) -> int:
        query = 'SELECT COUNT(*) AS cnt FROM "issue_reports"'
        try:
            row = self.fetch_one(query)
            if not row:
                return 0
            # sqlite3.Row supports mapping access by key
            return int(row["cnt"]) if row["cnt"] is not None else 0
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] get_total_reports failed") from e

    def get_status_distribution(self) -> list[dict]:
        query = """
            SELECT ls.status AS status, COUNT(*) AS count
            FROM (
                SELECT st1.issue_report_id, st1.status
                FROM "issue_report_statuses" st1
                JOIN (
                    SELECT issue_report_id, MAX(update_time) AS latest_update
                    FROM "issue_report_statuses"
                    GROUP BY issue_report_id
                ) st2
                ON st1.issue_report_id = st2.issue_report_id
                AND st1.update_time = st2.latest_update
            ) ls
            JOIN "issue_reports" ir ON ir.id = ls.issue_report_id
            GROUP BY ls.status
        """
        try:
            rows = self.fetch_all(query)
            return [{"status": r["status"], "count": int(r["count"])} for r in rows] if rows else []
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] get_status_distribution failed") from e

    def get_category_distribution(self) -> list[dict]:
        query = """
            SELECT category, COUNT(*) AS count
            FROM "issue_reports"
            GROUP BY category
            ORDER BY count DESC
        """
        try:
            rows = self.fetch_all(query)
            return [{"category": r["category"], "count": int(r["count"])} for r in rows] if rows else []
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] get_category_distribution failed") from e

    def get_monthly_counts(self, year: int) -> list[dict]:
        query = """
            SELECT CAST(strftime('%m', upload_time) AS INTEGER) AS month, COUNT(*) AS count
            FROM "issue_reports"
            WHERE strftime('%Y', upload_time) = ?
            GROUP BY month
            ORDER BY month
        """
        try:
            rows = self.fetch_all(query, (str(year),))
            result = {r["month"]: int(r["count"]) for r in rows} if rows else {}
            return [{"month": m, "count": result.get(m, 0)} for m in range(1, 13)]
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] get_monthly_counts failed") from e

    def get_recent_reports(self, limit: int = 5) -> list[dict]:
        query = """
            SELECT
                ir.id, ir.title, ir.upload_time,
                u.name AS reporter_name,
                ls.status AS latest_status
            FROM "issue_reports" ir
            LEFT JOIN "users" u ON u.id = ir.user_id
            LEFT JOIN (
                SELECT st1.issue_report_id, st1.status
                FROM "issue_report_statuses" st1
                JOIN (
                    SELECT issue_report_id, MAX(update_time) AS latest_update
                    FROM "issue_report_statuses"
                    GROUP BY issue_report_id
                ) st2
                ON st1.issue_report_id = st2.issue_report_id
                AND st1.update_time = st2.latest_update
            ) ls ON ls.issue_report_id = ir.id
            ORDER BY ir.upload_time DESC
            LIMIT ?
        """
        try:
            rows = self.fetch_all(query, (limit,))
            if not rows:
                return []
            result = []
            for r in rows:
                result.append({
                    "id": r["id"],
                    "title": r["title"],
                    "upload_time": r["upload_time"],
                    "reporter_name": r["reporter_name"],
                    "latest_status": r["latest_status"]
                })
            return result
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] get_recent_reports failed") from e
    
    def __auto_update_status_solusi_telah_diimplementasikan(self):
        """
        Auto-insert a new status for issue reports that have been in the
        'solusi telah diimplementasikan' state for >= 3 days, using vote rules.
        """
        query = """
                INSERT INTO "issue_report_statuses"
                        ("issue_report_id", "status", "update_time")
                SELECT
                        "candidates"."id",
                        CASE
                            WHEN ("candidates"."up_votes" - "candidates"."down_votes") >=
                                 ( CAST(((SELECT COUNT(*) FROM "users") * ? / 100.0) AS INTEGER) + 1 )
                            THEN ?

                            WHEN ("candidates"."down_votes" > "candidates"."up_votes") THEN ?

                            ELSE ?
                        END,
                        datetime('now', 'localtime')
                FROM    (
                            SELECT  "ir"."id",
                                    (
                                        SELECT COUNT(*)
                                        FROM   "solution_votes" "sv"
                                        WHERE  "sv"."issue_report_id" = "ir"."id"
                                        AND    "sv"."vote_type" = 1
                                    ) AS "up_votes",

                                    (
                                        SELECT COUNT(*)
                                        FROM   "solution_votes" "sv"
                                        WHERE  "sv"."issue_report_id" = "ir"."id"
                                        AND    "sv"."vote_type" = -1
                                    ) AS "down_votes"

                            FROM    "issue_reports" "ir"

                            JOIN    (
                                        SELECT "st1"."issue_report_id", "st1"."status", "st1"."update_time"
                                        FROM   "issue_report_statuses" "st1"
                                        JOIN   (
                                            SELECT   "issue_report_id", MAX("update_time") AS "latest_update"
                                            FROM     "issue_report_statuses"
                                            GROUP BY "issue_report_id"
                                        ) "st2"
                                        ON     "st1"."issue_report_id" = "st2"."issue_report_id"
                                        AND    "st1"."update_time" = "st2"."latest_update"
                                    ) "latest_status"
                                    ON "ir"."id" = "latest_status"."issue_report_id"

                            WHERE   "latest_status"."status" = ?
                            AND     datetime("latest_status"."update_time", '+3 days') <= datetime('now', 'localtime')
                        ) "candidates"
                """
        
        percentage_val = 10  # X% batas minimum
        status_satisfactory = 'laporan berakhir memuaskan'
        status_unsatisfactory = 'laporan berakhir tidak memuaskan'
        status_auto_close = 'laporan ditutup otomatis'
        status_trigger = 'solusi telah diimplementasikan'

        try:
            self.execute(query, (percentage_val, status_satisfactory, status_unsatisfactory,
                        status_auto_close, status_trigger,))
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to auto-update issue statuses") from e

    def get_all_with_filters( self, current_user_id: int, search: str = None, sort: str = None, category: str = None, status: str = None) -> list[IssueReport]:

        self.__auto_update_status_solusi_telah_diimplementasikan()

        query = """
        WITH base AS (
            SELECT 
                ir.*,
                sv.vote_type AS current_user_solution_vote_type,
                CASE WHEN sp.id IS NOT NULL THEN 1 ELSE 0 END AS current_user_support_voted,
                ls.status AS latest_status,
                ls.update_time AS latest_status_update_time,
                u.name AS issue_reporter_name,

                (SELECT COUNT(*) FROM comments c WHERE c.issue_report_id = ir.id) AS comment_count,
                (SELECT COUNT(*) FROM support_votes sv2 WHERE sv2.issue_report_id = ir.id) AS support_vote_count,
                (SELECT COUNT(*) FROM solution_votes so1 WHERE so1.issue_report_id = ir.id AND so1.vote_type = 1) AS solution_up_vote_count,
                (SELECT COUNT(*) FROM solution_votes so2 WHERE so2.issue_report_id = ir.id AND so2.vote_type = -1) AS solution_down_vote_count,

                -- similarity score equivalent
                (
                    (CASE WHEN :search IS NOT NULL AND LOWER(ir.title) LIKE '%' || LOWER(:search) || '%' THEN 1 ELSE 0 END) +
                    (CASE WHEN :search IS NOT NULL AND LOWER(ir.description) LIKE '%' || LOWER(:search) || '%' THEN 1 ELSE 0 END) +
                    (CASE WHEN :search IS NOT NULL AND LOWER(ir.location) LIKE '%' || LOWER(:search) || '%' THEN 1 ELSE 0 END) +
                    (CASE WHEN :search IS NOT NULL AND LOWER(u.name) LIKE '%' || LOWER(:search) || '%' THEN 1 ELSE 0 END) +
                    (CASE WHEN :search IS NOT NULL AND strftime('%Y-%m-%d %H:%M:%S', ir.upload_time) LIKE '%' || LOWER(:search) || '%' THEN 1 ELSE 0 END)
                ) AS similarity_score

            FROM issue_reports ir
            LEFT JOIN solution_votes sv
                ON ir.id = sv.issue_report_id AND sv.user_id = :current_user_id
            LEFT JOIN support_votes sp
                ON ir.id = sp.issue_report_id AND sp.user_id = :current_user_id
            LEFT JOIN users u
                ON ir.user_id = u.id
            LEFT JOIN (
                SELECT st1.issue_report_id, st1.status, st1.update_time
                FROM issue_report_statuses st1
                JOIN (
                    SELECT issue_report_id, MAX(update_time) AS latest_update
                    FROM issue_report_statuses
                    GROUP BY issue_report_id
                ) st2
                ON st1.issue_report_id = st2.issue_report_id
                AND st1.update_time = st2.latest_update
            ) ls ON ir.id = ls.issue_report_id
        )

        SELECT *
        FROM base
        WHERE 
            (:search IS NULL OR similarity_score > 0)
            AND (:category IS NULL OR LOWER(category) = LOWER(:category))
            AND (:status IS NULL OR LOWER(latest_status) = LOWER(:status))

        ORDER BY
            CASE WHEN :sort = 'Terpopuler'
                THEN support_vote_count END DESC,
            CASE WHEN :sort = 'Terbaru'
                THEN upload_time END DESC,
            CASE WHEN :sort = 'Terlama'
                THEN upload_time END ASC,
            CASE WHEN :sort = 'Paling Banyak Komentar'
                THEN comment_count END DESC,

            -- default ordering
            CASE WHEN :sort IS NULL THEN
                (
                    (support_vote_count * 3) +
                    (comment_count * 2) +
                    (solution_up_vote_count * 4) -
                    solution_down_vote_count +
                    (strftime('%s','now') - strftime('%s', upload_time)) * -0.0001
                )
            END DESC;
        """

        params = {
            "current_user_id": current_user_id,
            "search": search,
            "category": category,
            "status": status,
            "sort": sort
        }

        try:
            rows = self.fetch_all(query, params)
        except Exception as e:
            raise RuntimeError("[DB ERROR] Failed to fetch filtered issue reports") from e

        try:
            return [IssueReport(row) for row in rows]
        except Exception as e:
            raise RuntimeError("[MODEL ERROR] Failed to create IssueReport objects") from e