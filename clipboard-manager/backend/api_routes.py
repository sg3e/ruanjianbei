"""
API路由模块 - 8个REST API端点的实现
"""

import os
from io import BytesIO
from datetime import datetime
from flask import Blueprint, request, jsonify, current_app
from PIL import Image

from database import db
from models import ClipboardItem, SystemConfig, ImageProcessor

# 创建 Blueprint
api_bp = Blueprint('api', __name__, url_prefix='/api')


def make_response_json(code: int, msg: str, data=None) -> dict:
    """生成统一的JSON响应"""
    return {
        'code': code,
        'msg': msg,
        'data': data if code == 0 else None
    }


# ========== 1. GET /api/setting - 获取配置 ==========

@api_bp.route('/setting', methods=['GET'])
def get_setting():
    """获取系统配置"""
    try:
        config_dict = db.get_all_config()
        config = SystemConfig.format_config(config_dict)
        return jsonify(make_response_json(0, '成功', config))
    except Exception as e:
        current_app.logger.error(f'获取配置失败: {str(e)}')
        return jsonify(make_response_json(500, '数据库错误', None)), 500


# ========== 2. PUT /api/setting - 更新配置 ==========

@api_bp.route('/setting', methods=['PUT'])
def put_setting():
    """更新系统配置"""
    try:
        data = request.get_json()

        if not data or 'retention_days' not in data:
            return jsonify(make_response_json(400, '缺少必要参数: retention_days', None)), 400

        retention_days = data['retention_days']

        # 验证参数
        is_valid, error_msg = SystemConfig.validate_retention_days(retention_days)
        if not is_valid:
            return jsonify(make_response_json(400, error_msg, None)), 400

        # 保存配置
        db.set_config('retention_days', str(retention_days))
        config_dict = db.get_all_config()
        config = SystemConfig.format_config(config_dict)

        return jsonify(make_response_json(0, '配置已更新', config))
    except Exception as e:
        current_app.logger.error(f'更新配置失败: {str(e)}')
        return jsonify(make_response_json(500, '数据库错误', None)), 500


# ========== 3. POST /api/items - 创建剪贴项目 ==========

