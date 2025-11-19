from models.dao.user_dao import UserDao
from models.entities.user import User
from session_controller import SessionController
from authorization_controller import AuthorizationController

class AuthenticationController:
    # Notes : Validasi bisa disesuaikan dengan error message yang diperlukan :)
    def login_as_citizen(national_id : str, password : str):
        """
        Memproses upaya login sebagai citizen

        TODO:
        1. Ambil dari database user dengan parameter national_id
        2. Lakukan validasi password
        3. Set session login
        """
        user = UserDao.find_user_by_national_id(national_id)
        if not user:
            raise ValueError("User tidak terdata")
        
        if not user.get_is_registered():
            raise ValueError("User belum registrasi (aktivasi)")
        
        if password != user.get_password():
            raise ValueError("Password anda salah")
        
        # udah berhasil
        SessionController.login(user)

    def login_as_government(government_id : str, password : str):
        """
        Memproses upaya login sebagai citizen

        TODO:
        1. Ambil dari database user dengan parameter government_id
        2. Lakukan validasi password
        3. Set session login
        """
        user = UserDao.find_user_by_government_id(government_id)
        if not user:
            raise ValueError("User tidak terdata")
        
        if password != user.get_password():
            raise ValueError("Password anda salah")
        
        SessionController.login(user)

    def validate_registration(name : str, national_id : str, family_card_id : str, mother_name : str):
        """
        Memproses upaya registrasi (aktivasi akun)

        TODO:
        1. Cari di database user dengan parameter national_id
        2. cek is_registered-nya
        3. cek juga nantinya family_card_id dll (kalo is_registered = 0)
        """
        user = UserDao.find_user_by_national_id(national_id)

        if not user:
            raise ValueError("User tidak terdata")
        
        if user.get_is_registered():
            raise ValueError("User sudah registrasi (aktivasi), tidak perlu registrasi (aktivasi) lagi")
        
        if user.get_family_card_id() != family_card_id:
            raise ValueError("Family card id salah")
        
        if user.get_mother_name() != mother_name:
            raise ValueError("Mother name anda salah")
        
        
        # udah berhasil
        SessionController.login(user)

    def logout():
        """
        Memproses upaya logout

        TODO:
        1. Set session logout
        """
        if not SessionController.get_user():
            SessionController.logout()
        else:
            raise ValueError("Anda belum login")
        
    # Warga
    
    def validate_forget_password(national_id : str, mother_name : str) -> User:
        """
        Memproses verifikasi ketika akan mengganti password

        TODO:
        1. Cari di database user dengan parameter national_id
        2. cek apakah mother_name benar atau tidak
        """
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
    

