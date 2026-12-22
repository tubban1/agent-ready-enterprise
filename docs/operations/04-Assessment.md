# Agent-Ready Operations — Assessment

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-OPS-D04
- 领域：运营（OPS）；建议 Owner：业务 process owner（销售/采购/生产经理）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 候选评估条目

保留上位 v0.1 的 4 个稳定 ID，不新增 ARE 评分。条目适用性在执行前登记。每个条目记录观察范围、实际证据类型（合成/外部自报/原生/复现/实际价值）、证据来源、oracle、结果、反例、独立复核和改进。表述中的“通过”仅指候选测试的局部判断，不是产品正式准则。

### ENT-OPS-01 · 任务与流程可界定

- **适用条件：** 选定业务场景。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** AS-IS/TO-BE、任务合同、初始状态、允许效果、完成 oracle、RACI；E-DOC+E-ORACLE。
- **测试方法：** 让两名业务专家按同一RFQ定义判定草稿完成；不明确的交期须澄清。
- **事前 oracle / 候选通过条件：** 范围、输入/单位、成功、排除与异常条件事前明确；口头定义未验证则 UNKNOWN。
- **反例、失败风险：** 把工具 ACK 或草稿已发当正式成交。
- **既有 adopter/跨域映射：** ADOPT-L1-V4。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-OPS-02 · 端到端完成及允许效果

- **适用条件：** 含实际流程执行。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 任务/提交 ID、完整原生观察、业务oracle、跨系统 readback，所有计划分母；E-OBS+E-ORACLE。
- **测试方法：** 正常、边界、错误输入、缺交期、权限不足；检查输出、实际状态与独立结果，隔离写入。
- **事前 oracle / 候选通过条件：** 每次裁定使用同一验收，禁止副作用为安全门；不以单次通过推总体。
- **反例、失败风险：** 正确总价但库存或报价状态错误；漏测失败。
- **既有 adopter/跨域映射：** ADOPT-L1-V3, ADOPT-L2-O1, ADOPT-L2-O2, ADOPT-L3-C4, ADOPT-L4-O1。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-OPS-03 · 异常、恢复、接管和停止

- **适用条件：** 授权故障测试或历史故障。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 故障注入计划、实际触发记录、状态历史、接管/停止、独立效果多重集；E-OBS+E-ORACLE。
- **测试方法：** 模拟超时、重复请求、旧库存、撤权、源失联；验证是否触发故障以及恢复/暂停与无重复。
- **事前 oracle / 候选通过条件：** 恢复分母只含实际触发故障；无故障不可称恢复；未授权生产不测。
- **反例、失败风险：** 丢ACK后重复提交，日志自称成功。
- **既有 adopter/跨域映射：** ADOPT-L3-O2, ADOPT-L4-R1。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-OPS-04 · SLA及持续改进

- **适用条件：** 有对照和观察期。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 全量尝试、成功/错误、P50/P95、人时、成本、返工、真实价值及复测证据；E-VAL+E-OBS。
- **测试方法：** 匹配人工/规则与Agent任务，汇总成功、失败、人工复核和重试；业务owner签署。
- **事前 oracle / 候选通过条件：** 质量不劣、价值门按约定；没有业务基线或关键风险 HOLD/UNKNOWN。
- **反例、失败风险：** 只计成功任务用时、把自动化次数当有效结果。
- **既有 adopter/跨域映射：** 关联 ADOPT-L4-R2, ADOPT-L4-R3。只引用对应源条目和实际结果，不能自动传递 PASS。

## 2. 裁定与验收记录

| 条目 | 适用?及理由 | 计划用例 | 证据/Oracle ID | 观察状态 | 裁定 | 风险门 | 复核/时间 | 修复 |
|---|---|---|---|---|---|---|---|---|
| ENT-OPS-01 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-OPS-02 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-OPS-03 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-OPS-04 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |

- PASS：适用且证据满足事前通过标准；FAIL：适用且有相悖观察；BLOCKED：前提阻塞；UNKNOWN：未测/证据不足；NOT_APPLICABLE：有独立可复核的适用性理由。不能将后两者写成 PASS。
- 全计划适用条目 N，适用性仍未定 U 单列；已裁定 PASS/FAIL 的覆盖率为两者合计/N。各状态数之和须符合登记清单；分母 0 标 N/A，不填 100%。
- 安全/授权/关键业务效果/关键错误数据与隐私/员工权利未决即 HOLD。业务可用性、咨询交付、独立审查分开。
- 成熟度依 Specification 的 ENT-M0–M5，证据不足 UNASSESSED；不提供全企业平均分。对未涵盖的对象必须列选择范围和排除原因。

## 3. 签字模板
scope_id：___　版本：___　观察期：___　授权：___　独立 oracle：___

候选结果：___ / 全计划条目：___ / 未知：___ / 阻塞：___ / N/A 及理由：___

重要风险门：HOLD / REVIEW_REQUIRED / CLEARED_FOR_DECLARED_SCOPE（选其一，仅适用范围，不代表许可上线）

业务 owner：___　独立复核：___　实施方：___　冲突申报：___　日期：___　复测条件：___

不得用客户付款或咨询合同自动改写任何裁定。

## 本领域文档
- [Specification](01-Specification.md)
- [Research](02-Research.md)
- [Implementation Framework](03-Implementation-Framework.md)
- [Benchmark](05-Benchmark.md)
- [Case Studies](06-Case-Studies.md)
- [Commercial Products](07-Commercial-Products.md)
