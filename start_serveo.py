#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动 Serveo 隧道并输出公共访问地址
"""

import subprocess
import sys
import re
import time

def main():
    print("="*60)
    print("启动内网穿透服务")
    print("="*60)
    print("本地服务: http://localhost:3000")
    print("\n正在连接 Serveo...")
    print("="*60)

    cmd = ["ssh", "-o", "StrictHostKeyChecking=no", "-R", "80:localhost:3000", "serveo.net"]

    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        url_found = False
        while True:
            line = process.stdout.readline()
            if not line:
                break
            print(line.strip())
            if "Forwarding HTTP traffic from" in line:
                match = re.search(r'https://[^\s]+', line)
                if match:
                    url = match.group(0)
                    url_found = True
                    print("\n" + "="*60)
                    print("✅ 公共访问地址已生成!")
                    print("="*60)
                    print(f"\n📱 手机访问地址: {url}")
                    print(f"\n💻 电脑访问地址: {url}")
                    print("\n" + "="*60)
                    print("提示: 按 Ctrl+C 停止隧道")
                    print("="*60)
            if url_found and "Forwarding" in line:
                break

        process.wait()

    except KeyboardInterrupt:
        print("\n\n隧道已停止")
    except Exception as e:
        print(f"\n启动失败: {e}")
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())
