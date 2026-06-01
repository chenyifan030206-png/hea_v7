# External Skill Audit README

## Task purpose
审计两个指定 GitHub repositories，并在安全、有用的前提下将可控组件本地安装到 `manuscript/skills/external/`。

## Repositories
- `https://github.com/amine123max/PaperCitationFormat`
- `https://github.com/amine123max/JournalManuscript`

## Acquisition note
当前 PowerShell 环境中 `git` 不可用，因此未能执行真正的 `git clone`。GitHub API 又因未认证 rate limit 无法返回 metadata。随后通过 GitHub main-branch archive 下载并 staging：
- `PaperCitationFormat.zip`
- `JournalManuscript.zip`

因此本轮状态是：exact repository archive staged successfully, not git-cloned。

## Installation decision
- PaperCitationFormat: partial install。
- JournalManuscript: partial install。

## Key boundary
安装内容只用于 controlled citation audit、opt-in source discovery evidence log、manuscript checklist 和 claim-boundary review。不得自动修改 BibTeX、LaTeX、正文、候选、模型或数据 artifacts。

## No dependency installation
未安装 Python/Conda/system packages。
