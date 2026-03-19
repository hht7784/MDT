#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置 Node.js 环境变量并验证安装
"""

import os
import subprocess
import sys

def add_to_path(nodejs_path):
    """添加 Node.js 到系统 PATH """
    print("正在配置 Node.js 环境变量...")
    
    # 获取当前用户 PATH
    user_path = os.environ.get('PATH', '')
    
    # 检查是否已存在
    if nodejs_path in user_path:
        print(f"Node.js 路径已存在于 PATH 中: {nodejs_path}")
        return True
    
    # 添加到 PATH
    new_path = f"{nodejs_path};{user_path}"
    os.environ['PATH'] = new_path
    
    print(f"已添加 Node.js 到 PATH: {nodejs_path}")
    return True

def verify_nodejs():
    """验证 Node.js 安装 """
    nodejs_path = r"C:\Program Files\nodejs"
    node_exe = os.path.join(nodejs_path, "node.exe")
    npm_cmd = os.path.join(nodejs_path, "npm.cmd")
    
    print("\n" + "="*60)
    print("验证 Node.js 安装")
    print("="*60)
    
    # 检查文件是否存在
    if not os.path.exists(node_exe):
        print(f"错误: 找不到 node.exe: {node_exe}")
        return False
    
    print(f"✓ 找到 node.exe: {node_exe}")
    
    # 添加环境变量
    add_to_path(nodejs_path)
    
    # 验证 node 版本
    try:
        result = subprocess.run([node_exe, "--version"], 
                              capture_output=True, text=True, check=True)
        print(f"✓ Node.js 版本: {result.stdout.strip()}")
    except Exception as e:
        print(f"✗ 无法获取 Node.js 版本: {e}")
        return False
    
    # 验证 npm 版本
    try:
        result = subprocess.run([npm_cmd, "--version"], 
                              capture_output=True, text=True, check=True)
        print(f"✓ npm 版本: {result.stdout.strip()}")
    except Exception as e:
        print(f"✗ 无法获取 npm 版本: {e}")
        return False
    
    return True

def main():
    if verify_nodejs():
        print("\n" + "="*60)
        print("Node.js 安装验证成功！")
        print("="*60)
        print("\n现在你可以运行以下命令:")
        print("  npm install    - 安装项目依赖")
        print("  npm run dev    - 启动开发服务器")
        return 0
    else:
        print("\nNode.js 安装验证失败！")
        return 1

if __name__ == "__main__":
    sys.exit(main())
