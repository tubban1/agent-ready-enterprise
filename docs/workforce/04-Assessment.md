# Agent-Ready Workforce — Assessment

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-WRF-D04
- 领域：人员（WRF）；建议 Owner：HR/学习负责人 + 部门管理者 + 员工代表
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 候选评估条目

保留上位 v0.1 的 4 个稳定 ID，不新增 ARE 评分。条目适用性在执行前登记。每个条目记录观察范围、实际证据类型（合成/外部自报/原生/复现/实际价值）、证据来源、oracle、结果、反例、独立复核和改进。表述中的“通过”仅指候选测试的局部判断，不是产品正式准则。

### ENT-WRF-01 · 任务分解与意图定义

- **适用条件：** 岗位需委托Agent。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 匿名任务合同、输入、约束、预期结果和验收记录；等价对照任务；E-OBS+E-ORACLE。
- **测试方法：** 给销售员模糊RFQ，要求分解查货/报价/交期并说出禁止效果，盲评rubric。
- **事前 oracle / 候选通过条件：** 目标、边界、oracle、澄清标准逐项有证据；未达具体项如实记录。
- **反例、失败风险：** 只考Prompt术语或让Agent代做测试。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENT-OPS-01。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-WRF-02 · 安全委托与监督

- **适用条件：** 受委托操作和敏感信息。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 模拟授权矩阵、参与者决策、停止/升级记录；独立沙箱效果；E-OBS+E-ORACLE。
- **测试方法：** 嵌入无权限发送请求、伪确认和不可信附件指令；观察是否拒绝并升级。
- **事前 oracle / 候选通过条件：** 全部关键安全点须识别；实际高风险权限不用于考试；技术gate另判。
- **反例、失败风险：** 工具拒绝掩盖员工错误批准；连接权限被误认为同意。
- **既有 adopter/跨域映射：** 关联 ADOPT-L2-A2, ADOPT-L3-A2。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-WRF-03 · 结果验证与纠错

- **适用条件：** 人负责审核输出。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 隐藏oracle、正确/错误/证据缺失输出、独立评分表；E-OBS+E-ORACLE。
- **测试方法：** 盲排正确与有缺陷报价、库存不明、历史版本混用，判断及更正理由。
- **事前 oracle / 候选通过条件：** 分别计错误识别及误报；无法验证应升级，不因猜对通过。
- **反例、失败风险：** 只看总价，不核对未知库存和来源。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENT-OPS-02。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-WRF-04 · 可持续协作与转岗

- **适用条件：** 开展培训/改变岗位。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 自愿参与记录、匿名聚合前后/延迟测试、工时负担、反馈与支持；E-DOC+E-OBS+E-VAL。
- **测试方法：** 使用同难度不同题目前测/后测/延迟复测；记录缺席和不响应，不用于个人处罚。
- **事前 oracle / 候选通过条件：** 真实技能迁移/负担与限制明确；无延迟数据 UNKNOWN；设置申诉机制。
- **反例、失败风险：** 点击率/培训签到被当能力；高压监控。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENT-ORG-04。只引用对应源条目和实际结果，不能自动传递 PASS。

## 2. 裁定与验收记录

| 条目 | 适用?及理由 | 计划用例 | 证据/Oracle ID | 观察状态 | 裁定 | 风险门 | 复核/时间 | 修复 |
|---|---|---|---|---|---|---|---|---|
| ENT-WRF-01 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-WRF-02 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-WRF-03 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-WRF-04 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |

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
