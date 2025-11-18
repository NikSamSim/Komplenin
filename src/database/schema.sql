CREATE TABLE IF NOT EXISTS "users" (
    "id" INTEGER,
    "national_id" TEXT UNIQUE,
    "government_id" TEXT UNIQUE,
    "mother_name" TEXT,
    "family_card_id" TEXT,
    "name" TEXT NOT NULL UNIQUE,
    "password" TEXT,
    "role" TEXT NOT NULL CHECK ("role" IN ('citizen', 'government')),
    "image_path" TEXT,
    "is_registered" INTEGER NOT NULL CHECK ("is_registered" IN (0, 1)),
    PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS "issue_reports" (
    "id" INTEGER,
    "user_id" INTEGER,
    "title" TEXT NOT NULL,
    "description" TEXT NOT NULL,
    "category" TEXT NOT NULL CHECK ("category" IN ('fasilitas umum', 'lingkungan', 'lalu lintas',
                                    'transportasi', 'administrasi', 'lainnya')),
    "location" TEXT NOT NULL,
    "upload_time" NUMERIC NOT NULL,
    "image_path" TEXT NOT NULL,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("user_id") REFERENCES "users"("id")
);

CREATE TABLE IF NOT EXISTS "comments" (
    "id" INTEGER,
    "user_id" INTEGER,
    "issue_report_id" INTEGER,
    "upload_time" NUMERIC NOT NULL,
    "content" TEXT NOT NULL,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("user_id") REFERENCES "users"("id"),
    FOREIGN KEY ("issue_report_id") REFERENCES "issue_reports"("id") ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "support_votes" (
    "id" INTEGER,
    "user_id" INTEGER,
    "issue_report_id" INTEGER,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("user_id") REFERENCES "users"("id"),
    FOREIGN KEY ("issue_report_id") REFERENCES "issue_reports"("id") ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "solution_votes" (
    "id" INTEGER,
    "user_id" INTEGER,
    "issue_report_id" INTEGER,
    "vote_type" INTEGER NOT NULL CHECK ("vote_type" IN (-1, 1)),
    PRIMARY KEY ("id"),
    FOREIGN KEY ("user_id") REFERENCES "users"("id"),
    FOREIGN KEY ("issue_report_id") REFERENCES "issue_reports"("id") ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "issue_report_statuses" (
    "id" INTEGER,
    "issue_report_id" INTEGER,
    "update_time" NUMERIC NOT NULL,
    "status" TEXT NOT NULL CHECK("status" IN ('diterima', 'sedang diverifikasi',
                                'terverifikasi tidak Valid', 'diteruskan ke dinas terkait',
                                'dalam pengerjaan', 'solusi telah diimplementasikan', 'laporan berakhir tidak memuaskan',
                                'laporan berakhir memuaskan', 'laporan ditutup otomatis')),
    PRIMARY KEY ("id"),
    FOREIGN KEY ("issue_report_id") REFERENCES "issue_reports"("id") ON DELETE CASCADE
);

