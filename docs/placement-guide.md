# Where to put your contract · 契约放哪里

After step 4 you have approved rules. They only work where your assistant
actually reads standing instructions. This guide shows, per platform, which
file or field, which position inside it, and how to find it.

第 4 步批准的规则，只有放进助手真正会读的常驻指令位置才生效。下面按平台
说明放哪个文件或字段、放在什么位置、怎么找到它。

General rules for every platform:

- Put the contract in its own clearly titled section, for example
  `## Collaboration contract (CoCalibrate, review 2027-01-30)`.
- Keep one canonical copy. Other places should point to it, not fork it.
- Personal rules that should not be shared with a team go in the personal /
  global location, not in a committed repository file.

通用原则：契约单独成节并带复查日期；只保留一份正本，其他位置引用它；
不想与团队共享的个人规则放个人级位置，不要提交进仓库。

## Muse (Meta AI personal agent)

Muse keeps standing context in files in its home directory. You do not need
to find them yourself: the simplest placement is to tell Muse in chat.

- **Easiest:** paste the approved contract into the main chat and say
  "Save this as my collaboration contract and apply it in all chats."
  Muse writes it into its long-term memory (`~/MEMORY.md`) or a topic file
  under `~/memory/topics/`, and reports what was saved and where.
- **Where it lands:** durable preferences and working rules live in
  `~/MEMORY.md`; longer rule sets are kept as a topic file, for example
  `~/memory/topics/co-calibrate.md`, with a one-line pointer in
  `~/MEMORY.md` so future chats find it.
- **Position:** its own section with the review date in the heading. Do not
  bury it inside unrelated notes.
- **How to verify:** ask "Show me my collaboration contract and where it is
  saved." Muse should read it back from the file, not from chat history.
- **Scheduled review:** ask Muse to create a weekly scheduled task with the
  review prompt from `docs/scheduling.md`. It proposes; you approve; only
  then does it save.

中文：最简单是把批准的契约贴进主聊，让 Muse 保存为全聊天通用规则。
它会写入长期记忆 `~/MEMORY.md`，较长的规则集放 `~/memory/topics/` 下的
主题文件并在 MEMORY 里留指针。验证方法是让它读回契约并报出保存位置。
周复查让它建定时任务，只提案、你批准后才保存。

## ChatGPT

ChatGPT has no instruction file; the standing slot is Custom instructions.

- **Web / desktop:** profile icon → **Settings → Personalization →
  Custom instructions**, turn on **Enable customization**, paste into the
  **ChatGPT instructions** field, Save.
- **iPhone / Android:** **Settings → Customize ChatGPT** (some versions label
  it Personalization), turn on **Enable customization**, paste, Save.
- **Character limits:** about 1,500 characters on Free/Go, about 5,000 on
  paid plans (checked December 2026; verify in your account). Keep only the
  active rules here, one or two lines each: trigger → compensation → ask
  threshold. Keep the full contract, evidence counts, and review dates in a
  note or file you control.
- **Position:** put the contract first in the field, before style preferences,
  so truncation never cuts it. Start with a header line and review date.
- **Projects:** a Project has its own instructions (project menu → Project
  settings) which override the global field inside that project. Put
  project-specific rules there, global habits in Custom instructions.
- **Memory is different:** Memory is what ChatGPT inferred from chats
  (Settings → Personalization → Memory). Rules you approved belong in Custom
  instructions, where you can see and edit them verbatim.
- **Verify:** start a new chat and trigger one rule, for example say
  "something feels off" about a draft and check it preserves approved parts.

中文：网页/桌面走 设置 → 个性化 → 自定义指令，开启后粘贴保存；
手机走 设置 → 定制 ChatGPT。免费版约 1500 字符、付费版约 5000 字符，
只放生效规则的精简版，完整契约自己留档。契约放字段最前面。
项目内规则放 Project 设置，会覆盖全局。验证方法是开新聊天触发一条规则看反应。

## Claude (claude.ai and Claude Code)

- **claude.ai Projects:** open the project → project instructions field.
  Paste the contract there for work inside that project. For all chats, use
  Settings → Profile / personal preferences if your plan shows it, keeping
  the same compact format as ChatGPT above.
- **Claude Code, personal (all projects):** `~/.claude/CLAUDE.md` in your
  home directory. Create it if missing: `mkdir -p ~/.claude` then edit the
  file. Add the contract as its own section near the top.
- **Claude Code, one project:** `CLAUDE.md` in the repository root, or
  `CLAUDE.local.md` for personal rules you do not commit (gitignore it).
- **Find it:** run `ls ~/.claude/` for the personal file; in a repo,
  `ls CLAUDE.md CLAUDE.local.md`. Inside Claude Code, `/memory` shows which
  instruction files are loaded.
