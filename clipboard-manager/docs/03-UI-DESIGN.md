# 03 UI设计规范

## 📋 文档信息
- **版本**：1.0
- **最后更新**：2026-06-22
- **维护者**：Claude Copilot
- **状态**：完成 ✅

---

## 1. 设计理念

- **简洁性**：最少化设计元素，避免视觉混乱
- **轻量化**：快速加载，响应灵敏
- **蓝色调**：淡蓝色系，温和舒适
- **清晰层级**：优先级明确，用户易理解

---

## 2. 配色方案

### 2.1 主色调

| 名称 | 十六进制 | RGB | 用途 |
|------|---------|-----|------|
| 淡蓝背景 | #E8F4F8 | 232, 244, 248 | 页面背景 |
| 浅蓝卡片 | #F0F8FB | 240, 248, 251 | 卡片背景 |
| 中蓝 | #C5E1E0 | 197, 225, 224 | 边界/分割线 |
| 深蓝 | #3B7A9E | 59, 122, 158 | 按钮/链接 |
| 白 | #FFFFFF | 255, 255, 255 | 卡片内容区 |
| 深灰 | #333333 | 51, 51, 51 | 文字 |
| 浅灰 | #999999 | 153, 153, 153 | 辅助文字 |

### 2.2 状态颜色

| 状态 | 颜色 | 用途 |
|------|------|------|
| 成功 | #4CAF50 | 置顶成功、保存成功 |
| 错误 | #F44336 | 删除警告、错误提示 |
| 警告 | #FF9800 | 文件过大、格式错误 |
| 信息 | #2196F3 | 加载中、复制提示 |

---

## 3. 排版规范

### 3.1 字体

```css
/* 字体栈 */
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
```

### 3.2 字号

| 用途 | 大小 | 行高 |
|------|------|------|
| 页面标题 | 28px | 1.4 |
| 小节标题 | 18px | 1.5 |
| 卡片标题 | 14px | 1.6 |
| 正文 | 14px | 1.6 |
| 辅助文字 | 12px | 1.5 |
| 按钮 | 14px | 1 |

### 3.3 字重

| 用途 | 字重 |
|------|------|
| 标题 | 600 (semi-bold) |
| 正文 | 400 (regular) |
| 辅助文字 | 400 |

---

## 4. 布局规范

### 4.1 间距系统

基础单位：8px（8的倍数）

| 尺寸 | 像素 | 用途 |
|------|------|------|
| xs | 4px | 元素间最小间距 |
| sm | 8px | 小间距（内部padding） |
| md | 16px | 标准间距（元素间距） |
| lg | 24px | 大间距（区块间距） |
| xl | 32px | 超大间距（主区块间距） |

### 4.2 整体布局

