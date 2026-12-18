# Agent 自我养成计划（agent-self-growth）

让你的 AI 助手每天自己去社区学新玩法，你只负责拍板。

## 它做什么

- 每天（默认早上 8 点）搜索过去 24 小时中/英/日/韩社区的新 Skills、MCP、提示词、自动化工作流、开源项目
- 按 100 分制打分（需求匹配 30 / 省时 25 / 质量 20 / 频率 15 / 易装 10），80+ 优先推荐，60–79 观察，<60 淘汰
- 每天最多推 5 项，带原始来源链接；你回「应用 / 详解 / 暂缓 / 跳过」
- 获批后助手实际安装、配置、跑真实任务验证，记台账
- 每周日晚复盘：保留常用的、优化难用的、清理吃灰的；第 7/14 天阶段检查

## 安装

Codex：

```bash
git clone https://github.com/hamjim014-droid/agent-self-growth ~/.codex/skills/agent-self-growth
```

Muse / 其他支持 Skill 的助手：把本目录放进其 skills 目录即可。
装完新开会话，用 `$agent-self-growth` 或直接说「开始自我养成计划」触发。

## 一句话启动（发给你的助手）

> 从今天起执行自我养成计划：每天早上 8 点去社区学过去 24 小时的新 Skills/MCP/工作流，
> 打分后最多推 5 项给我，带来源链接；我批准你才安装验证；
> 每周日晚复盘清理。先检查你支不支持联网搜索、Skills 管理和定时任务，缺什么如实告诉我。

## 工具脚本（零依赖，python3 即可）

```bash
python3 scripts/growth_tools.py score --match 26 --save 20 --quality 16 --freq 12 --easy 8
python3 scripts/growth_tools.py log --name "某Skill" --action applied --note "验证通过"
python3 scripts/growth_tools.py review --ledger growth-ledger.json
```

## 目录

- `SKILL.md` 流程与铁律
- `references/scoring.md` 评分细则与降分规则
- `templates/` 每日汇报、每周复盘模板
- `scripts/growth_tools.py` 算分 / 台账 / 复盘清单
- `examples/` 示例候选与汇报

## 说明

灵感来自社区公开讨论的「助手自我养成」想法，本仓为独立实现，未复制任何原文。
MIT 许可，免费拿去用、改、卖，保留版权声明即可。
