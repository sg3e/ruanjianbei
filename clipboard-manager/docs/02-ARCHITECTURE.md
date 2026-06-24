# 02 技术架构文档

## 📋 文档信息
- **版本**：1.0
- **最后更新**：2026-06-22
- **维护者**：Claude Copilot
- **状态**：完成 ✅

---

## 1. 系统架构总览

### 1.1 架构图

```
┌─────────────────────────────────────────────────────────┐
│                  浏览器 (Chrome/Firefox)                  │
│  ┌───────────────────────────────────────────────────┐  │
│  │            前端 (HTML/CSS/JavaScript)              │  │
│  │  ┌─────────────────────────────────────────────┐  │  │
│  │  │  搜索栏 + 时效选择 + 粘贴输入               │  │  │
│  │  │  ↓                                          │  │  │
│  │  │  卡片流式展示（置顶/非置顶混合排列）        │  │  │
│  │  │  ↓                                          │  │  │
│  │  │  删除 / 置顶 / 复制 操作交互                │  │  │
│  │  └─────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────┘  │
│          ↕ (REST API + JSON)                             │
├─────────────────────────────────────────────────────────┤
│           后端 (Python Flask @localhost:5000)            │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app.py (Flask应用入口 + CORS配置)               │  │
│  │  ↓                                                │  │
│  │  api_routes.py (8个API路由)                      │  │
│  │  ├─ GET/PUT /api/setting (配置)                  │  │
│  │  ├─ POST /api/items (新增)                       │  │
│  │  ├─ GET /api/items (列表)                        │  │
│  │  ├─ DELETE /api/items/<id> (删除)                │  │
│  │  ├─ PATCH /api/items/<id>/pin (置顶)            │  │
│  │  ├─ POST /api/cleanup (清理)                     │  │
│  │  └─ POST /api/demo/reset (演示)                  │  │
│  │  ↓                                                │  │
│  │  models.py (数据模型 + 校验)                     │  │
│  │  ↓                                                │  │
│  │  database.py (SQLite操作)                        │  │
│  │  ↓                                                │  │
│  ├─ SQLite数据库 (data/clipboard.db)                │  │
│  │  ├─ clipboard_items (剪贴记录表)                 │  │
│  │  └─ system_config (配置表)                       │  │
│  │                                                   │  │
│  ├─ assets/images/ (图片存储)                       │  │
│  │  ├─ {id}.jpg (原始图片)                          │  │
│  │  └─ {id}_thumb.jpg (缩略图)                      │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### 1.2 技术栈

| 层级 | 技术 | 版本 | 用途 |
|------|------|------|------|
| **前端** | HTML5 | - | 页面结构 |
| | CSS3 | - | 样式 + 响应式 |
| | JavaScript (原生) | ES6+ | 交互逻辑 |
| | Clipboard API | - | 剪贴板操作 |
| **通信** | REST API | - | 前后端通信 |
| | JSON | - | 数据格式 |
| **后端** | Python | 3.8+ | 服务语言 |
| | Flask | 2.0+ | Web框架 |
| | flask-cors | - | 跨域支持 |
| | Pillow | 9.0+ | 图片处理 |
| **存储** | SQLite | 3.x | 本地数据库 |
| | 文件系统 | - | 图片存储 |
| **工具** | Git | - | 版本控制 |
| | PowerShell/Bash | - | 启动脚本 |

---

## 2. 前端架构

### 2.1 文件结构

```
frontend/
├── index.html          # 页面结构 (100行)
├── style.css           # 样式表 (300行)
│   ├─ 变量定义（颜色、字体）
│   ├─ 全局样式
│   ├─ 布局（网格、Flex）
│   ├─ 组件样式（卡片、按钮、输入框）
│   └─ 响应式查询
└── script.js           # 交互脚本 (600行)
    ├─ 配置管理模块
    ├─ API调用模块
    ├─ DOM操作模块
    ├─ 事件监听模块
    └─ 工具函数
```

### 2.2 核心流程

#### 页面初始化
```
浏览器打开 index.html
  ↓
加载 style.css (淡蓝色主题)
  ↓
加载 script.js
  ↓
