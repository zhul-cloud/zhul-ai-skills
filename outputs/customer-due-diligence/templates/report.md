# 客户背调报告｜{{company}}
> {{synthetic_label}} · {{version}}

## 核心结论
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 跟进优先级 | {{summary.priority}} |
| 综合评分 | {{summary.total_score}} |
| 主要矛盾 | {{summary.main_constraint}} |
| 第一步行动 | {{summary.first_action}} |
| 客户身份 | {{summary.identity}} |
| 产品货源 | {{summary.supply}} |
| 关键发现 | {{summary.finding}} |
| 最大障碍 | {{summary.obstacle}} |

## 模块一：客户真实性核查
### 基本信息表
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 公司全称 | {{basic.company}} |
| 所在国家/城市 | {{basic.country_city}} |
| 公司地址 | {{basic.address}} |
| 邮编 | {{basic.postal_code}} |
| 官网地址 | {{basic.website}} |
| 税号/注册号 | {{basic.registration}} |
| 成立时间 | {{basic.founded}} |
| 主营业务 | {{basic.business}} |
| 法人/负责人姓名 | {{basic.principal}} |
| 员工规模 | {{basic.employees}} |
| 年营收/公司规模 | {{basic.revenue}} |
| 客户类型 | {{basic.customer_type}} |
| 联系人姓名 | {{basic.contact_name}} |
| 联系人职位 | {{basic.contact_role}} |
| 联系人邮箱 | {{basic.email}} |
| 联系人电话 | {{basic.phone}} |
| WhatsApp | {{basic.whatsapp}} |
| 历史进出口记录 | {{basic.trade_history}} |

### 公司存在性
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 工商数据库有注册记录 | {{existence.registration_record}} |
| 有真实办公地址 | {{existence.office}} |
| LinkedIn 或行业目录有公司收录 | {{existence.directory}} |
| 法人/负责人信息可查证 | {{existence.principal_verified}} |

### 网站可信度
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 域名注册超过1年 | {{website.domain_age}} |
| 网站内容完整专业 | {{website.content_quality}} |
| 联系方式真实可用 | {{website.contact_verified}} |
| 使用企业邮箱 | {{website.corporate_email}} |

### 风险扫描
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 欺诈/骗货投诉记录核查 | {{risk.fraud}} |
| 制裁风险核查 | {{risk.sanctions}} |
| 重大法律纠纷核查 | {{risk.litigation}} |

### 真实性综合评分
| 维度 | 评分 | 权重 | 依据 |
|---|---:|---:|---|
| company_credibility | {{scores.authenticity.company_credibility.score}} | 40% | {{scores.authenticity.company_credibility.basis}} |
| website_professionalism | {{scores.authenticity.website_professionalism.score}} | 20% | {{scores.authenticity.website_professionalism.basis}} |
| risk_status | {{scores.authenticity.risk_status.score}} | 40% | {{scores.authenticity.risk_status.basis}} |
| 综合评分 | {{scores.authenticity.total}} | 100% | 按批准规则 |

## 模块二：公司背景与行业关联
### 2.1 历史进口记录摘要
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 是否有进口记录 | {{imports.has_imports}} |
| 最近一次进口时间 | {{imports.latest_import}} |
| 进口产品类别 | {{imports.categories}} |
| 进口金额量级 | {{imports.amount}} |
| 主要进口来源国 | {{imports.origins}} |
| 是否进口过工控类产品 | {{imports.industrial_control}} |
| 关键结论 | {{imports.conclusion}} |

### 2.2 与工业控制产品的业务匹配度
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 匹配度评级 | {{fit.rating}} |
| 本次匹配度结论 | {{fit.conclusion}} |

### 2.3 采购规模与频率推断
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 单次采购金额估算 | {{purchase.order_value}} |
| 采购频率估算 | {{purchase.frequency}} |
| 客户价值潜力 | {{purchase.potential}} |
| 推断依据 | {{purchase.basis}} |

### 2.4 供应商格局与切入机会
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 是否有现有供应商 | {{suppliers.existing}} |
| 现有供应商来源 | {{suppliers.origin}} |
| 切换供应商难度 | {{suppliers.switching}} |
| 我们的切入机会 | {{suppliers.entry}} |
| 我们的差异化价值点 | {{suppliers.value}} |

## 模块三：跟进价值判断
### 3.1 询盘类型识别
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 询盘类型 | {{inquiry.types}} |
| 特征 | {{inquiry.features}} |
| 距离成交（定性） | {{inquiry.distance}} |

### 3.2 采购背景推断
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 场景 | {{scenario.scenario}} |
| 识别信号 | {{scenario.signals}} |
| 客户心理（假说） | {{scenario.concern}} |
| 对我们的意义 | {{scenario.meaning}} |

### 3.3 货源与价格两要素分析
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 货源评估 | {{supply.availability}} |
| 货期预估 | {{supply.lead_time}} |
| 价格敏感度判断 | {{supply.sensitivity}} |
| 市场价格参考 | {{supply.market_price}} |

### 3.4 客户有没有钱？
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 有钱评分 | {{payment.score}} |
| 评分依据 | {{payment.basis}} |
| 首单付款方式建议 | {{payment.terms}} |

### 3.5 近期会不会成交？
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 近期成交评分 | {{intent.score}} |
| 评分依据 | {{intent.basis}} |
| 预计成交时间窗口 | {{intent.window}} |

### 3.6 联系人人性分析
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 联系人判断 | {{contact.assessment}} |
| 判断依据 | {{contact.basis}} |
| 他最可能的核心顾虑 | {{contact.concern}} |
| 决策权判断 | {{contact.authority}} |

## 模块四：最终结论与行动建议
### 最终结论与行动建议
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| 本次背调主要矛盾 | {{decision.main_constraint}} |
| 跟进优先级 | {{decision.priority}} |
| 必须核实清单 | {{decision.verify}} |
| 具体行动建议 | {{decision.action}} |

### 综合评分
| 维度 | 评分 | 权重 | 依据 |
|---|---:|---:|---|
| authenticity | {{scores.followup.authenticity.score}} | 20% | {{scores.followup.authenticity.basis}} |
| payment_evidence | {{scores.followup.payment_evidence.score}} | 20% | {{scores.followup.payment_evidence.basis}} |
| near_term_intent | {{scores.followup.near_term_intent.score}} | 35% | {{scores.followup.near_term_intent.basis}} |
| supply_availability | {{scores.followup.supply_availability.score}} | 25% | {{scores.followup.supply_availability.basis}} |
| 综合评分 | {{scores.followup.total}} | 100% | 按批准规则 |

## 模块五：生成 PDF 报告
### 生成 PDF 报告
| 项目 | 内容 / 状态 / 依据 |
|---|---|
| PDF交付状态 | {{pdf.status}} |
| 文件名 | {{pdf.filename}} |
| 排版复核结果 | {{pdf.review}} |

### 证据台账
{{evidence}}
