# 玩中学 · 学习星球

一个面向小学生的知识游戏化学习网站。单文件 HTML 应用，无需构建、无需依赖，打开即玩。

## 功能

- **6 个年级分级题库**：免费开放 1-3 年级，VIP 解锁 4-6 年级
- **5 大游戏**
  - 口算大挑战（按年级自动调整难度：10 以内加减 → 小数混合运算）
  - 汉字魔法（成语填空，每级独立题库）
  - 单词连连看（英语单词 → 中文，每级独立词库）
  - 百科闯关（每级独立百科题库）
  - 记忆翻牌（配对记忆）
- **VIP 会员**：¥19 永久
  - 解锁全部年级
  - 专属「词库大师」古诗词接句游戏（20 首）
  - 游戏得分 1.5 倍加成
- **联机对战**：口算实时 PK（WebSocket）

## 使用

直接用浏览器打开 `index.html` 即可。

所有图片（含收款码）以 base64 内嵌，因此整个站点只有一个文件，便于部署。

## 部署

`tools/` 下提供两个脚本（需自备小艺环境凭证，从 `~/.openclaw/.xiaoyienv` 读取，不在仓库中保存）：

```bash
# 1. 打包上传
python3 tools/osms_upload.py project.zip      # 输出临时下载 URL

# 2. 调用 BaaS 部署
python3 tools/baas_cli.py --x-api-type deploy --content-file-path deploy.json
# deploy.json: {"appUrl": "<上一步URL>", "apiKey": "<apiKey>", "appId": "<appId>"}
```

部署后返回的预览地址有效期为 24 小时。

## 技术说明

- 纯前端，零依赖，单文件
- 数据持久化：`localStorage`（积分、年级选择、VIP 状态）
- 响应式布局，适配手机 / 平板

## License

MIT
