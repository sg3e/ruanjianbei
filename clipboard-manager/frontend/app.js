/**
 * 剪贴历史管理工具 - 前端交互逻辑
 */

// ===== 常量 =====
const API_BASE = '/api';
const PAGE_SIZE = 12;
const SEARCH_DEBOUNCE = 300;

// ===== 状态 =====
let currentPage = 1;
let currentKeyword = '';
let totalPages = 1;
let searchTimer = null;

// ===== DOM引用 =====
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => document.querySelectorAll(sel);

const dom = {
    searchInput: $('#searchInput'),
    clearSearch: $('#clearSearch'),
    retentionSelect: $('#retentionSelect'),
    pasteZone: $('#pasteZone'),
    loading: $('#loading'),
    emptyState: $('#emptyState'),
    cardList: $('#cardList'),
    pagination: $('#pagination'),
    prevPage: $('#prevPage'),
    nextPage: $('#nextPage'),
    pageInfo: $('#pageInfo'),
    cleanupBtn: $('#cleanupBtn'),
    demoRestoreBtn: $('#demoRestoreBtn'),
    demoClearBtn: $('#demoClearBtn'),
    toast: $('#toast'),
    imageModal: $('#imageModal'),
    modalImage: $('#modalImage'),
    modalClose: $('#modalClose'),
};

// ===== 工具函数 =====
function showToast(msg, type = '') {
    dom.toast.textContent = msg;
    dom.toast.className = 'toast show ' + type;
    setTimeout(() => { dom.toast.className = 'toast'; }, 2500);
}

