from flask import Flask
from flask_cors import CORS
from api.text_api import text_bp
from config import HOST, PORT, DEBUG
from db.db_operations import init_db

app = Flask(__name__)

# 【兜底跨域配置】开发环境允许所有域名跨域（避免遗漏）
CORS(app, supports_credentials=True)  # supports_credentials解决前端带cookie的情况

# 注册蓝图
app.register_blueprint(text_bp)

init_db()

if __name__ == '__main__':
    # 强制指定端口，避免配置文件错误
    app.run(host='0.0.0.0', port=5000, debug=True)