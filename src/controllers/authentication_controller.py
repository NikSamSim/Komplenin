from exceptions.app_exceptions import AuthenticationError

from models.dao.user_dao import UserDao
from models.entities.user import User
from session_controller import SessionController
from authorization_controller import AuthorizationController

class AuthenticationController:
    def login_as_citizen(national_id : str, password : str):
        # Memproses upaya login sebagai citizen
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            if not national_id or not password:
                raise ValueError("National ID ataupun Password tidak lengkap")
            
            user = UserDao.find_user_by_national_id(national_id)

            if not user:
                raise AuthenticationError("National ID atau Password Salah")
            
            if not user.get_is_registered():
                raise AuthenticationError("User belum registrasi (aktivasi)")
                        
            if password != user.get_password():
                raise AuthenticationError("National ID atau Password Salah")
            
            SessionController.login(user)
            return {"ok" : True, "status" : 200, "message" : f"Login sebagai {user.get_role()}\nSelamat Datang {user.get_name()}!"}
        except ValueError as e:
            return {"ok" : False, "status": 400, "message" : str(e)}
        except AuthenticationError as e:
            return {"ok" : False, "status" : 401, "message" : str(e)}
        except Exception as e:
            return {"ok" : False, "status" : 500, "message" : str(e)}

    def login_as_government(government_id : str, password : str):
        # Memproses upaya login sebagai citizen
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            if not government_id or not password:
                raise ValueError("Government ID ataupun Password tidak lengkap")
            
            user = UserDao.find_user_by_government_id(government_id)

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

    def validate_registration(name : str, national_id : str, family_card_id : str, mother_name : str):
        # Memproses upaya registrasi (aktivasi akun)
        try:
            if SessionController.get_user() is not None:
                raise AuthenticationError("Anda masih login saat ini, silahkan logout terlebih dahulu")
            
            user = UserDao.find_user_by_national_id(national_id)
            
            if not name or not national_id or not family_card_id or not mother_name:
                raise ValueError("Government ID ataupun Password tidak lengkap")

            if not user or user.get_family_card_id() != family_card_id or user.get_mother_name() != mother_name or name != user.get_name():
                raise AuthenticationError("Terdapat ketidaksesuaian data pengguna")
            
            if user.get_is_registered():
                raise AuthenticationError("User sudah registrasi (aktivasi), tidak perlu registrasi (aktivasi) lagi")
            return {"ok" : True, "status" : 200, "message" : "Data Pengguna Sesuai, Silahkan Melanjutkan Proses Pembuatan Password"}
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

    def validate_forget_password(national_id : str, mother_name : str) -> User:
        # Memproses verifikasi ketika akan mengganti password

        # TODO:
        # 1. Cari di database user dengan parameter national_id
        # 2. cek apakah mother_name benar atau tidak
        # """
        user = UserDao.find_user_by_national_id(national_id)
        if not user:
            raise ValueError("Tidak terdapat user dengan national_id tersebut")
        
        if user.get_mother_name() != mother_name:
            raise ValueError("Mother name anda salah")
        
        return user

    def create_password(user : User, password : str, validasi_password : str):
        """
        Memproses pembuatan password (baik ketika pertama kali maupun ketika forget password)

        TODO:
        1. Validasi password dan validasi_password sama atau engga
        2. Set password di user jadi password
        3. Update di database pakai update dengan parameter user yang passwordnya telah diganti
        """
        if password != validasi_password:
            raise ValueError("Password-password anda tidak sesuai")
        
        user.set_password(password)

        UserDao.update(user)

    # Sebenarnya bisa langsung pake current user :/?
    
    def get_current_user_profile() -> User:
        """
        Memproses pengambilan data ketika akan menampilkan user di page profile

        TODO:
        1. Validasi role yang boleh pakai ini (pakai authorization controller)
        2. Pakai session untuk dapatin current_user
        """
        AuthorizationController.require_role("citizen")
        return SessionController.get_user()

    def update_profile_picture(selected_file):
        """
        Memproses perubahan profile picture

        TODO:
        1. Validasi format selected_file
        2. Pakai session untuk dapatin current_user
        3. Siapkan file path dan nama file
            format : <user_id>.jpg
            tempat penyimapanan : di database/images/profile_pictures
        4. Set image_path user yang didapatkan pada poin 2 dengan image_path baru
        5. update user di database
        """
    

