# Agent-Ready Engineering — 只读引用与集成契约

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

## 权威来源

本域不重复建设。固定 [ARE 主分支](https://github.com/tubban1/agent-ready-engineering/tree/cde619d8c763924cb7eb56ed535ccb6833281c27)，实际评估应从现行服务获取最新 scope、criteria、evidence contract。ARE 的软件、接口、数据视角独立于企业治理和模型性能；工程研究属性不是企业六领域。

| 层 | GitHub 固定文档 | 使用 |
|---|---|---|
| Specification | [S01](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S01-whitepaper.md), [S03](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S03-scope.md), [S04](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/02-quality-model/ARE-S04-quality-model.md), [S08](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/04-engineering/ARE-S08-engineering-guidelines.md) | 条件性属性、任务范围、G01–G08 |
| Research | [S07](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S07-empirical-validation.md), [研究计划](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/STUDIES.md), [参数](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/parameters.v0.1.json) | ER-001–005 保持独立 |
| Developer Framework | [D01](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D01-strategic-architecture.md), [D02](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D02-developer-guide.md) | P0–P8，价值/操作合同/授权/评估/价值复盘 |
| Assessment | [scope](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-ASSESSMENT-SCOPE-v1.md), [criteria](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-criteria-pilot.v1.json), [native](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-native-criteria-pilot.v1.json), [track map](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-track-map.v1.json) | MCP_V55 32、Native 32、offline adopter 23 分别保留原语义 |
| Benchmark | [tool design](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/agent-tool-design/README.md), [failure detection v0.3](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/v03/README.md) | 仅原有证据，不能拿合成结果当企业测试 |
| Case / products | [developer reference](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/mcp/reference/README.md), [governance](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/05-governance/ARE-S10-specification-governance.md) | 真实案例和独立工程服务应遵守原范围、版本和审查 |

## 与 Enterprise 的合同

| 引用 ID | 提交 Enterprise 的材料 | 原权威 |
|---|---|---|
| ENT-ENG-01 | target、revision、接口、操作、依赖、实际范围；profile 选择 | S03, G01, T02 |
| ENT-ENG-02 | 语义、真正原生操作、数据正确性、oracle | G02/G03、T03 |
| ENT-ENG-03 | 权限、故障、实际效果的独立验证及 HOLD | G04–G06、T04/T05、V5.5 |
| ENT-ENG-04 | 资源、版本、回归/组合与实际测量 | G07/G08，P7/P8 |

企业只保存引用：scope_id、profile_id/version、report_id、target/agent/task/version、适用范围及状态、原始 artifact_id/hash、reviewer/authorization、限制。若未正式提交仅 CANDIDATE_EVIDENCE/UNKNOWN，不冒充评估。不能把产品 pilot 结果换算为企业阶段；不能用企业制度证据覆盖数字系统的实际运行测试。

## 制造业交接

在共享RFQ fixture，ERP查询/价格计算/隔离草稿由工程方按 D02；软件仅执行已批准的读取与隔离草稿，禁止真实发件、联系客户、下单、支付、修改生产/MES。技术 gate 验证独立身份、scope、撤权、重复防护、失败状态与 readback。组织审批记录来自 ORG；正确报价应用来自 OPS；规则来源由 KNW；人员复核来自 WRF。无正式运行、无ARE评估报告：所有工程结论 UNKNOWN。

不使用企业模板直接调用 ARE 正式提交 API；使用其服务实际返回的范围、授权、单次私密提交及发布审查。任何 GitHub 或生产变更另行审批。