function formatTime(isoStr) {
    if (!isoStr) return '';
    const d = new Date(isoStr);
    const pad = (n) => String(n).padStart(2, '0');
    const now = new Date();
    const isToday = d.toDateString() === now.toDateString();
    const time = `${pad(d.getHours())}:${pad(d.getMinutes())}`;
    if (isToday) return `今天 ${time}`;
    return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())} ${time}`;
}

function formatExpiry(isoStr) {
    if (!isoStr) return '';
    const d = new Date(isoStr);
    const now = new Date();
    const diffMs = d - now;
    const diffDays = Math.ceil(diffMs / (1000 * 60 * 60 * 24));
    if (diffDays <= 0) return '已过期';
    if (diffDays === 1) return '明天过期';
    return `${diffDays}天后过期`;
}

async function apiFetch(url, options = {}) {
    try {
        const res = await fetch(API_BASE + url, {
            headers: { 'Accept': 'application/json' },
            ...options,
        });
        const data = await res.json();
        if (data.code !== 0) {
            throw new Error(data.msg || '请求失败');
        }
        return data;
    } catch (err) {
        if (err.message !== '请求失败') {
            showToast('网络错误：' + err.message, 'error');
        } else {
            showToast(err.message, 'error');
        }
        throw err;
    }
}

// ===== 图片路径处理 =====
function getImageUrl(path) {
    if (!path) return '';
    // 后端返回的是相对于backend目录的路径，需要映射到/assets/images/
    const filename = path.replace(/\\/g, '/').split('/').pop();
    return '/assets/images/' + filename;
}

// ===== 卡片渲染 =====
function renderCard(item) {
    const isImage = item.content_type === 'image';
    const timeStr = formatTime(item.created_at);
    const expiryStr = item.expires_at ? formatExpiry(item.expires_at) : '';
    const pinnedClass = item.is_pinned ? ' pinned' : '';

    let contentHtml = '';
    if (isImage) {
        const imgUrl = getImageUrl(item.image_path);
        contentHtml = `<img src="${imgUrl}" alt="剪贴图片" loading="lazy" onclick="openImageModal('${imgUrl}')">`;
    } else {
        contentHtml = `<div class="card-content">${escapeHtml(item.text_content || '')}</div>`;
    }

    return `
        <div class="card${pinnedClass}" data-id="${item.id}">
            <div class="card-header">
                <span class="card-time">${timeStr}${expiryStr ? ' · ' + expiryStr : ''}</span>
                <div class="card-badges">
                    ${item.is_pinned ? '<span class="badge badge-pinned">📌 置顶</span>' : ''}
                    <span class="badge badge-type">${isImage ? '🖼 图片' : '📝 文本'}</span>
                </div>
            </div>
            ${isImage ? contentHtml : contentHtml}
            <div class="card-actions">
                ${!isImage ? `<button class="btn-sm btn-copy" onclick="copyText(${item.id})">📋 复制</button>` : ''}
                <button class="btn-sm btn-pin" onclick="togglePin(${item.id})">${item.is_pinned ? '📌 取消置顶' : '📌 置顶'}</button>
                <button class="btn-sm btn-delete" onclick="deleteItem(${item.id})">🗑 删除</button>
            </div>
        </div>
    `;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function renderCards(items) {
    if (!items || items.length === 0) {
        dom.cardList.innerHTML = '';
        dom.emptyState.style.display = 'block';
        dom.pagination.style.display = 'none';
        return;
    }
    dom.emptyState.style.display = 'none';
    dom.cardList.innerHTML = items.map(renderCard).join('');
}

function updatePagination() {
    if (totalPages <= 1) {
        dom.pagination.style.display = 'none';
        return;
    }
    dom.pagination.style.display = 'flex';
    dom.prevPage.disabled = currentPage <= 1;
    dom.nextPage.disabled = currentPage >= totalPages;
    dom.pageInfo.textContent = `第 ${currentPage} / ${totalPages} 页`;
}

// ===== 加载列表 =====
async function loadItems(page = 1, keyword = '') {
    dom.loading.style.display = 'block';
    dom.emptyState.style.display = 'none';
    dom.cardList.innerHTML = '';

    try {
        const params = new URLSearchParams({ page, limit: PAGE_SIZE });
        if (keyword) params.set('keyword', keyword);

        const data = await apiFetch(`/items?${params}`);
        const items = data.data?.items || [];
        totalPages = data.data?.total_pages || 1;
        currentPage = data.data?.page || page;

        renderCards(items);
        updatePagination();
    } catch (err) {
        dom.emptyState.style.display = 'block';
        dom.pagination.style.display = 'none';
    } finally {
        dom.loading.style.display = 'none';
    }
}

// ===== 搜索 =====
function handleSearch() {
    const keyword = dom.searchInput.value.trim();
    if (keyword === currentKeyword) return;
    currentKeyword = keyword;
    currentPage = 1;

    // 显示/隐藏清除按钮
    if (keyword) {
        dom.clearSearch.classList.add('visible');
    } else {
        dom.clearSearch.classList.remove('visible');
    }

    loadItems(1, keyword);
}

function clearSearch() {
    dom.searchInput.value = '';
    currentKeyword = '';
    currentPage = 1;
    dom.clearSearch.classList.remove('visible');
    loadItems(1, '');
}

// ===== 配置管理 =====
async function loadConfig() {
    try {
        const data = await apiFetch('/setting');
        const retentionDays = data.data?.retention_days;
        if (retentionDays) {
            dom.retentionSelect.value = retentionDays;
            localStorage.setItem('retention_days', retentionDays);
        }
    } catch (err) {
        // 从localStorage回退
        const cached = localStorage.getItem('retention_days');
        if (cached) {
            dom.retentionSelect.value = cached;
        }
    }
}

async function updateConfig(retentionDays) {
    try {
        await apiFetch('/setting', {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ retention_days: parseInt(retentionDays) }),
        });
        localStorage.setItem('retention_days', retentionDays);
        showToast('⏱ 保留天数已更新为 ' + retentionDays + ' 天', 'success');
        loadItems(currentPage, currentKeyword);
    } catch (err) {
        // 回滚select
        const cached = localStorage.getItem('retention_days') || '3';
        dom.retentionSelect.value = cached;
    }
}

// ===== 创建项目 =====
async function createTextItem(text) {
    if (!text || !text.trim()) return;

    const formData = new FormData();
    formData.append('content_type', 'text');
    formData.append('text_content', text.trim());

    try {
        await apiFetch('/items', { method: 'POST', body: formData });
        showToast('✅ 文本已保存', 'success');
        loadItems(1, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

async function createImageItem(file) {
    const formData = new FormData();
    formData.append('content_type', 'image');
    formData.append('file', file);

    try {
        await apiFetch('/items', { method: 'POST', body: formData });
        showToast('🖼 图片已保存', 'success');
        loadItems(1, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

// ===== 粘贴处理 =====
function handlePaste(e) {
    const items = e.clipboardData?.items;
    if (!items) return;

    for (const item of items) {
        if (item.type === 'text/plain') {
            // 文本粘贴
            item.getAsString((text) => {
                if (text && text.trim()) {
                    createTextItem(text);
                }
            });
        } else if (item.type.startsWith('image/')) {
            // 图片粘贴
            const file = item.getAsFile();
            if (file) {
                // 前端预校验
                const allowedTypes = ['image/png', 'image/jpeg', 'image/gif', 'image/webp'];
                if (!allowedTypes.includes(file.type)) {
                    showToast('❌ 不支持的图片格式，仅支持 PNG/JPG/GIF/WebP', 'error');
                    return;
                }
                if (file.size > 5 * 1024 * 1024) {
                    showToast('❌ 图片大小不能超过 5MB', 'error');
                    return;
                }
                createImageItem(file);
            }
        }
    }
}

// ===== 删除 =====
async function deleteItem(id) {
    if (!confirm('确认删除该项？')) return;

    try {
        await apiFetch(`/items/${id}`, { method: 'DELETE' });
        showToast('🗑 已删除', 'success');

        // 如果当前页删除后为空，回到上一页
        const cards = dom.cardList.querySelectorAll('.card');
        if (cards.length <= 1 && currentPage > 1) {
            currentPage--;
        }
        loadItems(currentPage, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

// ===== 置顶切换 =====
async function togglePin(id) {
    try {
        const data = await apiFetch(`/items/${id}/pin`, { method: 'PATCH' });
        const pinned = data.data?.is_pinned;
        showToast(pinned ? '📌 已置顶' : '📌 已取消置顶', 'success');
        loadItems(currentPage, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

// ===== 复制文本 =====
async function copyText(id) {
    try {
        // 先获取完整文本
        const data = await apiFetch(`/items?page=1&limit=100`);
        const items = data.data?.items || [];
        const item = items.find(i => i.id === id);
        if (!item || !item.text_content) {
            showToast('❌ 未找到文本内容', 'error');
            return;
        }

        await navigator.clipboard.writeText(item.text_content);
        showToast('📋 已复制到剪贴板', 'success');
    } catch (err) {
        // 降级方案：使用 execCommand
        try {
            const textarea = document.createElement('textarea');
            textarea.value = item?.text_content || '';
            textarea.style.position = 'fixed';
            textarea.style.opacity = '0';
            document.body.appendChild(textarea);
            textarea.select();
            document.execCommand('copy');
            document.body.removeChild(textarea);
            showToast('📋 已复制到剪贴板', 'success');
        } catch (e) {
            showToast('❌ 复制失败，请手动复制', 'error');
        }
    }
}

// ===== 图片预览 =====
function openImageModal(url) {
    dom.modalImage.src = url;
    dom.imageModal.classList.add('show');
}

function closeImageModal() {
    dom.imageModal.classList.remove('show');
    dom.modalImage.src = '';
}

// ===== 清理过期 =====
async function cleanupExpired() {
    if (!confirm('确认清理所有过期项目？此操作不可撤销。')) return;

    try {
        const data = await apiFetch('/cleanup', { method: 'POST' });
        const count = data.data?.deleted_count || 0;
        showToast(`🧹 已清理 ${count} 条过期项目`, 'success');
        loadItems(1, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

// ===== 演示数据管理 =====
async function demoClear() {
    if (!confirm('⚠️ 确认清空所有数据？此操作不可恢复！')) return;
    if (!confirm('再次确认：清空后将无法恢复！')) return;

    try {
        await apiFetch('/demo/reset?mode=clear', { method: 'POST' });
        showToast('🗑 所有数据已清空', 'success');
        currentPage = 1;
        currentKeyword = '';
        dom.searchInput.value = '';
        dom.clearSearch.classList.remove('visible');
        loadItems(1, '');
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

async function demoRestore() {
    if (!confirm('确认恢复演示数据？现有数据将被替换。')) return;

    try {
        await apiFetch('/demo/reset?mode=restore', { method: 'POST' });
        showToast('🎲 演示数据已恢复', 'success');
        loadItems(1, currentKeyword);
    } catch (err) {
        // 错误已在 apiFetch 中处理
    }
}

// ===== 拖拽上传图片 =====
function handleDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    dom.pasteZone.classList.add('drag-over');
}

function handleDragLeave(e) {
    e.preventDefault();
    e.stopPropagation();
    dom.pasteZone.classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    e.stopPropagation();
    dom.pasteZone.classList.remove('drag-over');

    const files = e.dataTransfer?.files;
    if (!files || files.length === 0) return;

    for (const file of files) {
        if (!file.type.startsWith('image/')) {
            showToast('❌ 仅支持图片文件', 'error');
            continue;
        }
        const allowedTypes = ['image/png', 'image/jpeg', 'image/gif', 'image/webp'];
        if (!allowedTypes.includes(file.type)) {
            showToast('❌ 不支持的图片格式，仅支持 PNG/JPG/GIF/WebP', 'error');
            continue;
        }
        if (file.size > 5 * 1024 * 1024) {
            showToast('❌ 图片大小不能超过 5MB', 'error');
            continue;
        }
        createImageItem(file);
    }
}

// ===== 事件绑定 =====
function bindEvents() {
    // 搜索
    dom.searchInput.addEventListener('input', () => {
        clearTimeout(searchTimer);
        searchTimer = setTimeout(handleSearch, SEARCH_DEBOUNCE);
    });
    dom.clearSearch.addEventListener('click', clearSearch);
    // Enter键立即搜索
    dom.searchInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            clearTimeout(searchTimer);
            handleSearch();
        }
    });

    // 保留天数
    dom.retentionSelect.addEventListener('change', () => {
        updateConfig(dom.retentionSelect.value);
    });

    // 粘贴
    document.addEventListener('paste', handlePaste);

    // 拖拽上传
    dom.pasteZone.addEventListener('dragover', handleDragOver);
    dom.pasteZone.addEventListener('dragleave', handleDragLeave);
    dom.pasteZone.addEventListener('drop', handleDrop);

    // 分页
    dom.prevPage.addEventListener('click', () => {
        if (currentPage > 1) {
            loadItems(currentPage - 1, currentKeyword);
        }
    });
    dom.nextPage.addEventListener('click', () => {
        if (currentPage < totalPages) {
            loadItems(currentPage + 1, currentKeyword);
        }
    });

    // 操作按钮
    dom.cleanupBtn.addEventListener('click', cleanupExpired);
    dom.demoRestoreBtn.addEventListener('click', demoRestore);
    dom.demoClearBtn.addEventListener('click', demoClear);

    // 图片模态框
    dom.modalClose.addEventListener('click', closeImageModal);
    dom.imageModal.addEventListener('click', (e) => {
        if (e.target === dom.imageModal) closeImageModal();
    });
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && dom.imageModal.classList.contains('show')) {
            closeImageModal();
        }
    });
}

// ===== 初始化 =====
async function init() {
    bindEvents();
    await loadConfig();
    await loadItems(1, '');
}

// 启动
document.addEventListener('DOMContentLoaded', init);
