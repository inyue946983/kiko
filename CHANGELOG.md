# Changelog

## 1.0.2-beta.3 - 2026-12-29

- 修复共享会话快照与同步存储边界问题
- fix(live-activity): 实时化后台灵动岛推送闭环并支持零知识密文后台 Token 上报
- fix(desktop): 消除切入草图等 NativeView 插件面板时的黑屏闪烁

## 1.0.2-beta.2 - 2026-12-29

- Merge thread-collab Wave 1-9 & W11-02 fixes, 4-tier sharing, tiered sandboxes, and invite-code management
- Complete plugin project identity, Vault Bridge, and built-in Chromium passkey support
- Unify timeline pagination and improve temporary session keep-alive and waiting_turn_settlement handling
- Simplify feedback to web handoff with local diagnostics export and enable dual-track OSS/GitHub distribution

## 1.0.2-beta.1 - 2026-12-29

- Streamline the Harness settings header and support installing, updating, reinstalling, and uninstalling built-in Agent CLIs directly inside Kiko (with matching kiko provider CLI commands)
- Pin the + new-tab button on the right when tabs overflow in Browser, Files, Terminal, Temporary Sessions, and multi-tab plugin panes
- Improve folder count alignment, jitter-free hover switching, and folder context menus in Browser bookmarks and history modals

## 1.0.1 - 2026-12-28

- Add dual-track downloads (domestic Aliyun OSS and overseas GitHub Releases) for updates, daemon packages, and plugins
- Complete zh-CN and en bilingual localization with live switching across desktop, protocol, official plugins, and iOS
- Extract website, public docs, and feedback backend into standalone kiko-portal repository
- Fix stale temporary worktree paths in package-lock.json

## 1.0.1-beta.2 - 2026-12-28

- Add dual-track downloads (domestic Aliyun OSS and overseas GitHub Releases) for updates, daemon packages, and plugins
- Complete zh-CN and en bilingual localization with live switching across desktop, protocol, official plugins, and iOS
- Extract website, public docs, and feedback backend into standalone kiko-portal repository

## 1.0.1-beta.1 - 2026-12-28

- Add dual-track downloads (domestic Aliyun OSS and overseas GitHub Releases) for updates, daemon packages, and plugins
- Complete zh-CN and en bilingual localization with live switching across desktop, protocol, official plugins, and iOS
- Extract website, public docs, and feedback backend into standalone kiko-portal repository

## 1.0.0 - 2026-12-28

- Kiko 1.0.0 stable release: native GPUI macOS desktop, pure-Rust kiko-daemon, and kiko CLI
- Unified zh-CN and en bilingual localization with instant native live switching
- Plugin host bus and standalone official plugins with concurrent cross-project multi-window browser and sidebar mounting
- Embedded CEF 158 Chromium, native Markdown/Office/Design/terminal workbenches, and thread-level async collaboration
- Unified Harness native capability matrix, signed layered auto-updates, and independent stable/beta release channels

## 1.0.0-beta.2 - 2026-12-28

- Unify zh-CN and en bilingual i18n with native live switching
- Fix embedded Chromium multi-window migration and support concurrent cross-project browser/sidebar plugin windows
- Unify Harness native external capability matrix and desktop peripheral controls
- Enable stable release channel, dual-channel retention isolation, automatic OSS latest DMG pointer, and verified website download page
- Refine website hero typography and default porcelain polarity

## 1.0.0-beta.1 - 2026-12-28

- 接入 Developer ID 公证与 APNs 环境识别并优化选项对齐
- feat(website): 重构瓷白与黑曜石双极画册首页并清理历史品牌残留
- refactor(settings): 收拢帮助入口至设置并统一本机与支持分组及原生页面风格
- 优化并简化共享会话云端预览：剥离上下文封装、动态归档文案与轮次变更/过程折叠详情

## 0.5.1-beta.45 - 2026-12-28

- 修复终端面板可见性判断与重复自动创建
- feat(help): 新增独立帮助与关于中心、内置更新日志及免守护进程问题反馈闭环

## 0.5.1-beta.44 - 2026-12-28

- 优化 Bot 档案配置浮窗并清理冗余 vendor 测试
- feat(explorer): 支持文件管理器 ⌘Z/⇧⌘Z 撤销重做与软删除回收暂存
- 发布官方插件更新（1.0.2 / media-player 1.0.0）并补充插件标准发布流程

## 0.5.1-beta.43 - 2026-12-28

- 合入归档浏览瘦身与主编辑器虚拟条目标签复用；统一 iOS 提问回复与审批卡片为原生单列 Kiko 风格；精简定时任务详情页并支持精确跳转执行消息条；完善插件前端配置通道、调试日志、devUrl 代理、微 SDK 与公开文档；深度优化桌面端、守护进程、同步服务端、中继网关、插件与移动端时间线。

## 0.5.1-beta.42 - 2026-12-28

- 委派原生 omp usage CLI 并补全 Pi 账户额度探测；统一 Tooltip 最大宽度与路径中段省略；统一浮窗失焦收起并打通 SSH 与多引擎数据库连接闭环；新增多格式轻量媒体播放器插件与宿主 Range 流媒体桥接；重构统一历史面板并过滤历史消息中的内部上下文信封。

## 0.5.1-beta.41 - 2026-12-27

- 实现双层 Kiko CLI、工作台桥接与 L0/L1/L2 Agent 护栏；精简 Agent 与模型服务接入表单、占位符及空态文案。

## 0.5.1-beta.40 - 2026-12-27

- 解耦 HarnessFlavor 继承并完善模型目录发现与运行时控制；移除内置 Gemini CLI Provider 及相关图标与文档引用；支持会话内热切换 Harness（延迟持久化切换）；重构双栏 Agent 与模型工作台并打通第三方网关与额度治理；移动端修复批注协议并补齐对话/文档/Diff 批注闭环，常驻适配临时会话、多标签编辑器与完整 Git 原生侧栏。

## 0.5.1-beta.39 - 2026-12-27

- 升级更新时清理旧版 DockTile XPC helper 并在退出时干净重绘 Dock 图标；将插件 topbarActions 统一收纳至右侧「⋯」菜单并让新建按钮紧随原生顶栏标签；6 个官方插件清单版本更新至 1.0.1。

## 0.5.1-beta.38 - 2026-12-27

- 修复插件实时视图层级遮挡并将标签页提升至原生顶栏；统一持久化所有启动形态的窗口几何尺寸与按应用停靠宽度；离线持久化 Dock 图标极性并打包原生 Assets.car；统一浮窗选项行原语并精简项目管理弹窗、聊天气泡与输入框代码。

## 0.5.1-beta.37 - 2026-12-26

- 修复本地插件 UI 直挂与乱序分片重组；修复未启动 Dock 菜单 NSMenu 悬垂释放崩溃并扁平化宿主 Dock 菜单。

## 0.5.1-beta.36 - 2026-12-26

- 统一 Git 面板、原生侧边栏原语与 WebView 插件 UI 套件；统一时间线运行错误分类、合并展示与可执行操作卡；消除冷启动断连报错并预填本地目录快照；修复过期时间线快照恢复已清未读状态的问题。

## 0.5.1-beta.35 - 2026-12-26

- 新增可选项目上下文包三向同步与作用域接力；修复 CEF 158 调用 CloseAllConnections(nullptr) 引发的空指针崩溃；会话右键菜单补齐共享/取消共享切换。

## 0.5.1-beta.34 - 2026-12-26

- 修复 CEF 共享层更新包因包含 ._Contents 元数据导致旧版更新助手校验失败的问题
- 内置 Chromium 内核已升级至 CEF 158，支持 H.264 / HEVC / AAC MP4 视频播放

## 0.5.1-beta.33 - 2026-12-26

- 升级内置 Chromium 内核至 CEF 158（自有 OSS 镜像），支持 H.264 / HEVC / AAC MP4 视频播放
- 修复官方插件市场安装校验并新增插件 OSS 发布脚本
- 恢复原生 GPUI Git 工作台为常驻内置核心插件
- 保持共享会话按侧上下文排除与进程模式保真

## 0.5.1-beta.32 - 2026-12-26

- 支持应用未启动时的 macOS Dock 菜单并向插件全链路开放；为自带与官方拓展插件补齐 Dock 快捷子菜单与设置开关；优化共享会话免检出只读预览、按需接力与本地 CAS 并发同步。

## 0.5.1-beta.31 - 2026-12-26

- 完成插件宿主总线 M0–M5（推送投递、保活锁、零挤动角标、macOS .app 导出与统一插件运行器）；将 6 个可选模块（sketch、knowledge-base、svn、design、git、office/pdf）全面外置为独立插件；重构 Bot 工作台侧栏与聊天交互并修复构建脚本 useCache 引用。

## 0.5.1-beta.30 - 2026-12-26

- 完成插件宿主总线 M0–M5（推送投递、保活锁、零挤动角标、macOS .app 导出与统一插件运行器）；将 6 个可选模块（sketch、knowledge-base、svn、design、git、office/pdf）全面外置为独立插件；重构 Bot 工作台侧栏与聊天交互并更新相关文档。

## 0.5.1-beta.29 - 2026-12-25

- 浏览器收藏星标移入地址栏并新增收藏夹浮窗；优化归档快路径与元数据同步；将临时会话升级为核心内置插件并重构插件设置页、详情页、更新检测与 daemon L2 信任门控；移动端新增轻量线程分享、中继、轮次批注与 Safari 审阅修复；统一权限弹窗中文文案与左拒绝右允许顺序；支持 ACP elicitation 表单与多选权限守卫；优化线程协作面板、Bot 侧栏与主侧栏交互。

## 0.5.1-beta.28 - 2026-12-25

- 合入线程协作路线 1：双向拉取、仓库指引、轮次修订与实时过程流；新增 Web 端同步文件可视化预览与同构原位批注。

## 0.5.1-beta.27 - 2026-12-25

- 升级 Office 原生 DOCX 排版、飞书风格分组工具栏、PDFKit 按需布局预览、AI 结构化编辑及 .doc 转 .docx 去重；全面重构 KikoDesign 工作台为极简安静 UI（方案 A），统一原位批注覆盖层与全局中心，修复缩放、多文件撤销与外部 CSS Token；补充协作网页/桌面端划词菜单与批注触发；优化 GPU 资源回收、弹窗/提示与媒体缓存释放及 CEF 内存生命周期。

## 0.5.1-beta.26 - 2026-12-24

- 修复 KikoDesign CSS :root 字节解析边界问题（避免含非 ASCII 字符与字符串时误切分），修正 Radix / shadcn 框架识别误判，并同步优化设计工作台面板交互。

## 0.5.1-beta.25 - 2026-12-24

- 合入桌面端/daemon 深度内存回收与全链路性能优化（新增 GPU 资源回收器与缓存收敛）；合入 iOS KikoBotCore 解析、协议、存储与连接层深度性能优化；优化灵动岛锁屏紧凑布局与状态横幅展示。

## 0.5.1-beta.24 - 2026-12-24

- 恢复独立设置窗口并清理内嵌设置分支；修复更新后托管 daemon 冷启动竞态与超长报错弹窗；默认协作同步服务切换至 kiko.pggold.cn/share 并修复 WSS 与邀请界面；升级 KikoDesign 原生多画板空间工作台、语义调参、排版体检与工程交接闭环；上线统一 Kiko 插件系统与插件市场；修复 SSH 重连句柄稳定性并自动打开远端默认会话目录；对齐远端 daemon 升级签名清单与 tag CI；优化 Bot「重置运行态（保留上下文）」操作文案、显示时机与风险高亮。

## 0.5.1-beta.23 - 2026-12-24

- 合入定时任务权限模式配置、复用同步与无人值守自动拒绝守卫（桌面端与 iOS 同步）
- KikoDesign 合规精简：直编自动保存、资源库预览与媒体闭环，修复 MCP 批注路径与脏工作台同步
- 协作与批注：官方同步默认地址、加固 sync-server、双向聊天气泡批注、统一原位标记与回复浮窗
- Bot 与模型：顶栏确认/取消操作、推理深度与审批策略配置；移除 gemini/claw，新增通用 ACP 目录探测
- 桌面端与 iOS：时间线自动补齐、用户消息 Markdown 渲染、紧凑编排链接与历史胶囊排版优化
- 修复原生文件选择器异步化、SSH 内置编辑器、左侧设置与右侧边栏解耦及聊天气泡编译问题

## 0.5.1-beta.22 - 2026-12-24

- 以纯 Rust 单二进制线程级异步评审与 Worktree 接力取代旧共享空间，统一 SQLite/MCP/iOS 批注中心
- 全局禁用散装点选胶囊，统一 MCP 套件级权限开关与跨标签文档大纲
- 彻底解绑全局 Kiko Bot 与共享团队 Bot 的项目上下文，尊重 Harness 原生子代理能力
- 加固远程 SSH 隧道、daemon 发行版版本校验与自动清理（gzip 头部标准化）
- 修复滚动条拖拽震荡、会话分叉/交接错误响应兼容性与桌面端多处交互细节
- iOS 端将文件/检索/批注提升为顶栏核心工具，放大触控比例并精简 Bot 侧栏触控细节

## 0.5.1-beta.21 - 2026-12-24

- 一等模块插件化重构 KikoDesign，打通 OpenDesign 资源库、全会话/Bot MCP 与非 Office 导出；深度修复远程 SSH 主机隔离与工作台断点并打通双向隧道与完整体验；支持远端 Linux daemon 签名拉取、全量原子升级与旧版清理；优化批注与搜索筛选浮层、弹性锚点、跳转高亮及统一单色选中样式。

## 0.5.1-beta.20 - 2026-12-23

- 重构 Bot 工作台与插件全局设置，补齐跨工作区项目聚合与 Bot/子会话语义筛选
- 统一跨会话上下文胶囊与会话暂停青蓝色状态点（桌面端与 iOS）
- 重构 Pi/OMP 适配，移除第三方 ModelSource 模块并支持统一模型来源账户配额发现
- 暂时关闭桌面端共享空间入口并保留重构 TODO，精简远程 SSH 主机管理弹窗与设置页「切回本机」入口
- iOS 端适配 Bot 双视图分流、跨项目筛选、Handoff 交接摘要与本机历史引入，移除左侧栏终端入口
- 同步更新系统架构与术语表文档

## 0.5.1-beta.19 - 2026-12-23

