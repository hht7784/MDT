#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的内网穿透启动脚本
"""

import subprocess
import os
import sys

def main():
    print("="*60)
    print("启动 Cloudflare Tunnel")
    print("="*60)
    
    cloudflared_path = r"e:\MDT\cloudflared.exe"
    
    # 检查 cloudflared 是否存在
    if not os.path.exists(cloudflared_path):
        print("\n错误: 找不到 cloudflared.exe")
        print("请确保文件存在于:", cloudflared_path)
        return 1
    
    print("\n正在启动内网穿透...")
    print("本地服务地址: http://localhost:3000")
    print("\n请等待公网URL生成...")
    print("(这可能需要几秒钟时间)")
    print("\n" + "-"*60)
    
    # 启动隧道
    cmd = [cloudflared_path, "tunnel", "--url", "http://localhost:3000"]
    
    try:
        result = subprocess.run(cmd, check=False)
        return result.returncode
    except KeyboardInterrupt:
        print("\n\n隧道已停止")
        return 0
    except Exception as e:
        print(f"\n启动失败: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
