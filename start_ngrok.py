#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载 ngrok 并创建公共访问地址
"""

import os
import sys
import urllib.request
import zipfile
import shutil

def download_ngrok():
    ngrok_path = r"e:\MDT\ngrok.exe"

    if os.path.exists(ngrok_path):
        print("ngrok.exe 已存在，跳过下载")
        return True

    print("正在下载 ngrok...")
    url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"

    try:
        urllib.request.urlretrieve(url, r"e:\MDT\ngrok.zip")
        print("下载完成，正在解压...")

        with zipfile.ZipFile(r"e:\MDT\ngrok.zip", 'r') as zip_ref:
            zip_ref.extractall(r"e:\MDT")

        # 删除 zip 文件
        os.remove(r"e:\MDT\ngrok.zip")

        print("解压完成")
        return True
    except Exception as e:
        print(f"下载失败: {e}")
        return False

def start_tunnel():
    ngrok_path = r"e:\MDT\ngrok.exe"

    if not os.path.exists(ngrok_path):
        print("ngrok 未安装，尝试下载...")
        if not download_ngrok():
            return False

    print("\n" + "="*60)
    print("启动内网穿透服务")
    print("="*60)
    print("\n正在启动隧道...")
    print("本地服务地址: http://localhost:3001")
    print("\n请等待公网URL生成...")
    print("(这可能需要几秒钟时间)")
    print("\n" + "-"*60)

    os.system(f'"{ngrok_path}" http 3001')
    return True

if __name__ == "__main__":
    start_tunnel()