- 迁移 OMP Harness 与模型目录探测至 ACP 协议，支持原生重试/压缩事件、临时会话隔离与运行中引导
- 防止 OMP 重试与取消状态撕裂，强化取消落定等待机制（兼容 ACP 与 JSONL RPC）
- 抑制 JSONL 重复回显并保留结构化输入与 clientMessageId（Pi 等 JSONL Harness）
- Bot 档案支持可选扩展能力组（toolGroups），留空保持按需发现向后兼容，设置页新增「扩展能力」勾选项
- 子任务阻塞卡片支持直接内联「允许 / 拒绝」工具权限审批（携带 permissionRequestId）
- 同步更新协议契约与 agent-monitor / rust-hybrid-daemon 设计文档

## 0.5.1-beta.18 - 2026-12-23

- 共享空间整合进核心三栏工作台，完善协作会话同步与导入流程
- 优化原生优先与 Kiko 按需延迟加载 MCP 工具机制及 Bot 防护约束
- 统一全编辑器批注创建胶囊样式（Markdown/PDF/Office/代码/差异视图）
- 修复聊天气泡内 Markdown 表格塌缩问题，为表格启用横向滚动并保留圆角
- 优化 iOS 端后台保活、E2EE 流水线握手与前台无感恢复体验
- 优化 iOS 端阻塞状态、worktree 分支与按需 MCP 工具标签展示

## 0.5.1-beta.17 - 2026-12-23

- 精简 Bot 编排提示词、工具目录与 worktree 回执，移除旧协作板持久化读写
- 建立 Rust 与 Swift 线协议代码生成与跨端契约测试，新增终端快照/输入与结构化权限应答协议
- 移动端新增主机工具与会话工具视图，强化文件分片传输、重连恢复与灵动岛自动标题/紧凑布局
- 提示词自动触发设置改为经守护进程同步，统一 iOS 设置页 Kiko 风格
- 桌面端与守护进程增强原生子会话用量展示、macOS 权限通知快捷审阅、附件/搜索与终端池稳定性
- 同步更新协议兼容性、校验文档与 CI 契约检查

## 0.5.1-beta.16 - 2026-12-22

- 加固多智能体编排：协作板按项目隔离持久化，延迟串联任务支持取消墓碑，contextFrom 只读快照授权与 OV 投影补读
- 收紧临时子智能体工具组授权，Bot 档案落盘改为原子提交，原生分叉候选会话增加隔离保护
- 浏览器工具栏操作改为固定占位禁用态避免布局抖动，移除模块设置中冗余的外部扩展快捷卡片
- 设置界面精简：Agent 设置平铺为顶层标签页，模型来源统一收敛至 Agent 与模型
- 新增纯 Rust 实时协作客户端 kiko-collab 与原生项目分享界面，Git worktree 以实时状态为唯一数据源
- 守护进程与中继网关新增 iOS Live Activity 令牌注册与 APNs 推送支持
- iOS 端新增 Live Activity、触感反馈、内联引用、提示词建议与优化，并对齐代码与 Markdown 选区引用
- 同步更新多智能体编排、插件与 MCP 中文文档

## 0.5.1-beta.15 - 2026-12-22

- 移除临时会话顶栏空态占位文案
- 重构语言服务器 L1/L2 状态机、并发治理与桌面端管理面板
- feat(daemon,desktop): polish timeline UX noise and auto-fallback unrecoverable native resume
- fix(daemon,desktop): make restart auto-resume silent without timeline card

## 0.5.1-beta.14 - 2026-12-22

- 修复覆盖安装后托管守护进程被误判为外部启动导致无法安全重启

## 0.5.1-beta.13 - 2026-12-22

- 修复点击 Bot 按钮时渲染重入导致闪退

## 0.5.1-beta.12 - 2026-12-22

- 修复嵌套 Git 项目识别并支持按需发现实时 worktree；新增统一 Bot 生命周期管理、错误恢复与受管编排路由；优化手动继续静默执行并将瞬时重试改为轻量临时提示；移除空聊天窗格并确保主窗格可靠回退。

## 0.5.1-beta.11 - 2026-12-22

- 同步双端侧栏分组吸附设置并完成 Bot 深度精简
- refactor(bot,daemon,ios): 深度精简 Bot 协议与子任务工具开销，修复原生子智能体实时状态与步骤展示
- refactor(settings): unify Bot, Editor, Terminal, Browser, and Temp Session settings under Modules
- chore: checkpoint local work before consolidating app settings
- feat(bot,daemon): 移除主会话转交历史预注入，支持终态落卡不复读、懒同步与实时进度卡

## 0.5.1-beta.10 - 2026-12-22

- 新增侧栏分组标题吸附固定开关，并优化移动端吸顶遮罩与时间线首屏渲染；统一单色粗线小狗品牌图标、托盘图标与空状态水印；同步桌面端、daemon 与移动端侧栏分区及会话标签，支持双向吸顶分组坞；集成编排上下文精简与依赖接力（精简回执、折叠已结算历史、任务简报与按需读取）；移动端对齐桌面端状态圆点与分支连接线，支持文件链接跳转与行号定位；优化 daemon 自动交接蒸馏顺序与结果缓存。

## 0.5.1-beta.9 - 2026-12-21

- 修复顶部 Kiko Bot 入口重复创建标签页的问题
- 移动端新增图片预上传、乐观发送与排队体验，并支持项目资源目录切换与全路径面包屑
- 优化移动端输入框附件条位置与临时会话侧栏样式

## 0.5.1-beta.8 - 2026-12-21

- 守护进程重启后自动恢复未完成会话，桌面端新增“继续”主操作按钮
- Bot 视图顶栏移除加号/返回按钮，改为固定新建 Bot 行并支持作用域标签页
- 右侧栏拆分为核心/扩展分区，支持拖拽排序与增强的模块管理
- 简化输入框触发补全浮窗为符号前缀样式，优化待发队列行序号徽章与图标操作
- 对齐侧栏分区与折叠规则、独立会话入口及实心黑主操作按钮
- 同步 iOS 端多项体验与界面对齐改动（图标、侧栏玻璃抽屉、插件栏与定时任务）

## 0.5.1-beta.7 - 2026-12-21

- 修复 Kiko Bot 面板渲染重入导致的启动崩溃与中断提示重入隐患；优化设备配对存储校验与终端池状态；完善 iOS 端历史上下文胶囊与 /、@、$ 触发补全

## 0.5.1-beta.6 - 2026-12-21

- 修复移动端发送图片在桌面会话不显示的问题（支持后台本地解码与历史附件回退）；优化桌面端主对话输入、滚动宿主隔离与历史检索性能；同步移动端原生抽屉、Liquid Glass 侧栏、用量配额与桌面端体验对齐改造

## 0.5.1-beta.5 - 2026-12-20

- 统一 Bot 会话回退、草稿持久化、通知与重启恢复逻辑|修复移动端端到端加密配对与握手问题，移除旧版局域网直连与遗留加密代码|将移动端默认中继切换至 wss://kiko.pggold.cn|清理残留 Node 守护进程、sidecar IPC 代理及历史运行时层引用

## 0.5.1-beta.4 - 2026-12-20

- 优化子任务事件卡片结构化展示与并行上下文预算|修复提交历史展开行时提交图分支连线中断|升级 Kiko Bot 存储至 v2，一次性清理旧版内置指令并保留偏好与团队 Bot|新增全主机侧栏视图、离线远端缓存与项目消歧|加固移动端零知识加密中继、一步配对与 macOS 防休眠|移除第三方插件系统并统一内置工作区模块

## 0.5.1-beta.3 - 2026-12-19

- 升级 Kiko Bot 全局控制面作用域、批次屏障编排与跨板块协同（支持聚焦文件/选区/侧栏/批注上下文感知与定时任务指定角色执行）
- 统一主会话、Bot 与临时会话底部悬浮「回到底部 / 新消息」胶囊按钮为不透明浮层样式，防止正文透出
- 收敛插件侧栏状态筛选至筛选菜单与按需条件胶囊，与历史记录及定时任务侧栏保持一致

## 0.5.1-beta.2 - 2026-12-19

- 新增纯 Rust .doc / .ppt 传统办公文档只读预览并增强 .xls 样式解析
- 重构定时任务会话模型与弹窗交互，新增 AI MCP 定时任务管理（本次升级涉及定时任务存储结构变更，需下载完整安装包覆盖安装）
- 插件工作台迁移至右侧 SideApp，统一无边框关闭按钮并优化远程 SSH 主机弹窗
- 修复跨嵌入式视图拖拽调宽失效问题，精简历史记录与定时任务侧栏筛选交互，本地批注编号改为动态递增

## 0.5.1-beta.1 - 2026-12-19

- 重建内置浏览器原生检查器，接入实时 CDP DevTools 调试能力
- 统一左右侧扩展体系至纯 Rust Wasm（macOS Seatbelt 沙盒）与增强声明式扩展运行时，内置 7 个第一方扩展支持统一启停管理
- 浏览器书签快速文件夹选择器对齐 Edge 交互体验，支持层级排序与记忆最近使用目录

## 0.5.0-beta.64 - 2026-12-19

- 统一全局浮层提示与锚定确认浮窗，消除挤动布局的横幅与内联确认
- 全局滚动条与终端滚动条切换为自动隐藏悬浮动效（滚动/悬停显现，静置平滑淡出）并修复初始闪现

## 0.5.0-beta.63 - 2026-12-18

- Office 工作台全面优化：虚拟化 Excel 网格与大 Word 视图，修复 Word/Excel/PPT 排版、公式重算、样式、内联编辑、画布缩放及快捷键问题
- Kiko Bot 分层配置与协同升级：支持项目级分层配置、扩展 @ 提及至子智能体与 Provider，完善队列消息托盘、未读完成提示点与异步子智能体完成唤醒
- 会话阅读与导航体验升级：新增主会话/Bot/临时会话轮次快速导航条，统一各视图紧凑常显滚动条与居中阅读列布局
- 虚拟化 SVN 文件列表，提升大仓库场景下的滚动性能

## 0.5.0-beta.62 - 2026-12-18

- 升级远程 SSH 连接弹窗并接入 Kiko 凭据库，支持跳板机（ProxyJump）与凭据统一管理
- 优化左侧图标导航栏与 Bot/Git/SVN 顶栏分隔边框样式

## 0.5.0-beta.61 - 2026-12-18

- Office 工作台新增传统 .xls 电子表格原生渲染
- 重构 DOCX 编辑器至统一编辑面
- 对齐 Git/SVN 侧栏布局与 Bot 抽屉风格并支持拖拽调宽
- Bot 时间线支持历史分页加载与左侧栏分组折叠

## 0.5.0-beta.60 - 2026-12-18

- 优化 Bot 顶栏与配置浮窗，统一终端与 Bot 状态点
- 重构 Office 工作台轻办公体验，修复 DOCX/XLSX/PPTX 全部 27 项实测问题

## 0.5.0-beta.59 - 2026-12-18

- 统一 Kiko Bot 单色粗线条品牌矢量图标，随主题或自定义色板着色
- 统一左侧栏主机行样式并精简多主机交互流程
- 重构 Bot 单导航顶栏并收紧 Git / SVN 侧栏应用布局

## 0.5.0-beta.58 - 2026-12-17

- 上线纯 Rust 压缩包引擎、MCP 工具与原生 GPUI 预览/编辑工作台
- 左侧栏新增主机筛选条与跨主机快速创建操作
- 纯 Rust 桌面端支持 OpenSSH 直连远程主机
- 优化 Bot 与子智能体卡片、Kiko 品牌标识、悬浮提示及无顶栏原生阅读器

## 0.5.0-beta.57 - 2026-12-17

- fix(desktop): sync Bot composer placeholder & drafts across targets and unify composer placeholder copy
- feat(bot): resizable sidebar, personalized harness avatars, and harness-aligned native subagent timeline
- fix(git): 统一分支切换器至 GitPluginCommand 并标注工作树占用分支

## 0.5.0-beta.56 - 2026-12-17

- 时间线工具调用输出支持结构化解析与 Tree-sitter 语法高亮
- feat(desktop): split-aligned topbars with preview/pinned tabs for Bot, Git, SVN and Kiko Bot session isolation
- 主智能体改用原生系统提示通道并支持焦点锚点与跨项目会话编排
- fix(updates): probe OSS shared layers with authenticated HEAD

## 0.5.0-beta.55 - 2026-12-17

- 完成纯 Rust 核心重构，新增原生 kiko-cli 并移除 Node 守护进程与内嵌 server-runtime，显著缩小安装包体积
- 启用分层增量更新（Kiko-core.zip + CEF 共享层 APFS 克隆合装）、ULFO 高速 DMG、增量编译缓存与并发分片上传
- 拆出独立桌面工作空间 crate（kiko-ui / kiko-updater / kiko-pdf-ui / kiko-office-ui），加速增量构建

## 0.5.0-beta.54 - 2026-12-17

- 重构右侧智能体两栏 Bot 工作台，支持项目级 Bot 对话与配置
- 支持移动端扫码配对（局域网/E2EE 中继）与远程项目/会话控制
- 优化 Word 文档标题与多级列表解析、缩放与编辑体验，并更新侧栏与 Git/SVN 图标
- 修复用量详情加载卡住、LSP 浮层挤动布局，统一细滚动条与消息引用胶囊样式

## 0.5.0-beta.53 - 2026-12-17

- 支持 Office 工作台新建空白 docx/xlsx/pptx 文档与另存为，增强 Word/Excel/PPT 编辑与演示能力；支持代码审阅左侧文件栏折叠

## 0.5.0-beta.52 - 2026-12-16

- 统一 Git 与 SVN 内置插件工作台（kiko.git / kiko.svn），集成密码库凭据认证与全工作区批注中心
- 重构智能体编排工作台，支持角色配置保存与 @-mention 快捷唤起
- 上线纯 Rust Office 文档内核、GPUI 轻编辑套件与原生 PDFKit 查看器，移除 JS Sidecar
- 修复 CLI 升级触发双终端创建及标签丢失，优化通知中心条目布局

## 0.5.0-beta.51 - 2026-12-16

- 重构 KikoDesign 为内置 Chromium 插件扩展（kiko.design），支持多文档预览/源码切换、直编热更与多格式导出
- 统一临时会话与主会话消息渲染，修复重叠、滚动与快捷键交互问题
- 修复代码导航、LSP 跳转、语义高亮、虚拟化 Quick Picker、括号匹配与状态栏定宽控件
- 扩展项目草稿原生进程热备池至 ACP 与 Codex 多 Harness
- 加固守护进程用量采集、额度单飞防并发穿透及本地守护进程版本漂移检测与安全重启流程

