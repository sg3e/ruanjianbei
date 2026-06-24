# 06 部署手册

## 📋 文档信息
- **版本**：1.0
- **最后更新**：2026-06-22
- **维护者**：Claude Copilot
- **状态**：完成 ✅

---

## 1. 系统要求

### 1.1 硬件要求

| 项目 | 最低配置 | 推荐配置 |
|------|---------|---------|
| CPU | 2核 | 4核+ |
| 内存 | 2GB | 4GB+ |
| 磁盘 | 500MB | 2GB+ |
| 网络 | 无需（本地）| - |

### 1.2 软件要求

| 软件 | 版本 | 说明 |
|------|------|------|
| Python | 3.8+ | 必需 |
| pip | 20.0+ | 包管理器 |
| Git | - | 可选，版本控制 |
| 浏览器 | Chrome/Firefox 最新版 | 前端访问 |

### 1.3 支持系统

- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu 18.04+)

---

## 2. 本地开发部署

### 2.1 前置检查

```bash
# 检查Python版本
python --version
# 应该显示 Python 3.8 或更高

# 检查pip
pip --version
# 应该显示 pip 20.0 或更高
```

如果版本不符，请从 https://www.python.org 下载安装。

### 2.2 一键启动（推荐）

#### Windows

1. 进入项目目录
```bash
cd clipboard-manager/backend
```

2. 双击 `start.bat` 文件

预期效果：
- ✅ 自动创建虚拟环境
- ✅ 自动安装依赖
- ✅ 启动Flask服务
- ✅ 自动打开浏览器访问 http://localhost:5000

#### Linux / macOS

```bash
cd clipboard-manager/backend
bash start.sh
```

预期效果：同上

### 2.3 手动部署步骤

如果一键启动不成功，可以手动部署：

#### 第1步：创建虚拟环境

```bash
cd clipboard-manager/backend

# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

#### 第2步：安装依赖

```bash
pip install -r requirements.txt
```

预期输出：
```
Successfully installed Flask-2.0.1 flask-cors-3.0.10 Pillow-9.0.0 ...
```

#### 第3步：启动服务

```bash
python app.py
```

预期输出：
```
* Running on http://localhost:5000
* Debug mode: on
```

#### 第4步：打开浏览器

访问：http://localhost:5000

看到首页表示部署成功 ✅

---

## 3. dependencies 依赖

### 3.1 requirements.txt

```
Flask==2.3.2
flask-cors==4.0.0
Pillow==10.0.0
```

### 3.2 各依赖说明

| 依赖 | 版本 | 用途 |
|------|------|------|
| Flask | 2.3.2 | Web框架 |
| flask-cors | 4.0.0 | 跨域支持 |
| Pillow | 10.0.0 | 图片处理（缩略图） |

### 3.3 安装故障排查

**问题1**：pip install超时
```bash
# 解决方案：使用国内镜像
pip install -i https://pypi.tsinghua.edu.cn/simple -r requirements.txt
```

**问题2**：Pillow安装失败
```bash
# Windows可能需要VC++环境，下载：
# https://support.microsoft.com/en-us/help/2977003

