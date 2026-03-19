#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载 cloudflared 并启动内网穿透
"""

import os
import sys
import urllib.request
import subprocess
import time

CLOUDFLARED_PATH = r"e:\MDT\cloudflared.exe"
CLOUDFLARED_URL = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe"

def download_file():
    """下载 cloudflared"""
    if os.path.exists(CLOUDFLARED_PATH):
        print("✓ cloudflared 已存在，跳过下载")
        return True
    
    print("正在下载 cloudflared...")
    print(f"URL: {CLOUDFLARED_URL}")
    print("请耐心等待...\n")
    
    try:
        # 使用 urllib 下载
        urllib.request.urlretrieve(CLOUDFLARED_URL, CLOUDFLARED_PATH)
        print(f"✓ 下载完成: {CLOUDFLARED_PATH}")
        return True
    except Exception as e:
        print(f"✗ 下载失败: {e}")
        return False

def start_tunnel():
    """启动隧道"""
    print("\n" + "="*60)
    print("启动 Cloudflare Tunnel")
    print("="*60)
    print("\n本地服务: http://localhost:3000")
    print("正在获取公网URL...")
    print("(请等待几秒钟，看到 https://xxx.trycloudflare.com 即为成功)")
    print("\n" + "-"*60 + "\n")
    
    # 使用 subprocess.Popen 来实时显示输出
    cmd = [CLOUDFLARED_PATH, "tunnel", "--url", "http://localhost:3000"]
    
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
        bufsize=1
    )
    
    # 实时读取并显示输出
    try:
        for line in process.stdout:
            print(line, end='')
            
            # 检测到公网URL时高亮显示
            if "trycloudflare.com" in line:
                print("\n" + "="*60)
                print("🎉 内网穿透成功！")
                print("="*60)
    except KeyboardInterrupt:
        print("\n\n正在停止隧道...")
        process.terminate()
        print("✓ 隧道已关闭")
    
    return process.returncode

def main():
    print("="*60)
    print("Cloudflare Tunnel 设置工具")
    print("="*60)
    
    # 1. 下载
    if not download_file():
        print("\n✗ 下载失败")
        return 1
    
    # 2. 启动隧道
    return start_tunnel()

if __name__ == "__main__":
    sys.exit(main())