## 0.5.0-beta.50 - 2026-12-16

- 修复文件树目录加载卡滞问题，新增 8 秒超时自动过期、折叠/切换清理与重试提示

## 0.5.0-beta.49 - 2026-12-16

- 优化 Markdown 块级编辑：支持 Frontmatter 表单卡片、虚拟尾段、Pele Mermaid 引擎及空段插块索引修复
- 凭据审批接入通知中心并支持内联弹窗操作，新增视口感知锚定浮层
- 修复 LSP 跳转崩溃、补齐语义高亮与文件图标体系，并统一全局查找栏与用户消息内联药丸展示
- 移除新会话草稿终端发起模式并精简上下文栏
- 优化发布脚本 OSS 大文件分片上传稳定性与断点续跑逻辑

## 0.5.0-beta.48 - 2026-12-16

- 优化 Markdown 块级编辑：支持 Frontmatter 表单卡片、虚拟尾段、Pele Mermaid 引擎及空段插块索引修复
- 凭据审批接入通知中心并支持内联弹窗操作，新增视口感知锚定浮层
- 修复 LSP 跳转崩溃、补齐语义高亮与文件图标体系，并统一全局查找栏与用户消息内联药丸展示
- 移除新会话草稿终端发起模式并精简上下文栏

## 0.5.0-beta.47 - 2026-12-15

- 改用 GPUI NativeView 合成挂载 WebSurface 网页视图，在菜单、弹窗、提示与模态层下保持网页内容可见
- 移除冗余子面板遮罩层与 gpui-base 补丁，修复打开应用启动器销毁网页视图的问题

## 0.5.0-beta.46 - 2026-12-15

- 统一 7 类结构化凭据与密码库（同域匹配、双栏管理、Agent 授权与 CLI 安全读写；破坏性升级至 catalog_v3，需手动安装并先备份数据）
- 重构 Kiko 助手为直连模型流式引擎（kiko/state.json 升级至 v2）并精简智能体状态面板
- 重构图片查看引擎并统一灯箱与文件图片 Tab 体验，提升提示与浮层至独立子面板防止被网页遮挡
- 优化 10 色低饱和侧栏标签色板及跨版本读取兼容

## 0.5.0-beta.45 - 2026-12-14

- 统一 5 色会话标签与渐隐渲染，并保持与旧版侧栏状态的双向兼容存储
- 精简浏览器菜单、支持自定义地址栏一级快捷操作与标题域名悬浮提示
- 重构草图工作流与 Hot Exit 崩溃恢复，优化 Markdown 多图滚动缓存性能
- 简化 Bot 为 Kiko 助手并同步更新桌面端与 iOS 端

## 0.5.0-beta.44 - 2026-12-14

- 修复浏览器自动化白屏同步，支持分级权限模式、信任域名与实时接管反馈
- 隔离内置 Chromium 离屏视图焦点并统一工作台键盘焦点回收
- 统一密码库切窗与切页会话并修复验证回焦竞态

## 0.5.0-beta.43 - 2026-12-14

- 统一网页批注、元素拾取与样式编辑浮层的单色主题、宿主隔离与行内再编辑体验
- 新增工作区浏览器自动化配置、审批弹窗通知接入及智能桌面辅助模式，并简化为零配置默认值
- 支持选区引用以结构化卡片渲染，并默认居中平分搜索与批注侧栏分栏

## 0.5.0-beta.42 - 2026-12-14

- 支持 Markdown 原子块选中删除并重构图片缩放与编辑器交互
- 改用异步创建内置 Chromium 标签并复用请求上下文，支持休眠标签刷新唤醒

## 0.5.0-beta.41 - 2026-12-14

- 内置 Chromium 禁用系统钥匙串弹窗并接入本机密码库填充
- 简化浏览器上下文插入为 Composer Chip 并精简载荷
- 优化网页批注浮层明暗主题样式并支持创建后直接附加到会话

## 0.5.0-beta.40 - 2026-12-14

- 默认将 macOS 桌面操控限定到后台窗口，按快照投递坐标输入

## 0.5.0-beta.39 - 2026-12-13

- 按可执行文件身份校验本机通道，消除签名硬链接误判

## 0.5.0-beta.38 - 2026-12-13

- 更新后首次启动即提供桌面操控宿主

## 0.5.0-beta.37 - 2026-12-13

- 在 Kiko 内嵌 Peekaboo 桌面操控引擎并静默检查系统权限
- 修复批注删除卡死与代码锚点缺失，回归就地批注并重塑侧栏工作台

## 0.5.0-beta.36 - 2026-12-13

- 将会话用量明细接入设置页导航与历史返回
- 修复打开 Kiko 菜单时底层内嵌 Chromium 页面遮挡或隐藏问题

## 0.5.0-beta.35 - 2026-12-13

- 上线项目 Bot 编排引擎、移动端配对与 E2EE 中继网关及跨机 Git 交付验收流程
- 统一内嵌 Chromium 工作台浏览、原生浏览器自动化与 macOS 桌面操控能力
- 新增原生智能体协作树实时子会话跟踪、轮次验收与关联指令队列调度
- 优化原生 MCP 注入开销控制及独立设置窗口尺寸与侧栏搜索栏布局

## 0.5.0-beta.34 - 2026-12-13

- 将设置改为独立原生窗口并支持窗口置顶
- 禁止短时反馈挤动布局，固定操作控件并保留刷新期间的内容
- 修复 macOS 内置网页与工作台之间的键盘焦点交接

## 0.5.0-beta.33 - 2026-12-13

- 改用浮层承载浏览器和审阅临时操作，优化语音控件与窗口跟随体验
- 统一通知、定时任务与历史侧栏等宽筛选条与计数角标布局

## 0.5.0-beta.32 - 2026-12-13

- 保持定时任务向后兼容存储
- 重构定时任务：统一侧栏风格、主区工作台与原生守护进程调度引擎
- 补齐原生插件模板、自动回归、隔离预览、验收历史与签名分发
- 统一原生插件侧栏，接入开发项目、沙箱试跑与构建验收

## 0.5.0-beta.31 - 2026-12-12

- 精简临时会话空白态与新会话标题显示
- 共享文件支持三方审阅合并、Markdown 结构协同与离线草稿恢复
- 精简浏览器地址栏并将页面工具统一迁入顶栏操作菜单
- 共享 Markdown 接入原生所见即所得编辑与个人撤销
- 在线共享文件接入原生标签页，支持跨文件定位跟随、项目同步概览与冲突对比
- 支持多文件并行协同编辑、远端光标与选区、成员定位和跟随
- 完善插件作用范围、隔离运行、源码审查、Agent 扩展与签名分发
- 在文件标签页接入协同编辑，支持会话持续共享与按权限实时更新
- 统一多 Harness 斜杠命令发现、磁盘扫描、按目录探测与桌面缓存刷新
- 以 Rust 统一原生插件管理、隔离试用、面板与本地打包，接入 JSON 工具箱
- 在项目、文件和会话接入共享管理、讨论、协同编辑及版本恢复
- 接入桌面 Yjs 协同编辑、SQLite 离线队列与个人撤销
- 接入桌面 OIDC、精确文件预览与副本冲突处理，修复长效设备连接
- 修复跨成员协作回执、权限交接、目录查询与本地批注重放
- 精简历史侧栏，支持全文定位、问答收藏与保存知识库笔记
- 统一右侧边栏与独立窗口顶栏语义并精简扩展应用界面
- 切换窗口保留密码与凭据页面，隐藏明文并取消迟到的敏感交付

## 0.5.0-beta.30 - 2026-12-12

- 从通用受管技能清单移除知识库独占技能并补充测试
- 固定 macOS 自签名身份，统一语音授权与权限展示，静默读取 Claude 用量凭据
- 统一后台任务、持久队列和退出恢复流程
- 统一桌面通知弹卡与交互，消除操作失败的重复上报
- 优化设置页层级导航与凭据列表交互

## 0.5.0-beta.29 - 2026-12-12

- 优化 CLI 安装来源与包名识别（支持 Homebrew npm 全局包、Cellar/Caskroom 与 OMP 原生更新）
- 精简桌面设置弹窗右侧顶栏并延后侧栏搜索计算

## 0.5.0-beta.28 - 2026-12-12

- 新增原生端统一凭据管理与加密密码库（支持系统验证解锁、Provider 绑定迁移、连接授权与 kiko secret CLI）
- 拆分设置与领域服务模块结构并新增原生工具策略校验
- 兼容读取旧版语音时间线文本（不改写 SQLite 原表）

## 0.5.0-beta.27 - 2026-12-12

- 支持时间线编辑状态按窗口区间分页加载与增量合并，减少长会话内存占用
- 优化 SQLite 时间线首尾序号边界查询
- 支持右轨分栏宽度拖拽调整交互

## 0.5.0-beta.26 - 2026-12-11

- 优化时间线聚合回复去重与滚动定位，并改用按供应商单行排列的用量额度展示
- 精简独立应用菜单与版本控制顶栏展示，将切换分支失败接入通知中心
- 完善工作区符号检索筛选

## 0.5.0-beta.25 - 2026-12-11

- 新增 Antigravity ACP 热备进程池预热，并支持从临时会话发起独立平级临时会话
- 支持独立窗口置顶与直接启动独立侧栏应用窗口
- 统一侧栏应用默认新建标签模型与独立窗口浏览器绑定

## 0.5.0-beta.24 - 2026-12-11

- 优化文件快速跳转键盘导航与未命名标签序号复用
- 对齐临时会话时间线与虚拟进程组展示
- 重构原生 Rust 用量统计、Harness 配额、上下文分布及设置界面
- 对本地模型来源凭证落盘进行加密存储（破坏性迁移，需手动覆盖安装并先备份数据）

## 0.5.0-beta.23 - 2026-12-11

- 接入单项目 LSP 进程池、代码阅读导航（同名高亮与符号面包屑）、多光标编辑及 VS Code 快捷键与另存为流程
- 统一 checkout diff 实时订阅审阅流，以及代码与 Markdown 正则查找/替换浮层
- 支持轻量化委派子会话侧栏嵌套与 worktree 隔离、知识库多库管理与面板内搜索
- 新增失败轮次一键重试，优化侧栏/文件树滑动悬停与虚拟化渲染性能，统一全局 Toast 提示与独立窗口隔离

## 0.5.0-beta.22 - 2026-12-10

- 将工作区工具抽屉调整至右轨左侧并优化桌面端 UI 热路径性能

## 0.5.0-beta.21 - 2026-12-10

- 将工作区文件工具抽屉移至左侧并统一全局自动消失 Toast 提示
- 收口临时会话后端零落盘与租约生命周期并收编桌面端共享组件
- 实现左侧导航栏与右侧文件树整行平滑滑动悬停与虚拟化隔离渲染
- 统一代码编辑器与 Markdown 所见即所得查找/替换浮层并支持正则与标尺高亮
- 优化侧边导航栏双向吸顶/吸底分组与虚拟化渲染性能
- 优化右侧栏顶帽与零抖动分栏，并完整迁移临时会话输入框、提示词助手与语音功能
- 完善独立窗口 WebSurface 生命周期与分窗浮层菜单及确认弹窗隔离

## 0.5.0-beta.20 - 2026-12-10

- 优化侧栏与气泡紧凑布局及后台工具等待状态展示
- 修复左侧栏缝隙、将拓展区移至右轨右侧并支持独立窗口打开侧栏应用

## 0.5.0-beta.19 - 2026-12-10

- 优化会话切换阅读状态保留与非破坏性时间线对账
- 精简运行态与语音模块，优化桌面预览与构建脚本

## 0.5.0-beta.18 - 2026-12-10

- 优化代码智能检索、编辑器体验与桌面浮窗交互

## 0.5.0-beta.17 - 2026-12-10

- 完善临时会话能力与桌面交互体验

## 0.5.0-beta.16 - 2026-12-10

- 新增原生提示词优化与项目资源管理并完善发布规范

## 0.5.0-beta.15 - 2026-12-09

- 重构 Rust Harness 优先上下文架构并增强会话交接与编辑能力

## 0.5.0-beta.14 - 2026-12-09

- 增强代码工作台与侧栏应用并优化 Markdown 编辑与标题栏交互

## 0.5.0-beta.13 - 2026-12-09

- 修复知识库面板按钮方法编译错误
- 规范时间线载荷裁剪与分页预算并优化输入框交互

## 0.5.0-beta.12 - 2026-12-09

- 规范时间线载荷裁剪与分页预算并优化输入框交互

## 0.5.0-beta.11 - 2026-12-09

- 增强代码编辑器与 Markdown 解析渲染并优化会话编排

## 0.5.0-beta.10 - 2026-12-09

- 将知识库迁移至原生 Rust 并增强输入框与标签页体验

## 0.5.0-beta.9 - 2026-12-09

- 新增 Sidecar 语音转写与会话标题生成并清理旧测试与依赖

## 0.5.0-beta.8 - 2026-12-08

- 增强原生 Markdown 编辑与插件侧栏应用并优化代码工作台

## 0.5.0-beta.7 - 2026-12-08

- 优化侧栏主题与终端样式并在更新后刷新应用图标缓存

## 0.5.0-beta.6 - 2026-12-08

- 更新应用图标并优化主题交互与更新器体验

## 0.5.0-beta.5 - 2026-12-08

- 完善多模态输入与上下文管线并优化时间线与代码工作台

## 0.5.0-beta.4 - 2026-12-08

- 统一原生按钮与确认弹窗并优化会话快速创建

## 0.5.0-beta.3 - 2026-12-08

- 清理旧架构代码与文档并优化桌面端实现

## 0.5.0-beta.2 - 2026-12-08

- 修复终端原生菜单崩溃并增强提供方与模型源管理

## 0.5.0-beta.1 - 2026-12-08

- 升级 Rust 混合编排守护进程与四阶段分层扩展沙箱
- 新增纯 Rust Markdown 所见即所得编辑、AI 回复原位编辑与原位文件/代码/Git 审阅工作台
- 对齐会话首页与多主机并发连接：支持多主机并发连接池、主机/项目/工作区与分支选择、Provider 特性开关与终端快捷模式
- 整合提示词建议与优化一体化单入口，支持空态建议、非空态快优与可配置自动触发策略
- 新增 macOS 原生流式语音听写与全双工实时语音对话（CoreAudio 硬件回声消除与麦克风权限声明）

