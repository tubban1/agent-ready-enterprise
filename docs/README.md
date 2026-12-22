# Agent-Ready Enterprise · 五领域研究与实施文档体系 v0.1

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

## 目的和使用导航

本包为 Agent-Ready Enterprise Framework v0.1 的独立实施扩展，保留 STR/ORG/OPS/WRF/KNW/ENG、ENT-xx-01–04、M0–M5 及 E0–E7。不是正式标准。前一轮口头介绍曾建议 E0–E4 等级；为避免与本文 E0–E7 企业流程冲突，本包沿用已保存 Markdown 中 ENT-M0–M5，不采纳另一个等级。

父框架：[Agent-Ready-Enterprise-Framework-v0.1.md（原草案副本）](Framework-v0.1.md)。未改变该文件、GitHub 仓库、正式 ARE 准则、线上服务或历史 evidence。

| 领域 | Specification | Research | Implementation | Assessment | Benchmark | Case Studies | Commercial |
|---|---|---|---|---|---|---|---|
| Strategy / 战略 | [Specification](strategy/01-Specification.md) | [Research](strategy/02-Research.md) | [Implementation Framework](strategy/03-Implementation-Framework.md) | [Assessment](strategy/04-Assessment.md) | [Benchmark](strategy/05-Benchmark.md) | [Case Studies](strategy/06-Case-Studies.md) | [Commercial Products](strategy/07-Commercial-Products.md) |
| Organization / 组织 | [Specification](organization/01-Specification.md) | [Research](organization/02-Research.md) | [Implementation Framework](organization/03-Implementation-Framework.md) | [Assessment](organization/04-Assessment.md) | [Benchmark](organization/05-Benchmark.md) | [Case Studies](organization/06-Case-Studies.md) | [Commercial Products](organization/07-Commercial-Products.md) |
| Operations / 运营 | [Specification](operations/01-Specification.md) | [Research](operations/02-Research.md) | [Implementation Framework](operations/03-Implementation-Framework.md) | [Assessment](operations/04-Assessment.md) | [Benchmark](operations/05-Benchmark.md) | [Case Studies](operations/06-Case-Studies.md) | [Commercial Products](operations/07-Commercial-Products.md) |
| Workforce / 人员 | [Specification](workforce/01-Specification.md) | [Research](workforce/02-Research.md) | [Implementation Framework](workforce/03-Implementation-Framework.md) | [Assessment](workforce/04-Assessment.md) | [Benchmark](workforce/05-Benchmark.md) | [Case Studies](workforce/06-Case-Studies.md) | [Commercial Products](workforce/07-Commercial-Products.md) |
| Knowledge / 知识 | [Specification](knowledge/01-Specification.md) | [Research](knowledge/02-Research.md) | [Implementation Framework](knowledge/03-Implementation-Framework.md) | [Assessment](knowledge/04-Assessment.md) | [Benchmark](knowledge/05-Benchmark.md) | [Case Studies](knowledge/06-Case-Studies.md) | [Commercial Products](knowledge/07-Commercial-Products.md) |

**Engineering：** [现有 ARE 引用、适用范围、工程证据接口](engineering/README.md)。不创建新的工程 Specification/Assessment/Benchmark。

## 使用顺序

1. [领域边界和依赖、ID 及既有条目关联](shared/01-Architecture-and-Crosswalk.md)
2. [共享证据契约和治理](shared/02-Evidence-and-Governance.md)
3. [统一制造企业合成数据、oracle 与生产禁止项](shared/03-Manufacturing-Fixture.md)
4. [研究预注册、任务卡、证据表、验收模板](shared/04-Study-and-Acceptance-Templates.md)
5. 在各域 Specification → Implementation → Assessment 执行交付；Research 和 Benchmark 独立进行验证；Case Studies 是案例示范而非业绩。
6. [90 天集成试点与商业路线图](shared/05-Integrated-Pilot-and-Roadmap.md)
7. [本轮 GitHub 来源审查](shared/06-Source-Review.md)

本包实际文件由清单核对：五域 35 份、Engineering 1 份、shared 6 份、README 1 份，共 43 份 Markdown（另有文件清单与校验文件，不计入文档）。20 个既有 Enterprise 候选能力、30 个实施任务、10 个研究提案、30 个领域基准用例，另有8个共享RFQ案例。所有用例未跑真实 Agent/企业，仅提供期望结果和运行方法。

## 科研、商务、安全

以普通软件/管理方法为对照。独立评估与实施分离；商业交付、科研、技术裁定、上线授权四轴分开。任何猜测、未测和阻塞不得作为通过。不将付费客户当科研验证，不把咨询评估当认证。受保护行动未经批准禁止测试。