@api_bp.route('/items', methods=['POST'])
def create_item():
    """创建新的剪贴项目（支持文本和图片）"""
    try:
        # 获取配置的保留天数
        retention_days_str = db.get_config('retention_days')
        retention_days = int(retention_days_str) if retention_days_str else 3

        content_type = request.form.get('content_type')

        if not content_type:
            return jsonify(make_response_json(400, '缺少参数: content_type', None)), 400

        if content_type == 'text':
            # 文本类型
            text_content = request.form.get('text_content')

            # 验证文本
            is_valid, error_msg = ClipboardItem.validate_text(text_content or '')
            if not is_valid:
                return jsonify(make_response_json(400, error_msg, None)), 400

            # 保存到数据库
            item_id = db.add_item(
                content_type='text',
                text_content=text_content,
                retention_days=retention_days
            )

            item = db.get_item(item_id)
            return jsonify(make_response_json(0, '文本已保存', ClipboardItem.format_item(item))), 201

        elif content_type == 'image':
            # 图片类型
            if 'file' not in request.files:
                return jsonify(make_response_json(400, '缺少图片文件', None)), 400

            file = request.files['file']
            if file.filename == '':
                return jsonify(make_response_json(400, '图片文件为空', None)), 400

            # 读取文件内容到内存
            file_data = file.read()
            file_size = len(file_data)
            content_type_header = file.content_type or 'application/octet-stream'

            # 验证图片
            is_valid, error_msg = ClipboardItem.validate_image(file_size, content_type_header)
            if not is_valid:
                if file_size > ClipboardItem.MAX_IMAGE_SIZE:
                    return jsonify(make_response_json(413, error_msg, None)), 413
                else:
                    return jsonify(make_response_json(415, error_msg, None)), 415

            # 保存到数据库（先获取ID）
            temp_item_id = db.add_item(
                content_type='image',
                image_path='',  # 临时
                retention_days=retention_days
            )

            # 处理图片：保存原图和缩略图
            assets_dir = os.path.join(os.path.dirname(__file__), 'assets', 'images')
            os.makedirs(assets_dir, exist_ok=True)

            image_filename = ImageProcessor.get_image_filename(temp_item_id)
            image_path = os.path.join(assets_dir, image_filename)

            # 保存原图
            with open(image_path, 'wb') as f:
                f.write(file_data)

            # 生成缩略图
            try:
                img = Image.open(BytesIO(file_data))
                img.thumbnail(ImageProcessor.get_thumbnail_size(), Image.Resampling.LANCZOS)
                
                thumbnail_filename = ImageProcessor.get_image_filename(temp_item_id, is_thumbnail=True)
                thumbnail_path = os.path.join(assets_dir, thumbnail_filename)
                img.save(thumbnail_path, 'JPEG', quality=85)

                thumbnail_relative_path = ImageProcessor.get_image_path(temp_item_id, is_thumbnail=True)
            except Exception as e:
                current_app.logger.error(f'生成缩略图失败: {str(e)}')
                thumbnail_relative_path = None

            # 更新数据库中的图片路径（在实现update_item方法后）
            conn = db.get_connection()
            cursor = conn.cursor()
            try:
                image_relative_path = ImageProcessor.get_image_path(temp_item_id)
                cursor.execute('''
                    UPDATE clipboard_items SET image_path = ?, image_thumbnail = ? WHERE id = ?
                ''', (image_relative_path, thumbnail_relative_path, temp_item_id))
                conn.commit()
            finally:
                conn.close()

            item = db.get_item(temp_item_id)
            return jsonify(make_response_json(0, '图片已保存', ClipboardItem.format_item(item))), 201

        else:
            return jsonify(make_response_json(400, '不支持的content_type', None)), 400

    except Exception as e:
        current_app.logger.error(f'创建项目失败: {str(e)}')
        return jsonify(make_response_json(500, '服务器错误', None)), 500


# ========== 4. GET /api/items - 获取项目列表 ==========

@api_bp.route('/items', methods=['GET'])
def get_items():
    """获取剪贴项目列表（支持搜索和分页）"""
    try:
        keyword = request.args.get('keyword', '')
        limit = int(request.args.get('limit', 100))
        offset = int(request.args.get('offset', 0))

        # 参数验证
        if limit > 1000:
            limit = 1000
        if offset < 0:
            offset = 0

        # 获取项目
        items = db.get_items(keyword=keyword or None, limit=limit, offset=offset)
        formatted_items = [ClipboardItem.format_item(item) for item in items]

        return jsonify(make_response_json(0, '成功', {
            'items': formatted_items,
            'count': len(formatted_items)
        }))
    except Exception as e:
        current_app.logger.error(f'获取项目列表失败: {str(e)}')
        return jsonify(make_response_json(500, '数据库错误', None)), 500


# ========== 5. DELETE /api/items/<id> - 删除项目 ==========

@api_bp.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id: int):
    """删除剪贴项目"""
    try:
        # 获取项目信息（用于获取图片路径）
        item = db.get_item(item_id)
        if not item:
            return jsonify(make_response_json(404, '项目不存在', None)), 404

        # 删除数据库记录
        db.delete_item(item_id)

        # 删除图片文件
        if item['content_type'] == 'image':
            for img_path in [item['image_path'], item['image_thumbnail']]:
                if img_path:
                    full_path = os.path.join(os.path.dirname(__file__), img_path)
                    try:
                        if os.path.exists(full_path):
                            os.remove(full_path)
                    except Exception as e:
                        current_app.logger.warning(f'删除图片失败: {full_path}, {str(e)}')

        return jsonify(make_response_json(0, '项目已删除', None))
    except Exception as e:
        current_app.logger.error(f'删除项目失败: {str(e)}')
        return jsonify(make_response_json(500, '服务器错误', None)), 500


