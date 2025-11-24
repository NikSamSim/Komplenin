from models.entities.user import User

class SessionController:
    _current_user = None
    _pending_registration = None
    _pending_forget_password = None

    @classmethod
    def login(cls, user : User):
        cls._current_user = user

    @classmethod
    def logout(cls):
        cls._current_user = None
    
    @classmethod
    def get_user(cls):
        return cls._current_user

    @classmethod
    def get_user_role(cls):
        if cls._current_user is not None: 
            return cls._current_user.get_role()
        return "guest"
    
    # Bagian pending registration
    @classmethod
    def set_pending_registration(cls, user : User):
        cls._pending_registration = user

    @classmethod
    def get_pending_registration(cls):
        return cls._pending_registration
    
    @classmethod
    def clear_pending_registration(cls):
        cls._pending_registration = None

    # Bagian pending forget password
    @classmethod
    def set_pending_forget_password(cls, user : User):
        cls._pending_forget_password = user

    @classmethod
    def get_pending_forget_password(cls):
        return cls._pending_forget_password
    
    @classmethod
    def clear_pending_forget_password(cls):
        cls._pending_forget_password = None