## 0.4.0-beta.1 - 2026-12-06

- 切换 macOS 桌面客户端至 Rust GPUI + 按需 wry 混合原生架构（0.4.0-beta 系列），大幅降低常驻内存与安装包体积
- 增强原生热分叉、三态会话上下文与 Handoff 胶囊提炼及多提供方回退继承
- 开发版统一为 Kiko Dev 本机全局单实例共享模式，重入自动唤醒现有窗口并禁止多开
- 升级快速发布与清理链路，支持内容寻址去重签名可选扩展包并严格在双端仅保留当前版与 1 份回退备份

## 0.3.1-beta.6 - 2026-12-04

- 优化会话分叉继承、批注交接及 Antigravity 提供方生命周期

## 0.3.1-beta.5 - 2026-12-04

- 移除移动端冗余模块并增强 DOCX 编辑体验

## 0.3.1-beta.4 - 2026-12-03

- 深度精简模型首轮与每轮上下文及内置 MCP 工具 Schema，修复新建会话首轮后续建议开关漏传、ACP 首轮系统提示词漏传及 Codex 运行期写根过滤
- 增强编辑器页内搜索高亮、选区上下文解析与插件目录选择组件
- 空文件区替换为辅助工作台快捷导航页

## 0.3.1-beta.3 - 2026-12-03

- 修复应用内更新卡死、回退失败与旧备份堆积

## 0.3.1-beta.2 - 2026-12-03

- 增强压缩包编辑与嵌套预览并优化插件侧栏与工作区放置

## 0.3.1-beta.1 - 2026-12-03

- 完善用量数据源统计与提供方快照管理

## 0.2.0-beta.71 - 2026-12-02

- 优化侧栏会话导航逻辑与设计文档

## 0.2.0-beta.70 - 2026-12-02

- 重构设置弹窗导航目录并统一各设置页签路由跳转

## 0.2.0-beta.69 - 2026-12-02

- 新增压缩包预览面板并优化菜单、草稿与会话状态管理

## 0.2.0-beta.68 - 2026-12-02

- 超长上下文改为多趟隐藏预热无损注入并修复子智能体标题状态

## 0.2.0-beta.67 - 2026-12-02

- 新增上下文编译器、原生回退及桌面端电源防休眠管理

## 0.2.0-beta.66 - 2026-12-01

- 优化服务端会话历史续接与投影持久化逻辑
- refactor(app): 移除用量界面费用与缓存节省展示并过滤零 token 提供方

## 0.2.0-beta.65 - 2026-12-01

- fix(branch): 内聚封装会话上下文附属载荷并统一消息气泡单行展示
- 修复临时会话上下文多跳膨胀并支持原生 Antigravity 临时会话
- fix(server): 补充 MessageVersionStore 内部 UserRecord 类型别名
- feat(timeline): 以 SQLite 已提交时间线为唯一权威并彻底清理历史冲突核对冗余逻辑
- 将提示词优化浮窗纵向锚点回退至紧贴优化按钮上方并保留显隐切换
- fix(app): separate Monaco selection hue and translucent range highlight

## 0.2.0-beta.64 - 2026-12-01

- 完善实时协作共享范围忽略规则与同步逻辑
- 静默隐藏 Markdown 引用式链接定义并升级跨端 kbd 快捷键标签样式
- 统一在 Markdown 阅读与可视化编辑态静默隐藏纯 HTML 注释
- 统一在 Markdown 阅读与可视化编辑态静默隐藏空 HTML 锚点
- feat(commands): 补全斜杠命令来源溯源、修正 MCP Prompt 归属并对齐双行来源徽标
- feat(app): 新增多目录 Git 审阅窗口并将 SVN 远程仓库升级为多标签窗口
- 支持 Antigravity 实时与子会话缓存统计及 Cursor Hook 用量采集
- 将 Markdown 完成按钮改为柔和次级样式并将文档属性改为无底色默认折叠
- 优化 Markdown 退出编辑按钮尺寸一致性与文档属性卡片视觉样式
- 支持优化按钮切换浮窗显隐并将浮窗默认移至输入框上沿外侧
- 支持上下文窗口原生分类占比统计与多段进度条双列图例展示
- 修复流式回复中代码块语法高亮闪烁抖动并增加流式静态高亮占位
- 优化提示词改为按钮上方单行控制浮窗与输入框原地预览
- 修复 Antigravity ask_question 回放漂移、干净账本自动重对齐与冲突通知聚合
- 统一浮窗搜索框、表单桌面自适应几何、暗色悬停对比度与三档圆角规范
- 文件浏览器地址栏右键补充新建入口并按列表/分栏动态显示触发图标
- 精简文件浏览器工具栏：合并排序与视图菜单并将路径复制移入地址栏右键菜单

## 0.2.0-beta.63 - 2026-12-01

- 修复插件 Provider 连接恢复与设计指令剥离，优化提示词兜底与进度展示

## 0.2.0-beta.62 - 2026-12-01

- feat(antigravity): 桥接原生 subagent 至 Kiko 子智能体轨道并支持二次唤醒
- 优化全 harness 运行性能、轻量默认工具组与冗余清理

## 0.2.0-beta.61 - 2026-11-30

- 优化主机连接生命周期与断连宽限策略
- feat(markdown): collapse long YAML frontmatter by default with click-to-expand
- feat(markdown): use dedicated preserved_block node and preserve empty HTML anchors
- fix(app): stop share cutover dialog storm and use gitignore-style scope exclusion

## 0.2.0-beta.60 - 2026-11-30

- 修复 LaTeX 模块自遮蔽导致所有会话编辑器加载失败

## 0.2.0-beta.59 - 2026-11-30

- 增强 Markdown 编辑与渲染：支持 Web/桌面端 LaTeX 数学公式、Callouts 标注、高亮语法、Wikilink 补全跳转与可编辑源码/Frontmatter/HTML 块，修复输入法组词语法恢复与同步卡顿
- 新增会话输入框快捷键触发提示词优化与预览对比栏
- 优化 SVN 仓库控制与面包屑横向滚动置顶，移除右侧冗余历史视图，并保留 SCM 操作错误上下文与诊断脱敏日志
- 修复批注同步触发 React #185 滚动崩溃的问题

## 0.2.0-beta.58 - 2026-11-30

- 移除 Markdown 文件面板原地审阅改动视图与三方自动合并逻辑，简化编辑与保存流程
- 修复发布脚本在工作区仅含未暂存修改时漏暂存提交的边界问题

## 0.2.0-beta.57 - 2026-11-30

- 升级内置浏览器书签与地址栏：支持多级目录树书签与固定尺寸管理弹窗，统一书签与浏览历史至地址栏联想并移除首页 Bing 提示
- 文件管理器支持拖拽移动文件与目录、新增复制路径子菜单并优化重命名输入框间距
- 新增紧凑型侧栏 SVN 历史分屏视图并优化 SVN 按需加载性能
- 修复 Markdown 文件保存与选区投影串扰、扩展源码映射，切换编辑按钮为 Kiko 标准按钮并禁用不可用菜单分类
- 修复 Antigravity 模型目录降级重试、思考深度探测与强制刷新透传，并修复发布脚本 OSS HEAD 校验与兼容记录自动追加

## 0.2.0-beta.56 - 2026-11-30

- 新增插件全局弹窗 SDK 与限定单库的 kb mcp 服务，统一选区、文件、会话与 /kb 整理到知识库弹窗及后台整理流程，修复知识库会话在通用会话栏重复显示
- 切换源码与 Markdown 围栏代码块为预构建精简版 Monaco Editor，修复悬停浮层偏移、查找栏挤压与滚动条样式；补全 Markdown 可视化视图文档右键菜单、选区批注与插件选区动作
- 文件管理新增在系统文件管理器/外部应用打开、空文件窗口引导页与长路径中间省略并收紧树行高，修复多工作区状态隔离；内置浏览器完善收藏夹管理、浏览历史与地址栏联想并移除无标签空首页
- 临时会话支持继承来源主线/支线上下文并可跳过或移除，优化草图默认新建空白页、标签右键重命名与管理弹窗，并消除会话归档时的列表闪烁
- 优化 Office 单遍 OOXML 解压与媒体提取、只读批注查询免落盘与多范围并发拉取，并精简侧栏项目查询与终端通知订阅开销

## 0.2.0-beta.55 - 2026-11-29

- 升级工作区内置浏览器：新增默认首页与地址栏搜索、常驻选取元素/截屏/批注入口、常用菜单功能及当前站点 Cookie 管理与 JSON/Header 导入导出
- 完善批注生命周期闭环与状态筛选：浏览器批注默认发往当前聚焦会话、支持认领未指定批注与新支线携带可删主线上下文，并支持截屏直接作为会话附件
- 增强 DOCX 连续纸张编辑器版式投影：原位渲染页眉页脚、继承 styles.xml 首行缩进与行距、表格边框底纹及跨段目录点击跳转

## 0.2.0-beta.54 - 2026-11-29

- 新增基于 ProseMirror 的 DOCX 纸张编辑器与无损回写模型，支持原始属性槽透传、HTML 粘贴净化、快捷批注闭环与软分页参考线
- AI 回复与 Markdown 文件默认采用只读视图并提供显式所见即所得编辑模式，退出 Markdown 编辑模式时自动保存改动到磁盘

## 0.2.0-beta.53 - 2026-11-28

- 新增无损办公引擎与独立办公审阅工作台：移除 LibreOffice 依赖，支持 .docx/.xlsx/.pptx 声明式建稿、母版克隆、结构化补丁（插表/加表/加页）、两级 LCS 表级差异对齐、基线回滚与重复表头非破坏性告警，并打通 KikoDesign 作用域与会话文件交付
- 优化办公工作台多栏布局与点选交互：改为按面板容器宽度响应紧凑横条与覆盖式差异抽屉，支持三格式定位符一键引用到会话，打通 Web 端 DOCX 版式预览点选高亮与适应宽度/100% 切换
- 新增统一的「MCP 与技能」设置页，落地二分法工具组管理与主机技能目录巡检
- 支持文件管理器临时只读切换任意目录、顶栏直接打开工作区及远端目录选择器重命名与删除
- 设计库与工作区设计快照切换为服务端事件推送，修复网络共享隧道租约自愈及多语言与样式类型问题

## 0.2.0-beta.52 - 2026-11-27

- 优化远程 daemon 安装面板：打开即自动检测并在就绪时自动安装，root 或免密 sudo 主机自动启用 systemd linger，并精简安装表单与临时模式说明

## 0.2.0-beta.51 - 2026-11-27

- 仅在存在知识库时于左侧会话栏按需挂载精简「知识库」分区，支持查看知识库及关联会话、展开折叠、新建/归档会话与同步来源，无库时自动隐藏

## 0.2.0-beta.50 - 2026-11-27

- 升级插件预编译加载、安装模式拆分与双端沙箱隔离，新增 Linux bubblewrap 后端与主机 OS 沙箱状态展示
- 重构共享空间导航、目录树与会话协作界面，支持 OIDC 持久登录、桌面回环回调与链接口令直连加入
- 完善新会话首发交接、截图附件缓存与 Skill 选择解耦，补齐会话消息稳定批注原文身份并精简知识库插件界面
- 优化 SSH 远端连接报错区分与配置编辑器表单布局，修复退出时重复未保存确认弹窗

## 0.2.0-beta.49 - 2026-11-26

- 账户额度页改为单列一源一行布局（多窗口源宽屏内部 2×2 排布），错误态不再误归入未登录区；Antigravity 额度探测支持启动报错快速失败与瞬态 EOF 自动重试；新增额度快照持久化、SWR 秒显与启动后台预热

## 0.2.0-beta.48 - 2026-11-26

- 新增 SSH 配置编辑器与 ControlMaster 会话复用，优化远程主机接入与鉴权提示
- 重构用量中心看板与按 Harness 趋势视图，持久化会话上下文用量快照并支持参考定价缓存节省估算、Cursor 百分比套餐与按需费用展示，修复上下文窗口统计精度
- 对齐定时任务界面与会话侧栏导航交互、完善详情头部与全量多语言文案，并优化浅色主题次要文字对比度

## 0.2.0-beta.47 - 2026-11-26

- 升级用量统计存储与原生 Harness 观测指标（Phase 1-3），重构轻量上下文窗口浮层与用量中心总览看板、多维筛选浏览器及配额网格
- 将工作区与文件面板内联告警迁移至通知中心与状态栏锚定菜单，统一系统通知标题/正文多语言文案与来源展示

## 0.2.0-beta.46 - 2026-11-26

- 将会话导入迁移至 /import 路由，统一草稿与新建会话页面及全局加载状态展示
- 分离 ACP 命令与 Skill、保留原生投递并在补全菜单展示来源标签

## 0.2.0-beta.45 - 2026-11-26

- 支持只读项目资源、插件轮次上下文（turnContext）与三路 Markdown 审阅合并
- 优化历史索引刷新并接入受管会话事件驱动增量同步
- 优化工作区浏览器窗口编号、地址栏焦点与工具栏收纳，并改进新建支线内联加载与本地图片按需展开

## 0.2.0-beta.44 - 2026-11-26

- 修复应用内更新被随包 kb serve 阻塞的问题

## 0.2.0-beta.43 - 2026-11-26

- 优化 SVN 历史视图拆分、紧凑行悬停预览与内联搜索，并展示原生已保存账号认证状态
- 压紧历史列表并重做阅读器头部与消息区，缓存关闭会话原生回放并支持支线草稿非阻塞加载上下文
- 对齐 knowledge-base 侧栏导航行交互、悬停操作与选中高亮

## 0.2.0-beta.42 - 2026-11-25

- 完善内置插件管理与状态展示，修复插件 Provider 后续提示词透传、解析容错与切标签丢失问题
- 修复会话自动命名并优先使用当前 Provider 轻量模型
- 优化版本控制设置多仓库总览体验并移除侧边栏折叠分区项目数量显示

## 0.2.0-beta.41 - 2026-11-25

- 内置 knowledge-base 知识库插件并支持桌面端自动注入 KIKO_KB_BIN
- 支持将模型源绑定至 B1/B2 双向隧道并支持本地回环端点导入与发送前就绪校验
- 优化远端 Linux daemon 精简打包、容器构建与 SSH askpass 鉴权提示交互

## 0.2.0-beta.40 - 2026-11-25

