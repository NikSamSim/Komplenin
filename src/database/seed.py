import sqlite3
import random
import os
import shutil
from PIL import Image
from pathlib import Path
from faker import Faker
from faker.providers import BaseProvider
import faker_edu
import uuid
# Path
profile_pictures_images_dir = Path("../database/images/profile_pictures/")
issue_reports_images_dir = Path("../database/images/issue_reports/")
database_path = Path("../database/komplenin.db")
schema_path = Path("../database/schema.sql")

# Reset Everything
if os.path.exists(profile_pictures_images_dir):
    shutil.rmtree(profile_pictures_images_dir)

if os.path.exists(issue_reports_images_dir):
    shutil.rmtree(issue_reports_images_dir)

if os.path.exists(database_path):
    os.remove(database_path)


class CustomProvider(BaseProvider):
    def reports_category(self) -> str:
        category = ['fasilitas umum', 'lingkungan', 'lalu lintas',
                    'transportasi', 'administrasi', 'lainnya']
        return fake.random_element(category)
    
    def family_card_id(self) -> str:
        min_value = 10**15
        max_value = 10**16 - 1
        return str(random.randint(min_value, max_value))

    def government_id(self) -> str:
        min_value = 10**10
        max_value = 10**11 - 1
        return str(random.randint(min_value, max_value))

    
