#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
运行 npm 命令
"""

import subprocess
import os
import sys

def run_npm_command(command, cwd=None):
    """运行 npm 命令 """
    npm_cmd = r"C:\Program Files\nodejs\npm.cmd"
    
    # 设置环境变量
    env = os.environ.copy()
    env['PATH'] = r"C:\Program Files\nodejs;" + env.get('PATH', '')
    
    full_command = [npm_cmd] + command
    
    print(f"运行命令: {' '.join(full_command)}")
    print(f"工作目录: {cwd or os.getcwd()}")
    print()
    
    try:
        result = subprocess.run(
            full_command,
            cwd=cwd,
            env=env,
            check=True,
            capture_output=False,
            text=True
        )
        return result.returncode
    except subprocess.CalledProcessError as e:
        print(f"命令执行失败，返回码: {e.returncode}")
        return e.returncode
    except Exception as e:
        print(f"执行出错: {e}")
        return 1

def main():
    if len(sys.argv) < 2:
        print("用法: python run_npm.py <npm命令>")
        print("示例: python run_npm.py install")
        print("      python run_npm.py run dev")
        return 1
    
    command = sys.argv[1:]
    return run_npm_command(command, cwd=r"e:\MDT")

if __name__ == "__main__":
    sys.exit(main())