- 本地语音听写升级为 SenseVoiceSmall + VAD，并改为输入框内联实时听写与频率条界面。
- 新增远程主机双向端口转发隧道与出站代理支持（含 B1 代理、SSRF 防护与图形化管理面板）。
- 修复源码行号导航在选中或激活态下高亮消失的问题。

## 0.2.0-beta.39 - 2026-11-24

- 新增远程 SSH 主机接入、持久／临时双模式安装、远程目录浏览、权限预检、断连宽限与主机锚点提示。
- 新增知识库引擎（kb）、共享检索、托管工作区、插件导航与前端扩展点，以及知识库插件前后端实现。
- 优化大文件分片与本机上传路径，修复 file:// 链接打开、表格换行滚动与思考详情留白，并统一侧栏遮罩及界面动效规范。
- 移除 TaskRecovery 自动续跑层，更新重启期间走常规优雅关闭流程。

## 0.2.0-beta.38 - 2026-11-23

- 新增显式时间线核对（重新对齐保留编辑或归档重置索引），历史回放与已保存编辑冲突时可在输入框上方直接恢复并复制未匹配归档内容。
- 插件 Provider 支持声明式 replayPromptFormat 并在回放边界合并同一用户消息分块，统一在线恢复与离线读历史的提示词还原。
- 优化 Antigravity 配额探测与用量缓存：跳过信任提示并原子写入探测结果，保留套餐等级、缩短错误缓存时间并延长面板快照复用。

## 0.2.0-beta.37 - 2026-11-23

- 优化富文本输入框的补全计算与源码映射保留，避免按键时全量序列化文档与重复草稿替换。
- 增强消息发送错误提示与上下文重建恢复：在输入框上方展示错误与“仅按可见文本继续发送”等操作，当前会话直接操作失败不再静默抑制，且失败或被拒绝的重建不再提前锁定已编辑回复。
- 删除、归档或关闭当前会话导致工作区无可用定位时，自动回退至下一个侧栏会话或新建工作区，并过滤已归档任务根节点。

## 0.2.0-beta.36 - 2026-11-22

- 底层会话历史文件丢失等不可重试错误直接展示说明与归档／删除操作，不再重复触发重试通知。
- ACP 与反重力插件仅在 Provider 返回原生消息标识时写入持久 messageId，保留合成 sourceMessageId 供流式合并。
- 修复快速测试版隔离构建的依赖同步与签名资源复制。

## 0.2.0-beta.35 - 2026-11-22

- 支持在活动侧栏与归档页直接删除会话及普通支线级联删除，设计支线提示单独处理。
- 取消归档改为独立 RPC，仅恢复元数据与任务树状态，不再强制唤醒 Provider 进程。
- 优化本地测试版快速发布链路并自动清理超出当前版与最近一份回退的多余历史。

## 0.2.0-beta.34 - 2026-11-22

- 异步初始化会话在准备持久身份时等待就绪，并在启动后同步能力与模式。
- Cursor ACP 与反重力会话改用逻辑状态和日志元信息生成历史印记，避免只读回放重复重建历史页。
- 合并并发历史读取与分页构建，为已关闭会话增加管理历史缓存，并区分不可重试的时间线错误以停止无效重试。
- 侧栏删除活动会话前自动先归档，修复行尾操作区宽度与新建支线快照恢复提示；补充 Agent MCP 协议版本向下兼容。

## 0.2.0-beta.33 - 2026-11-22

- 侧栏会话行快捷按钮改用归档／恢复图标，选中会话时保持可见。
- 侧栏会话悬浮提示对齐整行，延迟至 500ms，打开右键菜单或拖拽时自动收起。

## 0.2.0-beta.32 - 2026-11-22

- 精简模型来源与 Provider 配置的重复校验。
- Markdown 编辑把表格和段落中的换行标签按行内换行保留，块级 HTML 仍整段保留。
- 统一发现共享 Skill；Provider 不原生支持时按路径注入，已有符号链接不会被重复写入。

## 0.2.0-beta.31 - 2026-11-21

- 尚未发出消息的反重力会话不再把连接编号当成原生会话；再次打开沿用原会话和本地历史。
- 待确认的首发不再显示为创建中，草稿继续保留，结果未明时不能删除。

## 0.2.0-beta.30 - 2026-11-21

- 反重力改用 agy 的 ACP 协议，支持多种模式和交互式权限审批。
- 新建会话可以先打开；首次发送前取得可恢复的会话身份，启动失败可以重试。
- 用量面板加入反重力配额，并精简用量界面。
- ACP 与插件可以读取历史，避免过期的推理档位覆盖当前选择。

## 0.2.0-beta.29 - 2026-11-20

- 新建会话不再等待 Cursor 和反重力启动，去掉创建中的状态文案，创建完成后直接进入会话。
- 反重力目录探测失败或超时时不再挡住启动，短暂连接中断会重试一次；推理深度会传给实际会话。
- 插件分段回复按同一条消息拼接。

## 0.2.0-beta.28 - 2026-11-20

- 反重力模型菜单可同时选择推理深度。
- 插件发送带附件的消息时去掉内部 composer 标记，避免被协议拒绝。

## 0.2.0-beta.27 - 2026-11-20

- **Manual installation and backup required:** This release includes a breaking data migration and cannot be installed through the in-app updater. Back up Kiko data and draft attachments first. An older version may not read new drafts or attachments, may lose subsequent edits, and may clean up attachments still needed by the new version.
- Rework draft ownership and first-send handoff for new conversations, branches, and design tasks. Persist send records and image references to improve recovery after closing, restarting, or an uncertain send, without duplicating creation or overwriting unsent input.
- Add authentication and recovery flows for Git and SVN operations, and improve SVN repository browsing, commit review, and history.
- Improve conversation history filtering, pagination, and refresh; reuse workspaces when creating conversations and refine conversation content and controls.
- Add experimental DOCX text editing and copy export while retaining read-only preview; this is not yet a complete office editor.
- Improve collaboration access and file panels, and complete office editing runtime tracing.

## 0.2.0-beta.26 - 2026-11-19

- Fix completed conversations leaving duplicate draft tabs after restart or archive. Layout restore no longer turns empty splits into saved drafts.
- Branches created from the sidebar and new side chats attach the main session’s context by default. The composer shows it as a removable label without a preview; you can also import context from other sessions.
- If automatic context inheritance fails, retry or continue without context while keeping the project and parent session.
- Opening Shared Spaces from the desktop workbench preserves its navigation. An unavailable login configuration is explained instead of showing a raw URL error.
- Fix inline editing and version controls for AI replies loaded from paged conversation history on desktop and web.
- Workspace annotations use the last saved text for inline reading, editing, and filtering. Pending text and old revisions no longer appear in the list. Each annotation has one row and a source action, with no separate details screen. The 300-character limit does not truncate existing text.
- SVN Source Control hides Git metadata and supports Kiko workspace filters with a temporary reveal option.

## 0.2.0-beta.25 - 2026-11-18

- 修复本地项目外文件打开失败后阻塞会话切换；共享空间按已共享文件解析会话链接。

- Hosted collaboration adds invitation links and local QR codes, approval-required join requests, and a browser sign-in and reader that do not require a paired host.
- Open Git or SVN authentication from the repository or an access-denied notification. SVN browsing starts at the working-copy URL without requiring access to the repository root.
- Renaming a session updates the sidebar even when its runtime is unloaded. Editing, rewinding, or reopening a conversation no longer recalculates its title.
- The annotation sidebar opens threads for reading. Reply and edit from the author row; source details and conversation delivery expand separately.
- Web pages, files, documents, and design previews use the same author-colored annotation numbers and anchored discussion popup. Region feedback follows the annotation color in Appearance.

## 0.2.0-beta.24 - 2026-11-18

- Annotation numbers now match the original author’s host-and-user color. Choose a separate text highlight color in Settings → Appearance; the open annotation uses a stronger tint.
- Fix Tab moving focus instead of accepting a suggested prompt in the empty message input.
- Kiko development launchers allow one desktop Metro preview and one mobile/web Metro preview per machine at the same time, including across worktrees. Same-target previews remain mutually exclusive.
- Kiko development launchers in the same checkout share one client and protocol watcher pair, reducing duplicate memory use without merging Metro servers.
- Continue through annotations by scrolling or jumping down. Show the arrow only when another page exists, and keep full paths in details instead of list titles.
- Add text annotations in place on desktop. Numbered markers open a read-only preview until you choose Edit or Reply, without opening the annotation management panel.
- In the annotation popup, use ✓ to save and × to discard edits. In preview mode, delete an annotation and its replies together after confirmation.
- Find legacy code bookmarks in annotation management with their folder paths, provenance, replies, and snapshots intact. Review the original evidence even when the source can no longer be located.
- Annotation errors can be deleted from Notification Center and no longer appear as pending tasks.
- Share one file in place from the Files sidebar without publishing its parent folder or sibling files.
- Group annotations from main and branch conversations while preserving their source messages. Share only selected message annotations with a conversation; share file annotations with the selected project files. Choose local recipients from the annotation’s source workspace.
- Opt in to design tasks from the same checkout when sharing a project. Independent designs and browser snapshots still require separate sharing.
- Show queued messages above the conversation toolbar in compact single-line rows with shared icons for editing and sending immediately.
- Route operation notices through Kiko’s Notification Center without a duplicate development warning banner, and explain when unverifiable conversation history blocks a text-only send.

## 0.2.0-beta.23 - 2026-11-17

- Preview next prompts as gray typewriter text inside the empty message input; switch with Up/Down and accept with Tab into an editable draft without sending or overwriting input.
- Open Workspace changes in the visible workspace's version-control sidebar, targeting the conversation's execution directory instead of a previously browsed repository, including branch conversations.

## 0.2.0-beta.22 - 2026-11-17

- Unify numbered annotations across conversations, source files, diffs, design previews and browser pages, with explicit pending-feedback delivery and preserved concurrent edits.
- Add explicit browser snapshot sharing and screenshot editing without sharing login credentials or later local edits.
- Improve sidebar expansion, compact toolbars, design source/preview switching and SVN repository browsing.
- Improve streaming history projection, connection recovery and desktop load recovery.

## 0.2.0-beta.21 - 2026-11-17

- Unify persistent toggle feedback with the shared selected background for sidebars, view modes, terminal controls and search tools; retain selected feedback while disabled, without treating one-shot actions as selected.
- Keep the files sidebar independently available while the auxiliary pane is expanded; preserve expansion when switching files, retrieval, or version control, align header and body widths, and distinguish panel edges with theme shadows.
- Give annotations persistent per-host, per-domain numbers that survive deletion, delivery and restart; open the matching thread in the unified manager from its number, with precise text highlights or design outlines and number-only browser markers. Shared host colors distinguish equal numbers without renumbering their sources; details retain host and author identity.
- Keep browser tabs and annotations local by default; explicitly share a frozen page snapshot with annotations and attachments into the project's shared space, without synchronizing later local edits or browser credentials.
- Open design files from a compact folder popover with parent-directory navigation, and use the eye button to toggle between source and preview without losing unsaved edits.
- Add browser screenshot editing with viewport/element capture, cropping, rectangle/freehand/text annotations, and undo/redo; attach edited images and notes to the current workspace composer for explicit harness delivery while retaining screenshot copying and page annotations.
- Support multiple browser annotations per page with inline editing and attachments backed by the shared pending drafts; deliver real image/file inputs and consume only harness-accepted versions, retaining failed submissions and concurrent edits.
- Renumber remaining browser windows after closing a window and when restoring saved state, so a lone window no longer retains a historical number.
- Consolidate conversation tasks, subagents, input files, artifacts, workspace changes, and pending annotations into one horizontally scrollable icon toolbar; retain counts, tooltips, and detail panels, and move annotation-only sending into its quick-view panel.
- Remove the file comment/edit mode switch and its persisted state; edit according to file permissions while keeping Add annotation available in the context menu.
- Reduce repeated history projection, tool-group copying and visibility scans during streaming.
- Reduce large-text search allocations and remove obsolete in-memory search code.
- Improve connection recovery scheduling and narrow workspace subscriptions.
- Remove the persistent body-lock notice while preserving annotation editing.
- Document the performance implementation and review workflow.

## 0.2.0-beta.20 - 2026-11-17

- Replace the commit graph's load-more text button with a small centered down chevron, retaining its tooltip and accessible label.
- Unify annotation input around persistent Yjs drafts, with pending feedback selected for the explicitly targeted conversation's next send; preserve edits made during submission and keep publication separate from execution.
- Add original-text selection and history access to the mobile annotation flow, and use the same discussion composer for source annotations instead of a separate file-owned form.
- Preserve Yjs character identity across local capture, sharing and history restoration; order recorded history by actual version sequence, expose unknown legacy ordering, and retain original evidence when anchors are explicitly remapped.
- Connect annotations to the actual execution reply and its source when continuing in a branch, without inferring targets from the active tab or treating completion as automatic resolution.

## 0.2.0-beta.19 - 2026-11-16

- Replace text across search results, within one file, or at an individual match, using the current case, whole-word, regular-expression and path filters. Report replacement counts and skip read-only resources or matches changed during planning.
- Show matching file counts and distinguish truncated search totals.
- Fix missing annotation composers in branch conversations by separating the shared page host from the execution workspace; preserve discussion ownership and list annotations from both scopes.

## 0.2.0-beta.18 - 2026-11-16

- Consolidate workspace annotations into the retrieval tools section with in-place list/detail navigation, compact icon actions, shared search and paginated discussion results. Keep source annotation forms in the same section without replacing editor buffers; release temporary text highlights when drafts are discarded and remove code markers after their final comment is deleted.
- Carry the chosen parent task explicitly when creating branches and history forks, commit sends only after the draft tab has been replaced, and avoid duplicate draft and live session rows.

## 0.2.0-beta.17 - 2026-11-16

- Recover new-session sends when a restored draft reuses a completed creation identity, while preserving retry deduplication and unknown-outcome protection.
- Browse design files by directory and in pages instead of scanning entire projects; refresh previews from their own dependencies.
- Reduce duplicate OMP subagent broadcasts, recover subscriptions after transport timeouts, stop offline polling, and reduce history, terminal, browser and editor memory use.
- Write annotations to independent workspaces-v3 storage and preserve beta.16 v2 records and legacy reading annotations for rollback.
- Unify file annotations with discussion threads and immutable evidence, preserving legacy notes, folders and unknown authors. Add durable in-place sharing for files, messages and designs with explicit buffer/evidence selection, resumable operation receipts, original-host navigation and safe detach; freeze message bodies used for generation while leaving annotations editable. Validate old-host capabilities before project scanning. Real OIDC/S3 multi-client deployment acceptance remains pending.
- Retire empty design creation entries after opening files or terminals, so creating another branch does not reopen an earlier prepared task that has since been archived; preserve input already edited in the existing task.
- Keep selected skills validated after closing autocomplete instead of incorrectly blocking sends. Surface actual skill verification failures through error notifications, preserve drafts, and resolve notifications on recovery.

