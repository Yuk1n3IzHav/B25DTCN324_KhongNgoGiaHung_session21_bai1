import bcrypt


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )


password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))

# 1. Không lưu mật khẩu trực tiếp: Nếu database bị lộ, hacker có thể đọc và sử dụng ngay mật khẩu của người dùng.
# 2. Hash khác nhau: Bcrypt sử dụng Salt ngẫu nhiên mỗi lần băm, nên cùng mật khẩu vẫn cho hash khác nhau.
# 3. Salt chống Rainbow Table: Salt làm mỗi mật khẩu có một hash riêng, khiến các bảng Rainbow Table được tạo sẵn khó sử dụng để dò mật khẩu.