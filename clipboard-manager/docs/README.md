# 标准文档导航

欢迎来到剪贴历史管理工具的文档中心。此文件夹包含项目的完整标准文档。

## 📚 文档列表

### 1. [需求说明书](01-REQUIREMENTS.md)
- 功能需求详解
- 用户场景描述
- 非功能需求
- 界面设计需求

**用于**：理解项目需要做什么

---

### 2. [技术架构](02-ARCHITECTURE.md)
- 系统架构图
- 技术栈选型
- 模块划分
- 外部依赖

**用于**：理解系统如何构建

---

### 3. [UI设计规范](03-UI-DESIGN.md)
- 设计稿和原型
- 配色方案（淡蓝色）
- 字体和排版
- 交互流程图
- 响应式布局

**用于**：指导前端开发

---

### 4. [API接口规范](04-API-SPEC.md)
- 8个API端点的详细说明
- 请求/响应格式示例
- 错误码定义
- 认证与授权

**用于**：前后端联调参考

---

### 5. [数据库设计](05-DATABASE-DESIGN.md)
- 两个表的完整结构
- 字段说明和类型
- 索引策略
- 数据迁移计划

**用于**：数据库维护和扩展

---

### 6. [部署手册](06-DEPLOYMENT.md)
- 环境要求（Python 3.8+）
- 依赖安装步骤
- 数据库初始化
- 一键启动脚本
- 故障排查指南

**用于**：本地部署和问题解决

---

### 7. [开发指南](07-DEVELOPMENT-GUIDE.md)
- Python代码风格规范
- JavaScript代码规范
- 提交规范（Commit Message）
- 测试方法
- 调试技巧

**用于**：开发过程中的规范遵循

---

## 🔗 文档关系图

```
01-REQUIREMENTS (需求)
    ↓
02-ARCHITECTURE (架构) ← 03-UI-DESIGN (UI)
    ↓
04-API-SPEC (API规范)
    ↓
05-DATABASE-DESIGN (数据库) 
    ↓
06-DEPLOYMENT (部署)
    ↓
07-DEVELOPMENT-GUIDE (开发)
```

---

## 💡 快速查询

**我想要...**

| 需求 | 查看文档 |
|------|---------|
| 了解产品功能 | [01-REQUIREMENTS.md](01-REQUIREMENTS.md) |
| 搭建开发环境 | [06-DEPLOYMENT.md](06-DEPLOYMENT.md) |
| 调试前后端API | [04-API-SPEC.md](04-API-SPEC.md) |
| 修改数据库 | [05-DATABASE-DESIGN.md](05-DATABASE-DESIGN.md) |
| 学习代码规范 | [07-DEVELOPMENT-GUIDE.md](07-DEVELOPMENT-GUIDE.md) |
| 了解系统架构 | [02-ARCHITECTURE.md](02-ARCHITECTURE.md) |
| 设计页面样式 | [03-UI-DESIGN.md](03-UI-DESIGN.md) |

---

## 📝 文档维护

### 什么时候更新文档？
- ✏️ 需求变更时 → 更新 [01-REQUIREMENTS.md](01-REQUIREMENTS.md)
- ✏️ API变更时 → 更新 [04-API-SPEC.md](04-API-SPEC.md)
- ✏️ 数据库结构变更时 → 更新 [05-DATABASE-DESIGN.md](05-DATABASE-DESIGN.md)
- ✏️ 部署流程变更时 → 更新 [06-DEPLOYMENT.md](06-DEPLOYMENT.md)
- ✏️ 代码风格调整时 → 更新 [07-DEVELOPMENT-GUIDE.md](07-DEVELOPMENT-GUIDE.md)

### 谁来更新？
- 代码开发者在修改代码时同步更新对应文档
- 避免文档与代码脱节

### 版本控制
- 每次更新添加 "**最后更新**" 和版本号
- 保持向下兼容性

---

## 🆚 对比规范文档

| 文档类型 | 受众 | 更新频率 | 优先级 |
|---------|------|---------|--------|
| 需求说明书 | 产品/测试 | 低 | 高 |
| 技术架构 | 架构师/TL | 低 | 高 |
| API规范 | 全体开发 | 中 | 高 |
| 数据库设计 | 后端/DBA | 低 | 高 |
| 部署手册 | DevOps/新手 | 中 | 中 |
| 开发指南 | 全体开发 | 中 | 中 |
| UI设计 | 前端 | 中 | 中 |

---

## 📞 问题反馈

遇到文档问题？
1. 检查最新版本是否已修复
2. 提交问题到 `dev-log/YYYY-MM-DD.md` 的"遗留问题"栏
3. 等待review后更新

---

**维护者**：Claude Copilot  
**最后更新**：2026-06-22
