<div align="center">
  <img src="https://raw.githubusercontent.com/dneo9527-ctrl/bark-bridge-macos/main/docs/media/app-icon.png" width="96" height="96" alt="Bark Bridge 陶瓷铃铛图标">
  <h1>Bark Bridge for Mac</h1>
  <p><strong>电脑继续忙，需要你时手机提醒。</strong></p>
  <p>把 Codex 的授权、提问和本轮完成提醒，送到 iPhone Bark。<br>同一 Mac 用户共用设备配置，现有接入目录换号继续用。</p>
  <p>
    <a href="https://github.com/dneo9527-ctrl/bark-bridge-macos/actions/workflows/checks.yml"><img src="https://github.com/dneo9527-ctrl/bark-bridge-macos/actions/workflows/checks.yml/badge.svg" alt="macOS 测试与构建状态"></a>
    <a href="https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/tag/v2.6.1"><img src="https://raw.githubusercontent.com/dneo9527-ctrl/bark-bridge-macos/main/docs/media/version.svg" alt="2.6.1 正式版"></a>
    <a href="LICENSE"><img src="https://raw.githubusercontent.com/dneo9527-ctrl/bark-bridge-macos/main/docs/media/license.svg" alt="MIT 许可证"></a>
  </p>
  <p><a href="https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.6.1/Bark-Bridge-2.6.1-macOS-arm64.zip"><strong>下载 Mac App 安装包 · 约 32 MB</strong></a> · <a href="https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.5.0-preview.1/Bark-Bridge-30s-demo.mp4">30 秒演示（v2.5 核心流程示意）</a> · <a href="docs/INSTALL.md">安装与接入</a> · <a href="docs/PRIVACY.md">隐私说明</a></p>
</div>

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/dneo9527-ctrl/bark-bridge-macos/main/docs/media/overview-mobile.svg">
  <img src="https://raw.githubusercontent.com/dneo9527-ctrl/bark-bridge-macos/main/docs/media/overview.svg" width="1320" alt="提醒示意：示例聊天等待授权、等待回答和本轮完成。手机查看提醒，Mac 回答与审批；非实机截图。">
</picture>

> **已封装为原生 macOS `.app`。** 安装后有菜单栏铃铛和独立设置窗口；Apple Silicon 安装 ZIP 内含图形安装助手及 Python 3.13.18，普通用户不用终端、Xcode 或自行装 Python。当前是 GitHub 2.6.1 正式分发，未上架 App Store，未使用 Developer ID 签名或 Apple 公证。插图和视频均为功能示意。

## 2.6.2 preview.13 · Build 62

**[预览版 Release](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/tag/v2.6.2-preview.13)** · [预览首装包](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.6.2-preview.13/Bark-Bridge-2.6.2-macOS-arm64-preview.zip) · [自动手机来源图标](docs/PHONE-ICONS.md) · [移动 App](docs/RELOCATION.md) · [Antigravity App 提醒](docs/ANTIGRAVITY.md)

本版会按应用标识为新来源和已有来源查找公开手机图标，可在「来源 → …」查看状态或重新识别。没有匹配图源时，通知仍使用 Bark 默认图标。已在 Mac 验证「快捷指令」图稿匹配与缓存，iPhone 显示待验收。

此预览保留 Bark.app 在同一磁盘移动或改名后的定位能力，并加入 Google 原生 Antigravity.app 的官方 Hook 接入：`ask_question`、新增资源权限申请 `ask_permission` 及明确正常结束，复用已有设备、路由、静音、勿扰与内容预览设置。

**原生 App 现场验证尚未完成。** 专用测试遇到模型服务不可用，真实提问／结束触发、空 JSON 在原生执行链中的动态中立性及手机实收未确认；仅隔离测试和合成网关链路通过。普通命令审批、纯文字提问、CLI／IDE／子代理不保证覆盖。手机端已配置 Google 官方彩色 HTTPS 图标；一次来源测试仅确认网关接受，手机实收和图标显示仍未确认。不依赖自建 Agy Console 或额外 Skill，详见 [接入及边界](docs/ANTIGRAVITY.md)。

