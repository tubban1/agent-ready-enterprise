# Enterprise 架构、域边界与 adopter 映射

> 2026-12-21 · v0.1.0 · WORKING_DRAFT / NON-NORMATIVE / NOT_CERTIFIABLE。中文独立讨论稿；不改变 ARE 英文规范、正式评估、研究参数或历史证据。所有人员、结果、阈值、价格为计划或虚构示例，除明确标出来源外，未实际执行。

## 对象—机制—证据的区分

| 领域 | 对象与责任 | 与邻域分界 |
|---|---|---|
| STR | 价值链、战略组合、对外客户和资源 | 选择方案不等于组织授权、软件成功或实际盈利 |
| ORG | 责任、策略、委托、审批和治理 | 策略与实际执行边界分证；个人能力归WRF |
| OPS | 业务工作流、任务完成及交接 | 业务结果与工具结果分证；定价语义归KNW |
| WRF | 人的能力与可持续协作 | 工作样本与Agent性能分证，不自动做人事裁决 |
| KNW | 知识条目、权威、生效、冲突 | 数据/技术读取归ENG；业务使用效果归OPS |
| ENG | 软件、接口与数据（重叠视角） | 采用方治理、Agent自身性能独立 |

STR → ORG 与 OPS；ORG → WRF, KNW, ENG；WRF/KNW/ENG → OPS；OPS 收集独立业务效果反馈全部领域。依赖有回路，不是瀑布。共享 evidence_id 唯一；例如一次拒绝记录可支持组织策略是否执行、软件授权是否强制以及员工是否判断正确，但不是三个独立观察；员工实际判断另需观察，不能由工具拒绝推断。

## 23 个 adopter 条目（原主张与适用性以 ARE catalog 为准）
以下承接父框架附录 B（主域分解），不重划原产品/采用方 track。
| 既有 ID | 主域 | Enterprise 候选关联（非新判定） |
|---|---|---|
| ADOPT-L1-V1 | STR | ENT-STR-01 |
| ADOPT-L1-V2 | STR | ENT-STR-01 |
| ADOPT-L1-V3 | OPS | ENT-OPS-02 |
| ADOPT-L1-V4 | OPS | ENT-OPS-01 |
| ADOPT-L1-A1 | ORG | ENT-ORG-01 |
| ADOPT-L1-C1 | ORG | ENT-ORG-02 / ENT-ENG-03 |
| ADOPT-L2-X4 | STR | ENT-STR-03 / ENT-ENG-04 |
| ADOPT-L2-A1 | ORG | ENT-ORG-02 / ENT-ENG-03 |
| ADOPT-L2-A2 | ORG | ENT-ORG-02 / ENT-ENG-03 |
| ADOPT-L2-O1 | OPS | ENT-OPS-02 / ENT-ORG-02 |
| ADOPT-L2-O2 | OPS | ENT-OPS-02 |
| ADOPT-L3-C4 | OPS | ENT-OPS-02 |
| ADOPT-L3-A1 | ORG | ENT-ORG-02 |
| ADOPT-L3-A2 | ORG | ENT-ORG-02 |
| ADOPT-L3-A3 | ENG | ENT-ENG-03 / ENT-ORG-02 |
| ADOPT-L3-A4 | ORG | ENT-ORG-02 / ENT-STR-03 |
| ADOPT-L3-O1 | ORG | ENT-ORG-02 / ENT-OPS-02 |
| ADOPT-L3-O2 | OPS | ENT-OPS-03 / ENT-ENG-03 |
| ADOPT-L4-O1 | OPS | ENT-OPS-02 / ENT-ENG-03 |
| ADOPT-L4-O2 | ENG | ENT-ENG-04 / ENT-ORG-04 |
| ADOPT-L4-R1 | OPS | ENT-OPS-03 / ENT-ORG-03 |
| ADOPT-L4-R2 | STR | ENT-STR-04 / ENT-OPS-04 |
| ADOPT-L4-R3 | STR | ENT-STR-04 |

ENG 继续引用 32/32，不在此重新列产品准则；父框架已逐项索引。五个域保留 20 个候选能力；WRF/KNW 没有直接专属采用方条目，这是研究缺口，不代表其断言已证。

## ER研究关联
| 工程研究 | 企业独立因素 |
|---|---|
| ER-001 | OPS异常处理责任、KNW权威源及适用性 |
| ER-002 | WRF任务表达和监督、OPS流程意图/交接 |
| ER-003 | ORG/OPS独立验收制度、证据归因 |
| ER-004 | ORG/OPS业务接管与恢复职责 |
| ER-005 | ORG委托策略、WRF授权判断 |

固定工程配置后再研究组织/人员/知识因素；同时调整只能评价组合。STR 的渠道和价值组合是企业独立问题。未经评审不推广到行业。ENT-RQ5 跨域预测能力需将持出企业作为独立验证单位，不能用五域自定义通过率证明预测效度。

## Gap register
新增未映射故障、法律/劳动/行业限制、物理风险、供应商依赖、能源、客户授权：记录 gap_id、发现、场景、owner、已知/未知、相关域、证据、试验限制、适用性及决定。治理横贯不强塞第七域；确需新研究对象提交版本化变更提案。
