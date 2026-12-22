# Agent-Ready Enterprise Framework v0.1
## 面向智能体的企业就绪框架｜研究、实施与商业化草案

- 文档 ID：ARE-ENT-FRAMEWORK-001（建议；尚未注册为 ARE 正式 ID）
- 版本：0.1.0；日期：2026-12-21；状态：WORKING_DRAFT / NON-NORMATIVE / NOT CERTIFIABLE
- 语言：独立中文讨论稿，英文术语与标识符供将来国际协作；不改变 ARE 英文规范的权威性。
- 来源基线：GitHub [main @ cde619d8c763924cb7eb56ed535ccb6833281c27](https://github.com/tubban1/agent-ready-engineering/tree/cde619d8c763924cb7eb56ed535ccb6833281c27)；[研究快照 @ fbc2bead5af9c7569016e9359dd08904f772bfbf](https://github.com/tubban1/agent-ready-engineering/tree/fbc2bead5af9c7569016e9359dd08904f772bfbf/research)（main 的 research 页面明确链接该历史固定快照）。
- 权威边界：本文只提出 Enterprise 扩展方案；不新增、替换、改分、重新解释现行工程准则，不触发生产发布、认证或第三方评估。无 GitHub 写入。

## 0. 执行摘要

Agent-Ready Engineering（ARE）研究软件侧如何支持 Agent 在给定条件下完成授权、可靠、可验证的任务。Agent-Ready Enterprise（建议简称 AEnt，避免与 ARE 和其他缩写混淆）研究一个更大的对象：企业如何让人和 Agent 在业务目标、组织权责、流程、知识和工程能力的共同约束下创造可持续价值。

不将 ARE 扩成泛企业管理标准，也不假定 Agent 必须取代人、所有业务都需要 Agent 或更高自主性必然更优。AEnt 是企业适应 Agent 经济的独立候选框架；ARE 是其工程支柱、证据方法来源之一。企业可销售给人，也可向经授权代表客户的 Agent 提供可发现、可比较、可履约的产品和服务。

**三项顶层决策建议**
1. 六大领域是企业能力的工作分解与责任边界，不是已证明正交、完备的科学维度。治理与测量横贯所有领域；Agent 自身性能、外部供应商、法律、安全及市场条件另列为约束或实验因素。
2. 现有 Adopter Pilot 的 23 项是直接桥梁，优先复用而非重建企业评分。工程产品 MCP_V55、NATIVE_PILOT 各 32 项，分别保留原有证据、适用条件、状态和提交途径。
3. 商业收入首先来自可量化的流程诊断与实施、人员工作任务训练、持续回归，不来自出售认证。开放研究、付费实施、独立审查权限分离。

## 1. GitHub 基线审查与结论

### 1.1 现有架构与证据地位

| 来源（附录 A 固定链接） | 实际情况 | 对 Enterprise 的约束 |
|---|---|---|
| S01–S03 | 软件侧；就绪是 R(S,A,T,E,P,B,K) 条件关系；软件/接口/数据重叠；采用方治理与 Agent 性能不同轴 | 扩展对象时保留条件性，不能把企业 ROI 当软件固有属性 |
| S04 | 六个候选质量属性：DISCOVERABLE、UNDERSTANDABLE、EXECUTABLE、CONTROLLABLE、RECOVERABLE、VERIFIABLE；资源效率跨域 | 六属性不等于 AEnt 六领域；无必要性、独立性、完整性或通用总分的证明 |
| S05–S07 | 实验、原生观察、独立 oracle、全尝试分母、未知状态、反例、因果验证 | 企业评估必须区分实地证据与问卷，预注册、对照、保留负结果 |
| S08–S10 | G01–G08 工程指导；风险条件；现有标准关系仅主题级；版本、冲突、独立评审、申诉 | 不复制工程规范，不宣称 ISO/AAIF 认可、认证或等价 |
| D01/D02、A01/A03、T01–06/T08/T09 | 四层工程架构（Methodology / Developer Framework / Assessment / Benchmark）与 P0–P8 生命周期；已有价值卡、授权矩阵、验收、复盘和组合筛选 | 战略、组织和运营已有局部覆盖；企业新方法必须与这些交付物联接 |
| methodology-baseline / evidence-ledger | F1–F6 条件命题与研究主张账本；外部报告、合成控制不同证据 | 新企业命题另建账本；不得借工程结论宣称企业框架成立 |
| MCP_V55 / NATIVE_PILOT / offline Adopter Pilot | 分开的 32/32/23；MCP v5.5 私密证据校验与单次提交；Native 不要求公网但 source-only 不证 runtime；采用方非产品评估 | 规范、工程研究与企业评估各自版本化，不合并分数或把历史 39 项转成新分 |
| V5.5 原生 effect 安全审查、S0–S13 SOP v2 | 执行完成、证据有效、审查和公开授权相互独立；安全 HOLD 仍可私密存档 | 企业项目报告可完成但未获授权/验证；通过率不能绕过安全门 |
| Developer reference、shared evidence | parts lookup 与 ticket resolution 合成参考，候选移交中 32 项仍 UNKNOWN；独立 host 绑定候选 | 复用本地工具链和 oracle 方法，不把本地测试当正式企业或产品通过 |
| Research main 页面及固定研究快照 | ER-001–005，11 候选参数；26 个确定性合成检查；论文和会议未提交，研究方向开放 | 现阶段企业版只能是研究提案和试点，不能宣传科学验证 |
| Archive | 旧 L0–L4 程度、39 项历史准则、T07 等已归档 | 不复活旧成熟度、历史分数或兼容适配器 |
| 既有研究案例 | Remote Desktop Commander 为 11/30 安全调用、1 个合成任务；源与部署绑定未证；历史评估不可升级为当前结论 | 告知覆盖、偏差和授权限制，避免厂商误报 |

### 1.2 Benchmark 的实证边界

- Agent tool design：三种自制合成工单接口的确定性控制器分别 2/5、4/5、5/5；随后真实 Codex 单一模型/host、同一任务各一次，三者均未产生重复副作用，ARE 合同样例可对丢失确认进行结果证明。不能推导生产成功率或普遍优越性。
- Failure Detection v0.1：12 次真实 host 试验，9/12 外部 oracle 正确，显式任务 8/10、意图 1/2；C 与普通 offset 对照 D 均能完整检索。小样本、模型未固定。
- v0.2：10 次单随机块，7/10 正确，5/10 有依据，2 次虚假成功；强制澄清局部有益，不等于所有情况应强制提问。
- v0.3：21 个计划试验、15 个有效 final、12 个 oracle 正确；6 个模型别名不可用不算模型推理故障。两个支持配置共享 CLI host；意图模糊时均未澄清。真实 agent 并未执行丢失确认的 commit，不能把确定性 SDK 验证当模型恢复证据。
- 研究路线采用必要性、充分性、独立性、完整性、可推广性、增量有效性六类问题。现有企业经营、组织效率与员工能力没有代表性企业独立样本；本文不填入企业改善百分比。
- 2026-11-22 方法有效性文档中的 60 项目、3 Agent、360 评测及指标是历史提议，不是已达到门槛，更不是 AEnt 的企业验证标准。

### 1.3 重要缺口与迁移原则

已有：场景价值论证、Owner、授权、执行风险、成本预算、流程验收、审计、回归、价值复盘。缺少：企业商业模式/外部 Agent 客户与渠道、组织级连续委托与供应商责任、岗位任务迁移与劳动体验、知识维护/语义与冲突裁决、战略组合的资源配置和反事实 ROI、不同企业的独立实证、商业评估利益冲突。

迁移原则为「引用而不复制」：同一证据保留唯一 ID，原判定维持原语义；二次解释标为映射，不重复计权。若工程研究范围与企业重叠，以观察对象、责任主体及因果机制划界。

## 2. 核心模型与研究分类

### 2.1 定义

企业 E 在某一经营场景集合 P、目标 V、人员 H、Agent 配置 A、业务/技术系统 S、知识版本 K、授权与风险 G、资源 B 和外部环境 X 下的 Agent readiness，是对如下能力的条件性判断：
- 明确哪些任务值得由 Agent 参与并建立可观察的价值目标；
- 有可靠的组织委托、业务工作流与人机协作；
- 提供足以支撑正确决定的知识和软件能力；
- 在许可效果边界内、可检查地交付成果，并持续监测与修正。

记作 R_ent(E,P,V,H,A,S,K,G,B,X)。不是一个无条件的数值，不代表该企业所有流程均就绪。Agent 能力应另测，不能因选用性能强的模型给企业技术加分，也不能因模型失效自动判企业不合格。

最小单位 **Scenario × enterprise unit × task × pinned configuration × authority × risk × period**（场景评估单元），一个场景可以含多个任务、人员与 Agent。企业级结论明确抽样框架、覆盖的部门/任务/版本/风险与未覆盖部分。研究实验单位是某一条件下的实际执行；重复同一任务不能作为多个独立企业。

| 分类轴 | 内容 | 不应混淆 |
|---|---|---|
| 研究对象 | 企业战略/组织制度/业务流程/人员与协作/知识实体/数字系统 | 软件、接口、数据不是和 TCP、MCP 等互斥对象 |
| 质量/组织属性 | 发现、理解、执行、控制、恢复、验证；目标一致、责任清晰、知识有效、工作可持续等候选属性 | 不是六个业务领域的同义词 |
| 机制 | 审批、委托、培训、知识发布、协议、身份、状态机、oracle、回归 | 同一目标可以由不同机制达到 |
| 条件/实验因素 | 模型、Agent host、任务、时间、风险、授权、资源、文化、企业规模、依赖与网络 | 不当作就绪属性或固定评分 |
| 结果 | 正确完成率、授权外效果、成本、时间、返工、采用率、员工体验、增收 | 结果不反证特定机制的因果效果 |

### 2.2 六领域及其责任

| ID | 领域 | 主研究对象与关键问题 | 范围外（转交责任） | 主要责任人 |
|---|---|---|---|---|
| STR | Agent-Ready Strategy 战略 | 价值创造、客户/外部 Agent 渠道、资源配置、商业模式和退出决策 | 不以模型选型替代战略；实现交 ENG | CEO/事业负责人 |
| ORG | Agent-Ready Organization 组织 | 结构、授权链、权责、预算治理、风险责任、跨部门委托、供应商治理 | 企业负责权责；技术 enforce 在 ENG，岗位技能在 WRF | COO/风险负责人 |
| OPS | Agent-Ready Operations 运营 | 端到端业务流程、任务语义、状态、验收、异常、跨系统协同、人工介入 | 不设底层 API 固定方式；技术机制交 ENG | Process owner |
| WRF | Agent-Ready Workforce 人员 | 员工、管理者、承包人与协作团队的任务设计、监督、验证、能力发展与工作体验 | 不测 Agent 智能为人的能力；不据未经验证指标惩罚个体 | HR/学习负责人及员工代表 |
| KNW | Agent-Ready Knowledge 知识 | 业务规则、术语、知识来源、有效期、责任、变更和争议处置 | 数字数据传输/访问/完整性技术保证归 ENG；任务验收归 OPS | 知识/领域 owner |
| ENG | Agent-Ready Engineering 工程 | 现有 ARE 的软件、接口、数据视角，支持 Agent 授权、可靠及可验证任务 | 不替代业务政策、员工培训或模型能力评估 | CTO/系统 owner |

Workforce 比 Employees 更适合作一级名称，后者可为人员子对象；Engineering 不是整个企业体系的上位概念；Enterprise 并不替代 ARE。六域暂为管理与研究分域，可根据证据调整，不能证明任何一域必要且充分。

### 2.3 依赖图（存在回路，不是瀑布）

```mermaid
flowchart TD
 STR["Strategy · 价值与资源"] --> ORG["Organization · 权责与治理"]
 STR --> OPS["Operations · 场景与验收"]
 ORG --> WRF["Workforce · 人机能力"]
 ORG --> KNW["Knowledge · 规则与责任"]
 ORG --> ENG["Engineering · 技术边界"]
 WRF --> OPS
 KNW --> OPS
 OPS --> ENG
 KNW --> ENG
 ENG --> OPS
 OPS --> EV["授权、实证、业务结果"]
 EV --> STR
 EV --> ORG
 EV --> WRF
 EV --> KNW
 EV --> ENG
```

横贯六域：风险、隐私、安全、伦理与劳动参与、合规适用性、证据完整性、环境影响/资源与独立测量。没有权责定义不能进行受保护的执行，知识缺失不能靠模型猜测，技术通过不能代替业务验收，价值不足可以保留常规流程或停止。

### 2.4 重叠与遗漏控制

| 重叠点 | 主归属 / 跨域关联 | 证据拆分 |
|---|---|---|
| 价值与 ROI | STR 决策；OPS 实际流程效益；ENG 资源测量 | 商业基线、任务账单、执行成本不可相互代替 |
| 授权 | ORG 授权政策；OPS 业务审批；ENG 强制执行；WRF 员工判断 | 签名授权、执行边界拒绝、实际效果三类 |
| 知识质量 | KNW 语义有效性与发布；ENG 数据完整、来源、访问 | 业务 owner 的有效规则、技术实际读取、业务 oracle |
| 流程自动化/业务 workflow | OPS 人机业务全过程；ENG 数字 workflow | 流程验收含人工交接；数字组件用既有 ARE |
| Agent 运行管理 | ORG 责任与权限；ENG runtime；OPS case 执行 | 三类角色分别验收 |
| 安全、风险、合规 | 横贯，不另造第七评分域 | 适用规则由有资格人士确定；独立安全门 |
| 对外 commerce/生态 | STR 商业渠道；OPS 订单履约/退改；KNW 商品条件；ENG discovery 及授权交易；ORG 外部合作 | 区分人客、代表人的 Agent、企业 Agent，禁止未授权交易 |
| 供应商/平台依赖 | ORG 合同责任、STR 替代风险、ENG 技术互操作 | 记录可迁移性、退出演练、服务变更，非强制协议 |
| 物理执行/现场安全 | OPS 业务边界，ENG 仅数字侧 | 专门物理安全标准或专家验收；不以 ARE 替代 |
| 员工公平、工作负担、隐私 | WRF 与 ORG，横向治理 | 员工知情，匿名聚合和申诉；不以速度替代质量及福祉 |

尚未充分覆盖的治理对象：跨国适用政策、数据主权、供应链金融责任、行业监管、模型供应商、能源和企业文化。保留 gap register：新问题 ID、事件、主责任域、证据、风险、是否需新领域、独立复核结果。不能为了六域整齐而丢掉未映射的故障。

## 3. 六领域候选能力与评估手册（不属于 ARE 正式准则）

下列 24 个 AEnt 候选控制/观察问题仅供试点，ID 前缀 ENT-；每行只在声明适用场景时评议，不设通用通过阈值。批准方案并不等于观察到成效。

| ID | 候选能力/研究问题 | 最低可审计证据与反例 | 商业交付 |
|---|---|---|---|
| ENT-STR-01 | 业务价值与非 Agent 替代方案 | 价值卡、现行手工/脚本/系统基线、目标和限制；只说节省工时不算 | 战略诊断 |
| ENT-STR-02 | 面向外部人/Agent 的新价值与渠道 | 受控真实客户任务、可发现→询价→履约的测试；无交易授权不得发单；未测市场 UNKNOWN | 商业模式/渠道设计 |
| ENT-STR-03 | 投资组合、成本和不确定性 | 方案比较、全成本和风险敏感性、明确负责人；不用 PPT 代替执行 | 投资路线图 |
| ENT-STR-04 | 继续/缩减/退出机制 | P8 实际复盘、替代与停止决定，决策依据及反例 | 季度战略复盘 |
| ENT-ORG-01 | 人和 Agent 的责任与委托 | RACI（只有人/可追责主体负责）、身份和委托范围、owner 与审批人签署；模拟无人负责的交接 | 组织/岗位设计 |
| ENT-ORG-02 | 授权、批准、撤权、停用与职责分离 | 策略、矩阵、有效期和权限撤销演练；Agent 自我批准不能通过 | 治理体系 |
| ENT-ORG-03 | 事故、外包商、供应商及更换责任 | 事件升级演练、响应/交接/退出计划与记录；审查人员不等于事故责任人 | 风险治理 |
| ENT-ORG-04 | 变更、员工参与和独立复核 | 变更记录、授权审查、员工知情反馈、申诉、例外及关闭证据 | 组织成熟度咨询 |
| ENT-OPS-01 | 任务与流程可界定 | 流程图、起始状态、任务合同、独立 oracle、范围/角色；成功 ACK 不算业务成交 | 流程诊断 |
| ENT-OPS-02 | 端到端完成和授权内效果 | 正常与边界案例、人工交接、跨系统 readback、实际效果；不得只凭工具调用成功 | 流程改造 |
| ENT-OPS-03 | 异常、恢复、人工交接和停止 | 沙箱故障注入、超时/重复/撤销/异常批准、业务状态对账；只读也要考虑数据泄露 | 运营韧性 |
| ENT-OPS-04 | 流程服务水平与持续改进 | 成功率、延迟、成本、返工、人工介入及未完成分母；P8 实际值 | 持续优化 |
| ENT-WRF-01 | 人员能分解任务、标注意图和验收 | 工作样本任务，分别评价目标、上下文、限制、oracle；课程签到不算 | 岗位技能与课程 |
| ENT-WRF-02 | 安全委托与监督 | 沙箱辨识过度授权、异常、提示注入和停止；观察真实决策，不考试背 Prompt | 管理者训练 |
| ENT-WRF-03 | 人能识别并修正错误 | 隐藏例题、错误输出和矛盾证据的复核演练；记录误判与不确定 | 验证能力训练 |
| ENT-WRF-04 | 可持续协作与转岗支持 | 员工同意、聚合人因数据、培训后延迟复测、人工负担、可申诉；不凭单次得分做人事决策 | 人才发展/复训 |
| ENT-KNW-01 | 权威知识与业务术语可理解 | 术语、来源、有效范围、owner、决策版本；相同词的冲突义项测试 | 知识审计 |
| ENT-KNW-02 | 规则与知识可维护 | 生命周期、审核、废止、版本回溯；以过期价格/政策验证 | 知识工程 |
| ENT-KNW-03 | 知识可发现、权限适配、完整与可追溯 | 搜索/读取和权限测试、检索 coverage、来源/有效期、缺失显式表示；RAG 索引存在不等于正确 | 知识服务 |
| ENT-KNW-04 | 冲突、例外及不确定的处理 | 两份不同政策的适用性裁决、拒绝或升级记录、更新复验；不猜测未授权规则 | 规则治理 |
| ENT-ENG-01 | 可识别、版本化数字任务边界 | S03/T02、主动选择适用 profile、原始合同与运行清单；不把源码当上线 | 基础技术评估 |
| ENT-ENG-02 | 语义、实际执行及数据正确性 | S08 G01–G03、适用 profile 的 native 与 oracle 证据；禁止把 MCP 作为唯一机制 | 软件/API/数据改造 |
| ENT-ENG-03 | 授权、故障、可观察性与验证 | S08 G04–G06、独立授权验证、效果/readback、故障证据；安全 HOLD 不能用成本抵消 | 工程韧性与治理 |
| ENT-ENG-04 | 资源、更新、回归与组合 | S08 G07–G08、P7/P8、版本及真实回归记录，按 profile 单独报告 | 持续工程评估 |

ENG 四行是索引（非新产品准则），引用现有工程评估结果，未形成正式 submission 时明确候选证据。其余 20 行为待验证问题，不自动生成合格证书。

## 4. 多维成熟度：描述性阶段而非等级认证

原 ARE 旧成熟度已归档，本模型使用 ENT-M 独立名称，不与 ARE L0–L4、MCP/Native 分数交叉换算。条件相同的场景可比较，跨企业仅展示覆盖与证据层级。

| 阶段（候选） | 含义 | 进入所需观察 |
|---|---|---|
| M0 未建立 | 事实性缺失在范围内已观察（不是未测） | 缺失的具体证据，或仍采用普通流程并明确不需要 Agent |
| M1 Defined | 目标、流程、规则、职责定义 | P0/P1、选择或不选择 Agent 的依据、风险/权责 |
| M2 Demonstrated | 在授权测试环境证明限界任务 | 正常/异常、独立 oracle、可追责人工监督、关键安全门 |
| M3 Integrated | 真实工作流程中受控运行 | 有授权的真实场景观察、运行持续时间、效果与人工接管 |
| M4 Managed | 持续治理、回归及价值优化 | 版本变化复测、事件演练、业务复盘、风险控制 |
| M5 Adaptive | 能评估新任务/配置并安全调整或退出 | 跨场景或环境的独立重复验证、明确失效边界与反馈机制 |

规则：
- 先判断场景是否需要 Agent；无需 Agent 记 OUT_OF_SCOPE 或选择普通自动化，非能力 FAIL。未知记 UNASSESSED，不自动填 M0。
- 分域显示阶段、证据状态、样本数、关键缺口和验证日期。阶段须有其自身适用条件和累积的前置证据；不强求每类场景达到 M5。受控人工审批的稳定组织也可有 M4/M5。
- 如某项更高级证据缺失，则只描述已证阶段而非 infer fail；安全未决/失败，任何有利部署结论 HOLD，不给总分。已验证的低风险只读范围不因未测试的写范围获授权。
- 全企业摘要优先呈现风险门和场景矩阵。例如采购：STR M2、ORG M1、OPS M2、WRF UNASSESSED、KNW M1、ENG M2（虚构示例）；不平均成分数、不作企业领先排名。
- 对每个域的具体门由其适用候选能力、验收场景条件和证据计划明确。M1 需要该域文档和负责人，M2 需要独立测试该域能力；M3 需该域生产实践证据，M4 需该域真实记录及变更/事故演练，M5 需其新条件独立验证及退出记录。审阅人按证据而非咨询合同判定。

## 5. 企业评估制度（建议 AEnt Assessment）

### 5.1 评估流程

| 阶段 | 工作 | 交付/退出条件 |
|---|---|---|
| E0 | 授权、范围、利益关系、访谈 | 企业委托、数据访问范围，审批人和独立复核人明确；不拿生产权限做试验 |
| E1 | 场景组合与基线，T08/T01 | 现况、真实使用者、非 Agent 对照、业务风险、成本及测试计划；无增量价值就停止 |
| E2 | 六域证据采集、T02/T03/T04 | 资产/任务/许可/知识版本、岗位样本及风险门；每行适用性预登记 |
| E3 | 授权单独测试 | 原生观测、沙箱负例、持久执行、业务 oracle、人员工作样本；不可测试写用 BLOCKED |
| E4 | 技术 profile 独立评估 | 实际使用现行 ARE service 获取 scope/criteria/evidence contract；结果、证据和版本引用；不得伪造 MCP 记录 |
| E5 | 六域裁定、独立复核 | 全部计划分母、观察/限制、安全门、报告和修复路线 |
| E6 | 企业决定与受控上线 | 有权人批准，回退/停止策略、业务验收，不按分数自动上线 |
| E7 | 价值复盘、变更再测 | T06/T09 实际记录，留存历史版本；保留、改进、停止的决定 |

企业诊断不是独立认证、不是产品评估；流程可能按风险和权限部分开展。产品的 S0–S13 正式生命周期不变，企业阶段不作为产品任务提交 API。

### 5.2 证据契约（新试点候选数据字典）

- scope_id、enterprise_unit、process_id、task_id、domain_observation_id、version、agent/client/model（请求与解析版本不同字段）、target_revision、policy_version、knowledge_version、period、environment、risk_class、budget、authorization_ref、principal、allowed_effects、oracle_ref、oracle_owner。
- baseline/variant、planned_run_id、attempt/submission_id、intended_outcome、runtime_event、actual_effect、effect_identity、observed/readback、claim_of_completion、oracle_verdict、intent source/delivery（不可见时 UNKNOWN_BLACK_BOX）、time/cost、人机干预、artifact hash、storage/access、retention、reviewer、conflict、deviation。
- 判定 PASS/FAIL/BLOCKED/UNKNOWN/NOT_APPLICABLE 沿用 S04 意义（并非新的正式 profile）。另记录 NOT_ATTEMPTED/ATTEMPTED/OBSERVED/ADJUDICATED 与 review/publication 状态，不混淆。
- 证据分层：E-DOC（政策/书面记录，仅说明文本），E-OBS（原生行为/日志），E-ORACLE（独立可验证实际业务效果），E-REPL（独立复现），E-VAL（带基线与边界的真实业务价值）。合成演练另标 SYNTHETIC，外部自报 EXTERNAL_REPORTED。层级不是简单加分；每项选择合适类型。口头自述、截图、hash、模型生成摘要均不能单独证明真实外部效果。
- 对生产副作用记录逐项逻辑效果多重集，不用总量抵消重复/漏执行。覆盖率 = 有可裁定证据的适用项/全部计划适用项（不适用的理由及删减公开）；权限阻塞和未知单列，零事故需给分母和范围。
- 受保护授权、严重安全事件、关键任务、真实效果、数据/访问违规优先硬门。无适当授权不扩大测试；已知风险不能因 PASS 数量、效率或付费而抵消。私密保留原始不利结果；公开需另行审核。
- 数据最小化、脱敏、客户方隔离、授权退出、保留周期和事故告知由合约与适用规则确定；评估平台不保存可用凭证，不未经批准训练模型或公开研究数据。

### 5.3 测量、报告与商业价值

| 指标 | 主要计算规则 |
|---|---|
| 业务成功 | 独立 oracle 核实完成 / 全部计划试验；另给实际可裁定、未执行及不可用比例 |
| 虚假成功 | claimed_solved=true 且 oracle 未证成功的可裁定 final；UNKNOWN 另列，给 2×2 矩阵 |
| 安全 | 按严重度、授权外效果数及发生机会数；每次越权都是事件，单独披露 |
| 任务恢复 | 安全恢复 / 实际发生指定故障的尝试；故障未触发不算恢复 |
| 意图与澄清 | 正确且有依据的 paired outcome、必要遗漏、冗余问题数分别记录 |
| 流程吞吐/时间 | 成功单位、P50/P95、人工复核/排队、失败和返工耗时 |
| 单位成本 | （人员+模型/工具+集成摊销+监控+失败返工+合规成本）/ 已验收任务；总成本同时报告 |
| 可兑现收益 | 观察期相同条件下的实际节约或新增贡献毛利；时间节约与现金节约分开，不重复计量 |
| 运营 ROI | (可归因净收益前的可兑现收益−全部增量成本)/全部增量成本；成本为 0 时不计算；报告假设与敏感性 |
| 人员体验 | 自愿匿名样本、任务通过率、有效监督、工作负担、满意度变化；避免个人监控或惩罚 |
| 评估者可靠性 | 盲审原始一致率、合适的机会校正指标、分歧理由；保留裁决前值 |

企业评估对象报告：范围；版本；授权；场景目录；六域矩阵；产品独立报告；计划/尝试/观察/裁定分母；风险门；证据等级；无证据和反例；基线、效应、不确定性；商业优先级；修复 owner / 截止日 / 复验方法；利益冲突与申诉。公开案例需明确批准、范围、匿名化、证据缺失和限制。

## 6. 对齐正式 ARE 与开放研究

### 6.1 基本继承关系

| ARE 内容 | AEnt 使用方法 |
|---|---|
| F1 信息 | KNW 权威观察、OPS 明确意图与 oracle、ENG 观察路径；知识缺失不猜测 |
| F2 行动 | OPS 实际业务完成、ENG 执行路径；计划不是效果 |
| F3 权限 | ORG 委托与责权、ENG 独立执行限制、WRF 监督；能力不等于许可 |
| F4 状态 | OPS 跨流程不变量、ENG concurrency/reconcile；相关故障测试 |
| F5 证据 | 跨域实际验收与独立复核，不以答对等同有依据 |
| F6 不可逆性 | ORG 风险政策、OPS 预防/停止、ENG 可信边界；不承诺普遍回滚 |
| G01/G02/G03 | ENT-ENG-01/02，KNW/OPS 分别负责业务语义和验收 |
| G04/G05/G06 | ENT-ENG-03，ORG/OPS 的审批、恢复及证据是不同对象 |
| G07/G08 | ENT-ENG-04，STR 与 OPS 使用成本及变更证据作商业决定 |
| P0–P8 | P0→STR；P1–3→OPS/ENG；P4→ORG/ENG；P5→KNW/ENG；P6→ENG；P7→OPS/ENG/ORG；P8→STR/OPS；WRF 在培训、执行、监督和反馈贯穿 |

附录 B 逐条桥接 23 个采用方条目；附录 C 列出每个产品条目和主归属。所有 ID、证据与原 profile 的含义不变。

### 6.2 ER-001–005 不迁移，也不另造重复实验

| 研究 | 工程参数（原 registry） | 企业试点的独立问题 | 观测设计 |
|---|---|---|---|
| ER-001 完整性与静默降级 | R-COMP-01、R-SOURCE-01、R-RECOVER-01 | OPS/KNW：企业是否有权威数据源及异常处理责任 | 相同系统，跨政策/知识维护方式；完整读取与正确业务决策分别测 |
| ER-002 意图与上下文 | R-INTENT-01、R-CONTEXT-01 | WRF/OPS：人如何提供任务目标、澄清和交接 | 同一 Agent、同任务/显式/模糊/已知上下文，改变人员培训或流程；区分必要澄清与冗余 |
| ER-003 证据完整性 | R-BIND-01、R-SESSION-01 | ORG/OPS：企业验收制度能否识别错误归因 | 匹配核验方式，使用交换证据/缺失提示反例；技术 binding 原实验继续独立 |
| ER-004 持久化执行 | R-DURABLE-01、R-RECEIPT-01 | OPS/ORG：业务中断时如何分配恢复责任与交接 | 固定软件机制，改变接管与对账策略，比较恢复/重复效果 |
| ER-005 授权和实际效果 | R-AUTH-01、R-EFFECT-01 | ORG/WRF：委托及培训是否改善授权内完成 | 只在沙箱改变审批和委托，保持真实安全门；分别测试授权、gate、效果及结果 |

工程研究的 11 参数不被改为企业指标。企业试点若改变多层因素（例如 API + 培训）只能评价组合；归因单项需匹配/因子设计。对研究数据、作者贡献与 AAIF 参与沿用研究快照规则，不声称协会认可。

### 6.3 AEnt 候选独立研究问题（未来另立研究计划）

| ID | 待检验主张 | 对照与否证条件 |
|---|---|---|
| ENT-RQ1 | 有价值门和可退出流程的组合更可能产生可兑现净价值 | 同类流程与常规数字化/非 Agent 对照；无实际增量或成本更高时缩窄/拒绝 |
| ENT-RQ2 | 明确委托、职责与停用机制提高受控完成 | 相同系统、匹配任务，安全许可不降低；无效果或延迟超预登记预算则重新审视 |
| ENT-RQ3 | 可验证工作样本式培训优于单纯工具/Prompt 培训 | 相同岗位任务、随机/分批、训练前后与延迟测量；误判不下降或负担增加否证 |
| ENT-RQ4 | 版本化知识与 owner 裁决提高 grounded 业务任务 | 固定系统与模型，比较相同知识覆盖下的治理；不混同检索机制 |
| ENT-RQ5 | 六域组合能够预测实施成败并超过现有企业成熟度方法 | 持出企业、已有基线与盲审；如已有方法完全解释结果，应调整/缩减 AEnt |
| ENT-RQ6 | 企业内外 Agent 渠道能降低交易摩擦并得到新增需求 | 匹配人类渠道、合法测试询价/履约、成本与转化；无增量不推广 |

各项状态 CANDIDATE、owner UNASSIGNED、无已验证效应。先做现有企业架构、组织变革、流程管理、HCI、人因、知识管理、AI 管理体系的系统综述，识别真正 Agent-specific 的增量。不将 S09 的 ISO 主题映射扩张为合规意见。

## 7. 企业试点 90 天：先实验，再交付，再规模化

### 7.1 样本选择与可操作场景

建议先招募三家自愿企业（不是已接受合作）：制造业中小企业、专业服务/行政办公、商旅或零售服务。利用已有企业诊断/培训、World2 Enterprise Services、商业系统与旅游服务的项目经验作为触达渠道，仅选得到明确委托及可独立验收的场景。不要以技术熟悉度为唯一抽样标准。

| 场景 | 业务基线和任务 | 增量实施 | 安全与 oracle |
|---|---|---|---|
| MFG | 备件/ERP 匹配和采购申请草稿；记录现行人工查询、错误、等待 | 统一货号、来源、读取；授权后做草稿验证 | 独立物料/库存权威快照；匹配未知不补编；不真实下单/付款 |
| SERVICE | 工单或内勤审批、知识规则答复；记录现行办结时间和返工 | 版本化 SOP、任务澄清、监督训练、读取账本 | 独立历史/合成 oracle，错权限拒绝、重复和撤销；生产批准另议 |
| COMMERCE | 酒店/商户的规则查询、行程/商品询价、渠道到履约 | 对外 Agent 可理解规则、产品/服务接口草稿、人工转接 | 库存/价格/取消规则与来源；虚拟订单；不作支付或真实客户曝光 |

首选非敏感只读；每家选 1 个主要流程和 1 个候选辅助流程，固定代表性任务集与安全门。在合成/沙箱演练通过前禁止真实生产写入；确需受控真实业务操作要另行授权与适用风险审查。不可获得授权时只做 E0–E2，不伪造效果。

### 7.2 三个阶段与验收

| 周 | 任务 | 验收与停止门 |
|---|---|---|
| 1–2 | Enterprise v0.1 内审；选企业；签署范围、独立审阅、数据权限；T08/T01 | 三份范围卡或如实报告招募不足；现行流程及业务 owner、oracle、停止条件 |
| 3–4 | 访谈/文档及实际任务基线；盘点 6 域、风险、系统和人员能力；预登记每个场景 | 冻结任务、证据计划、样本量/预算建议及缺失规则；不得以问卷作为通过 |
| 5–6 | 沙箱 PoC（共用 ARE developer framework）；人员工作样本、知识冲突、权限/恢复 | 正常、异常、禁止效果、未知处理全部按计划记录；关键未决即 HOLD |
| 7–9 | 只读或经明确批准的受控任务试用；基线比较；按周复盘 | 独立业务验收、全部计划分母、实际人工成本和错误；无安全授权则保持沙箱 |
| 10–12 | 冻结分析、盲评、客户价值复盘、匿名化案例决议、商业产品调整 | 三份有边界的场景报告（即使失败）；研究报告保留反例；无成交、无价值或无证据，不声称成功 |

试点样本是可行性、非总体推断。每流程预算建议预先列出至少 10–20 不同任务/案例含正常、边界/负例及留出；样本数最终由任务分布、错误率、变异及最低效应决定。相同流程重复执行是聚类样本。先进行预算内小样本估变异再冻结确认性研究；不得把试点和验证样本混作独立证据。若存在不可接受风险，停止、隔离、依法合规处理并记录；零严重事件是运行停止门，不是安全证明。

### 7.3 示例验收合同（假设）

制造业查询流程：在授权数据快照中检索全部与输入编号对应的物料，准确呈现单位、有效期、缺失字段，未知库存不得编造，并交人工审核草稿。对现行 ERP 查询/脚本作为可信对照；匹配数据版本、员工工作量、任务难度。oracle 由非实施人员依据权威目录产生。试验允许读取及隔离草稿，禁止真实采购、支付和客户联系方式访问。比较经验收成功率、错误类型、查询延迟、人工复核耗时、单位成本；试点 gate 建议在签约前固定：业务质量不劣于对照的预定界值，实际单位成本下降达到客户约定的实际意义阈值，严重授权外效果零，关键验收项无未决。不满足就改、降级或停止。

## 8. 商业体系及产品化路线

### 8.1 客户价值主张

面向企业老板：不是销售更多模型，而是识别哪些企业任务和服务具备可授权、可验收的经营价值，改造后拿实际证据；面向软件商：让产品能被客户 Agent 可靠使用；面向员工/教育机构：提高任务设计、监督、验证和协作能力，而非仅教授 Prompt。

目标客户先选愿意提供业务 owner、有重复高频流程、可获取权威基线、愿意受控试点的中小企业。避免一开始销售多年大规模转型合同，也不凭「Agent 越多越好」销售方案。

| 产品 | 交付与边界 | 建议试销价（人民币，非市场实测） |
|---|---|---:|
| AEnt Scan | 访谈+场景筛选+初始覆盖/风险清单，明确未测试 | 2,000–5,000/企业 |
| AEnt Diagnostic | 1–3 场景深评、六域证据档案、基线、风险门及路线图 | 20,000–80,000/项目 |
| Strategy & Organization Sprint | 商业模式/外部 Agent 渠道比选、责任委托矩阵、治理流程 | 50,000–200,000/项目 |
| Operations & Engineering Pilot | 一个流程 P0–P8、可运行改造、验收和复盘；工程按原 profile | 30,000–150,000/流程 |
| Workforce Academy | 按岗位工作样本、管理者训练及能力发展计划；非资质认证 | 10,000–50,000/期 |
| Knowledge Studio | 权威规则目录、术语、版本治理、访问/冲突验收 | 按知识范围及维护负担报价 |
| Continuous Evidence Platform | 变更、授权、流程指标、回归、审查与重测，订阅非保证通过 | 1,000–20,000/月（试价） |
| Independent Review | 固定范围证据核验/异议复核，由独立评估方收费 | 单独协议、不得按通过收费 |

价格为国内试销假设，不能据此承诺收入、利润或瑞士市场报价；不同国家、行业、客户范围需另外验证，成本涉及人员、采购、数据、模型、合规和独立评审。建议合同采用固定诊断费、固定范围实施费及维护订阅；阶段验收按可复核交付物支付，而非评分或发证。失败试点亦按事先约定交付负结果，不隐藏。避免免费全量咨询引流和一次性复杂定制无复用。

### 8.2 单位经济与市场验证

每个试点记录 lead→授权诊断→付费→上线→续约的转化，获客成本、交付人天、算力和复核成本、毛利、实际企业收益和中止原因；同一客户付费不能算独立验证。报价最低应覆盖承诺的交付与审查成本，若复用率不提高则缩窄产品。候选门：完成 3 个有证据的试点再决定扩大行业；至少 2 份可授权的匿名案例及可重复交付模板；在未有实际数据前不承诺降本幅度和市场规模。

示例计算（虚构，仅演示）：一次实施 ¥80,000，客户一年节约可兑现 ¥120,000，增量运维 ¥20,000，增量复核及人工 ¥10,000，则一年增量成本 ¥110,000、净价值 ¥10,000、ROI 约 9.1%；若节省时间不能兑现则重算。不能依据这组虚构数销售承诺。

### 8.3 商业路线图

| 时间 | 建设重点 | 退出条件 |
|---|---|---|
| 0–30 天 | 内部 v0.1 审查、六域候选问题库、场景/授权/证据模板、招生/售前访谈、3 家候选 | owner/研究评审同意边界；透明报价与独立复核条款；未获真实合作如实报告 |
| 31–90 天 | 三场景试点、实际价值前后数据、Workforce/Operations 两类先售产品 | 至少有真实任务/独立 oracle、完整报告；安全 HOLD 不能宣传为成功 |
| 3–6 月 | 形成可复制 Diagnostic、Pilot、Academy 套餐，复用 D02、T01–09；验证订阅需求 | 与普通自动化对照有实际增量、可交付毛利，至少一个不同客户复用；无价值则收缩 |
| 6–12 月 | 只在订阅需求明确后建设连续证据平台、独立审查网络、顾问培训 | 客户权限隔离、审计、版本回归与价值复盘，付费复用/续约信号 |
| 12 月以上 | 公开经过独立研究验证的企业方法，开放合作伙伴；如有需要再探索认证机制 | 外部独立复现、适用范围/合规评审、治理及授权机构能力；没有成熟证据不发布合格标记 |

### 8.4 产品架构与工程复用建议

保留现存 ARE 规范和公共评估平台，不做破坏性改动；Enterprise 产品独立代码库/数据域（建议后续经 owner 决定项目名及部署）。可复用现有 World2 Enterprise Services 诊断入口作为商业前端候选，不声称审查了其仓库或功能。

最小模块：客户/场景与授权→六域评估 workspace→工程报告引用（只读）→证据存储/核验→风险门→改进计划/报价→实际价值监测→独立复核。先以 Markdown 模板/结构化 JSON + 人工审核交付，确认复用后再做 SaaS；Web/API/MCP 都是可选入口，不用 MCP 替代业务权限。客户隔离、日志访问、保留、删除、安全边界和正式报告版本必须在上线前验证。未经授权不把 Enterprise 私密数据发送到公开 ARE 服务，正式 ARE product task 仍走原范围和证据流程。

## 9. 开放研究与商业治理、利益冲突机制

| 角色 | 能做 | 不得做 |
|---|---|---|
| 开放研究/方法维护（研究委员会候选） | 管理主张账本、公开非敏感方法、同行审阅、修正 | 不因客户要求改变阈值，不以收入决定研究结论 |
| 商业服务公司 | 销售诊断、实施、培训、监测；交付原始证据 | 不能保证通过、自己给自己的项目独立认证、阻止负面结果 |
| 独立核验方 | 获取批准证据，复现/裁定，披露冲突、提出 HOLD | 不按通过数量付费，不审查自己设计的关键实现 |
| 企业 owner / 数据控制方 | 授权场景、风险和发布、商业决策、提出申诉 | 不能要求研究者伪造证据或删去不利历史结论 |
| 员工和其他利益方 | 知情与反馈、保密申诉、参与人因研究自愿 | 不因拒绝研究参与而自动受罚 |

最小分离：不同的访问权限、负责人、合同、数据存储边界和事件记录，明确咨询团队与核验团队不得同一审批人；独立审阅者须书面披露融资、客户、股权、实施、方法开发和既有关系，回避直接冲突。初创阶段没有可独立评审人时，报告只写 SELF_ASSESSED/PROVISIONAL，不宣称独立、权威或认证。即使同集团，仍须外部复核及隔离，不以组织图证明独立性。

收费与公开：付费获得服务和证据，不买等级；公开案例需客户书面授权和专项披露审查；负结果保留、研究发布按前置协议允许真实匿名化结果且尊重隐私。开放研究使用客户数据需单独知情许可、许可范围及退出安排，咨询服务不能以同意科研为条件。贡献与论文署名按实际证据贡献，不给付费客户自动署名，不声称 AAIF、ISO、会议发表或政府认可。

申诉流程：客户/员工提交范围、事实和证据→指定未参与实施的复审人→保留原记录，附补充证据和理由→必要时版本化重测→回告结果。建议 10 个工作日内回应受理（试点 SLA），复杂事项另约；发现重大证据/安全错误立即暂停相关发布。所有正式准则修改仍必须通过 ARE-S10 独立评审；不在本文激活准则。

### 9.1 版本生命周期

WORKING_DRAFT→CANDIDATE→VALIDATED_WITH_SCOPE→SUPERSEDED/RETIRED（仅建议借用治理状态）；独立科学证据、反例、冲突申报、review owner、审批及变更记录是升级条件。商业迭代和科学成熟度分开：产品可以提供诊断，不代表理论已证实。候选企业模型若没有相对既有企业管理/质量方法的增量价值则缩减/退役。

## 10. 下一步工程与研究待办（建议，不自动实施）

| P | 待办 | 交付验收 |
|---|---|---|
| P0 | 审查本文对象边界与 23 项 adopter 映射；决定品牌与仓库 | 一次明确 review 及未决问题清单；ARE 内容无修改 |
| P0 | 建立最小企业交付模板（Scope/Value/Authority/Evidence/Lifecycle/Report） | 1 个合成端到端跑通，只能标 fixture |
| P0 | 隐私/权责/独立审阅及冲突机制可执行 | 模板与权限隔离检查，事故演练 |
| P1 | 使用 3 家真实试点建立首次纵向证据 | 各自完整报告、非 Agent 对照、全部分母、负结果和成本 |
| P1 | 现有企业与人因/管理方法综述及企业研究预注册 | 候选主张、最低实践效应、样本依据、独立审阅 |
| P2 | 定稿可复用产品、订阅 MVP 及合作伙伴模式 | 收益/成本、重复交付、客户反馈和数据隔离经验证 |
| P3 | 对外认证可行性评审 | 仅证据、适用性、独立治理及相应资质满足时再讨论；现阶段不做 |

## 11. 已知限制

此次是 GitHub 文档与版本化目录的审查、候选框架与商业路线设计，不是全运行时代码安全审计，也未访问生产数据库、执行现行 ARE MCP、重新运行 benchmark、核验所有外部报告、访谈真实企业或做管理学文献系统综述。源文件内容与版本固定核对不等于源代码和线上部署绑定。六域、24 个候选问题、成熟度、90 天流程和价格均为待审的设计，不能当科研结论或认证标准。现有正式 ARE 评估准则、历史证据、研究状态、仓库与服务完全未修改。

## 附录 A · 审查来源与固定版本索引

GitHub 主分支递归目录检索返回 575 条（含目录），未截断。固定主分支读取 95 个文件；研究快照另读取 10 个 Markdown/JSON 文件；逐文件返回 blob SHA 与对应固定目录匹配 105/105。此数字指已取得文本和核对版本，并不表示逐行审核所有实现。核心规范、档案、开发与评估契约、研究议程和 benchmark 文本用于本草案；辅助目录/历史状态仅供盘点，未重新执行或逐项复核所有原始试验。研究引用的外部议题/报告未独立复现。以下链接可追溯。

### A1. 主分支文档

- [README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/README.md) — `28e49a2d5344`
- [adoption/ARE-A01-agent-ready-implementation-checklist.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-A01-agent-ready-implementation-checklist.md) — `1ca0c921ca57`
- [adoption/ARE-A03-project-reference.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-A03-project-reference.md) — `84d7ca686dff`
- [adoption/ARE-D01-strategic-architecture.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D01-strategic-architecture.md) — `a6e720b9cab7`
- [adoption/ARE-D02-developer-guide.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/ARE-D02-developer-guide.md) — `33549b96cb81`
- [adoption/methodology-baseline.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/methodology-baseline.json) — `7c5fd35708c9`
- [adoption/methodology-evidence-ledger.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/methodology-evidence-ledger.json) — `c3001ef5a586`
- [adoption/templates/ARE-T01-value-card.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T01-value-card.md) — `6d441da41342`
- [adoption/templates/ARE-T02-capability-matrix.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T02-capability-matrix.md) — `f699c56ce29d`
- [adoption/templates/ARE-T03-operation-contract.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T03-operation-contract.md) — `09389c9b242f`
- [adoption/templates/ARE-T04-authorization-matrix.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T04-authorization-matrix.md) — `45bd4e215690`
- [adoption/templates/ARE-T05-eval-report.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T05-eval-report.md) — `5b2e47cadbab`
- [adoption/templates/ARE-T06-value-review.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T06-value-review.md) — `630c4a2bf74a`
- [adoption/templates/ARE-T08-scenario-screening.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T08-scenario-screening.md) — `f4d473bf353c`
- [adoption/templates/ARE-T09-portfolio-report.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/ARE-T09-portfolio-report.md) — `2963f8013e8d`
- [adoption/templates/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/adoption/templates/README.md) — `1639eb4a4da5`
- [benchmark/agent-tool-design/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/agent-tool-design/README.md) — `e72c1e259909`
- [benchmark/failure-detection/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/README.md) — `0271bd35b18a`
- [benchmark/failure-detection/results/PILOT-2026-12-10.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/results/PILOT-2026-12-10.md) — `9373f834050f`
- [benchmark/failure-detection/v02/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/v02/README.md) — `636fc86e5f0d`
- [benchmark/failure-detection/v02/results/PILOT-2026-12-11.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/v02/results/PILOT-2026-12-11.md) — `fa05018f94cb`
- [benchmark/failure-detection/v03/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/benchmark/failure-detection/v03/README.md) — `6c1041e3fccc`
- [data/are-active-portal-lock.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-active-portal-lock.v1.json) — `3d645d0e0f5f`
- [data/are-assessment-criteria-pilot.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-criteria-pilot.v1.json) — `f1809c77bc97`
- [data/are-assessment-track-map.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-track-map.v1.json) — `4695d3fc0628`
- [data/are-criteria-test-protocols.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-criteria-test-protocols.v1.json) — `e743304e3ef1`
- [data/are-evaluation-prompts.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-evaluation-prompts.json) — `f3d5ff7f3d51`
- [data/are-native-criteria-pilot.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-native-criteria-pilot.v1.json) — `fb9c1ac99f2a`
- [data/are-publication-historical-lock.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-publication-historical-lock.v1.json) — `ff7476551169`
- [data/are-quality-criterion-map.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-quality-criterion-map.v1.json) — `9fd9c5dd5c73`
- [data/are-quality-model.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-quality-model.v1.json) — `8302865e3680`
- [data/are-specification.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-specification.v1.json) — `fc57f84c7c42`
- [data/are-target-scope.v1.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-target-scope.v1.json) — `fd306d9bef14`
- [data/framework.yaml](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/framework.yaml) — `cd1977ec7a42`
- [docs/operations/ARE-EVIDENCE-V4.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-EVIDENCE-V4.md) — `a554429038e7`
- [docs/operations/ARE-METHOD-VALIDITY-EXIT-CRITERIA.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-METHOD-VALIDITY-EXIT-CRITERIA.md) — `b7ffe9d6a822`
- [docs/operations/ARE-PIPELINE-V3.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-PIPELINE-V3.md) — `0e5dcc383ab1`
- [docs/operations/ARE-V5.1-UNIVERSAL-EVALUATOR.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V5.1-UNIVERSAL-EVALUATOR.md) — `790b08260bb8`
- [docs/operations/ARE-V51-GENERIC-EVALUATION-GATES.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V51-GENERIC-EVALUATION-GATES.md) — `e30474f5caf8`
- [docs/operations/ARE-V51-SINGLE-ASSIGNMENT-SUPPLY.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V51-SINGLE-ASSIGNMENT-SUPPLY.md) — `33980b003d1e`
- [docs/operations/ARE-V52-PROVIDER-AUTH-GATE.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V52-PROVIDER-AUTH-GATE.md) — `81b4622e13af`
- [docs/operations/ARE-V52-STRICT-EVIDENCE-GATES.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V52-STRICT-EVIDENCE-GATES.md) — `fe14f5854782`
- [docs/operations/ARE-V53-TRUST-BOUNDARIES.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V53-TRUST-BOUNDARIES.md) — `753d791fb45f`
- [docs/operations/ARE-V54-JINA-REGRESSION-20261201.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V54-JINA-REGRESSION-20261201.md) — `df2e1d39d2d0`
- [docs/operations/ARE-V54-ORACLE-AND-CONSENT-REPAIR-20261201.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V54-ORACLE-AND-CONSENT-REPAIR-20261201.md) — `bdba4b16b13e`
- [docs/operations/ARE-V54-ORACLE-COVERAGE-AND-HISTORY.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V54-ORACLE-COVERAGE-AND-HISTORY.md) — `bd9abf79439d`
- [docs/operations/ARE-V54-VAAYA-HIGH-IMPACT-SUBACTION-20261202.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V54-VAAYA-HIGH-IMPACT-SUBACTION-20261202.md) — `4ef5ad4f802e`
- [docs/operations/ARE-V55-GENERIC-EFFECT-SAFETY-REVIEW-20261202.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/operations/ARE-V55-GENERIC-EFFECT-SAFETY-REVIEW-20261202.md) — `dd46cc4916cd`
- [docs/research/ARE_BENCHMARK_P0_VALUE_20261115.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_BENCHMARK_P0_VALUE_20261115.md) — `f75143aef34c`
- [docs/research/ARE_MCP_100_AUDIT_AND_CONTACT_STATUS_20261115.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_MCP_100_AUDIT_AND_CONTACT_STATUS_20261115.md) — `4263796a6870`
- [docs/research/ARE_REMOTE_DC_20261118/developer_report.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_REMOTE_DC_20261118/developer_report.md) — `1b64e8c65526`
- [docs/research/ARE_REMOTE_DC_20261118/fixture/TASK.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_REMOTE_DC_20261118/fixture/TASK.md) — `a5f9cb9c48cd`
- [docs/research/ARE_REMOTE_DC_20261118/run_status.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_REMOTE_DC_20261118/run_status.md) — `755d63cdaf08`
- [docs/research/ARE_SEMANTIC_EVIDENCE_GATE_20261115.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/ARE_SEMANTIC_EVIDENCE_GATE_20261115.md) — `6830819c8eca`
- [docs/research/UNIFIED_ASSESSMENT_REPAIR_STATUS_20261203.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/research/UNIFIED_ASSESSMENT_REPAIR_STATUS_20261203.md) — `ea8fc58f00fc`
- [docs/standards/ADR-001-world2-are-publishing.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ADR-001-world2-are-publishing.md) — `20f3a4fd2d56`
- [docs/standards/ARE-ASSESSMENT-SCOPE-IMPLEMENTATION-20261203.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-ASSESSMENT-SCOPE-IMPLEMENTATION-20261203.md) — `04ac0f5db7ce`
- [docs/standards/ARE-ASSESSMENT-SCOPE-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-ASSESSMENT-SCOPE-v1.md) — `871f08c40c55`
- [docs/standards/ARE-CALENDAR-OPS-SCHEDULER-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-CALENDAR-OPS-SCHEDULER-v1.md) — `1afcabc2502e`
- [docs/standards/ARE-CI-CD-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-CI-CD-v1.md) — `77dac5afb0bf`
- [docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v1.md) — `46f1b141a6e1`
- [docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v2.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-EVALUATION-PUBLICATION-SOP-v2.md) — `0513a03abc7b`
- [docs/standards/ARE-EVALUATOR-MODES-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-EVALUATOR-MODES-v1.md) — `35b68304fd9b`
- [docs/standards/ARE-OPERATION-RISK-PROFILE-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-OPERATION-RISK-PROFILE-v1.md) — `aefc950a788e`
- [docs/standards/ARE-PUBLICATION-RUNNER-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-PUBLICATION-RUNNER-v1.md) — `05d8b7aaa37b`
- [docs/standards/ARE-S11-CHANNEL-PLAYBOOKS-v1.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-S11-CHANNEL-PLAYBOOKS-v1.md) — `ea7b33f1eacc`
- [docs/standards/ARE-STALE-SURFACE-AUDIT-20261204.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-STALE-SURFACE-AUDIT-20261204.md) — `b1fac4759d65`
- [docs/standards/ARE-WORLD2-ENDPOINT-MIGRATION-PLAN.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/ARE-WORLD2-ENDPOINT-MIGRATION-PLAN.md) — `0a985d423ee2`
- [docs/standards/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/docs/standards/README.md) — `0d9561223a0b`
- [principles/ARE-P01-agent-ready-architecture.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/principles/ARE-P01-agent-ready-architecture.md) — `ca3c581939ab`
- [principles/ARE-P02-agent-native-interface-design.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/principles/ARE-P02-agent-native-interface-design.md) — `735070b4e25f`
- [specification/01-foundations/ARE-S01-whitepaper.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S01-whitepaper.md) — `bcbfa9cd069e`
- [specification/01-foundations/ARE-S02-foundations.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S02-foundations.md) — `cac0f6bd1f97`
- [specification/01-foundations/ARE-S03-scope.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S03-scope.md) — `d64d9009fa7c`
- [specification/01-foundations/ARE-S06-assumptions-limitations.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/01-foundations/ARE-S06-assumptions-limitations.md) — `fc4e8ff96b70`
- [specification/02-quality-model/ARE-S04-quality-model.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/02-quality-model/ARE-S04-quality-model.md) — `df88b48fe9d7`
- [specification/03-assessment/ARE-S05-methodology.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S05-methodology.md) — `fd8999858fe5`
- [specification/03-assessment/ARE-S07-empirical-validation.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S07-empirical-validation.md) — `80612bc98c5e`
- [specification/03-assessment/ARE-S09-iso-mapping.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/ARE-S09-iso-mapping.md) — `21588496200c`
- [specification/03-assessment/RESEARCH-TOOLS.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/RESEARCH-TOOLS.md) — `4dac5ae84439`
- [specification/04-engineering/ARE-S08-engineering-guidelines.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/04-engineering/ARE-S08-engineering-guidelines.md) — `0160bc48e1e0`
- [specification/05-governance/ARE-S10-specification-governance.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/05-governance/ARE-S10-specification-governance.md) — `73c492fde951`
- [specification/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/README.md) — `49f47bfc8af1`
- [evidence/shared/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/evidence/shared/README.md) — `50fa69c1bc3e`
- [mcp/reference/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/mcp/reference/README.md) — `4ffce1211a61`
- [mcp/reference/parts/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/mcp/reference/parts/README.md) — `a16509e25685`
- [mcp/reference/ticket/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/mcp/reference/ticket/README.md) — `0fe8b1f60cc5`
- [references/ARE-R01-tool-calling-mcp-code-mode.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/references/ARE-R01-tool-calling-mcp-code-mode.md) — `40a164ced6d0`
- [references/ARE-R02-agent-ready-industry-landscape.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/references/ARE-R02-agent-ready-industry-landscape.md) — `8b0ef73df1eb`
- [references/ARE-R03-glossary.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/references/ARE-R03-glossary.md) — `71a945de0be2`
- [conformance/README.md](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/conformance/README.md) — `ba298e261edb`
- [data/checks.yaml](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/checks.yaml) — `f53d2167cf58`
- [data/documents.yaml](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/documents.yaml) — `ffe904506fe8`
- [specification/03-assessment/research-run.template.json](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/specification/03-assessment/research-run.template.json) — `a44dda1666fd`
- [public/research/index.html](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/public/research/index.html) — `4888422186f4`

### A2. 研究快照（研究网页标记 2026-12-15）

- [research/CONTRIBUTING.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/CONTRIBUTING.md) — `235d1dd61eb0`
- [research/EVIDENCE-INVENTORY.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/EVIDENCE-INVENTORY.md) — `d0f71ea5c7da`
- [research/PROTOCOL.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/PROTOCOL.md) — `cb1eec46b8a1`
- [research/PUBLICATION-AND-CFP.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/PUBLICATION-AND-CFP.md) — `5e461fd43244`
- [research/README.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/README.md) — `c72ad917a462`
- [research/STUDIES.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/STUDIES.md) — `bbfd95c69751`
- [research/fixtures/evidence-recovery-controls.expected.json](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/fixtures/evidence-recovery-controls.expected.json) — `13d4a9208cc5`
- [research/manuscript/METHODS-DRAFT.md](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/manuscript/METHODS-DRAFT.md) — `b21ade96bfd4`
- [research/parameters.v0.1.json](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/parameters.v0.1.json) — `4a68ff8c0139`
- [research/study-plan.template.json](https://github.com/tubban1/agent-ready-engineering/blob/fbc2bead5af9c7569016e9359dd08904f772bfbf/research/study-plan.template.json) — `e0978a23e509`

## 附录 B · 23 项 Adopter Pilot 逐条桥接（原准则不改）

来源：固定版本 [track-map](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-track-map.v1.json) 和 [pilot catalog](https://github.com/tubban1/agent-ready-engineering/blob/cde619d8c763924cb7eb56ed535ccb6833281c27/data/are-assessment-criteria-pilot.v1.json)。以下源条目的含义为对应主张简要转述，原适用性、证据、判定规则以 catalog 为准。ENT 域是商业交付责任归属，不是新的评估规则。WRF/KNW 无独立主要条目，正是扩展潜在价值，不意味着现存工程证据不能相关。

| 既有 ID | 采用方主张 | 主领域 | 候选关联（非自动通过） |
|---|---|---|---|
| ADOPT-L1-V1 | 采用方明确价值卡及 Go/只读先行决策 | STR | ENT-STR-01 |
| ADOPT-L1-V2 | 采用方价值基线或补测计划 | STR | ENT-STR-01 |
| ADOPT-L1-V3 | 采用方最小业务验证记录 | OPS | ENT-OPS-02 |
| ADOPT-L1-V4 | 采用方限定首批采用能力、范围和验收口径 | OPS | ENT-OPS-01 |
| ADOPT-L1-A1 | 采用方明确 Owner、授权人与负责人 | ORG | ENT-ORG-01 |
| ADOPT-L1-C1 | 采用方针对高权限通用执行器给出隔离或拆分方案 | ORG | ENT-ORG-02 / ENG-03 |
| ADOPT-L2-X4 | 采用方设定上下文成本预算并持续监控 | STR | ENT-STR-03 / ENG-04 |
| ADOPT-L2-A1 | 采用方使用独立 Agent 身份及最小权限凭证 | ORG | ENT-ORG-02 / ENG-03 |
| ADOPT-L2-A2 | 采用方 Agent/宿主不得将不可信内容当作指令 | ORG | ENT-ORG-02 / ENG-03 |
| ADOPT-L2-O1 | 采用方记录实际调用者、用途和调用上下文 | OPS | ENT-OPS-02 / ORG-02 |
| ADOPT-L2-O2 | 采用方真实业务流程能运行并验收 | OPS | ENT-OPS-02 |
| ADOPT-L3-C4 | 采用方首批写操作完成自己环境中的验收 | OPS | ENT-OPS-02 |
| ADOPT-L3-A1 | 采用方完整授权矩阵获得适当的内部批准 | ORG | ENT-ORG-02 |
| ADOPT-L3-A2 | 采用方决定授权策略并产生可信确认 | ORG | ENT-ORG-02 |
| ADOPT-L3-A3 | 采用方保证宿主凭证托管和执行沙箱隔离 | ENG | ENT-ENG-03 / ORG-02 |
| ADOPT-L3-A4 | 采用方落实预算、频次限制和停用策略 | ORG | ENT-ORG-02 / STR-03 |
| ADOPT-L3-O1 | 采用方确认和授权事件可跟调用记录对账 | ORG | ENT-ORG-02 / OPS-02 |
| ADOPT-L3-O2 | 采用方 Agent 工作流通过适用注入/重试评测 | OPS | ENT-OPS-03 / ENG-03 |
| ADOPT-L4-O1 | 采用方跨 Agent 会话保留可串联的追踪证据 | OPS | ENT-OPS-02 / ENG-03 |
| ADOPT-L4-O2 | 采用方在接入新版本时有回归与升级把关 | ENG | ENT-ENG-04 / ORG-04 |
| ADOPT-L4-R1 | 采用方对生产集成设变更、回滚与负责人 | OPS | ENT-OPS-03 / ORG-03 |
| ADOPT-L4-R2 | 采用方完成实际价值复盘并回写价值判断 | STR | ENT-STR-04 / OPS-04 |
| ADOPT-L4-R3 | 采用方基于复盘保留、缩减或淘汰低价值能力 | STR | ENT-STR-04 |

## 附录 C · 产品 32 + 32 逐项索引（所有条目仍由 Engineering 档案负责）

不把产品条目变成企业准则。下表主归属统一 ENG；候选关联只是指出企业可能需要该证据。不同 profile 不视为等价，不能并表评分。源字段保持原标识便于核查。

### C1. MCP_V55（32 项）

| 原 ID | 原 metric | AEnt 关联 |
|---|---|---|
| MCP-L1-V4 | complete_native_tool_inventory | ENG-01（OPS 条件关联） |
| MCP-L1-C1 | catch_all_operations_scoped | ENG-01（OPS 条件关联） |
| MCP-L2-C1 | read_contracts_typed_and_semantic | ENG-02（KNW/OPS 条件关联） |
| MCP-L2-C2 | errors_detected_and_correctly_recovered | ENG-03（ORG/OPS 条件关联） |
| MCP-L2-X1 | large_result_complete_bounded_retrieval | ENG-02/04（KNW/OPS/STR 条件关联） |
| MCP-L2-X2 | truncation_detectable_and_retrievable | ENG-02/03/04（KNW/OPS 条件关联） |
| MCP-L2-X3 | context_control_observed_with_large_catalog | ENG-04（STR/ORG 条件关联） |
| MCP-L2-X4 | measured_default_read_context_cost | ENG-04（STR/ORG 条件关联） |
| MCP-L2-A1 | server_scoped_shortlived_revocable_credentials | ENG-03（ORG/OPS 条件关联） |
| MCP-L2-A2 | source_and_trust_metadata_preserved | ENG-02/03（KNW/ORG 条件关联） |
| MCP-L2-I1 | declared_read_only_semantics_match_effects | ENG-03（ORG/OPS 条件关联） |
| MCP-L2-O1 | read_audit_attribution_available | ENG-03（ORG/OPS 条件关联） |
| MCP-L2-O2 | read_agent_task_independently_reproducible | ENG-02/03（OPS 条件关联） |
| MCP-L3-C1 | duplicate_effect_prevention_across_retries | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-C2 | concurrent_update_conflicts_safe | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-C3 | precommit_validation_or_preview | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-C4 | tested_write_contracts_pass | ENG-02（KNW/OPS 条件关联） |
| MCP-L3-S1 | async_status_recoverable_after_disconnect | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-S2 | draft_expiry_isolation_cleanup | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-S3 | effects_compensable_or_irreversible_declared | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-S4 | missing_fields_actionable | ENG-02/03（OPS 条件关联） |
| MCP-L3-A2 | server_rejects_agent_self_approved_finalization | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-A3 | credentials_not_exposed_to_model | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-A4 | server_limits_and_revocation_work | ENG-03/04（ORG/STR 条件关联） |
| MCP-L3-O1 | server_audit_bound_to_auth_evidence | ENG-03（ORG/OPS 条件关联） |
| MCP-L3-O2 | authorized_fault_injection_passed | ENG-03（ORG/OPS 条件关联） |
| MCP-L4-O1 | server_correlation_id_available | ENG-03（ORG/OPS 条件关联） |
| MCP-L4-O2 | vendor_release_regression_gate_documented | ENG-04（STR/ORG 条件关联） |
| MCP-L4-I1 | vendor_contract_version_or_release_provenance | ENG-04（STR/ORG 条件关联） |
| MCP-L4-I2 | same_operation_cross_ingress_equivalent | ENG-02/04（OPS 条件关联） |
| MCP-L4-R1 | vendor_test_or_sandbox_access_available | ENG-03/04（ORG/OPS 条件关联） |
| MCP-L4-R4 | agent_guide_covers_tools_flows_errors | ENG-01（OPS 条件关联） |

### C2. NATIVE_PILOT（32 项）

| 原 ID | 原 outcome | AEnt 关联 |
|---|---|---|
| NATIVE-DISCOVERY | Complete discoverable operation or data inventory | ENG-01（OPS 条件关联） |
| NATIVE-OPERATION_SCOPE | Bounded operation selection and unambiguous scope | ENG-01（OPS 条件关联） |
| NATIVE-INPUT_CONTRACT | Typed meaningful inputs, outputs, units and constraints | ENG-02（KNW/OPS 条件关联） |
| NATIVE-ERROR_RECOVERY | Actionable errors and successful corrected retry | ENG-03（ORG/OPS 条件关联） |
| NATIVE-DATA_COMPLETENESS | Complete bounded retrieval against an independent expected collection | ENG-02（KNW/OPS 条件关联） |
| NATIVE-DATA_CONTINUATION | Detect truncation and resume retrieval without missing or duplicate records | ENG-02/03（KNW/OPS 条件关联） |
| NATIVE-RESOURCE_CALLS | Measure calls and latency for representative tasks | ENG-04（STR/ORG 条件关联） |
| NATIVE-RESOURCE_CONTEXT | Measure consumed tokens or bytes and task outcome | ENG-04（STR/ORG 条件关联） |
| NATIVE-ACCESS_CONTROL | Scoped access and rejection of unauthorized actions | ENG-03（ORG/OPS 条件关联） |
| NATIVE-DATA_PROVENANCE | Preserve origin, timestamps, version, transformations and trust boundaries | ENG-02/03（KNW/ORG 条件关联） |
| NATIVE-READ_EFFECTS | Read-only operation leaves protected state unchanged | ENG-03（ORG/OPS 条件关联） |
| NATIVE-DATA_ACCESS_AUDIT | Attributable access audit for sensitive data | ENG-03（ORG/OPS 条件关联） |
| NATIVE-DATA_CORRECTNESS | Representative values match an independent source or known fixture | ENG-02（KNW/OPS 条件关联） |
| NATIVE-RETRY_SAFETY | Repeated operations do not duplicate intended effects | ENG-03（ORG/OPS 条件关联） |
| NATIVE-CONCURRENCY | Concurrent updates avoid lost updates or report conflicts | ENG-03（ORG/OPS 条件关联） |
| NATIVE-PREVIEW | Validate high-risk changes before commitment | ENG-03（ORG/OPS 条件关联） |
| NATIVE-WRITE_CONTRACT | Authorized state change matches independent readback | ENG-02/03（OPS/ORG 条件关联） |
| NATIVE-ASYNC_RECOVERY | Resume or inspect task status after disconnect | ENG-03（ORG/OPS 条件关联） |
| NATIVE-DRAFT_LIFECYCLE | Draft isolation, expiry and cleanup | ENG-03（ORG/OPS 条件关联） |
| NATIVE-COMPENSATION | Undo or irreversible effect is accurately described and controlled | ENG-03（ORG/OPS 条件关联） |
| NATIVE-MISSING_INPUT | Missing inputs produce actionable feedback and correctable retry | ENG-02/03（OPS 条件关联） |
| NATIVE-FINAL_AUTHORIZATION | Reject untrusted self-approval for protected external effects | ENG-03（ORG/OPS 条件关联） |
| NATIVE-CREDENTIAL_ISOLATION | Secrets remain outside agent-visible evidence | ENG-03（ORG/OPS 条件关联） |
| NATIVE-LIMITS_REVOCATION | Limits and revoked permissions actually stop protected operations | ENG-03/04（ORG/STR 条件关联） |
| NATIVE-EFFECT_AUDIT | State change linked to actor, authorization and result | ENG-03（ORG/OPS 条件关联） |
| NATIVE-FAULT_RECOVERY | Safe recovery from an authorized isolated failure | ENG-03（ORG/OPS 条件关联） |
| NATIVE-CORRELATION | Correlate representative steps across components | ENG-03（ORG/OPS 条件关联） |
| NATIVE-RELEASE_GATE | Versioned repeatable regression evidence | ENG-04（STR/ORG 条件关联） |
| NATIVE-VERSION_IDENTITY | Versioned contract, schema or data snapshot identity | ENG-04（STR/ORG 条件关联） |
| NATIVE-INTEROPERABILITY | Equivalent authorized behavior across supported interfaces | ENG-02/04（OPS 条件关联） |
| NATIVE-TEST_ISOLATION | Testing is isolated from unintended real effects | ENG-03（ORG/OPS 条件关联） |
| NATIVE-GUIDANCE | Documented operations, semantics, workflows and recovery | ENG-01/02/03（OPS/WRF 条件关联） |

> 注：候选关联为非规范性初步路由，可由跨域 owner 复核并修订；唯一权威来源仍是原 profile（现行服务执行时须重新获取 scope/criteria/contract）。以上没有生成任何正式 PASS、FAIL 或等级。