Build 58 增加共用可缩放并记忆的面板、`⌘W`／`⌘Q` 和来源三横线拖动排序。正式 Build 58 已完成本机上下拖动、表外取消、退出重开保序并恢复原排列；持续停在边缘自动滚动、跨显示器／Space 与长期耗电未实测。Build 62 的签名升级和附件校验结果见本版 Release。

稳定版仍为上方 **2.6.1 / Build 49**。稳定客户端不自动发现预览版；已有预览客户端可检查签名更新，稳定版用户需按维护指导显式进入预览，首装助手拒绝覆盖已有安装。不要删除设备目录或手动覆盖 App 来切换版本。

## 离开电脑，也知道下一步

- **需要你时提醒。** 授权、提问／选择、本轮完成三类提醒分别控制，支持带聊天名及短问题预览。
- **配置一次，现有换号继续用。** 同一 macOS 用户共用手机地址，Mac 换 Codex 账号时，iPhone Bark 无需改配置。新的独立 CODEX_HOME 需接入一次。
- **由你决定发给谁、何时安静。** 记忆多台手机，按来源分配设备；也能暂停、临时静音或设置每日勿扰。

手机负责显示提醒，实际回答和审批仍在 Mac 上完成。Bark Bridge 不改变操作授权策略，也不自动批准请求。

## 现有功能

| 你想做什么 | Bark Bridge 如何帮助 |
| --- | --- |
| 找到需要处理的聊天 | 支持的授权、提问、完成事件可带聊天名；名称无法确定时保留短编号，避免串名 |
| 看清问题与选项 | 支持短问题和选项预览；可关闭手机内容预览 |
| 识别 Codex 提醒 | 2.6.1 起使用 Codex 自身图标，并将 Codex 提醒保存到手机 Bark 历史；需 iOS 15+，已由本机用户确认单台 iPhone 显示和留存 |
| 自动识别新应用的手机图标 | 开发候选 Build 62 添加应用时按真实应用标识查找公开图源并缓存，首次打开新版面板时自动尝试补齐已有来源；无公开图源则明确提示，不影响推送。见[自动手机图标](docs/PHONE-ICONS.md) |
| 选择接收手机 | 保存多台设备，独立启停，并按来源路由；指定设备已停用时跳过，不改投其他设备 |
| 少受打扰 | 全局暂停、单来源临时静音、每日勿扰，跳过后不积压补发 |
| 切换提醒场景 | “需要我时”“离开电脑”“专注片刻”；预设只组合开关，不自动检测离开 |
| 留意 Mac 电量 | 未接电源时的 20% / 10% 提醒，监听系统电源事件 |
| 知道长任务结束 | 显式包装的终端任务，以及 Mac 快捷指令末尾调用模板 |
| 保持版本更新 | 设置中检查版本，选择自动下载，校验后手动重启安装；[更新机制](docs/UPDATES.md) |
| 排查发送问题 | 按来源和结果筛选记录，查看各设备网关结果及脱敏错误类别 |

原生菜单栏支持右键铃铛暂停／恢复，设置面板可从菜单重新打开。**添加一个 .app 只是登记来源**，还需该应用提供 Hook、脚本或明确的调用入口，不会自动转发全部 macOS 通知。

自 Build 58 起，面板支持拖拽边框缩放，四个主页面共用并记住窗口大小；列表在页内滚动，切页和筛选不再自动伸缩。`⌘W` 关闭当前窗口，`⌘Q` 退出设置面板；菜单栏服务及独立 Hook 仍按原有方式运行。来源行左侧三条横线可直接拖动排序，列表顺序会记住；点击也可置顶、上移、下移或置底。

## 可以接入哪些来源

| 来源 | 接入方式与验证范围 |
| --- | --- |
| **Codex** | 本机 Hook 及共享 Skill；授权、支持的提问工具和主线程本轮结束已验证。普通文字提问依赖 Skill，可能遗漏 |
| **Mac 电池** | 系统电源事件；读数和阈值规则已验证，尚未做真实放电至低电量的测试 |
| **终端任务** | `bark-run` 包装明确指定的命令，保留输出与退出码；已验证事件链路 |
| **Mac 快捷指令** | 在末尾加入模板命令；调用链路已验证，需自行配置工作流，前面的动作失败可能导致末尾动作不执行 |
| **Claude Code · 实验性** | PermissionRequest、AskUserQuestion、Stop；仅完成配置合并与隔离测试，尚未验证真实会话 |
| **Antigravity App · 实验性预览** | 官方 Hook 接入提问、新增资源权限请求及正常结束；24 项新增隔离测试和合成网关链路通过，真实事件及手机实收未验收；不保证所有操作审批 |
| **其他应用** | 使用自定义调用入口；能否自动触发取决于应用是否提供事件能力 |

