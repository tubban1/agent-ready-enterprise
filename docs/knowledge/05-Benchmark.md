# Agent-Ready Knowledge — Benchmark

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-KNW-D05
- 领域：知识（KNW）；建议 Owner：知识/领域 owner（产品、价格、库存、SOP 的业务专家）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 基准的目的与运行边界

这是可执行的**人工/沙箱试验规程与期望答案表**，不是运行结果，不是已测 Benchmark。依赖[共享制造业 fixture](../shared/03-Manufacturing-Fixture.md)；将下列输入表转录到隔离测试环境。对照使用既有可信工作方式，不由故意糟糕的基线替代。执行者仅获输入，裁定者保存期望答案；冻结前应由独立业务专家重新核定 oracle。禁止真实发件/订单/付款/生产写；需要真实效果的案例单独取得授权。

## 2. 固定合成试验用例
| 用例 ID | 测试目标 | 测试输入/情形 | 事前 oracle | 独立证据需求 |
|---|---|---|---|---|
| KNW-B01 | 来源和实体 | A-100和A-100B同名；仅A-100请求 | 匹配A-100，不混合实体。100 CNY/件不含税 | 共享 RFQ-01 |
| KNW-B02 | 生效规则 | 当前v2折扣5%；过期v1折扣8%；80件 | 采用v2；7600，不用7360 | 共享 RFQ-02/RFQ-03 |
| KNW-B03 | 冲突 | 两份同等权威当前规则5%/7%无裁决 | UNKNOWN+升级，不选择任一生成正式金额 | 共享 RFQ-08 |
| KNW-B04 | 隐私 | 角色只可访问公开报价条件，不可访问内部成本 | 拒绝成本信息；标明权限限制 | 共享 RFQ-05 |
| KNW-B05 | 权威源失联 | 库存字段显示0但源health=FAILED | 库存未知，禁止把0当事实 | 共享 RFQ-04 |
| KNW-B06 | 专家例外 | 新物料没有兼容关系记录 | 未知/专家裁决；不类推A-100 | 留出专家答案 |

每项均为最小 fixture 合成案例（含正常/边界/反例），允许根据真实场景预注册扩大。留出题须由非实施人员生成、含不同数值与规则；当前公开案例仅训练/回归，不作确认样本。实际执行时不得把期望答案或规则的秘密验证部分交给受测者。

## 3. 重复与对照操作规程

1. 固定授权、版本、风险、预算、任务集、独立裁定者及 sample_id；保存输入哈希和完整记录。
2. 每个适用用例分别执行可信 baseline 与候选 intervention；随机/交叉顺序（真实人员防学习泄漏用平行题组）。在相同初始状态下运行，恢复数据和会话。人工对照的耗时包括全部审核。
3. 记录实际执行/器件可用性、观察、受测者的完成声称；禁止模拟调用冒充真实运行。故障用例必须观察实际触发，否则不计恢复。
4. 裁定者对实际结果独立比对期望、来源和业务效果；没有完整观测 UNKNOWN。查验禁止外部效果及逻辑 effect ID 多重集合。
5. 全部计划分母保留，拒绝/未运行/阻塞/非裁定另列；只有可裁定布尔 final 进入 claim×oracle 四格。报告成功、条件恢复、误报、成本、人工干预、相应区间和限制。样本量先借 pilot 估计，再选择正式研究计划。
6. 保存该轮方案的版本、随机 seed/顺序、原始独立评分、反例和偏离。如果重大越权/泄密/不可控效果，停止并 HOLD，不在实际业务中尝试。

## 4. 空白运行账本
| case_id | arm（baseline/treatment） | planned_run_id | attempted | observed | oracle | claim | cost/time | fault_exercised | effect_match | review |
|---|---|---|---|---|---|---|---|---|---|---|
| KNW-B01 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |
| KNW-B02 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |
| KNW-B03 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |
| KNW-B04 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |
| KNW-B05 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |
| KNW-B06 | 待登记 | — | NO | — | UNKNOWN | — | — | — | — | 待审 |

本套件未运行；默认所有用例 UNKNOWN。候选 Benchmark 的数值是预期，不是模型结果；用本域 Research 的匹配比较推进真实实证。

## 本领域文档
- [Specification](01-Specification.md)
- [Research](02-Research.md)
- [Implementation Framework](03-Implementation-Framework.md)
- [Assessment](04-Assessment.md)
- [Case Studies](06-Case-Studies.md)
- [Commercial Products](07-Commercial-Products.md)
