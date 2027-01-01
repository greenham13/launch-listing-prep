# Launch listing prep

[简体中文 · 中英文示例与本地检查](README.zh-CN.md)

Turn a public app description into a short, checkable listing with your coding assistant. This [Agent Skill](https://agentskills.io/specification) is published on behalf of Rocket Sloth for builders using [Rocket Sloth Launch](https://rocketsloth.ai/launch).

A useful listing shows someone what they can try. For example, “JSON tools for developers” leaves the first step unclear. “Turn two JSON samples into a field-by-field change list” gives readers a test they can run.

## Try it with an assistant

Read the [skill](skills/launch-listing-prep/SKILL.md) and [checker](skills/launch-listing-prep/scripts/check.py) first. You can follow the steps by hand. To preview the skill with the [Skills CLI](https://github.com/vercel-labs/skills), use Node.js 22.20 or newer. The first command lists skills. The second starts a project install for Codex. Both commands fetch code from the network.

```sh
DO_NOT_TRACK=1 npx skills@1.13.1 add greenham13/launch-listing-prep --list
DO_NOT_TRACK=1 npx skills@1.13.1 add greenham13/launch-listing-prep --skill launch-listing-prep -a codex
```

For your own project, try this prompt with public details:

> I want to submit my vibe-coded app to Rocket Sloth Launch. Use launch-listing-prep to draft the listing. Ask for the public URL, the audience and one thing a visitor can try. Leave my contact details out.

Example prompt for a fictional app:

> Use launch-listing-prep. I built Diff Cards in Cursor. API maintainers paste two JSON responses and see which fields were added, removed or changed. They can copy the list into release notes. Use https://example.org/diff-cards for this exercise. Draft only.

## Check a draft without an assistant

From a checkout of this repository, run the following example in a POSIX shell with Python 3.9 or newer. The checker uses the standard library, reads one UTF-8 JSON object (up to 64 KiB) from standard input and makes no network requests.

```sh
python3 skills/launch-listing-prep/scripts/check.py <<'JSON'
{
  "name": "Diff Cards",
  "url": "https://example.org/diff-cards",
  "tagline": "Turn two JSON samples into a field-by-field change list",
  "description": "API maintainers paste two JSON responses to see added, removed and changed fields. Copy the change list into a release note.",
  "category": "developer-tools",
  "tools": "Cursor"
}
JSON
```

Use public information only. Keep contact details, private links and sensitive examples out of the draft. A hosted assistant may receive your prompt. The checker accepts the five required public fields shown above and an optional `tools` string. It rejects unknown fields and duplicate keys. Exit code 0 means the local checks passed. Exit code 1 means the draft needs attention.

These checks are conservative. Use an ASCII host (Punycode for internationalized names), a clean HTTPS path and no query or fragment. For apps that require a query or hash route, verify the correct public URL yourself on the form. No offline check proves reachability or detects every secret.

## Submit your own app

Open the real URL in a signed-out browser and try the action in your tagline. If it works, copy your public fields into the [free submission form](https://rocketsloth.ai/launch/submit). Enter your maker name and review email there. Check screenshots for private details. The builder submits for automated review. Only approved apps appear in the directory.

You may copy, use and adapt this skill and its checker for your projects. Skill directories may display and distribute them with this notice and a [source link](https://github.com/greenham13/launch-listing-prep).

We submitted this skill to [Claude Code Marketplaces](https://www.claudemarketplace.net/skills/launch-listing-prep) in exchange for this link. The page may be unavailable during review.

## Run the tests

```sh
python3 -m unittest discover -s tests -v
```