“本轮完成”表示主线程一轮回复结束，不表示所有后台工作或整个聊天已完成。

## 快速开始

**新用户下载：[Bark-Bridge-2.6.1-macOS-arm64.zip](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.6.1/Bark-Bridge-2.6.1-macOS-arm64.zip)**（约 32 MB；精确大小与摘要见 Release）。完整解压，双击 `Install Bark Bridge.app`，查看安装位置与 Codex 接入选项，再点击“安装并打开”，助手会安装 `/Applications/Bark.app`。解压目录内 `Start Here.html` 提供操作说明。这是已封装的 App，不需要用户编译。

| 附件类型 | 下载哪个 | 用途 |
| --- | --- | --- |
| **首次安装 · 推荐新用户** | [macOS-arm64.zip](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.6.1/Bark-Bridge-2.6.1-macOS-arm64.zip) | 已封装的 App、安装助手与内置 Python；只用于没有旧安装的 Mac |
| 程序更新 | `Bark-Bridge-2.6.1-macOS-arm64-update.zip` | 供 2.6+ 客户端校验同一 Release 的签名清单后安装，不要自行覆盖安装目录 |
| 源码 | [Bark-Bridge-2.6.1-source.zip](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/download/v2.6.1/Bark-Bridge-2.6.1-source.zip) | 开发、审查和自行构建，普通安装不用下载 |

`bark-update-arm64.json` 和 `.sig` 供更新客户端验证；`SHA256SUMS` 用于核对附件摘要。[完整附件与发布核验](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/tag/v2.6.1)。

**2.6.0 起提供软件更新功能。** 设置中可检查更新、选择自动下载；自动下载默认关闭，开启后每 12 小时按需检查。下载并校验完成后仍需点击“重启并更新”才安装。更新保留设备、既有 Hook/Skill 入口及授权策略，详情见 [更新说明](docs/UPDATES.md)。

