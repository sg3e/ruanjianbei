"""
Flask应用主入口 - 应用初始化、路由注册、CORS配置
"""

import os
import sys
import logging
from flask import Flask, send_from_directory
from flask_cors import CORS

# 设置 stdout 编码为 UTF-8
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from api_routes import api_bp


def create_app(debug: bool = True):
    """创建并配置Flask应用"""

    backend_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(backend_dir, '..', 'frontend')

    app = Flask(__name__,
        static_folder=frontend_dir,
        static_url_path=''
    )

    # 配置
    app.config.update(
        DEBUG=debug,
        JSON_SORT_KEYS=False,
        JSON_AS_ASCII=False,
        MAX_CONTENT_LENGTH=10 * 1024 * 1024,  # 最大请求体 10MB
    )

    # 配置日志
    if not app.debug:
        file_handler = logging.FileHandler('app.log')
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)

    # CORS配置 - 允许所有源的请求
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # 注册 API Blueprint
    app.register_blueprint(api_bp)

    # 前端页面路由
    @app.route('/')
    def index():
        return app.send_static_file('index.html')

    # 图片静态文件服务
    @app.route('/assets/images/<path:filename>')
    def serve_image(filename):
        assets_dir = os.path.join(backend_dir, 'assets', 'images')
        return send_from_directory(assets_dir, filename)

    # 健康检查端点
    @app.route('/health', methods=['GET'])
    def health_check():
        return {'status': 'ok', 'message': 'Clipboard Manager Running'}, 200

    return app


if __name__ == '__main__':
    app = create_app(debug=True)
    print('=' * 60)
    print('[Clipboard Manager] Backend Starting...')
    print('=' * 60)
    print('  URL:      http://localhost:5000')
    print('  API Base: http://localhost:5000/api')
    print('=' * 60)
    print('API Endpoints:')
    print('  GET    /api/setting              - Get config')
    print('  PUT    /api/setting              - Update config')
    print('  POST   /api/items                - Create item')
    print('  GET    /api/items                - List items')
    print('  DELETE /api/items/<id>           - Delete item')
    print('  PATCH  /api/items/<id>/pin       - Toggle pin')
    print('  POST   /api/cleanup              - Cleanup expired')
    print('  POST   /api/demo/reset?mode=XXX  - Demo management')
    print('=' * 60)
    print('Press Ctrl+C to stop')
    print('=' * 60)
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
