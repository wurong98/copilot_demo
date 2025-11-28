from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime
from user_agents import parse
import os

app = Flask(__name__)
CORS(app)  # 允许跨域访问

# 数据库文件路径
DB_PATH = 'visitors.db'

def init_db():
    """初始化数据库,创建访客表"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT NOT NULL,
            visit_time TEXT NOT NULL,
            user_agent TEXT NOT NULL,
            browser TEXT,
            os TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_client_ip():
    """获取客户端真实IP地址"""
    if request.headers.get('X-Forwarded-For'):
        # 如果通过代理,获取真实IP
        ip = request.headers.get('X-Forwarded-For').split(',')[0]
    elif request.headers.get('X-Real-IP'):
        ip = request.headers.get('X-Real-IP')
    else:
        ip = request.remote_addr
    return ip

@app.route('/api/visit', methods=['POST'])
def record_visit():
    """记录访客信息"""
    try:
        # 获取访客信息
        ip_address = get_client_ip()
        visit_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        user_agent_string = request.headers.get('User-Agent', '')
        
        # 解析浏览器和操作系统信息
        user_agent = parse(user_agent_string)
        browser = f"{user_agent.browser.family} {user_agent.browser.version_string}"
        os_info = f"{user_agent.os.family} {user_agent.os.version_string}"
        
        # 存入数据库
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO visitors (ip_address, visit_time, user_agent, browser, os)
            VALUES (?, ?, ?, ?, ?)
        ''', (ip_address, visit_time, user_agent_string, browser, os_info))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': '访问记录成功'
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """获取访客统计信息"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # 获取总访问人数
        cursor.execute('SELECT COUNT(*) FROM visitors')
        total_visits = cursor.fetchone()[0]
        
        # 获取访问记录列表(按时间倒序)
        cursor.execute('''
            SELECT id, ip_address, visit_time, browser, os
            FROM visitors
            ORDER BY visit_time DESC
            LIMIT 100
        ''')
        visitors = cursor.fetchall()
        
        conn.close()
        
        # 格式化数据
        visitor_list = []
        for visitor in visitors:
            visitor_list.append({
                'id': visitor[0],
                'ip': visitor[1],
                'time': visitor[2],
                'browser': visitor[3],
                'os': visitor[4]
            })
        
        return jsonify({
            'success': True,
            'total_visits': total_visits,
            'visitors': visitor_list
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    # 初始化数据库
    init_db()
    print('数据库初始化完成')
    print('服务器启动在 http://localhost:5000')
    app.run(debug=True, host='0.0.0.0', port=5000)
