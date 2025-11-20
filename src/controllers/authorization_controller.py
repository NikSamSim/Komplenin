from exceptions.app_exceptions import *
from controllers.session_controller import SessionController

class AuthorizationController:
    @staticmethod
    def require_role(*allowed_roles):
        user = SessionController.get_user()
        if not user:
            raise AuthorizationError("Harus login terlebih dahulu")
        if user.get_role() not in allowed_roles:
            raise AuthorizationError(f"Role {user.get_role()} tidak punya izin untuk aksi ini")