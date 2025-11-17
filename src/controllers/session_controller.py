from models.entities.user import User

class SessionController:
    _current_user = None

    @classmethod
    def login(cls, user : User):
        cls._current_user = user

    @classmethod
    def logout(cls):
        cls._current_user = None
    
    @classmethod
    def get_user(cls):
        return cls._current_user