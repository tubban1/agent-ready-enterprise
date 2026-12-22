# GitHub 基线核查与证据边界

- 状态：WORKING_DRAFT / 2026-12-21
- 父框架：已重新读取原保存的 v0.1，606 行；本次不修改原文。
- 主分支：通过 GitHub 查询当前 main 为 cde619d8c763924cb7eb56ed535ccb6833281c27，与父框架审查版本一致；研究来源固定 fbc2bead5af9c7569016e9359dd08904f772bfbf。父框架先前审查 105 个文件，本轮在相同固定基线上重新核查 25 个关键文件（含 S01–S10、D01/D02、profile、benchmark 及研究文档），GitHub 读取返回 blob SHA。没有 GitHub 写操作。

## 审查到的约束

- S01–S04：软件侧条件性能力，软件/接口/数据重叠，采用组织治理与Agent性能是不同轴。六工程属性为候选，不是六企业领域；无通用加法评分。
- S05–S07：事前范围、授权、独立oracle、实际原生观察、全尝试分母、假设与反例；企业新增研究不得把历史案例当真实确认样本。
- S08–S10：风险承载边界，机制可等效，版本、独立审查及证据归档，不声称ISO符合性。根README为0.20.0 working specification，无认证。
- D01/D02、T00：四层架构及 P0–P8 继续使用原生工程交付，不以企业任务编号代替。
- scope & catalogs：MCP_V55 产品32项、Native32项、offline Adopter23项。track map 实际23个 adopter ID，与 crosswalk 一致。无历史39项转换；source-only 不代表 runtime，正式产品评估需要实际服务的范围和证据契约。
- SOP v2：私密存档、实际运行、审查和发布不能混淆；高风险未知保持HOLD。
- ER-001–005 与参数 registry：11个候选工程机制，企业研究按不同因素另列；共享 evidence 不能跨运行错误归因。failure detection v0.3 21计划/15有效final，12 oracle correct，未支持模型别名保留缺失，合成测试不代表真实企业。
- Developer reference 两个合成域，候选证据不生成正式通过。tool design 对照为自建设计，不是现成平台排行榜。

## 本轮读取来源（固定 commit + 返回 blob SHA）

| 文件 | Git blob SHA（前12位） |
|---|---|
| [README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/README.md) | `28e49a2d5344` |
| [specification/01-foundations/ARE-S03-scope.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S03-scope.md) | `d64d9009fa7c` |
| [specification/02-quality-model/ARE-S04-quality-model.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/02-quality-model/ARE-S04-quality-model.md) | `df88b48fe9d7` |
| [specification/03-assessment/ARE-S05-methodology.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S05-methodology.md) | `fd8999858fe5` |
| [specification/03-assessment/ARE-S07-empirical-validation.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S07-empirical-validation.md) | `80612bc98c5e` |
| [specification/04-engineering/ARE-S08-engineering-guidelines.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/04-engineering/ARE-S08-engineering-guidelines.md) | `0160bc48e1e0` |
| [specification/05-governance/ARE-S10-specification-governance.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/05-governance/ARE-S10-specification-governance.md) | `73c492fde951` |
| [adoption/ARE-D01-strategic-architecture.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D01-strategic-architecture.md) | `a6e720b9cab7` |
| [adoption/ARE-D02-developer-guide.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D02-developer-guide.md) | `33549b96cb81` |
| [data/are-assessment-track-map.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-track-map.v1.json) | `4695d3fc0628` |
| [docs/standards/ARE-ASSESSMENT-SCOPE-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-ASSESSMENT-SCOPE-v1.md) | `871f08c40c55` |
| [docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v2.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v2.md) | `0513a03abc7b` |
| [benchmark/failure-detection/v03/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/v03/README.md) | `6c1041e3fccc` |
| [research/STUDIES.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/STUDIES.md) | `bbfd95c69751` |
| [research/PROTOCOL.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/PROTOCOL.md) | `cb1eec46b8a1` |
| [research/parameters.v0.1.json](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/parameters.v0.1.json) | `4a68ff8c0139` |
| [specification/01-foundations/ARE-S01-whitepaper.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S01-whitepaper.md) | `bcbfa9cd069e` |
| [specification/01-foundations/ARE-S02-foundations.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S02-foundations.md) | `cac0f6bd1f97` |
| [specification/01-foundations/ARE-S06-assumptions-limitations.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S06-assumptions-limitations.md) | `fc4e8ff96b70` |
| [specification/03-assessment/ARE-S09-iso-mapping.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S09-iso-mapping.md) | `21588496200c` |
| [data/are-assessment-criteria-pilot.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-criteria-pilot.v1.json) | `f1809c77bc97` |
| [data/are-native-criteria-pilot.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-native-criteria-pilot.v1.json) | `fb9c1ac99f2a` |
| [mcp/reference/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/mcp/reference/README.md) | `4ffce1211a61` |
| [benchmark/agent-tool-design/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/agent-tool-design/README.md) | `e72c1e259909` |
| [adoption/templates/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/README.md) | `1639eb4a4da5` |

## 核查范围限制
本轮未重新读取父框架全部105个源文件、运行源码测试、评估线上运行服务、重新运行真实benchmark、核验外部工作组报告或做企业管理学系统综述。未开展任何真实客户、员工或企业执行。所有新增候选评估、试验、报价和阶段计划待研究与企业试点独立验证。本文档体系不是正式ARE扩展准则，也没有提交/合并PR。

