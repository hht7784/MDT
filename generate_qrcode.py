#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成 MDT 签到二维码
用于测试手机端签到功能
"""

import qrcode
import os
from datetime import datetime

def generate_signin_qr(url, output_path, title=""):
    """生成签到二维码"""
    
    # 创建 QRCode 对象
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    
    # 添加数据
    qr.add_data(url)
    qr.make(fit=True)
    
    # 生成图像
    img = qr.make_image(fill_color="black", back_color="white")
    
    # 保存
    img.save(output_path)
    
    print(f"✅ 二维码已生成: {output_path}")
    print(f"📱 扫码链接: {url}")
    
    return output_path

def main():
    print("=" * 60)
    print("MDT 签到二维码生成器")
    print("=" * 60)
    
    # 基础 URL（使用本地开发服务器地址）
    base_url = "http://192.168.1.104:3000"
    
    # 生成测试用的签到 token
    # 注意：这个 token 需要与数据库中的 schedule 记录匹配
    # 这里我们先生成一个示例二维码，你需要在系统中创建实际的会诊安排
    
    print("\n请选择生成方式:")
    print("1. 使用现有的 signin_token 生成二维码")
    print("2. 生成测试二维码（用于演示）")
    
    choice = input("\n请选择 (1/2): ").strip()
    
    if choice == "1":
        token = input("请输入 signin_token: ").strip()
        if not token:
            print("❌ token 不能为空")
            return 1
        
        url = f"{base_url}/doctor/signin/{token}"
        output_file = f"signin_qr_{token[:8]}.png"
        
    else:
        # 生成测试二维码
        test_token = "test_token_12345"
        url = f"{base_url}/doctor/signin/{test_token}"
        output_file = "signin_qr_test.png"
        print(f"\n⚠️  注意：这是测试二维码，token '{test_token}' 需要在数据库中存在才能正常签到")
    
    # 生成二维码
    output_path = os.path.join(r"e:\MDT", output_file)
    generate_signin_qr(url, output_path)
    
    print("\n" + "=" * 60)
    print("使用说明:")
    print("=" * 60)
    print("1. 确保手机和电脑在同一 WiFi 网络下")
    print(f"2. 开发服务器地址: {base_url}")
    print("3. 使用手机微信或浏览器扫描二维码")
    print("4. 登录医生账号后即可签到")
    print("\n⚠️  重要提示:")
    print("   - 如果使用手机测试，需要将 localhost:3000 替换为电脑 IP 地址")
    print("   - 确保 signin_token 在数据库中存在")
    print("   - 医生需要先登录才能签到")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
