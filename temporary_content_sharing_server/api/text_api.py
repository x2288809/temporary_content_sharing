from flask import Blueprint, request, jsonify
from db.db_operations import init_db, clean_expired_data, insert_temp_content, query_temp_content

# 创建蓝图，用于注册接口
text_bp = Blueprint('text_api', __name__, url_prefix='/api')

@text_bp.route('/generate', methods=['POST'])
def generate_token():
    """生成口令接口"""
    init_db()
    clean_expired_data()
    
    # 参数校验
    req_data = request.get_json()
    if not req_data or 'content' not in req_data:
        return jsonify({
            "code": 400,
            "msg": "参数错误：请传入content字段",
            "data": None
        }), 400
    
    content = req_data['content'].strip()
    if not content:
        return jsonify({
            "code": 400,
            "msg": "内容不能为空",
            "data": None
        }), 400
    
    # 插入数据
    try:
        result = insert_temp_content(content)
        query_link = f"{request.host_url}api/query?token={result['token']}"
        return jsonify({
            "code": 200,
            "msg": "口令生成成功",
            "data": {
                **result,  # 解构token、create_time、expire_time
                "query_link": query_link,
                "tips": "内容24小时后自动清除，请勿存储敏感信息"
            }
        }), 200
    except Exception as e:
        return jsonify({
            "code": 500,
            "msg": f"服务器错误：{str(e)}",
            "data": None
        }), 500

@text_bp.route('/query', methods=['GET', 'POST'])
def query_content():
    """查询内容接口（兼容GET/POST）"""
    init_db()
    clean_expired_data()
    
    # 获取口令参数
    if request.method == 'GET':
        token = request.args.get('token', '').strip()
    else:
        req_data = request.get_json() or {}
        token = req_data.get('token', '').strip()
    
    # 参数校验
    if not token or len(token) != 4:
        return jsonify({
            "code": 400,
            "msg": "参数错误：请传入4位有效口令",
            "data": None
        }), 400
    
    # 查询数据
    try:
        result = query_temp_content(token)
        if not result:
            return jsonify({
                "code": 404,
                "msg": "口令已过期或不存在",
                "data": None
            }), 404
        
        return jsonify({
            "code": 200,
            "msg": "查询成功",
            "data": {
                **result,
                "token": token
            }
        }), 200
    except Exception as e:
        return jsonify({
            "code": 500,
            "msg": f"服务器错误：{str(e)}",
            "data": None
        }), 500

@text_bp.route('/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    from datetime import datetime
    return jsonify({
        "code": 200,
        "msg": "服务正常",
        "data": {"timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    }), 200