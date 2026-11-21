# 自动手机来源图标

Build 62 开发候选把 Mac 列表图标和手机推送图标接到同一来源身份。选择 `.app` 时，Mac 继续使用系统读取的本地图标；手机需要可通过互联网加载的图像网址。

添加应用时自动读取应用的 `CFBundleIdentifier`，先使用已有精确来源的公开图稿；其余应用在同一次请求中查询 Apple 公开 Lookup 的 Mac 与其他软件目录，只接受与标识完全相同的结果及 HTTPS Apple 图稿 CDN 地址。不按显示名称搜索，不借用 Codex 或其他应用图标。已有来源在新版设置面板首次加载时自动尝试补齐，也可在来源“…”菜单点“重新识别手机图标”。

内置“快捷指令”来源会先核实系统 Shortcuts.app 的实际标识，再复用同一查找流程。终端脚本和没有对应 `.app` 的逻辑来源不冒用其他软件的图标。

状态含义：

- 已自动识别：本机取得并缓存了公开图源，后续该来源的测试和正常提醒均附带它，多设备共用。
- 未找到公开图源：无对应应用标识，或公开目录没有精确匹配，手机沿用 Bark 默认图标。
- 暂无法识别：元数据或网络暂不可用，可稍后重新识别。
- 待自动识别：尚未完成发现。

图标查找有超时和响应大小限制、缓存和失败间隔；不会在每次通知时重复查询，不添加常驻服务或轮询。无图和识别失败不会关闭来源、改变路由或阻塞提醒。临时查询失败不清空原有有效图源。

不会上传本机应用或图稿。部分未在 App Store 上架、区域受限或自建应用没有公开匹配，无法保证所有应用自动显示原图。即使标识相同，Apple 返回的图稿也可能来自其他平台版本。Mac 不会把 `file://`、内联 base64 或私人文件地址塞入通知冒充可用图源。

**识别成功不等于手机已加载。** iPhone 网络、iOS 版本及公开图片服务均会影响展示；旧通知不会追溯补图，网关接受也不等于图像已显示。现有手机归档策略保持。

本机状态保存在共享运行目录的受限 `phone-icons.json`，设备密钥仍在原受限配置中。此缓存不进入源码、诊断或公开发布包；卸载时清理自己的图标状态。

参考：[Bark 官方 IconProcessor.swift](https://github.com/Finb/Bark/blob/master/NotificationServiceExtension/Processor/IconProcessor.swift) 使用远程 URL 下载和缓存图标；[Apple 官方 Lookup 文档](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/LookupExamples.html) 说明公开目录查询。实现只依赖现有 Python 标准库与系统发送工具。
