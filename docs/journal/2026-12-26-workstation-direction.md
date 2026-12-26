# 2026-12-26 — 从日常工作站学习操作系统

## Utopia 从哪里开始

仓库中可以区分三个时间点，均按北京时间记录。

| 日期 | 证据 |
| --- | --- |
| 2026-09-19 | [最早的工作站构想](../../ideas/2026-09-19-utopia-linux-workstation.md)已经把 Arch、个人桌面和 CachyOS 性能实验分开。 |
| 2026-09-20 | [台式机迁移日志](2026-09-20-cachyos-desktop-and-utopia-direction.md)记录了从个人配置快照走向可复现工作站的讨论。 |
| 2026-09-21 | 01:26 首次[提交](https://github.com/imchikee/utopia/commit/dd0fea92d0d089ac653cdcd726d1ba22f7ef8820)，01:33 在 GitHub 建仓。 |

前两项是文档标注的日期。当前 Git 历史从第三项开始。

## 台式机登录迁移只完成了配置

12 月 25 日在 `cachyos-desktop` 上手动安装了 greetd 和 Noctalia Greeter。
下载 wlroots 的独立签名时镜像返回 404。缓存包的 SHA-256 与本地同步数据库一致，
从数据库取出的签名也通过了 CachyOS 密钥环验证。重试时保留了 pacman 的签名检查。

已核对 `display-manager.service` 指向 `greetd.service`，默认会话由
`greeter` 运行 `noctalia-greeter-session`，greetd 的 PAM 配置包含
`pam_systemd.so`。此次设置保留密码登录和 SDDM，未停止当时的图形会话。
这是主机上的手动变更，服务仍属 unmanaged，仓库尚不能复现这次切换。
笔记本安装器中的模板也不能证明笔记本当前运行的登录服务。

**待验收**：下次正常开机时，确认登录界面在 4K 屏上以预期的 2 倍缩放显示，
输入一次用户密码能进入 Niri，Noctalia 正常加载，注销后能回到登录界面。
磁盘解锁单独记录。若图形登录失败，在可用的 TTY 登录后执行
`sudo systemctl enable --force sddm.service`，确认服务链接恢复，再重启。
这条回退路径尚未实测。

## 编辑器仍有两条独立路径

日常配置仍为 [nvim-astro](https://github.com/imchikee/nvim-astro)，
Utopia 的 `editor/nvim` 固定在 `428b7f2`。原先归档的 `imchikee/nvim` 仓库已由维护者删除。
独立的 Kickstart 配置仓库随后更名为 [nvim](https://github.com/imchikee/nvim)，
保留了[初始提交](https://github.com/imchikee/nvim/commit/610d8175be664bb4a9f5301e4d45fcc95a57e667)。
这次更名没有改变 Utopia 的子模块或日常配置。

新配置的目标是逐步接替 AstroNvim。可以用 `NVIM_APPNAME=nvim-dev` 隔离试用，
以 Neovim 0.13 和 `vim.pack` 为起点，先复现常用操作，再决定保留哪些模板代码。
仓库名和 Lua 模块路径保持通用。

第一个回归用例来自多光标。对两行文本执行 `ggVjQ`、`I#<Esc>`，两行都应加上
前缀。干净的 0.13 环境下按 `Ctrl-L` 清除了两个光标，当前 AstroNvim 配置副本中
仍有两个，按键已映射为向右切换分屏。Kickstart 也定义了这个映射。
迁移前需要同时验证清除光标、分屏导航和 `Ctrl-D` 逐个追加匹配项。

## 下次从哪里继续

[Desktop v0.1](../roadmap.md#milestone-1--utopia-desktop-v01) 仍以笔记本为首个验收目标。
本次本地 main 在 `ae12d20` 上通过了 134 项主仓库测试和 67 项安装器测试。
台式机的登录验收和笔记本的桌面验收需要分别记录。另一个已知差异是台式机仍有
`Ctrl+Shift+1` 区域截图别名，共享策略使用 `Print`。本次没有覆盖台式机的本地按键。

[长期研究设想](../../ideas/2026-12-26-workstation-research.md)记录了如何从这些日常问题
进入操作系统学习、性能测量和合成器研究。正式里程碑沿用[现有路线图](../roadmap.md)。
