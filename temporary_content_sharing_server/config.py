import os

# 数据库配置：指定到运行目录下的data文件夹
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # 项目根目录
DATA_DIR = os.path.join(BASE_DIR, 'data')             # data文件夹路径
DATABASE = os.path.join(DATA_DIR, 'temp_text.db')     # 数据库文件路径

# 服务配置
HOST = '0.0.0.0'
PORT = 5000
DEBUG = True  # 生产环境改为False

# 业务配置
TOKEN_LENGTH = 4  # 口令长度
EXPIRE_HOURS = 24  # 过期时间（小时）