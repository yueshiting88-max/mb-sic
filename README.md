# MB-SIC V2.0 | 双国公开新闻工作台

## 0. 先了解边界

本项目面向个人安全官的公开新闻阅读、民事通告及业务连续性管理。不是现场实时报警、冲突行动监控或官方风险认证系统。GitHub 免费 Pages 仓库及网站对公众开放；请勿录入客户、员工、位置、行程或内部安全报告。保留现有 WhatsApp、X、使馆、Google Alerts、人工值班渠道。

- 首批目录共 50 项：26 个综合/行业 Google News RSS 查询（默认开启），18 个当地媒体候选入口和 6 个官方入口（默认未启用采集）。26 个查询共享同一索引，并非 26 家独立媒体。
- 直接 RSS 接口需检查发布者条款、地区范围和订阅地址后启用。仅保存标题、链接、来源和时间；不抓取全文、私人群、邮件或付费内容。搜索结果可能包含不相关信息，国别为订阅归类而非事件地理核实。
- 默认每半小时（UTC+0 的 :17、:47）尝试采集；计划时间不是承诺，Github 可能延迟或暂停。保留最近 365 天（从首次部署起积累），页面默认显示近期 30 天，历史按月加载。仅同源同标题/相同链接去重，不自动认定不同报道为同一事件。
- AI 是可选标题翻译（每天最多 8 次请求、每次 10 条，失败也计入；没有免费额度就留空）；译文不增加事实。报告是标题与来源的自动整理，并非全文 AI 摘要或已核实风险评估。默认未配置任何密钥。
- 通知可选：ntfy 通知仅针对用户确认并启用的官方民事通告 RSS，通用提示不含新闻细节。首次运行不批量提醒；可手动发测试消息。发布失败会显示在状态栏，不保证送达或重试。免费公共 ntfy 主题不是私密频道。
- PWA 支持浏览器添加桌面及已加载内容缓存；离线须检查更新时间。收藏及主题只保存在当前浏览器，不会同步。没有私有登录、全文抓取、AI风险评分或商业情报授权接口。

## 1. 最简单的部署（建议在电脑操作，安卓 Chrome 桌面版也可）

1. 打开 https://github.com/signup 注册，验证邮箱。登录后打开 https://github.com/new。
2. Repository name 填 `mb-sic`，选 Public（公开），创建仓库。不要上传秘密或内部资料。若网页显示 Quick setup，点击 uploading an existing file。
3. 解压下载包。将项目根目录中的 `site` 文件夹、`tests` 文件夹、`sources.py`、`update.py`、`discover.py`、`config.json`、`README.md` 上传到仓库根目录。电脑可拖入文件夹。上传后点击 Commit changes。注意不是把整个 ZIP 作为单个文件上传。
4. `.github` 是隐藏目录，若未上传，请进入 Add file → Create new file，文件名输入 `.github/workflows/refresh.yml`，打开部署包同名文件，复制全文到编辑框，Commit changes。检查仓库显示 `site/index.html` 和 `.github/workflows/refresh.yml`，不能多一层文件夹。
5. 仓库 Settings → Pages → Build and deployment → Source，选择 GitHub Actions。不必选择官方模板。
6. Settings → Actions → General → Workflow permissions，如组织策略允许，设 Read and write permissions；本工作流也显式声明 contents: write。不得通过公开 workflow 输出密钥。默认分支需允许本仓库 Actions 提交数据（不要关闭现有组织安全策略）。
7. 点击 Actions → Refresh public news and publish → Run workflow → Run workflow。等本次运行结束（页面绿色表示成功）。若无按钮，确认 YAML 已在默认分支。
8. Settings → Pages 查看实际网址，通常为 `https://你的用户名.github.io/mb-sic/`。安卓 Chrome 打开网址，菜单 → 添加到主屏幕或安装应用（取决于浏览器支持）。首次打开可能仍是空白数据或失败状态，检查 Actions 日志。
9. 定时任务会在默认分支运行。如果连续两次失败，先看日志与网站来源状态。GitHub 对长期无活动公开仓库会暂停定时任务；参考官方文档。此项目定期提交公开新闻档案，因此历史仓库体积会增长，需定期检查仓库大小。

## 2. 启用 AI 中文翻译（可选，不开通也能采集）

1. 打开 https://aistudio.google.com/api-keys ，登录 Google，检查项目确实拥有免费 API 配额。不要关联付费账单来试用。若项目没有免费额度，跳过。
2. 创建 API key。GitHub 仓库 Settings → Secrets and variables → Actions → Secrets → New repository secret。Name: `GEMINI_API_KEY`；Secret: 你的真实密钥。不要发到聊天、代码、公开 issue。
3. 在同一个 Actions settings 页面切换 Variables → New repository variable。Name: `GEMINI_MODEL`；Value: AI Studio 当前免费项目支持 `generateContent` 的模型 ID（例如仅当模型列表与配额明确支持时可选相应 Flash-Lite）。模型会退役，因此不硬编码过时 ID。查看 https://ai.google.dev/gemini-api/docs/models 与 https://ai.google.dev/gemini-api/docs/pricing 。
4. 再次手动 Run workflow。状态栏显示本次翻译数量，或 AI 不可用。默认每日最多尝试8次，每次最多10条；不是无限翻译。免费额度因项目变化，此限制不是付费金额上限。翻译队列按日期排序，新闻量大时旧标题可能一直未翻译；原文始终保留。
5. 如需关闭，删除上述 secret/variable。不要发送非公开信息到第三方翻译服务。

