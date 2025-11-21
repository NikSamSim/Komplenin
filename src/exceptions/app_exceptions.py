# Errors:
"""
401 : AuthenticationError
403 : AuthorizationError
422 : BusinessLogicError
400 : ValueError
500 : Exception

"""
class AuthorizationError(Exception):
    """Ketika user tidak punya akses."""
    pass

class BusinessLogicError(Exception):
    """Kesalahan logic kayak laporan sudah ditutup dan lain-lain"""
    pass

class AuthenticationError(Exception):
    """Exception untuk kegagalan login (salah password/user tidak ada)"""
    pass