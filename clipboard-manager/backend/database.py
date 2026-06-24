"""
数据库模块 - SQLite初始化、连接管理、CRUD操作
"""

import sqlite3
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

# 数据库文件路径
DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'clipboard.db')


class Database:
    """数据库管理类"""

    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        # 确保数据库目录存在
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_db()

    def get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # 返回字典形式
        return conn

    def _init_db(self):
        """初始化数据库：创建表、索引、默认配置"""
        conn = self.get_connection()
        cursor = conn.cursor()

        try:
            # 创建 clipboard_items 表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clipboard_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content_type TEXT NOT NULL CHECK(content_type IN ('text', 'image')),
                    text_content TEXT,
                    text_length INTEGER DEFAULT 0,
                    image_path TEXT,
                    image_thumbnail TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    expires_at DATETIME,
                    is_pinned BOOLEAN DEFAULT 0,
                    pin_time DATETIME,
                    CHECK ((content_type = 'text' AND text_content IS NOT NULL) OR 
                           (content_type = 'image' AND image_path IS NOT NULL))
                )
            ''')

            # 创建 system_config 表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS system_config (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            # 创建索引
            cursor.execute('''CREATE INDEX IF NOT EXISTS idx_created_at 
                            ON clipboard_items(created_at DESC)''')
            cursor.execute('''CREATE INDEX IF NOT EXISTS idx_expires_at 
                            ON clipboard_items(expires_at)''')
            cursor.execute('''CREATE INDEX IF NOT EXISTS idx_is_pinned 
                            ON clipboard_items(is_pinned, pin_time DESC)''')
            cursor.execute('''CREATE INDEX IF NOT EXISTS idx_content_type 
                            ON clipboard_items(content_type)''')

            # 初始化系统配置（如果不存在）
            cursor.execute('SELECT COUNT(*) FROM system_config')
            if cursor.fetchone()[0] == 0:
                cursor.execute(
                    "INSERT INTO system_config (key, value) VALUES (?, ?)",
                    ('retention_days', '3')
                )

            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    # ========== 系统配置 CRUD ==========

    def get_config(self, key: str) -> Optional[str]:
        """获取配置值"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT value FROM system_config WHERE key = ?', (key,))
            row = cursor.fetchone()
            return row[0] if row else None
        finally:
            conn.close()

    def set_config(self, key: str, value: str) -> bool:
        """设置配置值"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO system_config (key, value, created_at, updated_at)
                VALUES (?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
            ''', (key, value))
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def get_all_config(self) -> Dict[str, str]:
        """获取所有配置"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT key, value FROM system_config')
            return {row[0]: row[1] for row in cursor.fetchall()}
        finally:
            conn.close()

    # ========== 剪贴板项目 CRUD ==========

    def add_item(self, content_type: str, text_content: Optional[str] = None,
                 image_path: Optional[str] = None, image_thumbnail: Optional[str] = None,
                 retention_days: int = 3) -> Optional[int]:
        """添加剪贴项目"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            text_length = len(text_content) if text_content else 0
            expires_at = (datetime.now() + timedelta(days=retention_days)).isoformat()

            cursor.execute('''
                INSERT INTO clipboard_items 
                (content_type, text_content, text_length, image_path, image_thumbnail, expires_at)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (content_type, text_content, text_length, image_path, image_thumbnail, expires_at))

            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def get_items(self, keyword: Optional[str] = None, limit: int = 100, offset: int = 0) -> List[Dict]:
        """获取剪贴项目列表（支持搜索）"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            if keyword:
                # 搜索文本内容
                cursor.execute('''
                    SELECT id, content_type, text_content, text_length, image_path, 
                           image_thumbnail, created_at, expires_at, is_pinned, pin_time
                    FROM clipboard_items
                    WHERE content_type = 'text' AND text_content LIKE ?
                    ORDER BY is_pinned DESC, 
                             CASE WHEN is_pinned = 1 THEN pin_time ELSE created_at END DESC
                    LIMIT ? OFFSET ?
                ''', (f'%{keyword}%', limit, offset))
            else:
                # 获取所有项目，置顶优先，然后按创建时间倒序
                cursor.execute('''
                    SELECT id, content_type, text_content, text_length, image_path, 
                           image_thumbnail, created_at, expires_at, is_pinned, pin_time
                    FROM clipboard_items
                    ORDER BY is_pinned DESC,
                             CASE WHEN is_pinned = 1 THEN pin_time ELSE created_at END DESC
                    LIMIT ? OFFSET ?
                ''', (limit, offset))

            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    def get_item(self, item_id: int) -> Optional[Dict]:
        """获取单个剪贴项目"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                SELECT id, content_type, text_content, text_length, image_path, 
                       image_thumbnail, created_at, expires_at, is_pinned, pin_time
                FROM clipboard_items
                WHERE id = ?
            ''', (item_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def delete_item(self, item_id: int) -> bool:
        """删除剪贴项目"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM clipboard_items WHERE id = ?', (item_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def toggle_pin(self, item_id: int) -> Optional[bool]:
        """切换置顶状态"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            # 获取当前状态
            cursor.execute('SELECT is_pinned FROM clipboard_items WHERE id = ?', (item_id,))
            row = cursor.fetchone()
            if not row:
                return None

            is_pinned = row[0]
            new_pinned = not is_pinned
            pin_time = datetime.now().isoformat() if new_pinned else None

            cursor.execute('''
                UPDATE clipboard_items
                SET is_pinned = ?, pin_time = ?
                WHERE id = ?
            ''', (new_pinned, pin_time, item_id))

            conn.commit()
            return new_pinned
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    # ========== 清理过期项目 ==========

    def cleanup_expired(self) -> Tuple[int, List[str]]:
        """清理过期项目，返回 (删除数量, 需删除的图片列表)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            # 获取即将删除的图片列表
            cursor.execute('''
                SELECT image_path, image_thumbnail FROM clipboard_items
                WHERE expires_at < CURRENT_TIMESTAMP AND content_type = 'image'
            ''')
            image_files = []
            for row in cursor.fetchall():
                if row[0]:
                    image_files.append(row[0])
                if row[1]:
                    image_files.append(row[1])

            # 删除过期项目
            cursor.execute('DELETE FROM clipboard_items WHERE expires_at < CURRENT_TIMESTAMP')
            deleted_count = cursor.rowcount

            conn.commit()
            return deleted_count, image_files
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    # ========== 演示数据管理 ==========

    def clear_all(self) -> Tuple[bool, List[str]]:
        """清除所有数据和图片"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            # 获取所有图片文件
            cursor.execute('''
                SELECT image_path, image_thumbnail FROM clipboard_items WHERE content_type = 'image'
            ''')
            image_files = []
            for row in cursor.fetchall():
                if row[0]:
                    image_files.append(row[0])
                if row[1]:
                    image_files.append(row[1])

            # 清除数据
            cursor.execute('DELETE FROM clipboard_items')
            conn.commit()
            return True, image_files
        except Exception as e:
            conn.rollback()
            return False, []
        finally:
            conn.close()

    def reset_demo(self) -> Tuple[bool, List[str]]:
        """重置为演示数据"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            # 清除旧数据和图片
            _, image_files = self.clear_all()

            # 插入演示数据
            cursor.execute('''
                INSERT INTO clipboard_items (content_type, text_content, text_length, expires_at)
                VALUES (?, ?, ?, ?)
            ''', ('text', '欢迎使用剪贴历史管理工具！', 14,
                  (datetime.now() + timedelta(days=3)).isoformat()))

            conn.commit()
            return True, image_files
        except Exception as e:
            conn.rollback()
            return False, []
        finally:
            conn.close()


# 全局数据库实例
db = Database()