## 0.2.0-beta.16 - 2026-11-16

- Prevent migrated branch drafts from redirecting their containing main workspace, avoiding repeated conversation header and composer replacement during session updates.
- Keep new-session sends independent of preference storage latency or failure while submitting the selected configuration. Add correlated client preparation and OMP startup, prompt acknowledgement, and native turn-start timings without logging message text.
- Read OMP and Pi cold history tail-first, backfill native page indexes cooperatively, and reuse disk-backed source chunks for incremental append updates. Query canonical disk indexes without parsing the full directory; preserve edited text and translate native fork cursors. Use stable Pi native-entry fallback IDs and publish deferred OMP todo state when discovered.
- Simplify history paging state, terminal restoration and source checkpoint reuse; remove unused OMP paging extension paths, implementation-only assertions and the global file-I/O monkeypatch benchmark while retaining pagination, editing and fork regression coverage.
- Fix disabled local conversation annotations by capturing message identity, immutable source text and precise ranges. Preserve highlights with a desktop annotation side panel, and rename file-tool marks to annotations without discarding existing snapshots, notes or folders.
- Reserve non-shrinking sidebar action slots with consistent spacing regardless of tags, preventing long child-session titles from crowding completion and More buttons. Retarget repeated right clicks through the menu backdrop so another row's actions open in the same gesture.

## 0.2.0-beta.15 - 2026-11-16

- Separate history browsing from provider runtime restoration; defer full editing metadata, command discovery and full outlines until interaction. Bound initial rendering and load older pages on demand, using a disposable persisted page cache after first indexing without automatic deep-anchor backfill.
- Remove the obsolete design title and secondary Agent configuration form after opening files or terminals. Share main/branch ancestry, conversation tabs, and archive/restore rules across ordinary sessions and all design categories while preserving each task's execution workspace and drafts.
- Place workspace isolation and starting-ref controls before the task-type slider on unified creation pages, keeping execution-location controls together.

## 0.2.0-beta.14 - 2026-11-16

- Share one conversation tab group between an ordinary main session and its branches, including unsent drafts and restored tabs, without changing execution workspaces or attachments. Store layouts under an independent v10 key and retain the v9 rollback snapshot.
- Promote custom project partitions to top-level sidebar directories with independent collapse and preserved drag ordering.
- Fix Markdown source mapping across nested block content and line boundaries.

## 0.2.0-beta.13 - 2026-11-16

- Clarify the assistant reply copy tooltip in Chinese so it is distinct from copying the full conversation.
- Open unified creation directly from the project plus button, selecting a host only for multi-host projects. Preserve branch project placement and parent identity through draft normalization, persistence, and empty-workspace creation before model selection.
- Let resource names use the file explorer location bar's remaining width instead of competing with an expanding spacer. Fold breadcrumbs against the measured location width while keeping path copy and file actions trailing.
- Keep the development frontend running until editor close guards approve shutdown, cancel quit without discarding retained documents, and offer reload with diagnostics when a renderer exits unexpectedly.
- Store branch-aware empty-workspace layouts under an independent v9 key, preserving beta.12's v8 layout snapshot for rollback.

## 0.2.0-beta.12 - 2026-11-16

- Restore the original message footer actions; remove message-selection child creation and per-message parent-reference buttons and their unused selection state. Keep rewind, history forks, copy, undo and context controls.
- Remove orphaned message-operation labels, duplicate reference-document fallback and unused text-result reference handling. Resolve file-reference design ownership from one required snapshot instead of silently treating missing metadata as an ordinary conversation.
- Unify conversation and design creation placement: share host/project, Local/worktree and branch/PR selection, provision real workspaces for designs, and keep execution ownership separate from project references. Changing placement rotates prepared or uncertain task identities without losing draft input or attachments; store placement-aware preferences under a new key while retaining earlier rollback snapshots.
- Restore ordinary conversations to main sessions and direct branches only, with client and server creation guards. Flatten existing ordinary deep branches under their original main session while preserving sessions and backing up task relations; retain design task trees and provider delegation.
- Restore ordinary main-session archive/restore cascading and branch restore protection; keep history-context snapshots and creation handoff deduplication.
- Remove duplicate client tree normalization and branch-submission refreshes. Keep relation validation at the server boundary and validate only the added edge when attaching to an already validated forest.
- Keep the task-category picker and composer mounted across live category changes so form remounts and autofocus no longer interrupt dragging. Unify creation layout and input-draft ownership while retaining live selection and category-specific configuration.
- Use one creation composer and editing/fullscreen state across categories to prevent flicker and centered-layout jumps during dragging. Resolve category configuration synchronously from available model snapshots and remove the duplicate model query while preserving genuine loading and error feedback.

## 0.2.0-beta.11 - 2026-11-13

- Store new design-library preferences under an independent key, retaining beta.9-readable data for rollback; preserve a draft's selected parent task across restart.
- Unify conversation and design task trees, creation handoff and type headers; preserve authoritative history cursors when creating branches, including idle sessions.
- Add opt-in SSH installation for Ubuntu 24.04 x64/arm64 using signed daemon artifacts, explicit harness selection, resumable preparation and authenticated service identity checks. Native Linux artifacts must be built, signed and published separately before installation is available.
- Add selective local-to-remote model environment import with preview, conflict decisions, explicit credential inclusion, loopback endpoint decisions and durable operation reconciliation; never transfer OAuth login sessions.
- Stream file and design uploads/downloads through bounded acknowledged chunks with integrity checks, progress and cancellation. Use disk-backed desktop/browser design media previews and streaming exports rather than whole-file Base64.
- Persist host-scoped editor drafts and reconcile unknown saves, Git commits and design startup without blindly replaying mutations. Restore offline completion notifications without historical floods, and require daemon management permission for host authentication terminals.
- Match conversation outline previews and code hover surfaces to the shared tooltip background, continuous corners, and shadow.
- Fix branch creation for long effective histories by removing the obsolete 100,000-character cap; preserve selected content without truncation and enforce the existing 4 MiB serialized transfer budget.
- Match the desktop session list and navigation rail to the file panel's white semantic surface, separating the main chat with a floating shadow. Make the file panel shell square and flush at both ends without bottom spacing; retain internal control corners and compact layouts.
- Present Settings → Archive as a compact, collapsible project-grouped list with indented branches and subdued paths. Restore items inline, or use item and project More menus for permanent deletion and group deletion; retain existing confirmation, offline, error, and accessibility behavior.
- Replace retrieval search-scope and bookmark-source text dropdowns with compact icon menus, retaining translated tooltips, accessible names and menu choices.
- Tighten desktop sidebar conversation rows to 28px with 2px vertical text padding; retain 44px touch targets in compact layouts.

## 0.2.0-beta.10 - 2026-11-13 (source tag only)

- Publication stopped before installer preparation and upload after finding incompatible design-library writes; delivered with the storage compatibility fix in beta.11.

## 0.2.0-beta.9 - 2026-11-12

- Move the history search icon outside the input border and fit tag color stripes within the selected row's rounded outline.
- Remove the resting grey backplate from retrieval section headings; keep search and bookmark headers transparent with standard continuous corners on hover and press.
- Replace update-only task continuation with shared durable recovery after a full quit or daemon process crash. Reconcile unfinished work in the original agent and native conversation, retain execution and child-completion notification records and original schedule runs, and never replay the original request or automatically approve permissions. Do not revive explicitly stopped or completed tasks; surface uncertain admission or notification delivery for manual review rather than blindly repeating work.
- Extend tags to designs and all session menus, with inline sidebar colors and unified settings. Keep legacy organization data under its original key for rollback.
- Open the owning conversation from notifications, mark visible activity read, and clear completion attention when reopening retained chats.
- Refresh unchanged history sources incrementally and consolidate history search, filtering and view controls.

- Centralize archived conversations, designs, and projects in Settings → Archive, removing sidebar archive groups and history scans while preserving directory/mainline/branch hierarchy. Block independent branch restoration beneath an archived mainline; restoring the mainline restores every archived branch, and individually restored branches retain their original parent. Remove archive-batch filtering and deliver import restoration failures through the correlated RPC error contract.
- Use short Chinese file sidebar mode labels when space is limited, restoring full labels when expanded.
- Fix repeated file-reference insertion and Composer update loops when reopening session drafts: consume staged files by their stable attachment keys rather than object identity after draft normalization.
- Standardize application, website and plugin-example rounded rectangles on the Composer/search field's 16px continuous corners. Remove the old radius tiers and local overrides; retain semantic circles, capsules, joined edges and authored content, and make the rule a project-wide UI constraint.
- Make bookmark descriptions and entries smaller and compact the folder rows beneath the section heading.
- Harmonize settings cards, their interactive rows, and medium-sized controls with the search field's continuous rounded-corner hierarchy while preserving circular, pill, joined and embedded geometry.
- Show bookmark refresh and new-folder actions as separate toolbar icons, and use a consistent muted placeholder color across application inputs.
- Align application text fields and search focus borders with the Composer's rounded input design, while retaining compact inline and embedded editor geometry.
- Keep newly created sessions in the sidebar when an older directory refresh completes by replaying creation responses alongside ordered updates and removals. Reopen the owning conversation and project/tag groups after branch creation succeeds without changing navigation or unrelated collapsed groups.
- Keep the New conversation placeholder during model-based session naming and apply a rule-based name only on final failure. Remove the naming-storage wait from first-turn admission and keep naming errors from failing message submission.

## 0.2.0-beta.8 - 2026-11-11

- Fix content and file searches failing with `spawn ENOTDIR` in packaged desktop builds, including the design workbench, by launching the unpacked ripgrep executable.
- Preserve running tasks across internal update restarts using durable checkpoints bound to the original agent and native session, without replaying the original prompt or automatically approving permissions. Prepare every desktop window before stopping the daemon, retain unsaved design buffers, and drain Composer drafts, reading positions and workspace selection before exit; cancelled or failed preparation restores editing without stopping the daemon.
- Reconcile file-tree refreshes with directory removals and type changes while preserving valid expanded branches and selections.
- Simplify persistence cleanup callbacks, remove redundant runtime type checks, and consolidate update cancellation handling without weakening unsaved-content or duplicate-execution protection.

## 0.2.0-beta.7 - 2026-11-10

- Preserve usable content on loading failures, recover desktop window loads, and require explicit confirmation before force-closing an unresponsive editor.
- Preserve unknown timeline timestamps without inventing dates or crashing message rendering and replica-cache hydration.
- Unify thin rounded focus feedback and floating dialog elevation across the workbench.
- Fix workspace-symbol searches remaining in preparation after analysis becomes ready: derive discovery prerequisites and capabilities from subscribed snapshots rather than memoized reads of mutable stores.
- Unify content, file, workspace-symbol and current-file-symbol retrieval in one inline search field; remove separate search dialogs. Keep recovery below the input without shifting toolbars or retained content, restore translated Retry labels, and expose explicit encoding preview for legacy source files. Handle ripgrep base64 match payloads instead of failing on non-UTF-8 lines.
- Replace OpenAI video generation with the single ModelVerse MiniMax-H3 protocol, including frame/reference media URLs, resolution, aspect ratio, duration and watermark controls. Preserve OpenAI images and downloaded assets; require explicit reconfiguration for legacy video engines and stop collecting legacy remote jobs without a compatibility fallback.

## 0.2.0-beta.6 - 2026-11-10

- Organize sidebar projects into single-level, manually ordered partitions and classify main and branch sessions with multiple colored tags across projects and hosts in the same client storage. Keep project ownership, execution directories and host labels unchanged; preserve tags through archive/restore, scope each displayed tree's collapse state independently, and retain read-only tag summaries in archives. Save organization locally with strict recovery and retryable persistence errors; no automatic cross-device synchronization.

## 0.2.0-beta.5 - 2026-11-10

- Add read-only SVN repository browsing from an existing working copy at a fixed concrete revision, with branch/path/file history cursor pages beyond 500 revisions, scoped or full revision details, copy provenance and two-revision file comparisons. Open revision files inside existing file windows and stream single-file downloads with progress and cancellation; keep remote status separate from history and preserve local SVN operations. No SFTP, arbitrary remote host, repository writes or recursive downloads.

## 0.2.0-beta.4 - 2026-11-10

- Keep Claude API errors out of editable assistant replies in both live output and history replay; preserve independent reply-editing identities.
- Move Office preview conversion into a separately installed `office-reader` plugin; stop bundling its backend and conversion dependencies or prompting at first launch. Preserve built-in PDF reading, and distinguish plugin installation/activation from optional LibreOffice engine installation.
- Recover visible chat history, task progress and running state from the authoritative timeline after completion/error notifications and successful Stop requests. Fetch a reset page when a new timeline epoch is first observed after its initial event, instead of silently discarding subsequent updates.
- Restore historical v7 layouts containing retained file windows, retrieval state, and reading anchors without resetting user state; preserve original v7 bytes and reject malformed sources.

## 0.2.0-beta.3 - 2026-11-09