**已有安装请继续使用原 App。** 该助手只支持首次安装，检测到已有 App 或共用运行目录时会停止。已有 2.6.0+ 客户端可使用设置中的签名更新；2.4.x/2.5.x 需先按维护者指导启用可信的更新客户端。未公证包的系统提示请参考 [Apple 安全打开说明](https://support.apple.com/102445)，不修改全局安全设置。

**旧版用户不要删除设备或运行目录来强行重装。** 当前没有覆盖所有早期安装的一键迁移工具，按 [旧版维护说明](docs/INSTALL.md#已有-24x--25x-安装) 保留数据并获取针对性指导。

### 源码开发（可选）

以下仅供**从源码构建**；上面的 App 安装包用户无需执行这些命令。

**准备：** iPhone 安装 [Bark](https://github.com/Finb/Bark) 并允许通知；Mac 需要 Xcode 或 Command Line Tools、`/usr/bin/python3` 和 `curl`。测试还使用系统 OpenSSL，Python 无 pip 依赖。

### 1. 获取源码并构建

```sh
git clone https://github.com/dneo9527-ctrl/bark-bridge-macos.git
cd bark-bridge-macos
/usr/bin/python3 scripts/test.py
/usr/bin/python3 scripts/build.py
```

也可以从 [Releases](https://github.com/dneo9527-ctrl/bark-bridge-macos/releases/tag/v2.6.1) 下载源码 ZIP，解压后进入目录。构建只生成 `build/Bark.app`，不会安装或启动。

### 2. 预览并明确安装

先确认 Codex CLI 能从 PATH 或常见 App 路径找到；如果不是，先看[自定义 CLI 路径](docs/INSTALL.md#首次安装)。

```sh
/usr/bin/python3 scripts/install.py
/usr/bin/python3 scripts/install.py --apply --codex-home "$HOME/.codex"
open /Applications/Bark.app
```

首次安装器会拒绝覆盖已有 App 或共用运行目录，不用于自动升级。遇到失败或已有安装，请按[安装与恢复说明](docs/INSTALL.md)处理。

### 3. 添加手机，确认收到测试

打开面板管理接收设备，或从右上角菜单栏铃铛进入“设置…”。将 iPhone Bark 首页的 HTTPS 推送地址填入隐藏输入框，保存并发送测试，在手机上确认收到。

**手机地址只在自己的 Mac 填写。** 不需要放进聊天、Hook 或 GitHub；源代码和发布附件不包含发布者的设备密钥。

iPhone 需安装 Bark、允许通知并保持可用网络；Wi-Fi 或移动网络下是否实际送达还取决于手机联网、APNs 和所选推送服务。离线时不保证实时收到，网关接受不等于手机实收。

[完整安装与卸载指南 →](docs/INSTALL.md) · [多账号接入 →](docs/INSTALL.md#多账号与多个配置目录) · [终端／快捷指令模板 →](docs/INSTALL.md#接入终端快捷指令与-claude-code)

## 隐私与资源

设备地址位于 `~/Library/Application Support/CodexBark`，目录权限为 `0700`，手机配置为 `0600`。不读取账号令牌，也不打开聊天正文文件来获取名称；聊天名来自本地只读名称元数据。

预览开启时，所选 Bark 服务会收到聊天名、有限长度的问题／选项或固定文案。权限提醒不发送具体授权命令，完成提醒不发送回复正文；常见密钥形式会脱敏，但不能保证识别所有敏感内容。不希望外发摘要时，可关闭“手机内容预览”。详见[隐私说明](docs/PRIVACY.md)。

菜单与电池服务常驻，设置面板关闭后退出。发送器按事件短暂运行，失败不阻塞 Codex，不长期重试；可选软件更新另按上述时间门限检查。不宣称零内存或零耗电。

## 使用前了解

- **平台：** 界面仅在 macOS 26、Apple Silicon 实机验证；构建目标为 macOS 13+，旧系统和 Intel 界面尚未实测。
- **Codex 兼容：** 已验证版本为 `0.167.0-alpha.3.2`，Hook 与信任接口可能随更新变化；云端会话不自动继承本机接入。
- **送达：** 网关接受不等于手机实收。Mac 睡眠、关机、离线、APNs 或 iPhone 专注设置都可能影响提醒。
- **分发：** 安装包仅提供 Apple Silicon，采用 ad-hoc 签名，未使用 Developer ID 签名或 Apple 公证；首次安装与嵌入式 Python 已做隔离验证，全新 Mac 的下载隔离提示与首次打开流程尚未实机验收。Ed25519 更新签名不等于 Apple 公证；遇拦截请核对来源并参考 [Apple 安全打开说明](https://support.apple.com/102445)，不移除隔离标记或关闭 Gatekeeper。

本项目的[验证范围](docs/VERIFICATION.md)与[对应提交的 CI 结果](https://github.com/dneo9527-ctrl/bark-bridge-macos/actions/workflows/checks.yml)分别记录，不将隔离测试当作全部场景实测。

## 反馈与贡献

遇到问题，可在 [Issues](https://github.com/dneo9527-ctrl/bark-bridge-macos/issues) 描述 Mac／Codex 版本、触发场景及脱敏错误类别。提交截图前请隐藏聊天内容、设备地址和密钥。欢迎通过 Pull Request 改进兼容性、文档与测试。

本项目自己的代码采用 [MIT 许可证](LICENSE)。安装包内嵌 Python 及依赖，来源固定于 [运行时清单](assets/python-runtime.json)，各自许可见 [第三方许可](assets/python-licenses)。独立社区工具，与 Bark、OpenAI、Anthropic 无官方关联。Bark Bridge 应用图标由本项目的 AI 设计流程生成并适配，不使用 Bark 官方图标。Codex 来源图标归 OpenAI，不包含在本项目 MIT 授权内，见[第三方图稿说明](docs/THIRD_PARTY_ARTWORK.md)。插图与视频为功能示意，非实机录屏或送达证据。
