# MDT 系统手机端测试指南

## 数据库信息
- **数据库**: Supabase (PostgreSQL)
- **URL**: https://wzeoblqhigbajnejexir.supabase.co
- **状态**: ✅ 已连接，数据可正常访问

---

## 方案一：局域网直接访问（最简单）

### 前提条件
- 手机和电脑连接 **同一个 WiFi**
- 电脑防火墙允许 3000 端口访问

### 操作步骤

1. **获取电脑 IP 地址**
   ```
   在 PowerShell 中运行: ipconfig
   找到 IPv4 地址，例如: 192.168.1.104
   ```

2. **修改 Vite 配置**
   编辑 `vite.config.js`，添加 `host: true`:
   ```javascript
   export default defineConfig({
     plugins: [vue()],
     server: {
       host: true,  // 允许外部访问
       port: 3000
     },
     // ... 其他配置
   })
   ```

3. **重启开发服务器**
   ```bash
   python run_npm.py run dev
   ```

4. **手机访问**
   - 打开手机浏览器
   - 输入: `http://192.168.1.104:3000` (替换为你的实际IP)
   - 登录测试账号

---

## 方案二：Cloudflare Tunnel（公网访问）

### 操作步骤

1. **下载 cloudflared**
   - 访问: https://github.com/cloudflare/cloudflared/releases
   - 下载 `cloudflared-windows-amd64.exe`
   - 保存到 `e:\MDT\cloudflared.exe`

2. **启动隧道**
   在 PowerShell 中运行:
   ```powershell
   cd e:\MDT
   .\cloudflared.exe tunnel --url http://localhost:3000
   ```

3. **获取公网 URL**
   - 等待几秒钟
   - 看到 `https://xxx.trycloudflare.com` 即为成功
   - 复制这个 URL

4. **手机访问**
   - 使用手机浏览器访问该 URL
   - 或使用生成的二维码扫描

---

## 测试账号

### 医生账号
- **工号**: 000001
- **密码**: 123456
- **角色**: 医生（拥有全部测试权限）

### 管理员账号
- **工号**: 045012
- **密码**: 804903@Hy
- **角色**: 管理员

---

## 签到二维码生成

### 方法 1：使用在线二维码生成器
1. 访问: https://cli.im/ 或 https://www.qr-code-generator.com/
2. 输入签到链接: `https://你的公网地址/doctor/signin/测试token`
3. 下载二维码图片
4. 手机扫码测试

### 方法 2：使用项目中的签到功能
1. 管理员登录系统
2. 创建会诊安排
3. 进入"考勤管理"页面
4. 系统会自动显示签到二维码
5. 医生扫码签到

---

## 测试流程

### 完整签到测试流程

1. **管理员端** (PC):
   - 登录管理员账号
   - 进入 "会诊安排" → "创建安排"
   - 填写会诊信息，保存
   - 进入 "考勤管理" 查看该安排
   - 显示签到二维码

2. **医生端** (手机):
   - 扫描二维码 或 直接访问链接
   - 登录医生账号 (000001/123456)
   - 点击"签到"按钮
   - 签到成功

3. **验证** (PC):
   - 刷新考勤管理页面
   - 查看签到记录
   - 确认医生已签到

---

## 常见问题

### Q: 手机无法访问电脑 IP?
**A**: 检查以下几点:
1. 手机和电脑是否在同一 WiFi?
2. 电脑防火墙是否关闭或允许 3000 端口?
3. Vite 配置是否添加了 `host: true`?

### Q: Cloudflare Tunnel 连接失败?
**A**: 
1. 确保开发服务器已启动 (localhost:3000 可访问)
2. 检查网络连接
3. 尝试重新运行 cloudflared 命令

### Q: 签到提示 "无效的签到链接"?
**A**: 
- signin_token 必须在数据库中存在
- 需要在系统中先创建会诊安排
- token 格式: 系统会自动生成 UUID

---

## 快速测试链接

开发服务器运行后，可以使用以下链接测试:

- **登录页**: http://localhost:3000/login
- **医生端**: http://localhost:3000/doctor
- **管理端**: http://localhost:3000/admin

### 使用 ngrok 的替代方案

如果你已经有 ngrok 账号:

```bash
# 安装 ngrok
choco install ngrok

# 配置 authtoken
ngrok config add-authtoken YOUR_TOKEN

# 启动隧道
ngrok http 3000

# 使用生成的 https://xxx.ngrok.io 地址
```

---

## 技术支持

如需帮助，请联系:
- **开发**: 黄海涛
- **电话**: 18740990030
