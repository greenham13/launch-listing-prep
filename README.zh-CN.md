# 用编程助手准备 Rocket Sloth Launch 投稿

[English](README.md) · [技能说明（英文）](skills/launch-listing-prep/SKILL.md) · [本地检查脚本](skills/launch-listing-prep/scripts/check.py)

用 AI 编程工具做了一个能公开访问的应用、游戏或小工具？即使产品本身没有 AI 功能，也可以向 [Rocket Sloth Launch](https://rocketsloth.ai/launch) 免费投稿。这里以虚构的「字段对比卡」为例，演示怎样把一句「高效的 JSON 工具」改成读者能马上试的操作。请勿提交示例。

## 先用中文说清楚第一步

把下面这段话交给装有 `launch-listing-prep` 的编程助手。换成自己的项目时，只提供可以公开的信息。在线助手可能会收到你的输入。

> 请用 launch-listing-prep 帮我写一份投稿草稿。我用 Cursor 做了「字段对比卡」，示例网址是 https://example.org/diff-cards 。开发者粘贴两份 JSON，就能看到哪些字段新增、删除或改了值。先写一句中文说明，再拟一句英文，保持意思一致。不要读取项目文件、打开链接或提交表单。缺少的事实请先问我，不要索取邮箱。

- 中文示例：粘贴两份 JSON，逐项查看哪些字段发生了变化。
- 英文示例：Paste two JSON samples to see what changed in each field.

对照两句，检查英文有没有多写功能。例如，能查看差异，并不表示能自动修复数据。

## 不装技能也能检查

在仓库根目录用 Python 3.9 或更高版本运行以下命令（适用于 macOS 和 Linux 的常用终端）。脚本只用标准库，从标准输入读取一份 UTF-8 JSON，最多 64 KiB。无需登录，也不会联网或投稿。

```sh
python3 skills/launch-listing-prep/scripts/check.py <<'JSON'
{
  "name": "字段对比卡",
  "url": "https://example.org/diff-cards",
  "tagline": "粘贴两份 JSON，逐项查看哪些字段发生了变化。",
  "description": "开发者粘贴两份接口返回的 JSON，就能看到哪些字段是新增的、哪些已被删除，以及哪些字段的值发生了变化。",
  "category": "developer-tools",
  "tools": "Cursor"
}
JSON
```

输出中的 `Offline checks passed` 表示草稿通过本地检查。换成英文后再跑一次，译文的长度可能不同。

- 一句话介绍（`tagline`）要写在一行内，整理空白后至少 4 个字符，最多 80 个 UTF-16 单元。一个「字」占 1 个单元，一个「🚀」占 2 个。79 个「字」再加一个「🚀」会超限。
- 链接需要用 HTTPS。检查脚本会拒绝带查询参数或片段的链接，例如带 `?invite=demo` 的预览地址。请另找可公开访问的链接，别直接删掉参数就假定页面可用。网址路径也可能包含密钥，需自行检查。
- 草稿里不要放姓名、邮箱或真实客户数据。截图也要逐项核对。脚本无法判断网址是否可用，也无法识别所有隐私信息。

## 在 Codex 项目里安装

先查看上面的技能说明和脚本。以下命令会联网下载代码，需要 Node.js 和 npx。建议使用 Node.js 22.20 或更高版本。在目标项目目录中运行：

```sh
DO_NOT_TRACK=1 npx skills@1.13.1 add greenham13/launch-listing-prep --skill launch-listing-prep -a codex
```

## 自己确认并提交

退出登录或打开无痕窗口，按介绍里的步骤操作一次，确认陌生人能看到预期结果。再打开[英文投稿表单](https://rocketsloth.ai/launch/submit)，核对公开信息，自己填写公开署名和接收审核结果的邮箱。投稿后系统会自动审核，只有通过审核的项目才会展示。

本指南由 Rocket Sloth 提供。使用与转载范围见 [LICENSE](LICENSE)。
