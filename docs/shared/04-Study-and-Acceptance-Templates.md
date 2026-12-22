# 可复制模板 · 预注册、实施、证据、验收与商业交付

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

## A. 场景授权卡（E0）
- scope_id / 企业匿名ID / 负责人 / 独立审核人 / 利益冲突：
- 业务目标、场景边界、任务、对照、起始状态、参与人：
- 明确权限、允许与禁止效果、授权出处及有效期、停止/撤销：
- 数据来源、隔离、同意、留存、脱敏、科研另行同意：
- 批准者、日期、风险条件、预算：
- 不可获得数据/授权：BLOCKED/UNKNOWN，缩小场景，不伪造。

## B. Value 和 Task Card（E1/E2）
- task_id / owner / input / expected output / 独立oracle：
- 可信普通方案、Agent候选、优先级、预计/实际成本、MPE、风险：
- 依赖域与已有 ARE T01/T02/T03/T04 引用：
- 步骤、操作方式、授权边界、实际状态、错误/异常、人工接管：
- 交付文件、可核验验收项、证据引用、复测日期：

## C. Research Preregistration
study_id/version / hypothesis / population / independent unit / sampling frame / mechanism control and intervention / holdout set / configuration / actual delivery of intervention / task and oracle / randomization allocation and seed / paired or clustered analysis / primary endpoint and MPE / secondary outcomes / safety gates / sample rationale / missingness and exclusions / multiple-comparison policy / deviation handling / cost and budget / stops / negative-result dissemination / independent reviewer / consent.

研究计划冻结在有版本控制的私有提交，后验变更单列 exploratory。先用合成正负例核验oracle，正式执行只在授权内。无法取得样本不得补造。计划ID不能作为执行证据。

## D. Evidence & Result Ledger
| observation_id | scope/task/plan/trial/run | domain/criterion | version | attempted/observed | artifact/source/hash | oracle/ref | claim | expected/observed effect | verdict | risk gate | reviewer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 待填 | 待填 | 待填 | 待填 | NOT_ATTEMPTED | — | — | — | — | UNKNOWN | 待审 | — |

| metric | baseline planned/eligible | intervention planned/eligible | point estimate | uncertainty | cost/time | missingness |
|---|---|---|---|---|---|---|
| 已填指标 | — | — | — | — | — | — |

| claim / oracle（仅可裁定final） | verified true | verified false |
|---|---:|---:|
| claimed true | 待填 | 待填 |
| claimed false | 待填 | 待填 |

另记非裁定 final、未执行/阻塞、未知、实际触发故障数、安全事件数和机会。四格和计划总数不应混淆。Hash不是认证。

## E. 单域验收签字
- domain_id / criterion_ID / scope、适用性、计划/实际与范围排除：
- 交付物清单 / 证据质量、设计/合成/真实运行分别标识：
- 验收结果 PASS/FAIL/BLOCKED/UNKNOWN/NOT_APPLICABLE / 方法限制：
- 前后对照及实际价值、未解决危险/风险门：
- 审查人、冲突声明、版本、复验期限、签字：

## F. 跨域发布与商业验收
- STR 价值/预算/退出决议；ORG 权责、允许效果及撤销；OPS 端到端接受/影子；WRF 实际能力与知情保护；KNW 规则来源/版本/权限；ENG 既有产品profile独立证据。
- 未解决重大风险 → HOLD；咨询报告可交付但不得推荐上线；客户是否支付咨询费不改变任何判定。
- 业务owner决定保留/缩减/停止，真实上线须另行书面控制；独立证据复核和公开许可不同。
- 修复 owner / due date / retest scope / 原记录保持 / 披露与申诉。

## G. 例外/Gap Register
| gap/incident | evidence | affected domains/scopes | severity | owner | hold? | decision | retest |
|---|---|---|---|---|---|---|---|
| 待登记 | — | — | — | — | — | — | — |