- Fix protocol-validator startup crashes by binding generated validators to message tags rather than schema positions. Coordinate watch-mode generation and compilation before publishing matching artifacts, and bound metadata typing to avoid build memory exhaustion.
- Store layouts independently as v8, migrate existing layouts, and preserve v7 storage for rollback to beta.1.
- Separate runtime initialization responsibilities and simplify idle-unload eligibility checks.
- Reclaim reconstructible daemon history and message-version caches after runtime closure without deleting native sessions, edits or rewind state. Unload safely resumable agents after ten idle minutes and resume their native sessions only for execution; native background-work uncertainty keeps runtimes resident.
- Bound inactive chat history with a shared 64 MiB payload budget, reload evicted windows on demand, and preserve drafts and reading anchors without freezing old history references. Release hidden design/HTML preview frames while retaining unsaved document owners, and clear browser ownership metadata on explicit close.
- Preserve canonical file-read content in bounded history summaries, and recognize Pi read calls with null optional bounds. Validate required sample facts before experimental replay; retain measured failures rather than treating reduced input as proven savings. Allow optional manifest `scenes` selection for fresh runs only.
- Restore full-path and other toolbar-menu hover hints by forwarding the shared menu trigger's actual anchor ref to the tooltip.
- Keep Source Control directory names visible in a fixed-width, ellipsized picker, with full-path hover details and constrained basename menus. Flatten Search and Bookmarks inputs and section headers, tighten spacing, and preserve keyboard focus feedback and existing actions.
- Simplify the Markdown code-language search field to a single thin focus outline, removing the overlapping inner outline.
- Keep New conversation and New design fixed above the scrolling session list. Add an in-flow conversation content/process toolbar independent of the composer, including archived/read-only conversations; retain primary task/subagent actions on narrow screens and move secondary tools into one More page below 560px. Share target-bound management menus between tab right-click and ellipsis entry points, and constrain subagent details to a viewport-safe, scrollable popover.
- Add session-owned Imported/Generated file lists backed by durable exact-file evidence, not working-directory scans. Track bound prompt uploads/images, successful provider writes/edits/images and design imports, saves, media and exports; open entries read-only in the existing viewer with connection-bound authorization, including archived tasks. Require the new host sessionFiles capability without a legacy fallback; preserve source identity and provider-image content checks.
- Allow ordinary active errors to be removed from notifications, including clear-read, without acknowledging the underlying failure. Keep pending requests protected and prevent unchanged cleared causes from reappearing on repeated reports. Match settings with borderless notification rows, gray interaction backgrounds and shared row spacing.
- Add host-specific retained-session consumption accounting, separate from account quotas, with durable deduplication, cache coverage, fee provenance and explicit unknown values; retain archived records and remove permanently deleted sessions from totals.
- Reuse the native conversation after an exact edit undo when persisted context evidence proves equivalence; otherwise preserve conservative context rebuilding without rolling back native history.
- Limit long user-message text to a 240px preview with an always-visible expand/collapse icon below overflowing text. Share the behavior across ordinary and design conversations, preserve visible attachments and full-message copying with original references, and expand without nested scrolling.
- Preserve the original composer text and selected-skill references when restoring OMP skill-prompt history, and bind live skill echoes to submitted inputs using their exact frozen provider rendering rather than relaxing history identity checks.
- Preserve completed replies across asynchronous agent deliveries and native Claude peer messages, and scope interrupted-reply evidence across rebuilt sessions. Reconcile proven reply identities without discarding edits or weakening changed-history checks.
- Authorize provider-generated images as durable, workspace-scoped, read-only artifacts instead of treating them as unselected external files; preserve exact-file and content checks.
- Rebuild SVN Source Control on the shared Git panel skeleton: grouped checked changes, local and property diffs, linear revision history with full hover details and per-file comparisons, and independently refreshed remote changes. Add selective updates, explicit conflict choices, missing-file restore and system-trash removal. Auto-add checked unversioned files on commit; recursively added directories require an actual-path confirmation and retain disk files when cancelled. Preserve SVN drafts in shared repository state and keep remote failures separate from local polling.
- Give desktop right-side browser, file, design-workbench and sketch windows one continuous theme-aware 1px pale-grey square-cornered perimeter around their internal document tabs, toolbar and content, excluding the external title bar. Keep the windows flush and continuously joined to the central area, without added margins or shadows. Reuse the retained window root; preserve compact layouts, window lifecycles and Files sidebar geometry.
- Connect commit graph lanes through expanded changed-file lists, move full commit metadata into selectable hover details with keyboard and touch access, and hide the resting graph divider while preserving resizing.
- Unify right-side browser, file, design-workbench and sketch windows with theme-aware grey document tabs/toolbars and white application-owned content, including empty, loading, unavailable and error states. Preserve website, artwork, editor and authored sketch backgrounds, retained sessions and compact controls. Keep content boundaries flush without moving the Files sidebar; preserve its flush top and existing bottom geometry.
- Open staged, deleted and historical comparisons—including whole commits—as read-only documents inside real file windows. Preserve repository, path, staged state and commit SHA as comparison identity, migrate mixed legacy file/diff tabs without losing document order or selection, and retain comparison sessions. Reuse the single category menu for supported layout and line-wrapping controls; comparisons do not expose editing, saving, source-mode switching or current-file reading/symbol tools.
- Keep the right auxiliary shell and its file-window chrome visibly grey, distinct from the white chat area even after files close, without recoloring file content. Keep file editors and Source Control diff documents flat and flush, with no floating gap above document tabs. Give the shared Files/Version Control sidebar the existing white floating-dialog skin, including matching Git/SVN and header surfaces. Remove its horizontal and top gutters while preserving the 4px bottom inset, bottom position and history split; keep its resize handle outside the clip. Preserve edge-to-edge compact layouts, theme colors, embedded content and retained file/Git/SVN state.
- Organize file windows around internal document tabs and one active-file category menu. Move whole categories into More when space is limited without shrinking labels or dropping actions. Markdown uses File/Edit/Format/Insert/View, a single source/visual mode switch and View → Reading tools. Retain every open document's content, unsaved edits, undo history, selection and scroll while removing hidden menus, overlays and foreground command subscriptions; asynchronous actions stay bound to their originating document. Preserve Office reader tools without adding Office editing, and leave other auxiliary-window layouts unchanged.
- Consolidate Source Control into one shared toolbar with repository and branch selectors, create branch, refresh and more; keep change counts only in file sections. Avoid repeating the outer mode title; prioritize readable branch names with an icon-only repository picker in narrow panes, and move upstream counts into the sync menu description. Preserve action hit targets, branch dialogs, reconnect feedback and confirmed merge abort in the more menu.
- Move text encoding into the editor's bottom status bar with upward-opening shared menus: choose reopen or save, then an encoding. Preserve unknown-encoding previews, read-failure recovery, unsaved-edit protection and model-coordinated saves; display the editor's actual line endings and avoid rescanning unchanged content on cursor moves.

## 0.2.0-beta.2 - 2026-11-09 (source tag only; superseded by beta.3)

- Build cancelled before update preparation or artifact upload to include the requested runtime initialization and idle-unload cleanup in beta.3. No beta.2 installers were published; its changes are delivered with beta.3 above.

## 0.2.0-beta.1 - 2026-11-06

- Add a collapsible vertical reasoning-effort slider with drag previews and release-to-commit behavior. Reuse discrete sliders for reasoning effort, design categories and Files/Source Control, with shared keyboard interaction.
- Add a subtle, non-interactive Kiko watermark to empty drafts and auxiliary panes. The idle chat composer shows voice input when empty and switches to Send for text, attachments or external content, while preserving running-agent controls.
- Integrate desktop auxiliary-pane tabs into the workspace title bar while keeping pane content mounted; compact layouts retain their local header.
- Add serialization and recovery of DOCX source records in the experimental Office engine, validating identities, manifests and source fingerprints. This restores the import baseline only, not an editable Office session.
- Unify browser, sketch and design windows around shared outer window tabs, internal document tabs and business toolbars. Keep each window's document selection independent; closing its last document leaves an empty window, and closing the window does not delete files or design tasks.
- Store browser state under a separate versioned key, preserving pre-migration data instead of overwriting older versions' rollback storage.
- Remove unreachable internal slider paths while retaining the public slider controls and existing interactions.
- Use fixed-height notification rows and a single-column center up to 420px wide on every screen, switching between list and full details while preserving the filter and scroll position. Keep back, title, delete and close in one details toolbar; share the borderless menu floating skin across the center and popups, use the same clock icon for action-required items, and reuse shared dropdown menus for filters and popup actions. Reading marks only the selected notification; add explicit mark-all-read and clear-read actions while protecting active and action-required entries from manual removal.
- Merge file management and version control into the Files sidebar with a centered two-mode header and a separate Git/SVN tool selector. Keep the content box fixed during a 180ms light-fold transition, respect reduced motion, and prevent hidden content from receiving interaction or accessibility focus. Preserve browsing, selection, scrolling and commit drafts per host, workspace and repository; remove standalone SCM tabs and right-side launcher entries while retaining file and commit diff tabs. Strict v7 layout migration transfers existing SCM state and drafts and preserves old storage for rollback.
- Reuse the lowest available browser window number when opening a new window, starting at 1 after all windows close. Keep open windows' numbers stable and never reuse internal window or page identities.
- Give browser desktops stable numbered window names, keep webpage titles inside each window, and place the new-page button directly after its tabs. Grade repeated action icons by operation scope—larger and heavier outside, smaller and lighter inside—without shrinking hit areas; align tab-label measurement with reserved controls.
- Merge the Files header into one row, keeping sort and view controls on the left and ordering actions as new file, new folder, version control, terminal, hidden files and refresh; move overflowing actions into the more menu. Use finer desktop scrollbars that hide when idle while preserving drag targets.
- Make each sidebar browser tab an independent browser desktop with multiple page tabs and one shared toolbar. Preserve existing URLs and viewports, keep new-window tab requests in their source desktop, and retain the desktop when its last page closes. Fix page content drifting away from the toolbar when its panel moves or replaces its layout nodes.
- Remove assistant reply regeneration; retry by rewinding the user message and sending again. Preserve editing, undo/redo, context controls and previously regenerated history.
- Replace workbench perimeter outlines with theme-derived tonal surfaces across navigation, chat, files, auxiliary panes, composer and shared controls/cards; retain thin internal separators and explicit focus, read-only, error and drag feedback. Embedded content keeps its own palette.
- Join the desktop title/tab bar and left activity rail with the existing theme surface, including idle tabs and overflow shades; remove the auxiliary header's bottom divider while preserving panel controls and compact layouts.
- Keep the Files sidebar resize edge free of vertical strokes, including hover and drag; preserve its resize target, cursor, touch grip and internal header separator.
- Unify size-graded corners across controls, menus and dialogs. Give the composer and floating dialogs white light-theme surfaces with soft surrounding shadows, matching raised dark-theme surfaces, and keep fullscreen surfaces square and shadowless.

## 0.1.0-beta.31 - 2026-11-05

- Store editor save preferences separately so older versions can still read application settings. Move any save preferences previously written into the shared settings object to their own key and remove those extra fields without losing preferences.
- Deliver text editing and reading improvements through in-app updates from beta.24 and newer; no new manual-install boundary.

## 0.1.0-beta.30 - 2026-11-05 (source tag only; superseded by beta.31)

- Share one document between Web assistant reading and editing; preserve the reading position when resizing or closing the file pane and when entering or leaving editing.
- Remove unused internal string-write, model-only formatting and temporary-sketch save fallbacks; require explicit desktop exit confirmation and rollback callbacks, and centralize BOM validation without changing editing behavior.
- Default source, Markdown, design-canvas and saved sketch edits to explicit save, with one client-wide optional periodic autosave setting (1–300 seconds, 5 seconds by default). Keep immediate Cmd/Ctrl+S, explicit save/discard/cancel close protection, browser-native leave/stay prompts and coordinated multi-window desktop exit; Git commits warn about unsaved edits and offer only continue with disk content or cancel, never implicitly saving editor buffers.
- Edit content-detected text regardless of extension with strict UTF-8, UTF-16LE/BE and GB18030 handling, explicit encoding previews/reopening, and preserved encoding, BOM and newlines. Add shared-model CSV table editing up to 1 MiB with explicit delimiter/header choices, literal cells, rectangular paste and row/column operations; retain read-only size limits and source repair for malformed CSV.
- Add explicit Prettier formatting for JSON, HTML, CSS, JavaScript, TypeScript, Markdown and YAML, SQL formatting with a chosen dialect, and Shell/TOML/INI/env syntax highlighting without claiming semantic diagnostics. Formatting and encoding failures preserve unsaved edits.
- Full installer required: back up data before installing. Older versions cannot read settings saved by this version.

## 0.1.0-beta.29 - 2026-11-05

- Fix blank screens in all sessions after upgrading when legacy diff tabs are present. A targeted migration preserves every session’s tabs and layout, and keeps the old layout available for rollback.

## 0.1.0-beta.28 - 2026-11-05

- Follow automatic session titles consistently for new designs, preserve manual renames, and remove the sidebar-only title fallback while protecting historical designs without recorded title ownership. Deliver next-prompt instructions to OMP design turns and strip runtime instructions from public message history.
- Open Git working files and change-focus requests in the shared source editor, matching SVN inline comparisons. Preserve staged-only, deleted-file and historical comparisons in the shared structured diff document, including the selected repository and historical file scope; remove raw patch tabs.
- Refresh design previews when output dependencies are added, changed, or removed, and recover automatically after missing scripts or styles appear without discarding unsaved source edits.

## 0.1.0-beta.27 - 2026-11-04

- Fix SVN Unicode paths under an ASCII host locale and restrict authentication guidance to authentication failures. Prevent working-copy paths from clipping; let the composer and file list scroll together in short panes, with full-path viewing and copying.
- Fix local SVN diffs receiving an incorrect peg-escape suffix that made files appear missing, while preserving literal `@` characters in filenames.

## 0.1.0-beta.26 - 2026-11-04

- Unify sent user messages as literal plain text with preserved newlines and explicit metadata chips that wrap inline in the same typography and open details only. Remove history iframe/WebView rendering and internal scrolling; messages grow naturally within conversation scrolling. Selection copies plain text, while whole-message copy retains the original reference document where rich clipboard formats are supported (plain text only otherwise). Preserve rewind and fork behavior; native selection and cross-app clipboard behavior still require device acceptance.
- Fix SVN status loading exceeding the 8 MiB response limit in large clean working copies. Query file baselines and operations by target, stop automatic retries and polling after snapshot failures, resume polling after a successful manual refresh, and remove duplicate refresh requests.
- Keep the native caret fully visible after a composer reference at paragraph end, including after deleting its completion space. Separate the chip’s painted surface from its padded atomic boundary without adding message characters or changing reference editing.
- Share compact Reading tools between conversations and designs: keep grouped, live content search and bookmarks beside the existing file pane, with scoped keyboard pickers, adjustable navigation width, and narrow-screen list/file navigation. Reuse preview tabs without replacing unsaved files, promote them on editing or explicit opening, and keep code references draft-only.
- Guide manual installation across upgrade boundaries: versions that require a full installer are returned by update checks instead of appearing as no update, and the notification center and settings show the target version, reason and release notes. Snoozing a target version silences its automatic reminder until the next launch, while manual checks and the install entry always stay available; opening the entry downloads nothing and opens the signed installer URL in the system browser.

