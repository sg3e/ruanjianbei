# 07 开发指南

## 📋 文档信息
- **版本**：1.0
- **最后更新**：2026-06-22
- **维护者**：Claude Copilot
- **状态**：完成 ✅

---

## 1. 代码风格规范

### 1.1 Python代码规范

**遵循 PEP 8 标准**

#### 命名规范

| 类型 | 规则 | 示例 |
|------|------|------|
| 函数 | snake_case | `def add_item()` |
| 类 | PascalCase | `class ClipboardItem` |
| 常量 | UPPER_SNAKE_CASE | `MAX_IMAGE_SIZE = 5 * 1024 * 1024` |
| 变量 | snake_case | `retention_days` |
| 私有 | _开头 | `def _validate_input()` |

#### 代码结构

```python
# 导入顺序：标准库 → 第三方 → 本地
import os
import sqlite3
from datetime import datetime, timedelta

from flask import Flask
from PIL import Image

from models import ClipboardItem
from database import Database

# 常量定义
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_FORMATS = {'jpg', 'jpeg', 'png', 'gif', 'webp'}

# 全局变量
db = None

# 函数定义
def init_app():
    """初始化应用（使用文档字符串）"""
    global db
    db = Database()
```

#### 函数文档

```python
def add_item(content_type, text_content=None, image_data=None):
    """
    添加新的剪贴记录
    
    Args:
        content_type (str): 'text' 或 'image'
        text_content (str, optional): 文本内容
        image_data (bytes, optional): 图片二进制数据
    
    Returns:
        dict: {'id': int, 'created_at': str, ...}
    
    Raises:
        ValueError: 输入校验失败
        IOError: 文件写入失败
    """
    pass
```

#### 代码格式

```python
# 缩进：4个空格（不用Tab）
if condition:
    do_something()
    
# 空行：类之间2行，函数之间1行
class MyClass:
    pass


def my_function():
    pass

# 行长：最长120字符
very_long_variable_name = some_function_call(arg1, arg2, arg3)

# 字符串：优先使用双引号
name = "test"
multi_line = """
This is a
multi-line string
"""
```

### 1.2 JavaScript代码规范

#### 命名规范

```javascript
// 变量和函数：camelCase
const itemCount = 10;
function addItem(content) { }

// 常量：UPPER_SNAKE_CASE
const MAX_ITEMS = 1000;
const API_BASE = 'http://localhost:5000/api';

// 类：PascalCase
class ClipboardManager { }

// 私有方法：_开头
function _validateInput(data) { }
```

#### 代码结构

```javascript
// 文件头注释
/**
 * 剪贴板管理工具 - 前端脚本
 * @author Claude Copilot
 * @version 1.0
 */

// 常量定义（顶部）
const API_BASE = 'http://localhost:5000/api';
const DEBOUNCE_TIME = 300;

// 工具函数
function debounce(func, delay) {
    let timeout;
    return function(...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func(...args), delay);
    };
}

// 主模块
const ClipboardApp = {
    init() {
        this.bindEvents();
        this.loadItems();
    },
    
    bindEvents() {
        // 事件绑定
    },
    
    loadItems() {
        // 加载项目
    }
};

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    ClipboardApp.init();
});
```

#### 代码格式

```javascript
// 缩进：2个空格（JavaScript惯例）
if (condition) {
  doSomething();
}

// 空行规则
const a = 1;

function myFunc() {
  // ...
}

// 字符串：优先使用单引号
const name = 'test';

// 模板字符串
const message = `Hello ${name}`;

// 最长行：100字符
const veryLongVariableName = someFunction(arg1, arg2, arg3);
```

### 1.3 HTML/CSS规范

#### HTML

```html
<!-- 使用语义化标签 -->
<header>
  <nav><!-- 导航 --></nav>
</header>

<main>
  <article>
    <section>
      <!-- 内容 -->
    </section>
  </article>
</main>

<footer>
  <!-- 页脚 -->
</footer>
```

#### CSS