# Generate fake data
fake = Faker("id_ID")
fake.add_provider(CustomProvider)
fake.add_provider(faker_edu.Provider)
# user
users = []
citizen_ids = []
registered_citizen_ids = []
for i in range (1, 41):
    role = random.choice(['citizen', 'government'])
    has_profile_picture = random.choice([True, False])
    image_path = None
    if has_profile_picture:
            image = Image.new(mode = "RGB", size = (200, 200),
                        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
            # image format : <user_id>.jpg
            # Make sure the directory exists
            if not os.path.exists(profile_pictures_images_dir):
                os.makedirs(profile_pictures_images_dir)
            image_filename = f"{i}.jpg"
            image_path = profile_pictures_images_dir / image_filename
            image.save(image_path)


    if role == "citizen":
        is_registered = fake.boolean()
        password = None
        if is_registered:
            password = fake.password()
            registered_citizen_ids.append(i)
        user = {
            "national_id" : fake.ssn(),
            "government_id" : None,
            "mother_name" : fake.name_female(),
            "family_card_id" : fake.family_card_id(),
            "name" : fake.name() + f"_{uuid.uuid4().hex[:4]}",
            "password" : password,
            "role" : role,
            "image_path" : str(image_path),
            "is_registered" : is_registered
        }
        citizen_ids.append(i)
    else:
        user = {
            "national_id" : None,
            "government_id" : fake.government_id(),
            "mother_name" : None,
            "family_card_id" : None,
            "name" : fake.institution_name() + f"_{uuid.uuid4().hex[:4]}",
            "password" : fake.password(),
            "role" : role,
            "image_path" : str(image_path),
            "is_registered" : True
        }
    users.append(user)

# issue_report
issue_reports = []
for i in range (50):
    # creating image for each
    image = Image.new(mode = "RGB", size = (200, 200),
                        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    
    # image format : <uuid>_<upload_time>.jpg
    upload_time = fake.date_time_between(start_date= "-2y", end_date= "now")
    
    # Make sure the directory exists
    if not os.path.exists(issue_reports_images_dir):
        os.makedirs(issue_reports_images_dir)

    image_filename = f"{uuid.uuid4()}_{upload_time.strftime('%Y%m%d_%H%M%S')}.jpg"
    image_path = issue_reports_images_dir / image_filename
    image.save(image_path)

    # Preparing the dictionary
    issue_report = {
        "user_id" : random.choice(registered_citizen_ids),
        "title" : fake.sentence(),
        "description" : fake.paragraph(nb_sentences = 3),
        "category" : fake.reports_category(),
        "location" : fake.address(),
        "upload_time" : upload_time,
        "image_path" : str(image_path)
    }
    issue_reports.append(issue_report)

# comments
comments = []
for i in range (len(issue_reports)):
    report_created_time = issue_reports[i]["upload_time"]
    for _ in range (random.randint(0, 4)):
        comment = {
            "user_id" : random.choice(registered_citizen_ids),
            "issue_report_id" : i + 1,
            "upload_time" : fake.date_time_between(start_date=report_created_time, end_date="now"),
            "content" : fake.paragraph(nb_sentences = 2)
        }
        comments.append(comment)

# support_vote
support_votes = []
for i in range (len(issue_reports)):
    # decide how many voters
    voters_id = random.sample(registered_citizen_ids, k = random.randint(0, len(registered_citizen_ids)))
    for id in voters_id:
        support_vote = {
            "user_id" : id,
            "issue_report_id" : i + 1,
        }
        support_votes.append(support_vote)

# issue_report_status
status = ['diterima', 'sedang diverifikasi',
        'terverifikasi tidak Valid', 'diteruskan ke dinas terkait',
        'dalam pengerjaan', 'solusi telah diimplementasikan', 'laporan berakhir tidak memuaskan',
        'laporan berakhir memuaskan', 'laporan ditutup otomatis']

issue_report_statuses = []
final_statuses = []
for i in range (len(issue_reports)):
    # for starter
    update_time = issue_reports[i]["upload_time"]
    # decide how many status (only from Diterima -> Dalam Pengerjaan for starter)
    count = random.randint(1, 6)
    for j in range (count):
        issue_report_status = {
            "issue_report_id" : i + 1,
            "update_time" : update_time,
            "status" : status[j],
        }
        issue_report_statuses.append(issue_report_status)
        update_time = fake.date_time_between(start_date = update_time, end_date= "now")
    final_statuses.append(status[count - 1])

# solution_vote
solution_votes = []
for i in range (len(issue_reports)):
    # decide how many voters
    if final_statuses[i] != "solusi telah diimplementasikan":
        continue

    voters_id = random.sample(registered_citizen_ids, k = random.randint(0, len(registered_citizen_ids)))
    for id in voters_id:
        up_vote = random.choice([True, False])
        solution_vote = {
            "user_id" : id,
            "issue_report_id" : i + 1,
            "vote_type" : random.choice([1, -1]) # 1 for upvote while -1 for downvote
        }
        solution_votes.append(solution_vote)
        
# Seed the database
with sqlite3.connect(database_path) as connection:

    # Create a cursor object
    cursor = connection.cursor()

    # Execute schema
    with open(schema_path, "r") as schema:
        cursor.executescript(schema.read())
    
    # Inserting fake data to users table
    seeding_users_query = ("""
        INSERT INTO 'users'
                    (national_id, government_id, mother_name, family_card_id,
                    name, password, role, image_path, is_registered)
            VALUES
                    (:national_id, :government_id, :mother_name, :family_card_id,
                    :name, :password, :role, :image_path, :is_registered)
        """)
    cursor.executemany(seeding_users_query, users)

    # Inserting fake data to issue_reports table
    seeding_issue_reports = ("""
        INSERT INTO 'issue_reports'
                    (user_id, title, description, category, location, upload_time, image_path)
            VALUES
                    (:user_id, :title, :description, :category, :location, :upload_time, :image_path)
    """)
    cursor.executemany(seeding_issue_reports, issue_reports)

    # Inserting fake data to comments table
    seeding_comments = ("""
        INSERT INTO 'comments'
                    (user_id, issue_report_id, upload_time, content)
            VALUES
                    (:user_id, :issue_report_id, :upload_time, :content)
    """)
    cursor.executemany(seeding_comments, comments)

    # Inserting fake data to support_votes table
    seeding_support_votes = ("""
        INSERT INTO 'support_votes'
                    (user_id, issue_report_id)
            VALUES
                    (:user_id, :issue_report_id)
    """)
    cursor.executemany(seeding_support_votes, support_votes)

    # Inserting fake data to solution_votes table
    seeding_solution_votes = ("""
        INSERT INTO 'solution_votes'
                    (user_id, issue_report_id, vote_type)
            VALUES
                    (:user_id, :issue_report_id, :vote_type)
    """)
    cursor.executemany(seeding_solution_votes, solution_votes)

    # Inserting fake data to issue_reports_statuses table
    seeding_issue_reports_statuses = ("""
        INSERT INTO 'issue_report_statuses'
                    (issue_report_id, update_time, status)
            VALUES
                    (:issue_report_id, :update_time, :status)
    """)
    cursor.executemany(seeding_issue_reports_statuses, issue_report_statuses)

    connection.commit()