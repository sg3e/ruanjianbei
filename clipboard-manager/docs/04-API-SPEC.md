# 04 API接口规范

## 📋 文档信息
- **版本**：1.0
- **最后更新**：2026-06-22
- **维护者**：Claude Copilot
- **状态**：完成 ✅

---

## 1. API总体规范

### 1.1 基础信息

- **基地址**：http://localhost:5000/api
- **通信协议**：HTTP/HTTPS
- **数据格式**：JSON
- **字符编码**：UTF-8
- **请求超时**：30秒

### 1.2 通用响应格式

所有API返回统一格式：

```json
{
  "code": 0,           // 状态码：0成功，非0失败
  "msg": "成功",       // 错误消息
  "data": {}           // 响应数据（code!=0时为null）
}
```

### 1.3 状态码定义

| code | HTTP | 说明 |
|------|------|------|
| 0 | 200 | 成功 |
| 400 | 400 | 请求参数错误 |
| 403 | 403 | 禁止访问 |
| 404 | 404 | 资源不存在 |
| 413 | 413 | 请求体过大（图片>5MB） |
| 415 | 415 | 不支持的媒体类型 |
| 500 | 500 | 服务器错误 |

---

## 2. API端点详解

### 2.1 GET /api/setting - 获取配置

**功能**：获取系统配置

**请求**
```
GET /api/setting HTTP/1.1
```

**响应** (成功)
```json
{
  "code": 0,
  "msg": "成功",
  "data": {
    "retention_days": 3
  }
}
```

**响应** (失败)
```json
{
  "code": 500,
  "msg": "数据库错误",
  "data": null
}
```

---

### 2.2 PUT /api/setting - 更新配置

**功能**：更新系统配置

**请求**
```
PUT /api/setting HTTP/1.1
Content-Type: application/json

{
  "retention_days": 5
}
```

**参数说明**

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| retention_days | int | ✓ | 保留天数：1/3/5 |

**响应** (成功)
```json
{
  "code": 0,
  "msg": "配置已更新",
  "data": { "retention_days": 5 }
}
```

**响应** (参数错误)
```json
{
  "code": 400,
  "msg": "retention_days 只能是 1, 3, 5",
  "data": null
}
```

---

### 2.3 POST /api/items - 添加记录

**功能**：添加新的剪贴记录

**请求** (文本)
```
POST /api/items HTTP/1.1
Content-Type: application/json

{
  "content_type": "text",
  "text_content": "这是一条测试文本"
}
```

**请求** (图片)
```
POST /api/items HTTP/1.1
Content-Type: multipart/form-data

form-data:
  content_type: image
  image_file: <二进制图片>
```

**参数说明**

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| content_type | string | ✓ | "text" 或 "image" |
| text_content | string | 条件 | 文本内容（type=text时必需） |
| image_file | file | 条件 | 图片文件（type=image时必需） |

**验证规则**
- 文本：不能为空、仅空格
- 图片：≤5MB，格式jpg/jpeg/png/gif/webp

**响应** (成功)
```json
{
  "code": 0,
  "msg": "已保存",
  "data": {
    "id": 1,
    "content_type": "text",
    "text_content": "这是一条测试文本",
    "text_length": 8,
    "created_at": "2026-06-22 10:30:00",
    "expires_at": "2026-06-25 10:30:00",
    "is_pinned": false,
    "pin_time": null
  }
}
```

**响应** (文本为空)
```json
{
  "code": 400,
  "msg": "文本内容不能为空",
  "data": null
}
```

**响应** (图片过大)
```json
{
  "code": 413,
  "msg": "图片大小不能超过5MB",
  "data": null
}
```

---

### 2.4 GET /api/items - 获取列表

**功能**：获取剪贴记录列表

**请求**
```
GET /api/items?keyword=搜索词&limit=100 HTTP/1.1
```

**参数说明**

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| keyword | string | 否 | 搜索关键词（仅搜索文本类型） |
| limit | int | 否 | 返回数量限制，默认100，最多1000 |

**响应** (成功)
```json
{
  "code": 0,
  "msg": "成功",
  "data": {
    "items": [
      {
        "id": 1,
        "content_type": "text",
        "text_content": "这是一条置顶文本",
        "text_length": 9,
        "image_path": null,
        "image_thumbnail": null,
        "created_at": "2026-06-22 10:30:00",
        "expires_at": "2026-06-25 10:30:00",
        "is_pinned": true,
        "pin_time": "2026-06-22 11:00:00"
      },
      {
        "id": 2,
        "content_type": "image",
        "text_content": null,
        "text_length": 0,
        "image_path": "assets/images/2.jpg",
        "image_thumbnail": "assets/images/2_thumb.jpg",
        "created_at": "2026-06-22 10:20:00",
        "expires_at": "2026-06-25 10:20:00",
        "is_pinned": false,
        "pin_time": null
      }
    ],
    "total": 2
  }
}
```

**排序规则**
1. 置顶项优先（is_pinned=true）
2. 置顶项按 pin_time 降序
3. 非置顶项按 created_at 降序

**搜索示例**
```
GET /api/items?keyword=测试  → 返回文本内容包含"测试"的项
GET /api/items?keyword=中文  → 返回文本内容包含"中文"的项
```