## 3. 直连媒体与官方民事通告

默认不猜测 RSS 地址。已在网站来源页面列出候选 ID 与主页，检查网站许可后，可在电脑上运行 `python discover.py ML-l0`（例如 Studio Tamani）。只检测公开主页声明的 RSS/Atom，不抓取文章。若有有效地址，复制输出的 JSON 对象加入 `config.json` 的 `additional_feeds` 数组；检查此 RSS 只包含相应国家的内容。官方民事公开通告 RSS 经确认后，类型改为 `official_rss`。没有 RSS 时保留链接，避免绕过访问控制。例（占位地址不可直接运行）：

```json
"additional_feeds": [
  {"id":"my-ml-1","country":"ML","name":"经确认的媒体","type":"rss","url":"https://example.org/rss","home":"https://example.org/"}
]
```

`disabled_ids` 可放入不需要的查询 ID。发布者条件变更时及时停用。对于非新闻通告，如天气、公共卫生、民航服务，应优先订阅有合法公开接口的发布者。候选站点不是已验证的自动来源，首次真实联网验收是必要的。Google News 可能把其他国家新闻混入查询，需人工核对。

## 4. 安卓通知（可选）

1. 安装 ntfy 官方 Android App：https://play.google.com/store/apps/details?id=io.heckel.ntfy 。打开订阅（Subscribe to topic）。选择服务器 `https://ntfy.sh`。
2. 建立一个随机、难猜的 24–64 位字母数字主题名。不要使用公司名、姓名、常见词。公共服务器主题不是访问控制，不要发布敏感信息；需要真正私密时应使用有认证的方案。
3. GitHub Secrets 新增 `NTFY_TOPIC`（主题名）；如使用有授权的 ntfy.sh 账号，可配置 `NTFY_TOKEN`。主题名不要写到公开代码。
4. Actions → Run workflow，勾选 `test_notification` 运行。手机收到“MB-SIC 测试通知（不是事件警报）”才算端到端测试成功。开启安卓通知、锁屏显示和后台数据；检查勿扰模式。
5. 自动通告通知仅针对已启用的 `official_rss` 类型、带公开通告标记且近24小时发布的新文章。默认没有核实过的官方 RSS 自动启用，因此配置 ntfy 后测试通知可用，但业务通告触发还需要第3节。没有通知不代表没有风险，继续保留现有多渠道警报。通知失败不会自动补发。

## 5. 日常操作与验收

- 新闻：国家、类别、日期、文字筛选；原文链接可核实。新闻来源发布日缺失时用首次收录日期作档案日期，并明确显示发布时间未提供。
- 来源监测：检查成功数、失败数和最后成功时间；“成功 0 条”不同于“失败”。候选站点显示未启用。页面超过60分钟未采集时提示可能过期。
- 简报：每次采集自动生成 `site/data/reports.json`（24小时、7天、30天）；页面可按同一范围生成、复制和下载 TXT。每国最多展示100条，其他保留档案。审核后再用于工作汇报。
- 收藏：本浏览器保存，清理数据会丢失。离线浏览显示已缓存内容；没有自动手机推送的免费静态网页不会自己后台值班。
- 验收：至少连续观察数天，抽查两国当地媒体，记录发布时间与发现时间差，排查误报、缺失和翻译错误；实际锁屏测试通知。

## 6. 本地开发与排错

需要 Python 3.10+，无第三方依赖。项目根目录运行 `python -m unittest discover -s tests -v`，然后 `python update.py`（联网），`python -m http.server 8000 --directory site`，浏览器访问 http://127.0.0.1:8000 。离线可运行测试而不联网。若所有来源失败，保留已有未过期档案，查看状态；若 API 报错，检查项目额度和模型；若 Pages 部署失败，核对 Pages Source 和 Actions 权限；若 git push 被拒绝，确认默认分支权限和仓库策略，不要为了部署放松公司安全策略。

## 7. 官方参考

- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
- GitHub schedule: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule
- Gemini: https://ai.google.dev/gemini-api/docs/pricing
- ntfy: https://docs.ntfy.sh/publish/

版本说明：本地离线单元测试通过；交付环境 DNS 无法解析 Google News，真实 RSS、GitHub Pages、Gemini 及 ntfy 尚未端到端验证。免费服务的条款、配额与可用性可能变化。
