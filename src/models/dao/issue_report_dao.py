from .base_dao import BaseDao
from ..entities.issue_report import IssueReport

class IssueReportDao(BaseDao):

    # create an issue_report
    def create(self, issue_report : IssueReport):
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
        except Exception as e:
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
    
    def search(self, keyword: str, current_user_id: int) -> list[IssueReport]:
        print("DAO SEARCH DIPANGGIL:", keyword)
        self.__auto_update_status_solusi_telah_diimplementasikan()

        kw = f"%{keyword.lower()}%"

        query = """
            SELECT 
                "issue_reports".*,
                "solution_votes"."vote_type" AS "current_user_solution_vote_type",
                CASE WHEN "support_votes"."id" IS NOT NULL THEN 1 ELSE 0 END 
                    AS "current_user_support_voted",
                "latest_status"."status" AS "latest_status",
                "latest_status"."update_time" AS "latest_status_update_time",
                "users"."name" AS "issue_reporter_name",

                (
                    SELECT COUNT(*) FROM "comments"
                    WHERE "comments"."issue_report_id" = "issue_reports"."id"
                ) AS "comment_count",

                (
                    SELECT COUNT(*) FROM "support_votes"
                    WHERE "support_votes"."issue_report_id" = "issue_reports"."id"
                ) AS "support_vote_count",

                (
                    SELECT COUNT(*) FROM "solution_votes"
                    WHERE "solution_votes"."issue_report_id" = "issue_reports"."id"
                    AND "vote_type" = 1
                ) AS "solution_up_vote_count",

                (
                    SELECT COUNT(*) FROM "solution_votes"
                    WHERE "solution_votes"."issue_report_id" = "issue_reports"."id"
                    AND "vote_type" = -1
                ) AS "solution_down_vote_count"

            FROM "issue_reports"

            LEFT JOIN "solution_votes"
                ON "issue_reports"."id" = "solution_votes"."issue_report_id"
                AND "solution_votes"."user_id" = ?

            LEFT JOIN "support_votes"
                ON "issue_reports"."id" = "support_votes"."issue_report_id"
                AND "support_votes"."user_id" = ?

            LEFT JOIN "users"
                ON "issue_reports"."user_id" = "users"."id"

            LEFT JOIN (
                SELECT st1."issue_report_id", st1."status", st1."update_time"
                FROM "issue_report_statuses" st1
                JOIN (
                    SELECT "issue_report_id", MAX("update_time") AS latest_update
                    FROM "issue_report_statuses"
                    GROUP BY "issue_report_id"
                ) st2
                ON st1."issue_report_id" = st2."issue_report_id"
                AND st1."update_time" = st2."latest_update"
            ) latest_status
            ON "issue_reports"."id" = latest_status."issue_report_id"

            WHERE
                LOWER(title) LIKE ? OR
                LOWER("users"."name") LIKE ? OR
                LOWER(description) LIKE ? OR
                LOWER(category) LIKE ? OR
                LOWER(location) LIKE ? OR
                LOWER(latest_status."status") LIKE ? OR
                LOWER(upload_time) LIKE ?

            ORDER BY
                CASE 
                    WHEN LOWER(title) LIKE ? THEN 1
                    WHEN LOWER("users"."name") LIKE ? THEN 2
                    WHEN LOWER(description) LIKE ? THEN 3
                    WHEN LOWER(category) LIKE ? THEN 4
                    WHEN LOWER(location) LIKE ? THEN 5
                    WHEN LOWER(latest_status."status") LIKE ? THEN 6
                    WHEN LOWER(upload_time) LIKE ? THEN 7
                    ELSE 100
                END
        """

        params = (
            current_user_id,
            current_user_id,

            # WHERE params (7)
            kw, kw, kw, kw, kw, kw, kw,

            # ORDER BY params (7)
            kw, kw, kw, kw, kw, kw, kw
        )

        rows = self.fetch_all(query, params)
        return [IssueReport(r) for r in rows]


    def get_all_with_filters(self, current_user_id: int, search: str = None, sort: str = None, category: str = None, status: str = None) -> list[IssueReport]:

        reports = self.get_all(current_user_id)

        def similarity_score(report, s):
            s = s.lower()
            score = 0

            # 1. judul
            title = report.get_title() or ""
            if s in title.lower():
                score += 100

            # 2. reporter (issue_reporter_name)
            reporter = getattr(report, "issue_reporter_name", "") or ""
            if s in reporter.lower():
                score += 80

            # 3. deskripsi
            desc = report.get_description() or ""
            if s in desc.lower():
                score += 60

            # 4. kategori
            category = report.get_category() or ""
            if s in category.lower():
                score += 40

            # 5. lokasi
            loc = report.get_location() or ""
            if s in loc.lower():
                score += 20

            # 6. status
            status = getattr(report, "latest_status", "") or ""
            if s in status.lower():
                score += 10

            # 7. upload time
            up = str(report.get_upload_time() or "").lower()
            if s in up:
                score += 5

            return score

        if search:
            s = search.lower()
            reports = [r for r in reports if similarity_score(r, s) > 0]
            reports.sort(key=lambda r: similarity_score(r, s), reverse=True)

        # apply category filter
        if category:
            cat = category.lower()
            reports = [r for r in reports if r.get_category() and r.get_category().lower() == cat]

        # apply status filter
        if status:
            st = status.lower()
            reports = [r for r in reports if r.get_latest_status() and r.get_latest_status().lower() == st]

        # apply sorting
        if sort:
            if sort == "Terpopuler":
                reports.sort(key=lambda r: (r.get_support_vote_count() or 0), reverse=True)
            elif sort == "Terbaru":
                try:
                    reports.sort(key=lambda r: r.get_upload_time() or 0, reverse=True)
                except Exception:
                    pass
            elif sort == "Terlama":
                try:
                    reports.sort(key=lambda r: r.get_upload_time() or 0)
                except Exception:
                    pass
            elif sort == "Paling Banyak Komentar":
                reports.sort(key=lambda r: (r.get_comment_count() or 0), reverse=True)

        return reports

