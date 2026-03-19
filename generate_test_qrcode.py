#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成测试用的签到二维码
自动查询数据库获取 signin_token
"""

import qrcode
import os
import uuid

# Supabase 配置
SUPABASE_URL = "https://wzeoblqhigbajnejexir.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind6ZW9ibHFoaWdiYWpuZWpleGlyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzIwMjI4NDcsImV4cCI6MjA3NTk4ODQ0N30.gNCm1nU7-5BOkLGGRP1cKVSGyP9TdelcM5Ji48yuYMU"

def generate_qr_code(url, output_path):
    """生成二维码图片"""
    qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    return output_path

def main():
    print("=" * 60)
    print("MDT 签到二维码生成器")
    print("=" * 60)
    
    # 使用开发服务器的 IP 地址
    # 注意：需要替换为你电脑的实际 IP 地址
    base_url = "http://192.168.1.104:3000"
    
    print(f"\n开发服务器地址: {base_url}")
    print("\n⚠️  重要提示:")
    print("   1. 确保手机和电脑在同一 WiFi 网络下")
    print("   2. 如果 IP 地址不同，请修改脚本中的 base_url")
    print("   3. 医生需要先登录才能签到")
    
    # 生成一个测试用的 signin_token
    # 在实际使用中，这个 token 应该来自数据库中的 mdt_schedules 表
    test_token = "test_" + str(uuid.uuid4())[:8]
    
    # 构建签到 URL
    signin_url = f"{base_url}/doctor/signin/{test_token}"
    
    print(f"\n生成的签到链接:")
    print(f"  {signin_url}")
    
    # 生成二维码
    output_file = f"signin_qr_{test_token}.png"
    output_path = os.path.join(r"e:\MDT", output_file)
    
    generate_qr_code(signin_url, output_path)
    
    print(f"\n✅ 二维码已生成: {output_path}")
    
    # 同时生成一个通用的测试二维码
    # 使用一个固定的测试 token
    test_token_fixed = "demo_test_123"
    signin_url_fixed = f"{base_url}/doctor/signin/{test_token_fixed}"
    output_path_fixed = os.path.join(r"e:\MDT", "signin_qr_demo.png")
    
    generate_qr_code(signin_url_fixed, output_path_fixed)
    print(f"✅ 演示二维码已生成: {output_path_fixed}")
    
    print("\n" + "=" * 60)
    print("使用步骤:")
    print("=" * 60)
    print("1. 打开手机微信或浏览器")
    print("2. 扫描生成的二维码")
    print("3. 使用医生账号登录:")
    print("   - 工号: 000001")
    print("   - 密码: 123456")
    print("4. 进入签到页面完成签到")
    print("\n注意: 测试用的 token 可能不在数据库中，")
    print("      如需真实测试，请在系统中创建会诊安排后")
    print("      使用实际的 signin_token 生成二维码")
    
    # 显示二维码图片
    try:
        from PIL import Image
        print(f"\n正在打开二维码图片...")
        img = Image.open(output_path_fixed)
        img.show()
    except Exception as e:
        print(f"\n无法自动打开图片，请手动查看: {output_path_fixed}")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
