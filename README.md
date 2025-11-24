# IF2150-2025-K01-G10-Komplenin
Cara melakukan seeding :
1. ke directory database
2. python seed.py

notes :
jangan di-commit

Akses Database :
1. Ke directory database
2. sqlite3 komplenin.db
3. .header on
4. .mode column
5. query sesuai keperluan

    contoh :
    SELECT "national_id", "password", "government_id", "role" FROM "users";

    penjelasan query : mengambil national_id, password, government_id, dan role dari setiap user yang ada di tabel users

    notes :
    .schema untuk melihat tabel apa saja yang ada di database / buka schema.sql
    jika belum ada folder images di database, bisa seed database ulang (jangan di-commit)

run software:
1. ke directory src
2. python main.py