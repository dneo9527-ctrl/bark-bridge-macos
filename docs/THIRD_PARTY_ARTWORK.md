# 第三方来源标识

`docs/media/codex-source-icon.png` 是 OpenAI Codex 应用自带的来源图标，仅用于识别 Codex 推送，不是 Bark Bridge 应用图标。原始资源名为 `icon-codex-light.png`，来自 `com.openai.codex` macOS 应用，1024×1024 PNG；原文件 SHA-256 为 `de7d43f3386105ab20952958c2c25beb0d903e2aeb6e1aef57c49a648c0d1c07`。保留原图，未使用 AI 重绘。

Codex 名称、标识及图稿权利归 OpenAI；本项目的 MIT 许可不授予对第三方商标或图稿的权利。本项目与 OpenAI 无官方关联或背书。官网：<https://openai.com/codex/>。

Bark Bridge 自身的陶瓷铃铛由本项目设计流程生成，与上述来源标识区分。

Antigravity 手机通知使用 Google [官方 Press Assets](https://antigravity.google/press) 提供的彩色图标：`https://antigravity.google/assets/image/brand/antigravity-icon__full-color.png`。这是由 iPhone 按 Bark 的 `icon` 字段直接获取的公开图片，不包含设备或会话信息；本机不为获取图片增加网络请求或常驻进程。Google 可能调整该静态资源，手机网络也可能影响加载；旧通知不会追溯补图。Antigravity 名称和图稿权利归 Google，项目的 MIT 许可不授予第三方商标或图稿权利，本项目与 Google 无官方关联或背书。

自动识别的其他应用图标仅引用 Apple Lookup 为精确 Bundle ID 返回的公开 Apple 图片 CDN 地址，不提取上传本地图稿，不在仓库重新分发。应用商标与图稿权利仍归各权利人；本项目的 MIT 许可不包含这些权利，也不表示任何官方关联。Lookup 的应用标识匹配不保证对应特定 macOS 版本的图稿。无匹配时保留手机 Bark 默认图标。