执行初始化函数：
  ├─ 1. 获取配置 (GET /api/setting)
  │    ├─ 成功 → 使用后端值 + 保存到localStorage
  │    └─ 失败 → 使用localStorage或默认值(3天)
  │
  ├─ 2. 加载卡片列表 (GET /api/items)
  │    └─ 按排序规则渲染卡片
  │
  ├─ 3. 绑定事件监听器
  │    ├─ paste事件 (输入框)
  │    ├─ click事件 (按钮)
  │    ├─ input事件 (搜索框，debounce)
  │    ├─ change事件 (时效选择)
  │    └─ keydown事件 (快捷键)
  │
  └─ 4. 页面准备完成，显示内容
```

#### 粘贴流程
```
用户在输入框中粘贴内容
  ↓
paste事件触发
  ↓
检测内容类型：
  ├─ 文本：提取text/plain
  └─ 图片：提取image/png等
  ↓
前端校验：
  ├─ 文本：检查是否为空
  └─ 图片：检查大小(≤5MB) + 格式
  ↓
调用 POST /api/items
  ├─ 请求体：FormData(content_type, text/图片等)
  └─ 后端校验 + 保存
  ↓
刷新卡片列表 (GET /api/items)
  ↓
新卡片出现在列表顶部
```

#### 搜索流程（Debounce）
```
用户输入关键词
  ↓
触发input事件（每次按键）
  ↓
Debounce 300ms（延迟检测）
  ↓
调用 GET /api/items?keyword=xxx
  ↓
后端返回过滤后的卡片
  ↓
重新渲染卡片列表
  ↓
如果无结果 → 显示空状态
```

### 2.3 关键模块

#### 配置管理
```javascript
// 获取配置（优先级）
1. GET /api/setting → 成功则使用
2. localStorage.getItem('retention_days') → 有则使用
3. 默认值 3 → 最后兜底

// 更新配置
PUT /api/setting 
  → localStorage也更新
```

#### API调用
```javascript
// 统一的API基地址
const API_BASE = 'http://localhost:5000/api'

// 常用接口
GET /items         // 列表
POST /items        // 新增
DELETE /items/<id> // 删除
PATCH /items/<id>/pin // 置顶
```

#### DOM渲染
```javascript
// 卡片模板（动态生成）
<div class="card" data-id="123">
  <div class="card-content">内容</div>
  <div class="card-meta">时间、类型、字数</div>
  <div class="card-actions">
    <button onclick="togglePin(123)">置顶</button>
    <button onclick="deleteItem(123)">删除</button>
  </div>
</div>
```

---

## 3. 后端架构

### 3.1 文件结构

```
backend/
├── app.py              # Flask应用主文件 (50行)
│   ├─ Flask初始化
│   ├─ CORS配置
│   ├─ 路由注册
│   └─ 错误处理器
├── database.py         # 数据库模块 (200行)
│   ├─ 数据库连接
│   ├─ 表创建
│   ├─ CRUD操作
│   └─ 事务管理
├── models.py           # 数据模型 (150行)
│   ├─ ClipboardItem类
│   ├─ SystemConfig类
│   └─ 校验逻辑
├── api_routes.py       # API路由 (400行)
│   ├─ 8个路由函数
│   ├─ 请求处理
│   ├─ 响应格式化
│   └─ 错误捕获
├── requirements.txt    # 依赖列表
├── start.bat / start.sh # 启动脚本
├── data/
│   └── clipboard.db    # SQLite数据库
└── assets/images/      # 图片存储目录
    ├─ 1.jpg          # 原始图
    ├─ 1_thumb.jpg    # 缩略图
    └─ ...
```

### 3.2 模块设计

#### app.py
```python
from flask import Flask
from flask_cors import CORS
from api_routes import register_routes

app = Flask(__name__)
CORS(app)

# 注册所有API路由
register_routes(app)

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
```

#### database.py
```python
import sqlite3
from datetime import datetime, timedelta

class Database:
    def __init__(self, db_path='data/clipboard.db'):
        self.db_path = db_path
        self.init_db()  # 初始化表结构
    
    def init_db(self):
        # 创建 clipboard_items 表
        # 创建 system_config 表
    
    def add_item(self, content_type, text_content=None, ...):
        # 插入新记录
    
    def get_items(self, keyword=None, limit=1000):
        # 查询记录（支持关键词搜索）
    
    def delete_item(self, item_id):
        # 删除记录
    
    def cleanup_expired(self):
        # 清理过期记录（事务隔离）
