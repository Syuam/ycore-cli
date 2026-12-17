# ycore-cli · 跨平台 API 配置助手

本项目由 ycore-api 维护。支持自选 HTTPS 服务商，Python 3.9+，无需安装依赖。下载源码并在解压目录中打开终端。Windows 可将 python3 换成 py -3。

```
python3 ycore.py init --base https://sub.nyoru.com --model gpt-6.2-sol
python3 ycore.py check --base https://sub.nyoru.com
```

init 离线生成 Codex、OpenClaw 和 Claude Code 示例到 ycore-examples。用 --out 自选目录，已有同名文件会先更名为 .bak-时间戳。合并前备份个人配置，需要还原时将备份改回原名。Claude 的示例只提供地址，需另行设置兼容分组的令牌。配置示例请对照本机客户端版本和模型权限核对。

check 在显示目标后隐藏输入密钥，仅向指定地址请求 /v1/models，不跟随重定向。请使用可信终端、独立限额密钥和可信服务商。检测列表权限不代表推理可用。程序不保存密钥。测试命令为 python3 -m unittest。

更多资料见 https://sub.nyoru.com/learn/?utm_source=github 。已有安装器的原始发布包见 https://sub.nyoru.com/docs/ 。安装器与本仓库分开分发。
