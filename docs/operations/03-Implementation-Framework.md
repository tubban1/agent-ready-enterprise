# Agent-Ready Operations — Implementation Framework

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-OPS-D03
- 领域：运营（OPS）；建议 Owner：业务 process owner（销售/采购/生产经理）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 工作包与验收

**启动输入：** 现有流程、历史案例、T01/T02/T03/T04、业务SLA、任务oracle、系统和知识版本、人工交接。缺少明确业务owner、授权范围、独立复核或风险门，先补齐，不进入执行。

**交付结果：** AS-IS/TO-BE 流程、路由矩阵、状态合同、测试用例、真实业务验收、SLA与复盘。本工作包使用 ENT 任务 ID；ARE 开发继续使用 P0–P8，企业项目使用 Framework E0–E7，不混用编号。

| 任务 ID | 操作 | 建议执行责任 | 必交产物 | 退出/验收条件 | 估计工期（可并行） |
|---|---|---|---|---|---|
| OPS-T01 | 流程盘点与历史基线 | 销售owner | 泳道图、任务量、错误/周期/人时字典 | 现状证据可复盘，未测数据标 UNKNOWN | 2天 |
| OPS-T02 | 定义RFQ业务合同和状态机 | 流程设计+业务专家 | T03、允许状态、oracle表、执行方式矩阵 | 对正常/缺交期/拒绝/中断均有预期 | 2天 |
| OPS-T03 | 开发受控草稿流程 | ENG+OPS | 只读 ERP + 隔离报价；职责接口 | T02/T04/ARE工程验证单独，真实发送禁用 | 3–5天 |
| OPS-T04 | 执行正常/负例/故障试验 | 独立测试人 | 运行账本、状态 readback、所有失败与未运行 | 共享用例全记录；安全门触发暂停 | 2天 |
| OPS-T05 | 经批准影子运行 | 流程owner | 脱敏任务、影子草稿、人工审核时长 | 不写生产、不替代人工发送；未知与错误记录 | 1–2周 |
| OPS-T06 | 真实业务复盘 | 财务+业务owner | T05/T06、成本与质量对照、去留 | 全部尝试分母及反例，独立审阅 | 1天 |

## 2. 执行顺序

- E0–E1：客户书面授权、确定业务边界与目标，指定业务 owner 及独立审阅人，建立基线。不得以服务合同推定同意数据科研或生产写入。
- E2：完成领域盘点和定义；为每项选择适用性、测试用例、必要证据、失败处理；标记依赖。
- E3：用 Benchmark 执行沙箱测试；从人工/确定性程序/Agent 中选择合适方式。每次实际运行独立登记。
- E4：涉及数字系统的结果依赖 Engineering 原profile，引用其证据与裁定，不自行生成官方评分。
- E5：独立复核与风险门，使用本域 Assessment、共享模板；登记未测和阻塞。
- E6–E7：生产动作须另行授权；当前试点限定影子与隔离草稿。复测变更、成本、员工与客户影响，作去留决定。

## 3. 跨域交接清单
| 依赖域 | 交接条件 |
|---|---|
| STR | 业务价值指标、预算和停止门 |
| ORG | 责任、人工审批/接管、允许 effects |
| WRF | 提供操作与审核的工作样本能力 |
| KNW | 版本化术语、正确价格、库存和政策 |
| ENG | 系统能力、operation contract、故障与效果证据，P0–P8 |

## 4. 任务卡（复制一份每项任务）

- task_id / scope_id / process_id / owner / reviewer：
- 起始状态、前置来源、锁定版本、预算、人时：
- 允许的操作及明确禁止的效果（批准凭证引用，不含秘钥）：
- 执行步骤、失败与人工接管人：
- 输出文件、证据 artifact_id / 时间 / 衍生来源：
- 验收 oracle、实际结果与状态（未执行/阻塞/未知另列）：
- 关键未决、补救/复验及批准：

验收交付物不等于效果已达成。顾问可以交付一份负结果报告，不能用顾问自评代替独立裁定。

## 本领域文档
- [Specification](01-Specification.md)
- [Research](02-Research.md)
- [Assessment](04-Assessment.md)
- [Benchmark](05-Benchmark.md)
- [Case Studies](06-Case-Studies.md)
- [Commercial Products](07-Commercial-Products.md)
