import urllib.request
import json
import urllib.error

apikey = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind6ZW9ibHFoaWdiYWpuZWpleGlyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzIwMjI4NDcsImV4cCI6MjA4NzU5ODg0N30.gNCm1nU7-5BOkLGGRP1cKVSGyP9TdelcM5Ji48yuYMU"

# 使用 SQL 添加字段
url = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/rpc/exec_sql"
sql = """
ALTER TABLE users ADD COLUMN IF NOT EXISTS employee_id TEXT;
ALTER TABLE users ADD COLUMN IF NOT EXISTS password TEXT;
ALTER TABLE users ADD COLUMN IF NOT EXISTS status TEXT DEFAULT 'active';
"""

data = json.dumps({"query": sql}).encode('utf-8')

req = urllib.request.Request(url, data=data, method='POST')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)
req.add_header('Content-Type', 'application/json')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        print(f"Response: {response.read().decode()}")
except urllib.error.HTTPError as e:
    print(f"Status: {e.code}")
    print(f"Response: {e.read().decode()}")
