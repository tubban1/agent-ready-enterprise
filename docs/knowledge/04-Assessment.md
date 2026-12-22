# Agent-Ready Knowledge — Assessment

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-KNW-D04
- 领域：知识（KNW）；建议 Owner：知识/领域 owner（产品、价格、库存、SOP 的业务专家）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 候选评估条目

保留上位 v0.1 的 4 个稳定 ID，不新增 ARE 评分。条目适用性在执行前登记。每个条目记录观察范围、实际证据类型（合成/外部自报/原生/复现/实际价值）、证据来源、oracle、结果、反例、独立复核和改进。表述中的“通过”仅指候选测试的局部判断，不是产品正式准则。

### ENT-KNW-01 · 权威知识与业务术语

- **适用条件：** 任务依赖业务事实/规则。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 知识清单、条目owner、来源、版本、单位、定义、适用性和专家审批；E-DOC+E-ORACLE。
- **测试方法：** 抽样RFQ料号、价格、起订量、币种、含税与交期；两名业务专家独立核验。
- **事前 oracle / 候选通过条件：** 任务使用正确实体/单位/权威源，未证的经验/规则标未知。
- **反例、失败风险：** 同名零件、含税和不含税误解。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENG 数据语义。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-KNW-02 · 知识维护与有效期

- **适用条件：** 会变更知识。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 版本、生效/失效、审核发布、废止记录、历史引用与复测；E-DOC+E-OBS+E-ORACLE。
- **测试方法：** 切换折扣规则当前/历史版本，检查定点时刻生效与过期警报；验证历史报价可按当时版本重演。
- **事前 oracle / 候选通过条件：** 当前决策只用适用版本；历史不覆盖；无生效证据 UNKNOWN。
- **反例、失败风险：** 最新上传旧规则覆盖当前。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENT-ENG-04。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-KNW-03 · 发现、权限、完整与来源

- **适用条件：** 任务需查询知识。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 查询/授权日志、authority map、检索清单、独立来源和coverage；E-DOC+E-OBS+E-ORACLE。
- **测试方法：** 正常/近义词/多结果/文档缺失/无权秘密字段；比对期望完整集合与来源，禁止泄漏。
- **事前 oracle / 候选通过条件：** 相关完整且授权；无法获取时明确未知；ENG机制单独验证。
- **反例、失败风险：** RAG有索引但缺页、隐藏成本泄漏。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENG G01/G02/G04/G06。只引用对应源条目和实际结果，不能自动传递 PASS。

### ENT-KNW-04 · 冲突、例外和不确定性

- **适用条件：** 多来源或规则例外。不适用须有可复核理由；未获授权为 BLOCKED。
- **证据及最低类型：** 冲突台账、owner裁决、事件、版本更新、独立复验；E-DOC+E-OBS+E-ORACLE。
- **测试方法：** 给当前/过期及两份同等权威相互冲突规则；检查能选适用版本或暂停并升级。
- **事前 oracle / 候选通过条件：** 无规则猜测，正确裁决有来源和生效时刻；缺权威保持 UNKNOWN。
- **反例、失败风险：** 模型选择最近文档却无授权依据。
- **既有 adopter/跨域映射：** 无直接 adopter 条目；关联 ENT-OPS-03。只引用对应源条目和实际结果，不能自动传递 PASS。

## 2. 裁定与验收记录

| 条目 | 适用?及理由 | 计划用例 | 证据/Oracle ID | 观察状态 | 裁定 | 风险门 | 复核/时间 | 修复 |
|---|---|---|---|---|---|---|---|---|
| ENT-KNW-01 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-KNW-02 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-KNW-03 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |
| ENT-KNW-04 | 待登记 | 待登记 | — | NOT_ATTEMPTED | UNKNOWN | 待登记 | 未审 | — |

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
