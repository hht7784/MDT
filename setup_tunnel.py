#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
设置 Cloudflare Tunnel 内网穿透
用于手机通过公网访问本地开发服务器
"""

import os
import subprocess
import sys
import time
import urllib.request
import zipfile

CLOUDFLARED_URL = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe"
CLOUDFLARED_PATH = r"e:\MDT\cloudflared.exe"

def download_cloudflared():
    """下载 cloudflared"""
    if os.path.exists(CLOUDFLARED_PATH):
        print("✓ cloudflared 已存在")
        return True
    
    print("正在下载 cloudflared...")
    print(f"下载地址: {CLOUDFLARED_URL}")
    
    try:
        urllib.request.urlretrieve(CLOUDFLARED_URL, CLOUDFLARED_PATH)
        print(f"✓ 下载完成: {CLOUDFLARED_PATH}")
        return True
    except Exception as e:
        print(f"✗ 下载失败: {e}")
        return False

def start_tunnel(port=3000):
    """启动内网穿透隧道"""
    if not os.path.exists(CLOUDFLARED_PATH):
        print("✗ cloudflared 不存在，请先下载")
        return None
    
    print(f"\n正在启动内网穿透隧道...")
    print(f"本地端口: {port}")
    print("请等待几秒钟，公网URL将会显示...\n")
    
    # 启动隧道
    cmd = [CLOUDFLARED_PATH, "tunnel", "--url", f"http://localhost:{port}"]
    
    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        public_url = None
        
        # 读取输出获取公网URL
        for line in process.stdout:
            print(line.strip())
            
            # 提取公网URL
            if "trycloudflare.com" in line:
                # 提取 https://xxx.trycloudflare.com 格式的URL
                import re
                match = re.search(r'https://[a-zA-Z0-9-]+\.trycloudflare\.com', line)
                if match:
                    public_url = match.group(0)
                    print("\n" + "="*60)
                    print(f"🎉 内网穿透成功！")
                    print(f"🌐 公网访问地址: {public_url}")
                    print("="*60)
                    break
        
        return process, public_url
        
    except Exception as e:
        print(f"✗ 启动隧道失败: {e}")
        return None, None

def generate_qr_code(url, output_path):
    """生成二维码"""
    try:
        import qrcode
        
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
        
        print(f"\n✅ 二维码已生成: {output_path}")
        
        # 尝试打开图片
        try:
            from PIL import Image
            img = Image.open(output_path)
            img.show()
        except:
            pass
            
        return True
    except ImportError:
        print("✗ 请安装 qrcode: pip install qrcode[pil]")
        return False

def main():
    print("="*60)
    print("Cloudflare Tunnel 内网穿透设置")
    print("="*60)
    
    # 1. 下载 cloudflared
    if not download_cloudflared():
        print("\n✗ 下载失败，请检查网络连接")
        return 1
    
    # 2. 启动隧道
    process, public_url = start_tunnel(port=3000)
    
    if not public_url:
        print("\n✗ 未能获取公网URL，请检查输出信息")
        return 1
    
    # 3. 生成二维码
    print("\n正在生成二维码...")
    
    # 生成登录二维码
    login_url = f"{public_url}/login"
    login_qr_path = r"e:\MDT\qr_login.png"
    generate_qr_code(login_url, login_qr_path)
    
    # 生成医生端首页二维码
    doctor_url = f"{public_url}/doctor"
    doctor_qr_path = r"e:\MDT\qr_doctor.png"
    generate_qr_code(doctor_url, doctor_qr_path)
    
    print("\n" + "="*60)
    print("使用说明:")
    print("="*60)
    print(f"\n1. 公网访问地址: {public_url}")
    print(f"2. 登录页面: {login_url}")
    print(f"3. 医生端: {doctor_url}")
    print("\n4. 测试账号:")
    print("   - 医生: 工号 000001, 密码 123456")
    print("   - 管理员: 工号 045012, 密码 804903@Hy")
    print("\n5. 签到二维码:")
    print("   在系统中创建会诊安排后，访问管理端的考勤页面")
    print("   即可看到签到二维码")
    print("\n⚠️  注意:")
    print("   - 保持此窗口运行以保持隧道连接")
    print("   - 每次启动会生成新的公网URL")
    print("   - 免费版URL有效期为24小时")
    
    print("\n按 Ctrl+C 停止隧道...")
    
    try:
        process.wait()
    except KeyboardInterrupt:
        print("\n\n正在停止隧道...")
        process.terminate()
        print("✓ 隧道已关闭")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