## 0.1.0-beta.25 - 2026-11-04

- Keep the source-control panel’s directory menu and refresh action on one toolbar row when the selected directory is not a Git repository. Center a short title and wrapping directory-selection guidance in the remaining area, without adding repository initialization.
- Add everyday SVN working-copy control alongside Git: inspect file, property and conflict status; add, undo add, schedule deletion, revert, resolve, update and commit an explicit selection. Keep unselected changes out of commits, confirm destructive operations, and surface host authentication and tool failures without disguising them as empty repositories.
- Compare original source files inline against Git HEAD or SVN BASE, including live unsaved edits, with line markers and expandable old/new content instead of a separate patch tab. Share the comparison with native read-only source views, preserve exact-file access boundaries, and report binary, size or computation limits separately from existing reader limits.
- Make insert-then-send slash completions atomic command chips with editable arguments, while local `/exit` and `/clear` remain immediate. Keep command text out of attachment semantics, show skill icons and short names without changing native identities, and reserve real chip/caret spacing with stable selection width on web and native inputs.
- Add configurable model-based session naming. New sessions keep the rule-based title from the first message line by default; choosing model-based naming generates a concise title in the background from the first message using the metadata model preferences, keeping the rule-based name on failure. The server stores the choice in `agents.metadataGeneration.sessionTitleStrategy` and shares it across clients; explicit or manually edited names always win.

## 0.1.0-beta.24 - 2026-11-04

- Add explicit project archive, restore and permanent deletion. Archiving stops owned agents and terminals and makes the project read-only while every session, design, workspace, file and worktree keeps its state; restoring is explicit and restarts nothing; permanent deletion removes only the project container and icon and never touches retained content.
- Add atomic composer reference tokens: `/` discovers commands, `$` selects skills and `@` selects files as identity-carrying references. Selections keep their exact targets through persistence, replay, rewind, forks and rich clipboard copies, while typed or pasted plain text never gains reference identity.
- Fix UTF-8 corruption across provider stdout chunks that could make OMP regeneration and edited-message resubmission fail with a persisted native message identity error. Preserve strict native message identity validation.
- Preserve design next-prompt suggestions and canonical reference history across timeline restores, replay and reload.

## 0.1.0-beta.23 - 2026-11-04

- Suggest up to three next prompts when a design agent turn completes, shown as selectable rows under the composer. Filling the draft is an explicit action that pre-populates the input without replacing an edited draft, and suggestions never auto-send. The request carries an explicit opt-in flag and old clients ignore the new optional protocol fields.

## 0.1.0-beta.22 - 2026-11-03

- Fix conversation reply editing, undo and regeneration after history restoration: isolate display conflicts per message, load history before mutations, preserve native input identities across repeated prompts, and start a fresh regeneration after an acknowledged failed or cancelled attempt. OMP replay now follows the confirmed active branch and native message entries instead of positional or same-text guesses. Remove obsolete replay-separator compatibility handling.

## 0.1.0-beta.21 - 2026-11-03

- Keep line ranges written in a file link's label, such as `path/file.cpp:214-280`, when the link destination omits them. Ranges already present in the destination still win, and only labels that name the same file contribute; inline code labels work as well. Editor clicks and read-only rendering open the same source range without rewriting stored Markdown or the authored href.

## 0.1.0-beta.20 - 2026-11-03

- Support Obsidian image embeds and editable HTML images alongside standard Markdown. Preserve authored references and dimensions during prose edits; resize inline and block images without changing paragraph structure or storing ratios in alt text. Confirm per-image format conversion when resizing standard Markdown images.
- Store attachment locations in Kiko project settings, with Markdown-relative defaults and per-file absolute overrides. Resolve bare image names only in the Markdown directory and configured attachment subtree; require explicit directory authorization and candidate selection for duplicate names.
- Extend the cross-host notification center to warnings, information, successes and actionable requests, with severity/unread/action-required filters and persistent per-type popup controls. Keep app popups separate from OS notifications, sounds and badges.
- Bring session completions, permission/input requests, terminal attention, provider notices, download/export results and update reminders into structured notification history; preserve source navigation, resolve handled requests, and avoid replaying duplicate events or foreground popup backlogs. Keep copy feedback, local progress, validation and confirmation forms in context.
- Consolidate application errors in a shared, cross-host notification center below Settings. Reuse the notification design's bottom-left center and popup stack, with unread counts, repeat counts, retry/navigation actions, reason highlighting and persistent per-type popup preferences.
- Remove duplicate inline error reasons and error-only dialogs while preserving field validation, conversation history error cards, drafts and recovery controls. Merge repeated incidents, limit popups to once per minute per cause, and remove ongoing incidents after recovery.
- Add persistent sidebar sorting for projects, sessions and designs, with separate group ordering, pinned partitions, keyboard and menu moves, desktop dragging and native long-press dragging. Sorting v2 persists under its own storage key and leaves the legacy key's bytes readable for rollback.
- Restore Claude Code permission-mode selection before starting a design, preserve controls across session restoration, and keep native approval decisions inside the unchanged design write boundary.
- Restore reasoning-effort options for Claude models imported from user settings and CCSwitch model pickers.
- Unify desktop updates on the signed kiko_update service: remove the legacy check/install IPC, the Electron auto-updater quit takeover and history-transaction recovery warnings. Settings show only the signed service's state, and quitting still waits for the managed daemon while the signed installer handles exchange, health receipts and rollback.

## 0.1.0-beta.19 - 2026-11-03

- Bring the enhanced source-control panel to every workspace, including chat, design, independent and plugin workspaces, with shared host and repository context.
- Add Smart Commit and amend with editable AI-generated commit messages. Ask before sending code to an AI provider and preserve drafts when generation is cancelled or the repository changes.
- Keep file selection and context-menu actions aligned with the current repository; inspect commit-history diffs and refresh changes, staging and conflicts after source-control operations.
- Stop delegated descendants with their parent, including OMP background tasks and nested sessions, without restarting cancelled work or deleting history.
- Remove repository test suites and runners while retaining static quality checks, real smoke verification and packaged desktop acceptance.

## 0.1.0-beta.18 - 2026-11-02

- Add bulk deletion for archived project conversations and designs, independent conversations, and archived branches under each conversation. Keep active items and other archive groups untouched.
- Load complete execution history before checking message-editing identities after session restoration, preventing false missing-message conflicts without discarding saved versions or weakening conflict checks.
- Preserve provider turn IDs when recording replayed history, preventing unchanged replies split across notifications from falsely reporting changed history.

## 0.1.0-beta.17 - 2026-11-02

- Show active child conversations before the nested archive at the end of each conversation tree. Indent the archive and its children to distinguish them from project archives, preserve independent folding, and remove unused embedded archive state subscriptions.

## 0.1.0-beta.16 - 2026-11-02

- Keep independent design workspaces able to access their own files and resolve relative file links in the correct workspace. Refresh archived conversations after renaming or deletion. Store new layouts separately as v5, preserving v4 layouts for rollback to beta.15.
- Keep the file and side-panel toggles together across chat, design and plugin workspaces, including maximized panels. Pin the auxiliary panel’s `+` menu at the far right after plugin and fullscreen controls, outside scrolling tabs; preserve compact layouts and main-pane add behavior.
- Keep archived project and independent conversations in their own collapsible sidebar groups, backed by the host’s complete persistent history directory. Preserve child-session hierarchy, host filters and original project placement across refresh, reconnect and restore.
- Read Claude Code's user-level `modelPicker` when refreshing the provider catalog, honoring custom options and built-in replacement; configured entries do not guarantee model availability.
- Configure sketch storage per project: temporary runtime-only canvases, files in the project, or host-wide shared sketches. Keep existing project storage as the default, preserve open sketches' storage scope when changing the setting, and allow opening saved sketches from either location. Confirm before discarding nonempty temporary sketches; never restore them from disk or persisted layouts.
- Make project file access aware of multiple directory roots and exact-file members, with authoritative host-side write checks and project-aware code reading. Explicitly opened external files remain temporarily read-only; grants are connection/workspace scoped, revoked on release or disconnect, and require reauthorization after restoration. Add an external file as an exact project member or move it into a project directory from its tab’s `…` menu without overwriting existing files. Claude’s controlled native writes use live project checks; Codex refreshes native sandbox roots each turn while preserving approval policy. This does not isolate arbitrary terminal commands or guarantee all-provider OS isolation; mid-turn native revocation and Codex exact-file sandbox semantics remain unverified/upstream limitations.
- Keep message-history conflicts local to affected replies, preserving other edited replies, both saved versions and unsaved drafts. Safely align proven same-message, same-content segmentation changes without guessing edit split points; report orphaned records and retain strict validation for context execution.
- Move code analysis status and engine details into an on-demand, dismissible dialog on all screen sizes without shrinking the editor. Remove repeated analysis readiness explanations from code context-menu items while preserving capability-based disabling.
- Hide routine sketch autosave labels and tab dirty dots while preserving autosave, save-error recovery, and close protection.
- Offer an optional Office preview engine during desktop first-run setup, with the same install controls in host plugin settings and missing-document previews. Download verified macOS LibreOffice bundles from OSS into Kiko-managed user storage; reuse existing engines and enable previews without restarting.
- Rediscover LibreOffice when retrying a missing Office preview component, including macOS user Applications installs, and use the discovered engine for conversion without restarting the host service. Explicit engine configuration remains authoritative.
- Build the current server runtime before launching desktop development, preventing new sketch commands from reaching stale task-creation handlers and failing with an undefined path argument.
- Move optional setup guidance and update/architecture reminders out of the sidebar into independent overlays. Show worktree setup guidance once per project during creation, without requiring setup; use transient toasts for short results and dialogs for actionable failures, retaining persistent status and recovery controls in context across desktop, web and mobile.
- Publish installers only to OSS, retaining the current release and one verified rollback release. Clean older, unreferenced artifacts only after full public-download verification and the signed-index switch; keep Gitea source and tags without package attachments.
- Fix desktop sketches remaining in a loading state by serving the bundled sketch runtime entrypoint instead of redirecting it to the application shell.

## 0.1.0-beta.15 - 2026-11-01

- Remove the standalone add-sketch menu from the new design page; open the right sidebar first, then add a sketch from its tab bar's `+` menu.
- Keep independent sessions visible after creation, live updates, directory refresh and history lookup. Preserve explicit unassigned project placement without inferring a project from the working directory; exclude independent sessions only when filtering by a project.
- Clear the design session’s selected sidebar background when switching to an ordinary chat, while remembering the design selection for returning to the design page.
- Add project-level Excalidraw sketches through the right sidebar's `+` menu, with multiple independent sketch tabs, rename, confirm-delete, autosave and reopening. Native `.excalidraw` files and embedded images stay under the source project's `sketches/`; closing a tab keeps its file. Desktop and Web bundle the engine and fonts offline. Open multiple design workbenches and select supported existing files independently; remove the embedded sketch list and singleton workbench opening.

## 0.1.0-beta.14 - 2026-11-01

### More resilient conversations

- Decouple ordinary chat from auxiliary message-version checks.
- Preserve original history when history projection fails.
- Isolate optional-configuration and provider-recovery errors, and reduce repeated parsing.
- Retain safeguards for editing conflicts, pending execution and permissions.

## 0.1.0-beta.13 - 2026-10-31

- Restore in-app updates for current Kiko installations by correcting the previous release’s manual-migration flag. This release introduces no new data migration; download in the app and confirm a restart to install.

## 0.1.0-beta.12 - 2026-10-31

### Design branches and a cleaner workspace

- Create one level of design conversation branches that share the same artwork files while continuing with separate conversation contexts.
- Use a compact icon toolbar and floating element, property and comment panels without shrinking the canvas; keep file access in the shared workspace.
- Archive and restore design groups together. Delete archived designs directly or clear the current archive group.
- Keep the desktop sidebar toggle in the shared top bar, including project selection; remove retired sidebar and layout branches.
- Refine plugin creation, workspace navigation and desktop startup diagnostics.
- Install the complete DMG manually. Back up existing data and complete any required explicit migration; older data formats and mixed-version clients and hosts remain unsupported.

## 0.1.0-beta.11 - 2026-10-31

### Kiko identity, code intelligence and plugin workbench

- Manual installation required: back up existing data and explicitly migrate before use. Older versions cannot read the new formats; mixed-version clients and hosts are unsupported.
- Unify application, CLI, plugin and stored-data names under Kiko; remove retired compatibility paths and upstream service defaults.
- Use a bundled, isolated OMP system engine for code navigation, references and symbol queries, with a per-host code intelligence switch.
- Add an in-app plugin workbench with dedicated creation, immutable builds, explicit trials, runtime recovery and source checkpoints.
- Refine the design canvas, zoom and editing tools; fix outside-click dismissal and compact sizing of selection sliders.

## 0.1.0-beta.10 - 2026-10-30

- Fix conversation history conflicts after background-task replies and OMP context rebuilds, while preserving the current and previous edited reply. Refresh model context capacity before previewing or rebuilding input, and stop automatic retries for missing conversations.
- Keep unsent conversation and design drafts across navigation within the current app runtime; clear them on application restart or page reload instead of restoring the old disk cache.
- Add explicit recovery actions for uncertain context runs and preserve the entered explanation when recovery fails. Keep Markdown blank lines in their canonical form and prepare reply editors as they approach the viewport.
- Merge design creation and management into the session sidebar, with New design below New session and tasks grouped under their selected project or Design. Preserve the existing workbench and task actions, expose archived tasks in collapsible groups, and remove the separate Design navigation, sidebar and filters.
- Fix conversation tabs remaining in a loading state when their title is empty. Image-only first messages no longer prevent later text from initializing a title; reopening untitled conversations repairs missing automatic titles without replacing manual or legacy names.
- Move file browsing to an independent dock on the right edge of the middle content region, left of the existing auxiliary sidebar, revealed on demand by the top-right folder button. Both docks have independent toggles and can stay open together. Remove the standalone Files tab and launcher entry while preserving file previews, operations, and existing layouts.

## 0.1.0-beta.6 — 2026-10-27

### Updates and desktop fixes

- Move new installations and future updates to oss-ainyue, while preserving upgrade access for existing installations.
- Improve Codex and Claude executable discovery and honor provider launch environments.
- Keep development and installed app data, daemon ports and logs separate.
- Autosave Markdown files; allow empty change notes for explicit edits.