```css
/* 组织方式 */
.container {
  /* 盒模型 */
  display: flex;
  padding: 20px;
  margin-bottom: 20px;
  
  /* 尺寸 */
  width: 100%;
  height: 40px;
  
  /* 背景/文本 */
  background-color: #f0f8fb;
  color: #333;
  
  /* 边框/阴影 */
  border: 1px solid #c5e1e0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
  
  /* 其他 */
  border-radius: 4px;
  transition: all 0.3s ease;
}

/* BEM命名法 */
.card {
  /* 块级 */
}

.card__header {
  /* 元素 */
}

.card--pinned {
  /* 修饰符 */
}
```

---

## 2. Commit 提交规范

### 2.1 Commit Message 格式

```
[DAYx] 功能模块：简短说明（≤50字）

详细说明（可选）：
- 做了什么1
- 做了什么2
- 修复了什么问题

相关文件：
- backend/api_routes.py
- frontend/script.js

验证方式：
- npm test
- 手动测试场景X

相关问题：
- fixes #123
- related to #456
```

### 2.2 示例

```
[DAY2] API：实现GET /api/items列表接口

- 添加关键词搜索功能（debounce 300ms）
- 实现排序规则（置顶优先）
- 添加分页参数（limit）
- 修复了日期排序错误

相关文件：
- backend/api_routes.py
- docs/04-API-SPEC.md

验证方式：
- curl http://localhost:5000/api/items
- 搜索测试：关键词"test"能正确过滤
- 排序测试：置顶项在最上方

related to #8（DAY2计划）
```

### 2.3 Commit规范

| 类型 | 前缀 | 示例 |
|------|------|------|
| 新功能 | feat: | `feat: 添加图片上传功能` |
| 修复 | fix: | `fix: 修复日期排序错误` |
| 优化 | perf: | `perf: 优化搜索性能` |
| 重构 | refactor: | `refactor: 重构API路由` |
| 文档 | docs: | `docs: 更新API文档` |
| 测试 | test: | `test: 添加单元测试` |
| 样式 | style: | `style: 调整卡片间距` |

---

## 3. 测试方法

### 3.1 手动测试

#### 后端API测试（使用curl）

```bash
# 1. 测试配置接口
curl http://localhost:5000/api/setting

# 2. 测试文本添加
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{"content_type":"text","text_content":"test"}'

# 3. 测试列表查询
curl "http://localhost:5000/api/items?keyword=test&limit=10"

# 4. 测试置顶
curl -X PATCH http://localhost:5000/api/items/1/pin

# 5. 测试删除
curl -X DELETE http://localhost:5000/api/items/1
```

#### 前端功能测试

| 功能 | 测试步骤 | 预期结果 |
|------|---------|---------|
| 粘贴文本 | 在输入框粘贴文本 | 卡片出现在列表顶部 |
| 搜索 | 输入关键词 | 列表过滤，显示匹配项 |
| 置顶 | 点击置顶按钮 | 卡片移到最上方 |
| 删除 | 点击删除按钮 | 卡片消失 |
| 配置 | 修改时效选择 | 配置保存到后端 |

### 3.2 自动化测试（可选）

```python
# tests/test_api.py
import unittest
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
    
    def test_get_setting(self):
        response = self.app.get('/api/setting')
        self.assertEqual(response.status_code, 200)
        self.assertIn('retention_days', response.json['data'])
    
    def test_add_item(self):
        response = self.app.post('/api/items', json={
            'content_type': 'text',
            'text_content': 'test'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('id', response.json['data'])

if __name__ == '__main__':
    unittest.main()
```

运行测试：
```bash
python -m pytest tests/
```

---

## 4. 调试技巧

### 4.1 Python调试

```python
# 使用 print 调试
print(f"DEBUG: variable = {variable}")

# 使用 pdb 交互调试
import pdb; pdb.set_trace()

# 或在代码中设置断点
breakpoint()  # Python 3.7+
```

### 4.2 JavaScript调试

