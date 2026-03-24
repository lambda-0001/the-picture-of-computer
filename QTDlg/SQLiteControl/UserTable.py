import hashlib
import os
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker,declarative_base
from datetime import datetime, timezone
# 以下代码都是用智谱清言生成的，未做任何修改,我只是加入了适当的注释
# 使用前需要安装sqlalchemy，安装方法：pip install sqlalchemy
# 如果上述安装较慢，请在上面代码后加上国内pip镜像源，最后安装sqlalchemy的命令就像这样：
# pip install sqlalchemy -i https://pypi.tuna.tsinghua.edu.cn/simple

# 定义模型
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    # 定义各个字段，这个id是自增长的主键
    id = Column(Integer, primary_key=True)
    # 用户名，必须唯一，不能为空
    username = Column(String, unique=True, nullable=False)
    # 密码，不能为空
    password_hash = Column(String, nullable=False)
    # 电子邮件，必须唯一，不能为空
    email = Column(String, unique=True, nullable=False)
    # 创建时间，自动生成
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    # 设置密码，使用PBKDF2算法进行加密，不用明文
    def set_password(self, password):
        salt = os.urandom(16)
        salt_hex = salt.hex()
        pwdhash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)
        pwdhash_hex = pwdhash.hex()
        self.password_hash = f"{salt_hex}${pwdhash_hex}"
    # 检查密码，使用相同的PBKDF2算法进行解密
    def check_password(self, password):
        salt, pwdhash_hex = self.password_hash.split("$", 1)
        salt = bytes.fromhex(salt)
        pwdhash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)
        return pwdhash.hex() == pwdhash_hex


# 创建数据库引擎，可以echo=False关闭引擎日志
engine = create_engine("sqlite:///DataBase/login.db", echo=True)
Base.metadata.create_all(engine)

# 创建Session类
Session = sessionmaker(bind=engine)


class UserDAO:
    def __init__(self):
        self.session = Session()

    def add_user(self, username, password, email):
        """添加用户

        Args:
            username (_type_): _description_
            password (_type_): _description_
            email (_type_): _description_
        """
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        try:
            
            self.session.add(new_user)
            self.session.commit()
        except Exception as e:
            print(f"Error adding user: {e}")
            self.session.rollback()
        

    def get_user_by_username(self, username):
        """根据用户名得到当前用户

        Args:
            username (_type_): _description_

        Returns:
            _type_: 返回的是User数据类型
        """
        return self.session.query(User).filter_by(username=username).first()

    def get_user_by_email(self, email):
        """根据email得到信息

        Args:
            email (_type_): _description_

        Returns:
            _type_: _description_
        """
        return self.session.query(User).filter_by(email=email).first()

    def verify_password(self, username, password):
        """检查当前用户名与密码是否正确

        Args:
            username (_type_): _description_
            password (_type_): _description_

        Returns:
            _type_: 成功登录返回User对象，失败返回None
        """
        user = self.get_user_by_username(username)
        if user and user.check_password(password):
            return user
        return None

    def close_session(self):
        self.session.close()


# 使用示例
if __name__ == "__main__":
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
