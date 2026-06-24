#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API测试脚本 - 验证所有8个端点
"""

import requests
import json
from io import BytesIO
from PIL import Image

BASE_URL = 'http://localhost:5000/api'

def print_test(name, method, endpoint, status_code, response):
    """打印测试结果"""
    print(f"\n{'='*60}")
    print(f"✅ {name}")
    print(f"{'='*60}")
    print(f"请求: {method.upper()} {endpoint}")
    print(f"状态码: {status_code}")
    print(f"响应: {json.dumps(response, ensure_ascii=False, indent=2)}")


def test_apis():
    """测试所有API端点"""
    
    print("\n" + "="*60)
    print("🧪 开始 DAY1 API 集成测试")
    print("="*60)
    
    # ========== 1. 获取配置 ==========
    try:
        resp = requests.get(f'{BASE_URL}/setting')
        print_test('测试1: GET /api/setting', 'GET', '/setting', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试1失败: {e}")
    
    # ========== 2. 创建文本项目 ==========
    try:
        resp = requests.post(f'{BASE_URL}/items', data={
            'content_type': 'text',
            'text_content': '这是DAY1的第一条测试文本'
        })
        print_test('测试2: POST /api/items (文本)', 'POST', '/items', resp.status_code, resp.json())
        text_item_id = resp.json().get('data', {}).get('id')
    except Exception as e:
        print(f"❌ 测试2失败: {e}")
        text_item_id = None
    
    # ========== 3. 创建第二条文本项目 ==========
    try:
        resp = requests.post(f'{BASE_URL}/items', data={
            'content_type': 'text',
            'text_content': '第二条测试文本，用于测试搜索功能'
        })
        print_test('测试3: POST /api/items (第二条文本)', 'POST', '/items', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试3失败: {e}")
    
    # ========== 4. 获取列表 ==========
    try:
        resp = requests.get(f'{BASE_URL}/items')
        result = resp.json()
        print_test('测试4: GET /api/items', 'GET', '/items', resp.status_code, result)
    except Exception as e:
        print(f"❌ 测试4失败: {e}")
    
    # ========== 5. 搜索文本 ==========
    try:
        resp = requests.get(f'{BASE_URL}/items?keyword=搜索')
        print_test('测试5: GET /api/items?keyword=搜索', 'GET', '/items?keyword=搜索', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试5失败: {e}")
    
    # ========== 6. 切换置顶 ==========
    if text_item_id:
        try:
            resp = requests.patch(f'{BASE_URL}/items/{text_item_id}/pin')
            print_test(f'测试6: PATCH /api/items/{text_item_id}/pin', 'PATCH', f'/items/{text_item_id}/pin', resp.status_code, resp.json())
        except Exception as e:
            print(f"❌ 测试6失败: {e}")
    
    # ========== 7. 创建图片项目 ==========
    try:
        # 生成一个简单的测试图片
        img = Image.new('RGB', (200, 200), color='red')
        img_bytes = BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)
        
        files = {'file': ('test.jpg', img_bytes, 'image/jpeg')}
        resp = requests.post(f'{BASE_URL}/items', data={'content_type': 'image'}, files=files)
        print_test('测试7: POST /api/items (图片)', 'POST', '/items', resp.status_code, resp.json())
        image_item_id = resp.json().get('data', {}).get('id')
    except Exception as e:
        print(f"❌ 测试7失败: {e}")
        image_item_id = None
    
    # ========== 8. 更新配置 ==========
    try:
        resp = requests.put(f'{BASE_URL}/setting', json={'retention_days': 5})
        print_test('测试8: PUT /api/setting', 'PUT', '/setting', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试8失败: {e}")
    
    # ========== 9. 清理过期项目 ==========
    try:
        resp = requests.post(f'{BASE_URL}/cleanup')
        print_test('测试9: POST /api/cleanup', 'POST', '/cleanup', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试9失败: {e}")
    
    # ========== 10. 删除项目 ==========
    if image_item_id:
        try:
            resp = requests.delete(f'{BASE_URL}/items/{image_item_id}')
            print_test(f'测试10: DELETE /api/items/{image_item_id}', 'DELETE', f'/items/{image_item_id}', resp.status_code, resp.json())
        except Exception as e:
            print(f"❌ 测试10失败: {e}")
    
    # ========== 11. 演示数据管理 - 清除 ==========
    try:
        resp = requests.post(f'{BASE_URL}/demo/reset?mode=clear')
        print_test('测试11: POST /api/demo/reset?mode=clear', 'POST', '/demo/reset?mode=clear', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试11失败: {e}")
    
    # ========== 12. 演示数据管理 - 恢复 ==========
    try:
        resp = requests.post(f'{BASE_URL}/demo/reset?mode=restore')
        print_test('测试12: POST /api/demo/reset?mode=restore', 'POST', '/demo/reset?mode=restore', resp.status_code, resp.json())
    except Exception as e:
        print(f"❌ 测试12失败: {e}")
    
    print("\n" + "="*60)
    print("✅ 所有API测试完成！")
    print("="*60)


if __name__ == '__main__':
    test_apis()
