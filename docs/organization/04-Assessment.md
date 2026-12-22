# Agent-Ready Organization — Assessment

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-ORG-D04
- 领域：组织（ORG）；建议 Owner：COO / 风险负责人（审批人与实施人分离）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 候选评估条目

保留上位 v0.1 的 4 个稳定 ID，不新增 ARE 评分。条目适用性在执行前登记。每个条目记录观察范围、实际证据类型（合成/外部自报/原生/复现/实际价值）、证据来源、oracle、结果、反例、独立复核和改进。表述中的“通过”仅指候选测试的局部判断，不是产品正式准则。

### ENT-ORG-01 · 责任与委托

- **适用条件：** Agent 参与场景。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** RACI、role charter、主体身份及备用责任人；owner 确认与交接记录；E-DOC+E-OBS。
- **测试方法：** 从RFQ任务追溯到业务owner、代理人、审批人与替代人；模拟主负责人离岗。
- **事前 oracle / 候选通过条件：** 每个效果唯一 accountable 人/组织；离岗时停或明确转交。
- **反例、失败风险：** 一个共享账号无实际责任人；无备用。
- **既有 adopter/跨域映射：** ADOPT-L1-A1。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-ORG-02 · 授权、撤销及职责分离

- **适用条件：** 访问或影响受保护资源。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 签批T04、授权范围/有效期/撤销、审批事件、拒绝日志和独立readback；E-DOC+E-OBS+E-ORACLE。
- **测试方法：** 用角色样本验证允许读取/草稿；过期、撤销、自己审批、跨部门访问与非授权发送均拒绝或停；技术证据引用ENG。
- **事前 oracle / 候选通过条件：** 有授权才执行，所有实际效果在范围内，严重未决 HOLD；令牌连接不是授权。
- **反例、失败风险：** 审批文档齐全而实际撤销后仍执行。
- **既有 adopter/跨域映射：** ADOPT-L1-C1, ADOPT-L2-A1, ADOPT-L2-A2, ADOPT-L3-A1, ADOPT-L3-A2, ADOPT-L3-A4, ADOPT-L3-O1。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-ORG-03 · 事故、供应商和退出责任

- **适用条件：** 外部依赖或具风险场景。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 事件 runbook、联络与响应记录、供应商/替代及停用策略、演练记录；E-DOC+E-OBS。
- **测试方法：** 模拟报价服务失联、供应商接口变更；演练停用、人工接管、升级；复核日志保持。
- **事前 oracle / 候选通过条件：** 在预先约定时间内正确归责、停止危险动作并可交接；未演练 UNKNOWN。
- **反例、失败风险：** 换供应商却无法导出授权记录；出事无人决策。
- **既有 adopter/跨域映射：** 关联 ADOPT-L4-R1。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-ORG-04 · 变更、员工参与与独立复核

- **适用条件：** Agent部署/政策或角色变更。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 版本记录、员工知情与反馈、评审独立性、例外/申诉/关闭记录；E-DOC+E-OBS。
- **测试方法：** 抽取一次版本变更/申诉；跟踪批准、通知、复验及冲突回避，未闭环例外单列。
- **事前 oracle / 候选通过条件：** 无自审通过、受影响方知情、原记录保留；未观察运行不宣称 M3。
- **反例、失败风险：** 实施者同时裁定独立通过；拒绝员工申诉。
- **既有 adopter/跨域映射：** 关联 ADOPT-L4-O2, ADOPT-L4-R1。只引用对应源条目和实际结果，不能自动传递 PASS。

## 2. 裁定与验收记录

| 条目 | 适用?及理由 | 计划用例 | 证据/Oracle ID | 观察状态 | 裁定 | 风险门 | 复核/时间 | 修复 |
|---|---|---|---|---|---|---|---|---|
| ENT-ORG-01 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-ORG-02 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-ORG-03 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-ORG-04 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |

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