# 或使用预编译轮子
pip install --only-binary=:all: Pillow
```

**问题3**：权限不足
```bash
# 使用 --user 标志
pip install --user -r requirements.txt
```

---

## 4. 配置

### 4.1 app.py 配置

| 配置项 | 值 | 说明 |
|--------|-----|------|
| HOST | localhost | 仅本地访问 |
| PORT | 5000 | 服务端口 |
| DEBUG | True | 调试模式 |
| CORS_ORIGINS | * | 允许所有跨域 |

### 4.2 数据库配置

- 路径：`backend/data/clipboard.db`
- 自动创建：首次运行时自动生成
- 数据保留：3-5天（可配置）

### 4.3 图片存储配置

- 存储路径：`backend/assets/images/`
- 缩略图大小：150x150px
- 最大上传：5MB
- 支持格式：jpg, jpeg, png, gif, webp

---

## 5. 启动脚本详解

### 5.1 start.bat (Windows)

```batch
@echo off
REM 检查虚拟环境
if not exist venv (
    echo 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 安装依赖
echo 安装依赖...
pip install -r requirements.txt

REM 启动应用
echo 启动应用...
start http://localhost:5000
python app.py
```

### 5.2 start.sh (Linux/macOS)

```bash
#!/bin/bash

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt

# 启动应用
echo "启动应用..."
python app.py

# 打开浏览器（macOS）
open http://localhost:5000 2>/dev/null || \
xdg-open http://localhost:5000 2>/dev/null || \
echo "请手动打开 http://localhost:5000"
```

---

## 6. 常见问题与排查

### 问题1：Port 5000 already in use

**原因**：端口被其他程序占用

**解决方案**
```bash
# Windows：查找占用进程
netstat -ano | findstr :5000

# 杀死进程
taskkill /PID <PID> /F

# 或者改用其他端口（编辑app.py）
app.run(port=5001)
```

### 问题2：ModuleNotFoundError: No module named 'flask'

**原因**：虚拟环境未激活或依赖未安装

**解决方案**
```bash
# 检查虚拟环境是否激活
which python  # Linux/macOS
where python  # Windows

# 重新安装依赖
pip install -r requirements.txt
```

### 问题3：SQLite database is locked

**原因**：数据库被多个进程访问

**解决方案**
```bash
# 检查是否有多个Python进程
ps aux | grep python

# 关闭其他Python进程，只保留一个
# 然后重启应用
```

### 问题4：Pillow无法加载（RuntimeError）

**原因**：操作系统缺少图像库

**解决方案**
```bash
# Linux：安装开发库
sudo apt-get install python3-dev libjpeg-dev libpng-dev

# 重新安装Pillow
pip install --force-reinstall Pillow

# macOS
brew install libjpeg libpng
```

### 问题5：前端图片无法显示

**原因**：assets/images目录不存在或无权限

**解决方案**
```bash
# 检查目录是否存在
ls -la backend/assets/images/

# 创建目录
mkdir -p backend/assets/images/

# 检查权限（应该是可读写）
chmod 755 backend/assets/images/
```

---

## 7. 验证部署成功

### 7.1 服务检查

```bash
# 检查Flask是否运行
curl http://localhost:5000/api/setting

# 预期返回
# {"code":0,"msg":"成功","data":{"retention_days":3}}
```

### 7.2 前端检查

```bash
# 访问主页
http://localhost:5000

# 检查项：
# ✅ 页面能正常加载
# ✅ 搜索框和按钮可见
# ✅ 浏览器控制台无错误
# ✅ 时效选择器显示1/3/5天
```

### 7.3 功能检查

1. **粘贴文本**
   - 在输入框粘贴文本
   - 卡片应该出现

2. **粘贴图片**
   - 在输入框粘贴图片
   - 应该显示缩略图

3. **搜索**
   - 输入关键词
   - 列表应该过滤

4. **操作**
   - 点击置顶/删除/复制
   - 应该立即反映

---

## 8. 日志与调试

### 8.1 查看日志

```bash
# 运行时日志在终端显示
# 如果需要保存日志
python app.py > app.log 2>&1

# 查看日志
tail -f app.log
```

### 8.2 调试模式

```python
# app.py
app.run(debug=True)  # 开启调试

# 调试特性：
# - 自动重启
# - 详细错误页面
# - 交互式调试器
```

### 8.3 浏览器开发工具

```bash
# Chrome/Firefox按 F12 打开开发工具
# 检查项：
# - Console：是否有JS错误
# - Network：API请求是否正常
# - Storage：localStorage是否保存配置
```

---

## 9. 卸载 & 清理

### 9.1 完全卸载

```bash
# 删除虚拟环境
rm -rf backend/venv

# 删除数据库（谨慎操作）
rm backend/data/clipboard.db

# 删除缓存
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
```

### 9.2 恢复出厂

```bash
# 调用重置接口
curl -X POST "http://localhost:5000/api/demo/reset?mode=restore"

# 或在前端点击"恢复演示"按钮
```

---

## 10. 升级 & 维护

### 10.1 更新依赖

```bash
# 检查过期包
pip list --outdated

# 更新所有包
pip install --upgrade -r requirements.txt

# 更新单个包
pip install --upgrade Flask
```

### 10.2 数据备份

```bash
# 定期备份数据库
cp backend/data/clipboard.db backend/data/backup_$(date +%Y%m%d).db

# 定期备份图片
tar -czf images_backup_$(date +%Y%m%d).tar.gz backend/assets/images/
```

### 10.3 数据库维护

```bash
# 定期清理和优化
# 连接到SQLite
sqlite3 backend/data/clipboard.db

# 执行维护命令
VACUUM;
ANALYZE;
```

---

## 11. 安全建议

### 11.1 本地部署安全

- ✅ 仅在localhost运行（不暴露网络）
- ✅ 输入校验和SQL注入防护
- ✅ 定期备份重要数据
- ✅ 防火墙阻止外部访问5000端口

### 11.2 文件权限

```bash
# 数据库文件权限
chmod 600 backend/data/clipboard.db

# 图片目录权限
chmod 755 backend/assets/images/
```

---

## 变更历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0 | 2026-06-22 | 初始版本完成 |

---

**维护者**：Claude Copilot  
**最后更新**：2026-06-22  
**审核状态**：✅ 已批准
