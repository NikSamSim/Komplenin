from exceptions.app_exceptions import AuthenticationError, AuthorizationError

from models.dao.user_dao import UserDao
from models.entities.user import User
from controllers.session_controller import SessionController
from controllers.authorization_controller import AuthorizationController

from pathlib import Path
from PIL import Image
import os
from datetime import datetime
import uuid
class AuthenticationController:

    def cancel_registration() -> dict:
        SessionController.clear_pending_registration()
        return {"ok": True, "status" : 200}

    def cancel_forget_password() -> dict:
        SessionController.clear_pending_forget_password()
        return {"ok": True, "status" : 200}

    def login_as_citizen(national_id : str, password : str) -> dict:
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            if not national_id or not password:
                raise ValueError("National ID ataupun Password tidak lengkap")
            
            user = UserDao().find_user_by_national_id(national_id)

            if not user:
                raise AuthenticationError("NIK atau Kata Sandi Salah")
            
            if not user.get_is_registered():
                raise AuthenticationError("Akun belum diaktivasi. Silahkan Registrasi")
            
            if password != user.get_password():
                raise AuthenticationError("NIK atau Kata Sandi Salah")
           
            SessionController.login(user)
            return {"ok" : True, "status" : 200, "message" : f"Login sebagai {user.get_role()}\nSelamat Datang {user.get_name()}!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}

    def login_as_citizen_auto(national_id : str) -> dict:
        """
        Convenience method to auto-login a registered citizen by national_id without password.
        Intended for development/testing. Will only login if the user exists and is registered.
        """
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")

            if not national_id:
                raise ValueError("National ID harus diisi")

            user = UserDao().find_user_by_national_id(national_id)

            if not user:
                raise AuthenticationError("National ID tidak ditemukan")

            if not user.get_is_registered():
                raise AuthenticationError("User belum registrasi (aktivasi)")

            SessionController.login(user)
            return {"ok" : True, "status" : 200, "message" : f"Auto-login sebagai {user.get_role()} - {user.get_name()}"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}

    def login_as_government(government_id : str, password : str) -> dict:
        # Memproses upaya login sebagai citizen
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            if not government_id or not password:
                raise ValueError("Government ID ataupun Password tidak lengkap")
            
            user = UserDao().find_user_by_government_id(government_id)

            if not user or password != user.get_password():
                raise AuthenticationError("Government ID atau Password Salah")
            
            SessionController.login(user)

            return {"ok" : True, "status" : 200, "message" : f"Login sebagai {user.get_role()}\nSelamat Datang {user.get_name()}!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
        
    def logout() -> dict:
        # Memproses upaya logout
        if SessionController.get_user() is None:
            return {"ok": False, "status": 401, "message": "Anda belum login"}

        SessionController.logout()
        return {"ok": True, "status": 200, "message": "Logout berhasil"}

    def validate_registration(name : str, national_id : str, family_card_id : str, mother_name : str):
        # Memproses upaya registrasi (aktivasi akun)
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            if not name or not national_id or not family_card_id or not mother_name:
                raise ValueError("Isi data secara lengkap!")
            
            user = UserDao().find_user_by_national_id(national_id)
            
            if not user or user.get_family_card_id() != family_card_id or user.get_mother_name() != mother_name or name != user.get_name():
                raise AuthenticationError("Terdapat ketidaksesuaian data pengguna")
            
            if user.get_is_registered():
                raise AuthenticationError("User sudah registrasi (aktivasi), tidak perlu registrasi (aktivasi) lagi")
            SessionController.set_pending_registration(user)
            return {"ok" : True, "status" : 200, "message" : "Data Pengguna Sesuai, Silahkan Melanjutkan Proses Pembuatan Password"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}

    def update_password_after_registration_validation(new_password : str, validasi_new_password : str) -> dict:
        # Mengganti password dari forget password
        try:
            if not new_password or not validasi_new_password:
                raise ValueError("Isi data secara lengkap!")
            
            user = SessionController.get_pending_registration()

            if new_password != validasi_new_password:
                raise AuthenticationError("Password Baru Anda Tidak Sesuai")
            
            user.set_password(new_password)
            user.set_is_registered(True)
            UserDao().update(user)

            SessionController.clear_pending_registration()
            return {"ok" : True, "status" : 200, "message" : "Password Anda Berhasil Diganti!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
        
    def update_password_from_profile(old_password : str, new_password : str, validasi_new_password : str) -> dict:
        # Mengganti password dari profile
        try:
            if not old_password or not new_password or not validasi_new_password:
                raise ValueError("Isi data secara lengkap!")
            
            user = SessionController.get_user()

            if user.get_password() != old_password:
                raise AuthenticationError("Password Lama Anda Tidak Sesuai!")
            
            if new_password != validasi_new_password:
                raise AuthenticationError("Password Baru Anda Tidak Sesuai")
            
            user.set_password(new_password)

            UserDao().update(user)
            return {"ok" : True, "status" : 200, "message" : "Password Anda Berhasil Diganti!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
    
    def update_password_from_forget_password(new_password : str, validasi_new_password : str) -> dict:
        # Mengganti password dari forget password
        try:
            if not new_password or not validasi_new_password:
                raise ValueError("Isi data secara lengkap!")
            
            user = SessionController.get_pending_forget_password()

            if new_password != validasi_new_password:
                raise AuthenticationError("Password Baru Anda Tidak Sesuai")
            
            user.set_password(new_password)

            UserDao().update(user)

            SessionController.clear_pending_forget_password()
            return {"ok" : True, "status" : 200, "message" : "Password Anda Berhasil Diganti!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
        

    def validate_forget_password(national_id : str, mother_name : str) -> dict:
        try:
        # Memproses verifikasi ketika akan mengganti password
            if not national_id or not mother_name:
                raise ValueError("Isi data secara lengkap!")
            
            user = UserDao().find_user_by_national_id(national_id)

            if not user or user.get_mother_name() != mother_name:
                raise AuthenticationError("Tidak terdapat user dengan data tersebut")
            SessionController.set_pending_forget_password(user)
            return {"ok" : True, "status" : 200, "message" : "Data Valid, Silahkan Lanjut Membuat Password Baru"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}
    
    def get_current_user_profile() -> dict:
        try:
            AuthorizationController.require_role("citizen")
            user = SessionController.get_user()
        except AuthorizationError as e:
            return {"ok" : False, "status" : 403, "message" : str(e)}
        return {"ok" : True, "status" : 200, "user" : user.to_api_dict()}
    
    def delete_profile_picture() -> dict:
        """Menghapus foto profil pengguna saat ini"""
        try:
            AuthorizationController.require_role("citizen", "government")
            user = SessionController.get_user()
            
            if not user:
                raise AuthenticationError("User tidak ditemukan")
            
            current_path = user.get_image_path()
            if current_path and os.path.exists(current_path):
                try:
                    os.remove(current_path)
                except OSError:
                    pass 
            
            user.set_image_path(None)
            UserDao().update(user)
            
            return {"ok": True, "status": 200, "message": "Foto profil berhasil dihapus"}
            
        except AuthenticationError as e:
            return {"ok": False, "status": 401, "message": str(e)}
        except AuthorizationError as e:
            return {"ok": False, "status": 403, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}

    def update_profile_picture(selected_file) -> dict:
        # Memproses pergantian profile picture
        try:
            AuthorizationController.require_role("citizen", "government")

            user = SessionController.get_user()
            if user is None:
                raise AuthenticationError("User tidak ditemukan")
            
            if not selected_file:
                raise ValueError("Pastikan Anda melampirkan file")
            
            current = Path(__file__).resolve()
            src_root = current.parent.parent
            profile_pictures_images_dir = src_root / "database" / "images" / "profile_pictures"
            
            if not os.path.exists(profile_pictures_images_dir):
                os.makedirs(profile_pictures_images_dir)

            old_path = user.get_image_path()
            if old_path and os.path.exists(old_path):
                try:
                    os.remove(old_path)
                except OSError:
                    pass 

            unique_code = str(uuid.uuid4())[:8] 
            image_filename = f"{user.get_id()}_{unique_code}.jpg"
            img_path = profile_pictures_images_dir / image_filename

            with Image.open(selected_file) as img:
                img.load()
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                resized = img.resize((200, 200))
                
                resized.save(img_path, format="JPEG") 

            user.set_image_path(str(img_path))
            UserDao().update(user)

            return {"ok" : True, "status" : 200, "message" : "Foto profil berhasil diperbarui"}

        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except AuthorizationError as e:
            return {"ok" : False, "status" : 403, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}

    @staticmethod
    def check_registration_eligibility(name: str, national_id: str) -> dict:
        try:
            if not name or not national_id:
                raise ValueError("Nama dan NIK wajib diisi")
            user = UserDao().find_user_by_national_id(national_id)
            if not user:
                 raise AuthenticationError("NIK tidak ditemukan dalam database kependudukan.")
            if user.get_name().lower() != name.lower():
                 raise AuthenticationError("Nama tidak sesuai dengan NIK yang dimasukkan.")
            if user.get_is_registered():
                return {"ok": False, "status": 400, "message": "Akun dengan NIK ini sudah terdaftar. Silakan Login."}
            
            return {"ok": True, "status": 200, "message": "Boleh Lanjut"}
        except ValueError as e:
            return {"ok": False, "status": 400, "message": str(e)}
        except AuthenticationError as e:
            return {"ok": False, "status": 404, "message": str(e)}
        except Exception as e:
            return {"ok": False, "status": 500, "message": str(e)}