# ========== 6. PATCH /api/items/<id>/pin - 切换置顶 ==========

@api_bp.route('/items/<int:item_id>/pin', methods=['PATCH'])
def toggle_pin(item_id: int):
    """切换项目置顶状态"""
    try:
        item = db.get_item(item_id)
        if not item:
            return jsonify(make_response_json(404, '项目不存在', None)), 404

        new_pinned = db.toggle_pin(item_id)
        item = db.get_item(item_id)

        return jsonify(make_response_json(0, '置顶状态已更新', {
            'is_pinned': new_pinned,
            'item': ClipboardItem.format_item(item)
        }))
    except Exception as e:
        current_app.logger.error(f'切换置顶失败: {str(e)}')
        return jsonify(make_response_json(500, '服务器错误', None)), 500


# ========== 7. POST /api/cleanup - 清理过期项目 ==========

@api_bp.route('/cleanup', methods=['POST'])
def cleanup_expired():
    """清理过期项目"""
    try:
        deleted_count, image_files = db.cleanup_expired()

        # 删除图片文件
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        for img_file in image_files:
            try:
                full_path = os.path.join(os.path.dirname(__file__), img_file)
                if os.path.exists(full_path):
                    os.remove(full_path)
            except Exception as e:
                current_app.logger.warning(f'删除过期图片失败: {img_file}, {str(e)}')

        return jsonify(make_response_json(0, f'已清理{deleted_count}条过期项目', {
            'deleted_count': deleted_count
        }))
    except Exception as e:
        current_app.logger.error(f'清理过期项目失败: {str(e)}')
        return jsonify(make_response_json(500, '服务器错误', None)), 500


# ========== 8. POST /api/demo/reset - 演示数据管理 ==========

@api_bp.route('/demo/reset', methods=['POST'])
def demo_reset():
    """演示数据管理: mode=clear 清除所有 | mode=restore 恢复演示数据"""
    try:
        mode = request.args.get('mode', 'clear')

        if mode == 'clear':
            success, image_files = db.clear_all()

            # 删除图片文件
            for img_file in image_files:
                try:
                    full_path = os.path.join(os.path.dirname(__file__), img_file)
                    if os.path.exists(full_path):
                        os.remove(full_path)
                except Exception as e:
                    current_app.logger.warning(f'删除图片失败: {img_file}, {str(e)}')

            if success:
                return jsonify(make_response_json(0, '已清除所有数据', None))
            else:
                return jsonify(make_response_json(500, '清除失败', None)), 500

        elif mode == 'restore':
            success, image_files = db.reset_demo()

            # 删除旧的图片文件
            for img_file in image_files:
                try:
                    full_path = os.path.join(os.path.dirname(__file__), img_file)
                    if os.path.exists(full_path):
                        os.remove(full_path)
                except Exception as e:
                    current_app.logger.warning(f'删除图片失败: {img_file}, {str(e)}')

            if success:
                items = db.get_items()
                formatted_items = [ClipboardItem.format_item(item) for item in items]
                return jsonify(make_response_json(0, '已恢复演示数据', {
                    'items': formatted_items
                }))
            else:
                return jsonify(make_response_json(500, '恢复失败', None)), 500

        else:
            return jsonify(make_response_json(400, '无效的mode参数', None)), 400

    except Exception as e:
        current_app.logger.error(f'演示数据操作失败: {str(e)}')
        return jsonify(make_response_json(500, '服务器错误', None)), 500


# 错误处理
@api_bp.errorhandler(404)
def not_found(error):
    return jsonify(make_response_json(404, '资源不存在', None)), 404


@api_bp.errorhandler(405)
def method_not_allowed(error):
    return jsonify(make_response_json(400, '方法不允许', None)), 405


@api_bp.errorhandler(500)
def internal_error(error):
    return jsonify(make_response_json(500, '服务器错误', None)), 500