```javascript
// 使用 console
console.log('DEBUG:', variable);
console.error('ERROR:', error);

// 使用 debugger 语句
debugger;  // 浏览器会在此暂停

// 条件日志
if (DEBUG) {
    console.log('Debug info');
}
```

### 4.3 浏览器开发工具

**打开方式**：F12 或 Ctrl+Shift+I

**常用功能**：
- **Console**：执行JS，查看日志
- **Network**：检查API请求/响应
- **Storage**：查看localStorage
- **Application**：查看缓存
- **Performance**：性能分析

---

## 5. 项目结构最佳实践

### 5.1 后端结构

```python
# app.py：Flask应用主文件
# ├─ 导入
# ├─ 初始化CORS
# ├─ 注册蓝图
# └─ 错误处理

# database.py：数据库抽象
# ├─ class Database
# ├─ def __init__
# ├─ def add_item
# ├─ def get_items
# └─ def delete_item

# models.py：数据模型
# ├─ class ClipboardItem
# ├─ class SystemConfig
# └─ 验证方法

# api_routes.py：API端点
# ├─ @app.get('/api/setting')
# ├─ @app.post('/api/items')
# ├─ @app.get('/api/items')
# ├─ @app.delete('/api/items/<id>')
# ├─ @app.patch('/api/items/<id>/pin')
# ├─ @app.post('/api/cleanup')
# └─ @app.post('/api/demo/reset')
```

### 5.2 前端结构

```javascript
// script.js
// ├─ 常量定义
// ├─ 工具函数
// │  ├─ debounce
// │  ├─ formatDate
// │  └─ ...
// │
// ├─ API调用函数
// │  ├─ fetchSetting
// │  ├─ postItem
// │  ├─ getItems
// │  └─ ...
// │
// ├─ DOM操作函数
// │  ├─ renderCard
// │  ├─ renderList
// │  └─ ...
// │
// ├─ 事件处理函数
// │  ├─ onPaste
// │  ├─ onSearch
// │  ├─ onClick
// │  └─ ...
// │
// └─ 初始化函数
//    └─ init
```

---

## 6. 常见错误与解决

### 错误1：导入错误

```python
# ❌ 错误
from database import *

# ✅ 正确
from database import Database
from models import ClipboardItem
```

### 错误2：数据库操作未关闭

```python
# ❌ 错误
conn = sqlite3.connect('db.db')
cursor = conn.cursor()
# 忘记关闭

# ✅ 正确
with sqlite3.connect('db.db') as conn:
    cursor = conn.cursor()
    # 自动关闭
```

### 错误3：跨域请求失败

```python
# ✅ 正确配置
from flask_cors import CORS
app = Flask(__name__)
CORS(app)  # 允许所有来源
```

### 错误4：JavaScript作用域问题

```javascript
// ❌ 错误：全局污染
var itemCount = 0;

// ✅ 正确：模块化
const ClipboardApp = {
    itemCount: 0
};
```

---

## 7. 性能优化建议

### 7.1 后端优化

- ✅ 使用数据库索引加快查询
- ✅ 实现缓存（如最近查询）
- ✅ 异步处理耗时操作（如缩略图生成）
- ✅ 启用gzip压缩

### 7.2 前端优化

- ✅ 实现防抖搜索（debounce）
- ✅ 虚拟滚动（如列表超大时）
- ✅ 图片懒加载
- ✅ 缓存API响应到localStorage

### 7.3 通用优化

- ✅ 定期清理过期数据
- ✅ 监测性能指标
- ✅ 使用CDN缓存静态资源

---

## 8. 参考资源

### 文档链接
- PEP 8: https://pep8.org/
- Flask: https://flask.palletsprojects.com/
- MDN Web Docs: https://developer.mozilla.org/
- SQLite: https://www.sqlite.org/

### 工具推荐
- VSCode + Python/JavaScript扩展
- Postman：API测试
- TablePlus：数据库GUI

---

## 变更历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0 | 2026-06-22 | 初始版本完成 |

---

**维护者**：Claude Copilot  
**最后更新**：2026-06-22  
**审核状态**：✅ 已批准