---

### 2.5 DELETE /api/items/<id> - 删除记录

**功能**：删除指定记录

**请求**
```
DELETE /api/items/1 HTTP/1.1
```

**参数说明**

| 参数 | 类型 | 位置 | 说明 |
|------|------|------|------|
| id | int | URL | 记录ID |

**响应** (成功)
```json
{
  "code": 0,
  "msg": "已删除",
  "data": null
}
```

**响应** (记录不存在)
```json
{
  "code": 404,
  "msg": "记录不存在",
  "data": null
}
```

---

### 2.6 PATCH /api/items/<id>/pin - 切换置顶

**功能**：切换指定记录的置顶状态

**请求**
```
PATCH /api/items/1/pin HTTP/1.1
```

**参数说明**

| 参数 | 类型 | 位置 | 说明 |
|------|------|------|------|
| id | int | URL | 记录ID |

**逻辑**
- 如果 is_pinned=false → 改为true，pin_time=当前时间
- 如果 is_pinned=true → 改为false，pin_time=null

**响应** (成功，置顶)
```json
{
  "code": 0,
  "msg": "已置顶",
  "data": {
    "id": 1,
    "is_pinned": true,
    "pin_time": "2026-06-22 11:00:00"
  }
}
```

**响应** (成功，取消置顶)
```json
{
  "code": 0,
  "msg": "已取消置顶",
  "data": {
    "id": 1,
    "is_pinned": false,
    "pin_time": null
  }
}
```

---

### 2.7 POST /api/cleanup - 手动清理过期

**功能**：手动触发过期记录清理

**请求**
```
POST /api/cleanup HTTP/1.1
```

**特点**
- 事务隔离：清理失败自动回滚
- 只删除 expires_at < NOW() 的记录
- 同时删除对应的图片文件

**响应** (成功)
```json
{
  "code": 0,
  "msg": "清理完成",
  "data": {
    "deleted_count": 5,
    "deleted_size": "2.3MB"
  }
}
```

**响应** (清理失败)
```json
{
  "code": 500,
  "msg": "清理过程中出错，已回滚",
  "data": null
}
```

---

### 2.8 POST /api/demo/reset - 演示数据管理

**功能**：管理演示数据（清空或恢复）

**请求** (清空)
```
POST /api/demo/reset?mode=clear HTTP/1.1
```

**请求** (恢复)
```
POST /api/demo/reset?mode=restore HTTP/1.1
```

**参数说明**

| 参数 | 类型 | 位置 | 说明 | 值 |
|------|------|------|------|-----|
| mode | string | Query | 操作模式 | clear / restore |

**模式详解**

| 模式 | 功能 |
|------|------|
| clear | 仅删除所有剪贴记录，保留配置 |
| restore | 删除全部 + 恢复10条示例 + 配置重置为3天 |

**响应** (clear成功)
```json
{
  "code": 0,
  "msg": "已清空所有数据",
  "data": {
    "deleted_count": 15,
    "mode": "clear"
  }
}
```

**响应** (restore成功)
```json
{
  "code": 0,
  "msg": "已恢复演示数据",
  "data": {
    "deleted_count": 15,
    "inserted_count": 10,
    "retention_days": 3,
    "mode": "restore"
  }
}
```

---

## 3. 请求/响应示例

### 3.1 完整流程示例

```bash
# 1. 获取当前配置
curl -X GET http://localhost:5000/api/setting

# 2. 修改配置为5天
curl -X PUT http://localhost:5000/api/setting \
  -H "Content-Type: application/json" \
  -d '{"retention_days": 5}'

# 3. 添加文本
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{"content_type": "text", "text_content": "Hello"}'

# 4. 获取列表
curl -X GET "http://localhost:5000/api/items?limit=10"

# 5. 置顶某条记录
curl -X PATCH http://localhost:5000/api/items/1/pin

# 6. 删除某条记录
curl -X DELETE http://localhost:5000/api/items/1

# 7. 清理过期记录
curl -X POST http://localhost:5000/api/cleanup

# 8. 恢复演示数据
curl -X POST "http://localhost:5000/api/demo/reset?mode=restore"
```

---

## 4. 错误处理

### 4.1 通用错误

```json
{
  "code": 500,
  "msg": "服务器内部错误，请稍后重试",
  "data": null
}
```

### 4.2 特定错误

| 错误 | code | 处理方式 |
|------|------|---------|
| 参数缺失 | 400 | 检查必需参数 |
| 参数格式错 | 400 | 检查参数类型 |
| 记录不存在 | 404 | 刷新列表 |
| 图片过大 | 413 | 压缩图片 |
| 格式不支持 | 415 | 转换格式 |
| 服务器错 | 500 | 重试或反馈 |

---

## 5. 性能指标

| 操作 | 目标响应时间 |
|------|------------|
| GET /api/items | <100ms |
| POST /api/items (文本) | <100ms |
| POST /api/items (图片) | <1s |
| 搜索 | <200ms |
| 清理 | <2s |

---

## 变更历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0 | 2026-06-22 | 初始版本完成 |

---

**维护者**：Claude Copilot  
**最后更新**：2026-06-22  
**审核状态**：✅ 已批准