- If the project already has `AGENTS.md`, a `CLAUDE.md` containing only
  `@AGENTS.md` imports it, so the contract can live in one place.

中文：claude.ai 放项目指令；Claude Code 个人级放 `~/.claude/CLAUDE.md`，
项目级放仓库根目录 `CLAUDE.md`，个人不提交的放 `CLAUDE.local.md`。
用 `/memory` 查看实际加载了哪些文件。

## Codex (OpenAI)

- **Personal:** `~/.codex/AGENTS.md` (or `$CODEX_HOME/AGENTS.md`).
- **Project:** `AGENTS.md` in the repository root; nested `AGENTS.md` files
  in subdirectories apply to those subtrees, closer file wins.
- **Position:** own section near the top. Codex reads the chain from repo
  root to current directory with a combined size cap (32 KiB default), so
  keep the contract compact.
- **Find it:** `ls ~/.codex/AGENTS.md` and `ls AGENTS.md` in the repo root.
  If missing, create the file; no registration step is needed.

中文：个人级 `~/.codex/AGENTS.md`，项目级仓库根目录 `AGENTS.md`，
子目录可再放一份只管该子树。注意总长度上限，契约写精简。

## Cursor

- **Project rules:** `.cursor/rules/co-calibrate.mdc` in the repository,
  with frontmatter so it always applies:

  ```mdc
  ---
  description: Collaboration contract
  alwaysApply: true
  ---
  (contract rules here)
  ```

- **Personal:** Cursor Settings → Rules → User Rules, paste the compact
  contract. This follows you across projects on that machine.
- Cursor also reads a root `AGENTS.md`; if your team already uses one, put
  shared rules there and keep personal rules in User Rules.
- **Find it:** `ls .cursor/rules/` in the repo. The legacy single file
  `.cursorrules` in the root still works in older versions but is deprecated.

中文：项目级 `.cursor/rules/*.mdc` 并设 `alwaysApply: true`；
个人级在 Cursor 设置的 User Rules。旧版 `.cursorrules` 已弃用。

## GitHub Copilot

- **Project:** `.github/muse-instructions.md` in the repository. Create
  the `.github` folder if missing. Contract as its own section.
- **Scoped rules:** `.github/instructions/*.instructions.md` with an
  `applyTo` glob in frontmatter, only if a rule should apply to some paths.
- **Personal:** on github.com, your Copilot settings hold personal
  instructions; in VS Code, user-level instruction files live under your
  user profile. Personal habits belong there, not in a shared repo file.
- Copilot also reads a root `AGENTS.md` in recent versions; one canonical
  copy is enough.

中文：项目级 `.github/muse-instructions.md`；按路径生效的规则放
`.github/instructions/` 并写 `applyTo`；个人习惯放个人设置，不要提交进共享仓库。

## Gemini CLI

- **Personal:** `~/.gemini/GEMINI.md`. **Project:** `GEMINI.md` in the repo
  root; subdirectory files load as the agent works there.
- To make Gemini CLI read `AGENTS.md` instead, add it to `context.fileName`
  in `~/.gemini/settings.json`, for example `["AGENTS.md", "GEMINI.md"]`.
- **Verify:** `/memory show` inside Gemini CLI lists loaded context.

中文：个人级 `~/.gemini/GEMINI.md`，项目级根目录 `GEMINI.md`；
想读 `AGENTS.md` 就在 settings.json 的 `context.fileName` 里加上。
用 `/memory show` 验证加载结果。

## Other coding agents

Most current coding agents read a root `AGENTS.md`. If yours does, that is
the one place to maintain. Tool-specific files (`.windsurf/rules/`,
`.clinerules/`, `.kiro/steering/`, `.devin/rules/`) follow the same pattern:
a rules folder in the repo, one Markdown file per rule set, contract as its
own titled section. When unsure, check the tool's docs for "rules" or
"instructions", then verify by triggering one rule in a fresh session.

中文：多数代码助手都读根目录 `AGENTS.md`，维护这一份即可。
其他工具的规则目录同理。放好后用新会话触发一条规则验证是否生效。

## No standing-instruction slot?

Some assistants have neither memory nor custom instructions. Keep the
contract in a note you control and paste the compact version at the start of
each new conversation, before your first real request. It is less elegant
and it works.

中文：没有常驻指令位置的助手，把契约精简版存在自己手里，
每次新对话开头先贴，再发正式需求。

## After placement

1. Trigger one rule in a fresh chat or session and confirm the behavior.
2. Note the review date where you will see it, or schedule the weekly review
   from `docs/scheduling.md`.
3. When a rule changes, edit the canonical copy first, then re-paste the
   compact version wherever a character limit forced a summary.

Menu names and limits change; this guide was checked in December 2026.
If your screen differs, search the platform's help center for
"custom instructions" or "rules" and apply the same placement logic.
