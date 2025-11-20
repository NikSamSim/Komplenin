from .base_dao import BaseDao
from ..entities.user import User

class UserDao(BaseDao):
    # Updating from profile
    def update(self, user : User):
        record = user.to_record()
        query = """
                UPDATE "users"
                SET    "national_id" = ?, "government_id" = ?, "mother_name" = ?,
                        "family_card_id" = ?, "name" = ?, "password" = ?,
                        "role" = ?, "image_path" = ?, "is_registered" = ?
                WHERE "id" = ?
                """
        try:
            self.execute(query, (record["national_id"], record["government_id"],
                                record["mother_name"], record["family_card_id"],
                                record["name"], record["password"], record["role"],
                                record["image_path"], record["is_registered"], user.get_id()))
        except Exception as e:
            raise RuntimeError("Failed update user") from e
        
    # Getting current user data
    def get_current_user_data(self, current_user_id : int):
        query = """
                SELECT *
                FROM   "users"
                WHERE  "id" = ?
                """
        try:
            return User(self.fetch_one(query, (current_user_id,)))
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create User objects") from e
            
    def find_user_by_national_id (self, national_id : str):
        query = """
                SELECT *
                FROM "users"
                WHERE "national_id" = ?
                """
        try:
            return User(self.fetch_one(query, (national_id,)))
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create User objects") from e

    def find_user_by_government_id (self, government_id : str):
        query = """
                SELECT *
                FROM "users"
                WHERE "government_id" = ?
                """
        try:
            return User(self.fetch_one(query, (government_id,)))
        except Exception as e:
            raise RuntimeError ("[MODEL ERROR] Failed to create User objects") from e