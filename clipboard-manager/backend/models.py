"""
数据模型 - 输入验证、数据转换
"""

from typing import Optional, Dict
from datetime import datetime
import os


class ClipboardItem:
    """剪贴项目模型"""

    MAX_TEXT_LENGTH = 100000  # 最大文本长度
    MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
    ALLOWED_IMAGE_FORMATS = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}

    @staticmethod
    def validate_text(text: str) -> tuple[bool, Optional[str]]:
        """
        验证文本内容
        返回: (是否有效, 错误信息)
        """
        if not text:
            return False, "文本内容不能为空"
        if len(text) > ClipboardItem.MAX_TEXT_LENGTH:
            return False, f"文本长度不能超过{ClipboardItem.MAX_TEXT_LENGTH}字符"
        return True, None

    @staticmethod
    def validate_image(file_size: int, content_type: str) -> tuple[bool, Optional[str]]:
        """
        验证图片
        返回: (是否有效, 错误信息)
        """
        if file_size == 0:
            return False, "图片文件为空"
        if file_size > ClipboardItem.MAX_IMAGE_SIZE:
            return False, f"图片大小不能超过{ClipboardItem.MAX_IMAGE_SIZE / 1024 / 1024}MB"
        if content_type not in ClipboardItem.ALLOWED_IMAGE_FORMATS:
            return False, f"不支持的图片格式: {content_type}"
        return True, None

    @staticmethod
    def format_item(item: Dict) -> Dict:
        """格式化数据库项目为API响应格式"""
        return {
            'id': item['id'],
            'content_type': item['content_type'],
            'text_content': item['text_content'],
            'text_length': item['text_length'],
            'image_path': item['image_path'],
            'image_thumbnail': item['image_thumbnail'],
            'created_at': item['created_at'],
            'expires_at': item['expires_at'],
            'is_pinned': bool(item['is_pinned']),
            'pin_time': item['pin_time']
        }


class SystemConfig:
    """系统配置模型"""

    RETENTION_OPTIONS = [1, 3, 5]  # 保留天数选项

    @staticmethod
    def validate_retention_days(days: int) -> tuple[bool, Optional[str]]:
        """
        验证保留天数
        返回: (是否有效, 错误信息)
        """
        if not isinstance(days, int):
            return False, "保留天数必须是整数"
        if days not in SystemConfig.RETENTION_OPTIONS:
            return False, f"保留天数只能是: {SystemConfig.RETENTION_OPTIONS}"
        return True, None

    @staticmethod
    def format_config(config: Dict) -> Dict:
        """格式化配置为API响应格式"""
        return {
            'retention_days': int(config.get('retention_days', 3))
        }


class ImageProcessor:
    """图片处理工具"""

    THUMBNAIL_SIZE = (150, 150)

    @staticmethod
    def get_image_filename(item_id: int, is_thumbnail: bool = False) -> str:
        """生成图片文件名"""
        suffix = '_thumb' if is_thumbnail else ''
        return f"{item_id}{suffix}.jpg"

    @staticmethod
    def get_image_path(item_id: int, is_thumbnail: bool = False) -> str:
        """获取图片相对路径"""
        filename = ImageProcessor.get_image_filename(item_id, is_thumbnail)
        return f"assets/images/{filename}"

    @staticmethod
    def get_thumbnail_size() -> tuple[int, int]:
        """获取缩略图尺寸"""
        return ImageProcessor.THUMBNAIL_SIZE