```

#### models.py
```python
class ClipboardItem:
    def __init__(self, content_type, ...):
        self.validate()  # 校验输入
    
    def validate(self):
        # 检查空白、格式、大小等

class SystemConfig:
    @staticmethod
    def get(key):
        # 获取配置
    
    @staticmethod
    def set(key, value):
        # 设置配置
```

#### api_routes.py
```python
@app.get('/api/items')
def get_items():
    # 返回卡片列表

@app.post('/api/items')
def create_item():
    # 处理粘贴上传

@app.patch('/api/items/<item_id>/pin')
def toggle_pin(item_id):
    # 置顶操作

# ... 其他5个路由
```

---

## 4. 数据流

### 4.1 完整数据流示例

```
用户场景：用户粘贴一条文本，然后置顶

时间线：
1. [前端] 用户在输入框粘贴 "这是一条测试文本"
   └─ paste事件触发

2. [前端] 检测内容类型 → text/plain
   └─ 前端校验通过

3. [前端] 调用 POST /api/items
   ├─ 请求体：{content_type: 'text', text_content: '这是...'}
   └─ 发送给后端

4. [后端] api_routes.py 的 create_item() 处理
   ├─ 接收请求
   ├─ 校验输入（拦截空白）
   ├─ 创建 ClipboardItem 对象
   └─ 调用 Database.add_item()

5. [后端] database.py 的 add_item()
   ├─ 计算 expires_at (created_at + retention_days)
   ├─ 插入 SQLite
   ├─ 返回新生成的 item_id

6. [前端] 接收响应，获取 item_id
   └─ 调用 GET /api/items 刷新列表

7. [后端] api_routes.py 的 get_items()
   ├─ 查询所有非过期记录
   ├─ 按排序规则排列
   └─ 返回 JSON 数组

8. [前端] 渲染卡片列表
   └─ 新卡片显示在最上方

9. [用户] 点击卡片上的"置顶"按钮

10. [前端] 调用 PATCH /api/items/123/pin

11. [后端] api_routes.py 的 toggle_pin()
    ├─ 切换 is_pinned 状态
    ├─ 更新 pin_time 为当前时间
    └─ 保存到数据库

12. [前端] 接收成功响应
    └─ 刷新列表，卡片移到最上方

[完成]
```

---

## 5. 扩展性设计

### 5.1 未来扩展点

| 扩展 | 当前 | 未来 |
|------|------|------|
| **数据库** | SQLite本地 | PostgreSQL服务器 |
| **认证** | 无 | 用户登录 |
| **同步** | 无 | 多设备同步 |
| **云备份** | 无 | 支持云存储 |
| **AI功能** | 无 | 智能分类、标签 |
| **移动端** | 无 | 专用App或响应式 |

### 5.2 代码结构设计

当前采用模块化设计，便于扩展：
- 数据库层独立 → 易于迁移数据源
- API路由集中 → 易于添加新端点
- 前端组件化 → 易于复用和扩展

---

## 6. 部署架构

### 6.1 本地部署（当前）

```
用户电脑
├─ Python 3.8+
├─ 虚拟环境 (venv)
├─ Flask应用 (localhost:5000)
├─ SQLite数据库 (本地文件)
└─ 浏览器打开 http://localhost:5000
```

### 6.2 未来云部署架构（可选）

```
云服务器 (如AWS EC2)
├─ Python应用
├─ PostgreSQL数据库
├─ CDN存储图片
├─ 负载均衡
└─ 域名/SSL
```

---

## 7. 架构决策

| 决策 | 原因 |
|------|------|
| 无框架前端 | 简化部署，无需npm |
| Flask后端 | 轻量级，学习曲线平缓 |
| SQLite数据库 | 本地适用，无需单独数据库服务 |
| REST API | 前后端分离，易于测试 |
| 文件存储图片 | 简单直接，无需对象存储 |

---

## 变更历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0 | 2026-06-22 | 初始版本完成 |

---

**维护者**：Claude Copilot  
**最后更新**：2026-06-22  
**审核状态**：✅ 已批准
