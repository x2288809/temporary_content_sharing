import sqlite3
import random
import string
import os  # 新增：导入os模块
from datetime import datetime, timedelta
from config import DATABASE, TOKEN_LENGTH, EXPIRE_HOURS, DATA_DIR  # 新增DATA_DIR

def init_db():
    """初始化数据库表（先创建data文件夹，再初始化表）"""
    # 新增：创建data文件夹（不存在则创建）
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS temp_content
                 (token TEXT PRIMARY KEY, 
                  content TEXT NOT NULL, 
                  create_time TEXT NOT NULL, 
                  expire_time TEXT NOT NULL, 
                  query_count INTEGER DEFAULT 0)''')
    conn.commit()
    conn.close()

def generate_unique_token():
    """生成指定长度的唯一随机口令（大写字母+数字）"""
    characters = string.ascii_uppercase + string.digits
    token = ''.join(random.choice(characters) for _ in range(TOKEN_LENGTH))
    
    # 检查口令唯一性
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT 1 FROM temp_content WHERE token=?", (token,))
    if c.fetchone():
        conn.close()
        return generate_unique_token()  # 重复则递归生成
    conn.close()
    return token

def insert_temp_content(content):
    """插入临时内容，返回口令和时间信息"""
    token = generate_unique_token()
    now = datetime.now()
    create_time = now.strftime('%Y-%m-%d %H:%M:%S')
    expire_time = (now + timedelta(hours=EXPIRE_HOURS)).strftime('%Y-%m-%d %H:%M:%S')
    
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("""
        INSERT INTO temp_content (token, content, create_time, expire_time)
        VALUES (?, ?, ?, ?)
    """, (token, content, create_time, expire_time))
    conn.commit()
    conn.close()
    
    return {
        "token": token,
        "create_time": create_time,
        "expire_time": expire_time
    }

def is_token_expired(token):
    """检查口令是否过期"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT expire_time FROM temp_content WHERE token=?", (token,))
    result = c.fetchone()
    conn.close()
    
    if not result:
        return True
    expire_time = datetime.strptime(result[0], '%Y-%m-%d %H:%M:%S')
    return datetime.now() > expire_time

def query_temp_content(token):
    """查询口令对应的内容，并更新查询次数"""
    if is_token_expired(token):
        return None
    
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    # 查询基础信息
    c.execute("""
        SELECT content, create_time, expire_time, query_count 
        FROM temp_content WHERE token=?
    """, (token,))
    result = c.fetchone()
    if not result:
        conn.close()
        return None
    
    # 更新查询次数
    content, create_time, expire_time, query_count = result
    new_count = query_count + 1
    c.execute("UPDATE temp_content SET query_count=? WHERE token=?", (new_count, token))
    conn.commit()
    conn.close()
    
    return {
        "content": content,
        "create_time": create_time,
        "expire_time": expire_time,
        "query_count": new_count
    }

def clean_expired_data():
    """清理过期数据"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    c.execute("DELETE FROM temp_content WHERE expire_time < ?", (now,))
    conn.commit()
    conn.close()