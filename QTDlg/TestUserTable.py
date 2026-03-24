from SQLiteControl.UserTable import *
user_dao = UserDAO()

# 添加用户
user_dao.add_user("john_doe", "securepassword", "john1@example.com")

# 验证密码
user = user_dao.verify_password("john_doe", "securepassword")
if user:
    print(f"User authenticated: {user.username}")
else:
    print("Authentication failed")

# 关闭会话
user_dao.close_session()