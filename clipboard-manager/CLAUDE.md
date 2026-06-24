# 剪贴历史管理工具 - 项目总引文档

## 📌 快速导航

### 📚 标准文档索引
| 文档 | 说明 | 路径 |
|------|------|------|
| 需求说明书 | 功能需求、用户场景 | [docs/01-REQUIREMENTS.md](docs/01-REQUIREMENTS.md) |
| 技术架构 | 系统设计、技术栈 | [docs/02-ARCHITECTURE.md](docs/02-ARCHITECTURE.md) |
| UI设计规范 | 界面设计、配色方案 | [docs/03-UI-DESIGN.md](docs/03-UI-DESIGN.md) |
| API接口规范 | 8个API详细说明 | [docs/04-API-SPEC.md](docs/04-API-SPEC.md) |
| 数据库设计 | 表结构、字段说明 | [docs/05-DATABASE-DESIGN.md](docs/05-DATABASE-DESIGN.md) |
| 部署手册 | 环境配置、启动步骤 | [docs/06-DEPLOYMENT.md](docs/06-DEPLOYMENT.md) |
| 开发指南 | 代码规范、测试方法 | [docs/07-DEVELOPMENT-GUIDE.md](docs/07-DEVELOPMENT-GUIDE.md) |

### 📊 进度跟踪
- 开发日志：[dev-log/](dev-log/)
- 总体进度：[dev-log/SUMMARY.md](dev-log/SUMMARY.md)

---

## 🤝 标准化协作规范

### 1. 开发流程
**小步快走，每天一个功能闭环**
- 每日早间：回顾前日dev-log，确认今日计划
- 工作中：实时更新dev-log中的进度
- 工作后：提交当日完成清单 + 明日待办

### 2. 日志记录规范
**位置**：`dev-log/YYYY-MM-DD.md`
**内容**：
```
✅ 已完成事项（打勾）
📝 每项任务的详细说明（耗时、验证方式、问题记录）
⏳ 待办事项（明日）
📊 进度统计（日/总体）
🐛 遗留问题及解决方案
📝 技术笔记（重要发现、踩坑总结）
```

### 3. 任务粒度要求
- **单个任务**：控制在1-2小时能完成
- **验证方式**：每个任务必须有具体的验证步骤
- **风险识别**：及时记录遗留问题，不要积压

### 4. 代码提交规范
**Commit Message格式**：
```
[DAY1] 后端框架：创建虚拟环境 + 初始化数据库

- 创建Python虚拟环境
- 安装Flask、Pillow依赖
- 初始化SQLite数据库
- 创建clipboard_items、system_config表

验证：python app.py 正常启动，数据库成功创建
```

### 5. 沟通协作
**遇到问题时**：
1. 在dev-log中记录问题详情
2. 提出2-3个可选方案
3. 等待review后再继续

**信息同步**：
- 每日计划→今日待办→完成汇总→明日计划
- 避免信息孤岛，确保上下文一致

### 6. 文档同步
**规则**：代码变更同步更新对应文档
- 代码逻辑变更 → 更新[开发指南](docs/07-DEVELOPMENT-GUIDE.md)
- API端点变更 → 更新[API规范](docs/04-API-SPEC.md)
- 数据库结构变更 → 更新[数据库设计](docs/05-DATABASE-DESIGN.md)

---

## 📂 项目结构

```
clipboard-manager/
├── backend/                 # Python后端
│   ├── app.py
│   ├── database.py
│   ├── models.py
│   ├── api_routes.py
│   ├── requirements.txt
│   ├── start.bat / start.sh
│   ├── data/
│   │   └── clipboard.db
│   └── assets/images/
├── frontend/                # 前端HTML/CSS/JS
│   ├── index.html
│   ├── style.css
│   └── script.js
├── docs/                    # 标准文档
│   ├── 01-REQUIREMENTS.md
│   ├── 02-ARCHITECTURE.md
│   ├── 03-UI-DESIGN.md
│   ├── 04-API-SPEC.md
│   ├── 05-DATABASE-DESIGN.md
│   ├── 06-DEPLOYMENT.md
│   ├── 07-DEVELOPMENT-GUIDE.md
│   └── README.md
├── dev-log/                 # 开发日志
│   ├── 2026-06-22.md
│   ├── SUMMARY.md
│   └── README.md
├── CLAUDE.md                # 本文档（项目总引）
└── README.md                # 项目介绍
```

---

## 🚀 快速开始

### 本地开发
```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python app.py
# 打开 http://localhost:5000
```

### 一键启动
```bash
# Windows
cd backend && start.bat

# Linux/Mac
cd backend && bash start.sh
```

### 查看进度
```bash
# 查看今日日志
cat dev-log/2026-06-22.md

# 查看整体进度
cat dev-log/SUMMARY.md
```

---

## 📋 开发计划
- **DAY 1** (2026-06-17)：后端框架 + 数据库
- **DAY 2** (2026-06-18)：API基础端点
- **DAY 3** (2026-06-19)：图片处理
- **DAY 4** (2026-06-20)：前端界面
- **DAY 5** (2026-06-21)：前端交互
- **DAY 6** (2026-06-22)：搜索 + 配置持久化
- **DAY 7** (2026-06-23)：演示功能 + 容错
- **DAY 8** (2026-06-24)：集成测试 + 优化

📊 预计总耗时：8 个工作日

---

## ✅ 验收清单

项目交付时需要满足以下条件：
- [ ] 所有8个API端点功能正常
- [ ] 前端卡片流式展示 + 搜索
- [ ] 粘贴监听 + 图片缩略图
- [ ] 置顶、删除、复制操作
- [ ] 时效管理 + 自动清理
- [ ] 演示数据 + 一键启动
- [ ] 完整文档 + 开发日志
- [ ] 浏览器兼容性（Chrome/Firefox）
- [ ] 无已知critical bugs

---

## 🙋 常见问题

**Q: 如何快速查看项目状态？**  
A: 查看 `dev-log/SUMMARY.md` 的进度表

**Q: 遇到问题应该怎么办？**  
A: 在当日dev-log中记录问题，包括错误日志、尝试过的方案、建议的解决方向

**Q: 如何添加新功能或修改需求？**  
A: 更新相关文档（如docs/01-REQUIREMENTS.md），然后在下一日的dev-log中反映到计划中

**Q: 代码风格有要求吗？**  
A: 见 `docs/07-DEVELOPMENT-GUIDE.md`

---

## 📞 联系方式
- 技术支持：查阅对应的docs文档
- 问题反馈：dev-log中的遗留问题栏
- 文档更新：提交前同步相关文档

---

**最后更新**：2026-06-22  
**维护者**：Claude Copilot
