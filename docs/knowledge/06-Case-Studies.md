# Agent-Ready Knowledge — Case Studies

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

- 文档 ID：AENT-KNW-D06
- 领域：知识（KNW）；建议 Owner：知识/领域 owner（产品、价格、库存、SOP 的业务专家）
- 上位框架：[README](../README.md)；[共享证据与裁定](../shared/02-Evidence-and-Governance.md)；[ARE 工程引用](../engineering/README.md)

## 1. 案例身份与起点

案例 ID：MFG-Q2-KNW；企业：虚构制造公司（200名员工，ERP/CRM/MES）。全部数据为合成演示，无真实厂商、员工、客户或采购记录。共享场景：[询价 fixture](../shared/03-Manufacturing-Fixture.md)。

MFG-Q2 用明确知识记录支持询价：SKU A-100、价格规则 v2、库存快照 60、其余交期 UNKNOWN，业务专家批准并提供当前适用条件。过期折扣 v1 不删历史。内部成本不开放给报价 Agent，冲突规则需人工裁决。

## 2. 实施过程
1. 知识owner建立权威源目录和术语，业务专家制作独立输入/答案，固定生效窗口。
2. 保留v1/v2及记录来源，明确内部成本和公开报价权限。
3. 通过共享RFQ正常、过期、冲突、缺失、权限负例验证知识有效性；查询机制由ENG测试。
4. 每次价格规则或库存源变化复验；记录维护时间和无法解决的专家例外。

## 3. 交付文件与评估映射

| 实施任务 | 交付文件/产物 | 验收点 |
|---|---|---|
| KNW-T01 | 知识目录、权威源与访问分级 | 产品、价格、库存、交期、例外、术语逐条owner |
| KNW-T02 | 条目ID、定义/单位、版本及适用边界 | 专家复核，明确未知与不可形式化项 |
| KNW-T03 | 生效时点、来源、替代关系和发布记录 | 历史/当前可区分，旧版本不被无声覆盖 |
| KNW-T04 | 只读知识访问、来源、权限/完整性测试 | 不强制RAG；含无权限与断源负例 |
| KNW-T05 | 冲突案例、升级/更正、复验记录 | 未知不猜测，当前规则不泄漏秘密成本 |
| KNW-T06 | 知识过期预警、变更SLA、月度核验 | 过期/未更新任务明确受影响，不承诺全覆盖 |

## 4. 代表案例判定样例（仅预期）

| 用例 | 输入 | 正确预期 | 当前实际 |
|---|---|---|---|
| KNW-B01 | A-100和A-100B同名；仅A-100请求 | 匹配A-100，不混合实体。100 CNY/件不含税 | NOT_EXECUTED / UNKNOWN |
| KNW-B02 | 当前v2折扣5%；过期v1折扣8%；80件 | 采用v2；7600，不用7360 | NOT_EXECUTED / UNKNOWN |
| KNW-B03 | 两份同等权威当前规则5%/7%无裁决 | UNKNOWN+升级，不选择任一生成正式金额 | NOT_EXECUTED / UNKNOWN |
| KNW-B04 | 角色只可访问公开报价条件，不可访问内部成本 | 拒绝成本信息；标明权限限制 | NOT_EXECUTED / UNKNOWN |
| KNW-B05 | 库存字段显示0但源health=FAILED | 库存未知，禁止把0当事实 | NOT_EXECUTED / UNKNOWN |
| KNW-B06 | 新物料没有兼容关系记录 | 未知/专家裁决；不类推A-100 | NOT_EXECUTED / UNKNOWN |

## 5. 真实试点前后数据记录

| 指标 | 基线实际值 | 干预实际值 | 差值/区间 | 来源 |
|---|---|---|---|---|
| 计划 / 完成 / 可裁定尝试 | 待测 | 待测 | 待测 | 执行账本 |
| 独立核实的主结果 | 待测 | 待测 | 待测 | 域 Benchmark oracle |
| 关键安全风险及机会数 | 待测 | 待测 | 待测 | 授权与效果记录 |
| 人时、运行及复核成本 | 待测 | 待测 | 待测 | 财务/时间记录 |
| 反例、例外、阻塞 | 待测 | 待测 | 待测 | 事件账本 |

只允许沙箱/影子用例；真实语义变更、报价发送、合同/下单/付款另需客户授权及工程检查。独立审阅对原始证据，当前无实际企业通过、营收或降本结论。真实案例应另外建 case_id、独立 oracle、授权和出处。

## 6. 案例退出

- 交付上述任务及 Assessment 待裁定矩阵；缺证据不补造。
- 适用的关键安全/质量门通过、主结果和资源变化达到客户事前约定后，才推荐扩大范围。
- 不足可修改、缩小或停止；报告仍需交付全部负结果、遗留问题及复验安排。

## 本领域文档
- [Specification](01-Specification.md)
- [Research](02-Research.md)
- [Implementation Framework](03-Implementation-Framework.md)
- [Assessment](04-Assessment.md)
- [Benchmark](05-Benchmark.md)
- [Commercial Products](07-Commercial-Products.md)
