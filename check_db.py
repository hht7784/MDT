import urllib.request
import json
import urllib.error

apikey = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind6ZW9ibHFoaWdiYWpuZWpleGlyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzIwMjI4NDcsImV4cCI6MjA4NzU5ODg0N30.gNCm1nU7-5BOkLGGRP1cKVSGyP9TdelcM5Ji48yuYMU"

# 查询 mdt_applications 表结构
url = "https://wzeoblqhigbajnejexir.supabase.co/rest/v1/mdt_applications?select=*&limit=1"

req = urllib.request.Request(url, method='GET')
req.add_header('apikey', apikey)
req.add_header('Authorization', 'Bearer ' + apikey)

try:
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        print(f"Response: {response.read().decode()}")
except urllib.error.HTTPError as e:
    print(f"Status: {e.code}")
    print(f"Response: {e.read().decode()}")
