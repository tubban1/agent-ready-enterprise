# 共享证据契约、裁定、成熟度与治理

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

## 1. 统一身份与数据字典
| 字段 | 描述 |
|---|---|
| enterprise_id / scope_id / process_id / unit_id | 企业匿名代号与授权边界、流程唯一标识 |
| task_id / case_id / plan_id / trial_id / run_id / submission_id | 任务至实际尝试的身份，禁止跨run串证 |
| domain_id / criterion_id / observation_id / artifact_id | 域主张与观察、证据一对多引用，不重复计算 |
| target_revision / agent / host / model_alias / resolved_revision | 固定配置；不可见模型版本 UNKNOWN |
| policy_version / knowledge_version / initial_state / environment | 精确适用条件及快照；观察期和变更 |
| principal / auth_ref / allowed_effects / effect_identity / risk / budget | 授权凭证引用不含 secret；业务影响和资源限制 |
| oracle_ref / oracle_owner / oracle_version | 独立或独立理由明确的参考答案，预先固定 |
| planned / attempted / observed / adjudicated / missing_reason / fault_exercised | 分开记录计划、实际运行、观察及裁定 |
| claim_of_completion / verified_outcome / intended_effect_multiset / observed_effect_multiset | 声称、结果、实际效果对账；缺完整观察UNKNOWN |
| artifact_hash / source / time / access / retention / redaction | 原始证据完整性与来源；hash非身份和真实性证明 |
| review_status / reviewer / conflict / verdict / deviation / decision | 审查、冲突、状态、偏差及上线决议分别记录 |

E-DOC 文档；E-OBS 原生观察；E-ORACLE 独立验证；E-REPL 独立复现；E-VAL 实际价值。标 SYNTHETIC、EXTERNAL_REPORTED、REAL_AUTHORIZED；合成验证只证明所测夹具。截图、口头自报、hash 不能代替实际外部效果；证据必须相关且可复核。内部消息传递不可见标 UNKNOWN_BLACK_BOX；有传递也不能推断实际使用。

## 2. 分母、状态及安全门

PASS 仅适用且证据满足事前oracle；FAIL 有相悖证据；BLOCKED 前提受阻；UNKNOWN 不足；NOT_APPLICABLE 有当事范围理由。另列 NOT_ATTEMPTED / ATTEMPTED / OBSERVED / ADJUDICATED。预登记 N 个案件，全部保留。成功/全计划 N；可裁定/全计划 N；有依据的成功/全计划 N；故障恢复/实际触发故障数；缺失不算失败推理也不算成功。对于 eligible boolean finals，claim true/false × oracle true/false 四格计数，仅 oracle false 且 claim true 是已证虚假成功；未知、无final或未裁定独立列。P50/P95 应给数量和范围。零严重越权需给风险机会数；非安全证明。

受保护授权、隐私、严重错误、关键业务结果、不可控效果或权益未决/失败即 HOLD。无需 Agent 则 OUT_OF_SCOPE 或选择非Agent。无证据 UNASSESSED；成熟度以 M0 已观察缺失、M1 定义、M2 独立测试、M3 实际受控、M4 持续治理、M5 独立新条件适用为描述。无加权总分；安全不因其他域高阶段抵消。

## 3. 成本与价值

总单位成本 = (人时+模型/工具+集成摊销+复核+失败返工+安全/维护)/已验收完成数，分母为0不计算。净价值=可兑现收益（实际现金节约或新增贡献毛利，避免重复）−全部增量成本；ROI=净价值/全部增量成本（0不计算）。释放时间不等于现金；新收入需可归因及实际客户反馈。对照共享同一业务初始状态、风险与观察期，非随机比较只作描述。

## 4. 治理、保密与复核
- 研究负责人维护开源方法；商业实施人交付；独立审阅者在无直接利益冲突时核验；企业 owner 决定风险、授权和业务上线。没有独立人员只能 self-assessed/provisional。
- 策略授权与实际执行/效果观察独立；受保护操作和外部发件等须事前批准，撤权即停止。工程按原现行 profile 和 service evidence contract。
- 合成不需要客户真实数据；真实研究许可与服务授权分开、最小权限、用途与留存约定、隔离、脱敏、退出/删除和事故机制。原始证据在被授权的私密存储；发布需独立披露审查。
- 员工参与自愿、知情、匿名汇总及申诉；不得将未经验证的试点分用于招聘/解雇/奖惩。
- 报告完成、证据有效、独立审阅、发布资格四轴独立；付费不改变裁定。申诉登记范围和证据→无参与实施者复核→保留原报告→新的版本和复验。安全重大错误立即暂停相应发布。
- 无 ISO/AAIF 认可、职业资质、科研验证或认证声明。变更通过独立评审和版本记录。
