import urllib.request
import json
import urllib.error

apikey = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind6ZW9ibHFoaWdiYWpuZWpleGlyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzIwMjI4NDcsImV4cCI6MjA4NzU5ODg0N30.gNCm1nU7-5BOkLGGRP1cKVSGyP9TdelcM5Ji48yuYMU"

# 添加 employee_id 字段
url_employee = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/rpc/add_column"
data_employee = json.dumps({"table_name": "users", "column_name": "employee_id", "column_type": "text"}).encode('utf-8')

req = urllib.request.Request(url_employee, data=data_employee, method='POST')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)
req.add_header('Content-Type', 'application/json')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Add employee_id: {response.status}")
except urllib.error.HTTPError as e:
    print(f"Add employee_id: {e.code} - {e.read().decode()}")

# 添加 password 字段
url_password = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/rpc/add_column"
data_password = json.dumps({"table_name": "users", "column_name": "password", "column_type": "text"}).encode('utf-8')

req = urllib.request.Request(url_password, data=data_password, method='POST')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)
req.add_header('Content-Type', 'application/json')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Add password: {response.status}")
except urllib.error.HTTPError as e:
    print(f"Add password: {e.code} - {e.read().decode()}")

# 添加 status 字段
url_status = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/rpc/add_column"
data_status = json.dumps({"table_name": "users", "column_name": "status", "column_type": "text"}).encode('utf-8')

req = urllib.request.Request(url_status, data=data_status, method='POST')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)
req.add_header('Content-Type', 'application/json')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Add status: {response.status}")
except urllib.error.HTTPError as e:
    print(f"Add status: {e.code} - {e.read().decode()}")

print("Columns added. Now updating admin user...")

# 更新管理员账号
url_update = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/users?id=eq.1"
data_update = json.dumps({
    "employee_id": "045012",
    "password": "804903@Hy",
    "status": "active"
}).encode('utf-8')

req = urllib.request.Request(url_update, data=data_update, method='PATCH')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)
req.add_header('Content-Type', 'application/json')
req.add_header('Prefer', 'return=representation')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Update admin: {response.status}")
        print(f"Response: {response.read().decode()}")
except urllib.error.HTTPError as e:
    print(f"Update admin: {e.code} - {e.read().decode()}")
