# GitHub 发布与 OpenAI 申请准备

本文件用于协助项目所有者真实、完整地发布 RepoReady CN，并在具备资格后填写 Codex for Open Source 申请。不要把方括号中的占位符直接提交。

## GitHub 仓库建议设置

- 仓库名称：`repo-ready-cn`
- 可见性：Public
- 简介：`中英双语、无运行时依赖的开源仓库健康度检查工具。`
- English description: `A bilingual, dependency-free CLI for auditing open-source repository readiness.`
- Topics：`open-source`、`repository-health`、`maintainer-tools`、`python`、`cli`、`chinese`
- 默认分支：`main`
- 许可证：MIT（已经包含）
- Issues：开启
- Discussions：项目获得首批用户后开启
- Private vulnerability reporting：开启

发布后必须把 README 顶部 CI 徽章中的 `OWNER` 替换为真实 GitHub 用户名。

## 建议的首次提交

提交标题：

```text
feat: launch bilingual repository readiness auditor
```

提交说明应提到：

- 11 项透明检查与 100 分制评分
- 中英双语文本输出和 JSON 输出
- 无第三方运行时依赖
- 单元测试、CI 和社区健康文件

## 发布后的真实维护计划

1. 创建 0.1.0 release，并附上 CHANGELOG 内容。
2. 邀请 2–3 位真实开发者在他们自己的公开仓库运行工具并反馈。
3. 把反馈记录为公开 issue；修复问题时使用 pull request。
4. 每个版本保留测试结果、变更日志和 release notes。
5. 只记录真实星标、下载量、使用仓库和贡献者数据。

## Codex for Open Source 表单字段

需要项目所有者提供或创建的信息：

- 姓氏、名字
- 与 ChatGPT 帐户关联的电子邮箱
- 公开的 GitHub 用户名
- 公开仓库 URL
- OpenAI Organization ID

角色可选择 `主要维护者`，前提是项目由本人公开发布并持续负责 issue、PR 和版本维护。

## “为什么这个代码仓库符合要求？”草稿

以下草稿只能在括号中的事实已经真实发生后使用：

```text
RepoReady CN helps Chinese-speaking and international maintainers audit the collaboration readiness of public repositories with transparent, offline checks. It has [真实星标数] stars, [真实月下载/使用数据], and is used by [真实公开仓库或用户数量]. I maintain releases, triage issues, review contributions, and keep its bilingual guidance current.
```

当前项目刚创建，尚无真实采用数据，因此现在提交这段内容不合适。OpenAI 官方说明会审核实际使用、生态重要性和活跃维护证据。

## “你将如何使用 API 额度？”草稿

```text
I would use API credits to help maintain bilingual rule explanations, classify incoming issues, draft test cases for new repository layouts, summarize pull requests for review, and generate release-note drafts. Every code or scoring change would remain human-reviewed, tested, and transparent in the public repository.
```

## “其他需要说明的事项”草稿

```text
The project is designed for privacy and accessibility: audits run locally, repository contents are not uploaded, runtime dependencies are intentionally avoided, and contributor guidance is available in Chinese and English.
```

## 申请前的最低证据清单

- [ ] GitHub 个人资料和仓库均为公开
- [ ] 至少有多个真实用户或公开仓库使用记录
- [ ] 有一段时间的 issue 分类、PR 评审和版本发布记录
- [ ] 星标、下载量和用户数据均有可核验来源
- [ ] OpenAI Organization ID 已创建并核对
- [ ] 申请文字没有夸大、虚构或把自检分数当成采用度

