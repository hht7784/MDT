#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载 Node.js 安装程序
使用国内镜像源
"""

import urllib.request
import os
import sys

def download_file(url, output_path):
    """下载文件并显示进度"""
    print(f"开始下载: {url}")
    print(f"保存到: {output_path}")
    print()

    def report_progress(block_num, block_size, total_size):
        downloaded = block_num * block_size
        if total_size > 0:
            percent = min(100, (downloaded / total_size) * 100)
            # 每 5% 打印一次
            if block_num % 20 == 0 or percent >= 100:
                print(f"\r下载进度: {percent:.1f}% ({downloaded / 1024 / 1024:.1f} MB / {total_size / 1024 / 1024:.1f} MB)", end='', flush=True)

    try:
        urllib.request.urlretrieve(url, output_path, reporthook=report_progress)
        print()  # 换行

        # 验证文件
        file_size = os.path.getsize(output_path)
        print(f"\n下载完成!")
        print(f"文件大小: {file_size / 1024 / 1024:.2f} MB")

        # Node.js v20.11.1 MSI 文件应该大约 30-35 MB
        if file_size < 20 * 1024 * 1024:  # 小于 20MB 可能有问题
            print("警告: 文件大小异常，可能下载不完整")
            return False

        print("文件完整性检查通过!")
        return True

    except Exception as e:
        print(f"\n下载失败: {e}")
        return False

def main():
    # 国内镜像源列表
    mirrors = [
        ("阿里云镜像", "https://mirrors.aliyun.com/nodejs-release/v20.11.1/node-v20.11.1-x64.msi"),
        ("华为云镜像", "https://mirrors.huaweicloud.com/nodejs/v20.11.1/node-v20.11.1-x64.msi"),
        ("清华大学镜像", "https://mirrors.tuna.tsinghua.edu.cn/node/v20.11.1/node-v20.11.1-x64.msi"),
    ]

    output_path = r"e:\MDT\nodejs-installer.msi"

    # 如果文件已存在，先删除
    if os.path.exists(output_path):
        print(f"删除已存在的文件: {output_path}")
        os.remove(output_path)

    # 尝试从各个镜像下载
    for mirror_name, url in mirrors:
        print(f"\n{'='*60}")
        print(f"尝试从 {mirror_name} 下载")
        print(f"{'='*60}")

        if download_file(url, output_path):
            print(f"\n成功从 {mirror_name} 下载!")
            return 0
        else:
            print(f"从 {mirror_name} 下载失败，尝试下一个镜像...")
            if os.path.exists(output_path):
                os.remove(output_path)

    print("\n所有镜像都下载失败，请检查网络连接")
    return 1

if __name__ == "__main__":
    sys.exit(main())