```
┌─────────────────────────────────────────┐
│ padding: 20px                            │
│ ┌───────────────────────────────────┐  │
│ │ 搜索框 + 时效选择 (height: 50px)  │  │
│ └───────────────────────────────────┘  │
│ margin-bottom: 20px                     │
│ ┌───────────────────────────────────┐  │
│ │ 粘贴输入框 (height: 100px)        │  │
│ └───────────────────────────────────┘  │
│ margin-bottom: 20px                     │
│ ┌───────────────────────────────────┐  │
│ │ 卡片容器 (flex column)            │  │
│ │ - 每张卡片 height: auto           │  │
│ │ - 卡片间距 margin-bottom: 16px   │  │
│ └───────────────────────────────────┘  │
│ margin-top: 20px                        │
│ ┌───────────────────────────────────┐  │
│ │ 底部按钮栏                         │  │
│ └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

---

## 5. 组件设计

### 5.1 搜索框

```
┌─────────────────────────────────┐
│ 🔍 输入关键词...              x │ ← 清空按钮
└─────────────────────────────────┘
```

- 高度：40px
- padding: 8px 16px
- border: 1px solid #C5E1E0
- border-radius: 4px
- 焦点时：border-color: #3B7A9E

### 5.2 时效选择

```
时效选择：[✓ 3天] [ 1天 ] [ 5天 ]
```

- 按钮风格：radio形式
- 高度：36px
- 间距：12px
- 选中状态：背景色#3B7A9E，文字white

### 5.3 粘贴输入框

```
┌─────────────────────────────────────────┐
│ 点击或粘贴内容到此                      │
│                                         │
│ 支持：文本、图片(JPG/PNG/GIF/WebP)    │
└─────────────────────────────────────────┘
```

- 高度：100px
- border: 2px dashed #C5E1E0
- background: #F0F8FB
- padding: 16px
- text-align: center
- color: #999999

### 5.4 卡片

```
┌──────────────────────────────────────┐
│ 📌 content-preview                   │ ← 内容区
│                                       │
│ 📄 文本，共234字  |  2026-06-22 10:30 │ ← 元数据
│                                       │
│ [置顶] [删除]                        │ ← 操作区
└──────────────────────────────────────┘
```

#### 卡片尺寸
- 宽度：100% (max-width: 800px)
- 最小高度：100px
- padding: 16px
- border-radius: 8px
- background: white
- border: 1px solid #C5E1E0
- box-shadow: 0 2px 4px rgba(0,0,0,0.05)
- margin-bottom: 16px

#### 卡片内容区
- 最大高度：200px (溢出时截断)
- 行高：1.6
- 字色：#333333

#### 图片缩略图
- 宽高：150x150px
- border-radius: 4px
- object-fit: cover

#### 元数据行
- 字号：12px
- 颜色：#999999
- 间距：16px

#### 操作按钮
- 按钮大小：28x28px
- 间距：8px
- 样式：纯文字链接
- 悬停：color变成#3B7A9E，加粗

### 5.5 按钮

#### 主按钮（置顶、删除）
```
按钮: 28x28px | 纯文字 | 加粗600 | 蓝色
悬停: 颜色变深 | 背景淡蓝 | 鼠标pointer
```

#### 工程按钮（清空、恢复）
```
[清空数据] [恢复演示]
按钮大小: 40px height, 120px width
padding: 0 16px
background: #3B7A9E
color: white
border: none
border-radius: 4px
margin: 0 8px
```

### 5.6 空状态

```
┌─────────────────────────────────┐
│                                 │
│         📭 无搜索结果           │
│                                 │
│       尝试更换关键词            │
│                                 │
└─────────────────────────────────┘
```

- 垂直居中，padding: 60px 20px
- 图标：大字号(48px)
- 文字：18px，#999999
- 提示：14px，#CCCCCC

---

## 6. 响应式设计

### 6.1 断点

| 屏幕 | 宽度 | 样式调整 |
|------|------|---------|
| 手机 | <600px | 单列、减小padding |
| 平板 | 600-1024px | 单列、正常padding |
| 桌面 | >1024px | 最大宽度1200px，居中 |

### 6.2 响应式规则

```css
/* 手机 */
@media (max-width: 600px) {
  body { padding: 12px; }
  .card { margin-bottom: 12px; }
  .card-actions { flex-direction: column; }
}

/* 平板 */
@media (max-width: 1024px) {
  .container { max-width: 100%; }
}

/* 桌面 */
@media (min-width: 1024px) {
  .container { max-width: 1200px; margin: 0 auto; }
}
```

---

## 7. 交互规范

### 7.1 悬停效果

```
按钮悬停：background-color变化 + cursor: pointer
链接悬停：color变化 + underline + cursor: pointer
输入框焦点：border颜色变化 + box-shadow
```

### 7.2 加载状态

```
API调用中：按钮显示loading...，禁用点击
列表更新中：卡片列表淡化，显示"加载中..."
```

### 7.3 反馈提示

```
✅ 成功：绿色提示，2秒后消失
❌ 错误：红色提示，5秒或用户关闭
ℹ️ 信息：蓝色提示，3秒消失
⚠️ 警告：橙色提示，常驻或用户关闭
```

---

## 8. 无障碍设计

### 8.1 颜色对比度
- 正文与背景：至少 4.5:1
- 按钮与背景：至少 3:1

### 8.2 焦点管理
```css
:focus {
  outline: 2px solid #3B7A9E;
  outline-offset: 2px;
}
```

### 8.3 标签和ARIA
```html
<input placeholder="搜索..." aria-label="搜索剪贴板">
<button aria-label="删除此项">删除</button>
```

---

## 9. 动画规范

### 9.1 过渡效果

| 元素 | 属性 | 时间 |
|------|------|------|
| 按钮 | background-color | 200ms |
| 卡片 | opacity | 300ms |
| 列表更新 | 淡入 | 300ms |

### 9.2 禁用动画

尊重用户偏好设置：
```css
@media (prefers-reduced-motion: reduce) {
  * { animation-duration: 0 !important; }
}
```

---

## 10. 实现示例

### 简化的HTML结构

```html
<div class="container">
  <!-- 顶部栏 -->
  <div class="header">
    <input class="search-input" placeholder="搜索..." />
    <div class="retention-selector">
      <label><input type="radio" name="retention" value="1" /> 1天</label>
      <label><input type="radio" name="retention" value="3" checked /> 3天</label>
      <label><input type="radio" name="retention" value="5" /> 5天</label>
    </div>
  </div>

  <!-- 粘贴输入 -->
  <div class="paste-area">
    <p>点击或粘贴内容到此</p>
  </div>

  <!-- 卡片列表 -->
  <div class="cards-container" id="cardsContainer"></div>

  <!-- 底部按钮 -->
  <div class="footer">
    <button class="btn btn-primary">清空数据</button>
    <button class="btn btn-primary">恢复演示</button>
  </div>
</div>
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
