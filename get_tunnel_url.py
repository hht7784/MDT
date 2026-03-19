#!/usr/bin/env python3
import subprocess
import sys
import time
import os

output_file = r"e:\MDT\tunnel_url.txt"

print("Starting tunnel...")
print("Local: http://localhost:3000")

cmd = ["ssh", "-o", "StrictHostKeyChecking=no", "-R", "80:localhost:3000", "serveo.net"]

process = subprocess.Popen(
    cmd,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True
)

time.sleep(15)

output = process.stdout.read(4096)
print(output)

if "Forwarding HTTP traffic from" in output:
    import re
    match = re.search(r'https://[^\s]+', output)
    if match:
        url = match.group(0)
        print(f"\nPublic URL: {url}")
        with open(output_file, 'w') as f:
            f.write(url)
        print(f"URL saved to: {output_file}")

process.kill()
