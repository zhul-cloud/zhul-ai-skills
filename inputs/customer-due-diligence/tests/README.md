# Offline input contract tests
验证结构化字段清洗、来源引用、空/冲突输入、三种路由、URL/日期/数量、原始询盘保留、未知键拒绝及不覆盖。测试只用虚构数据，不证明 OCR 或模型抽取准确性，不执行网络或真实客户工作。
Adapter 测试覆盖独立公司/URL/邮箱、询盘原文、混合文本、产品候选待复核、歧义、重复标签、转发、权限边界、JSON 重复键、长度、空输入、替代产品、复核清单及摘要、公司名关键词与小数数量。为规则级离线测试，不代表复杂语义提取准确率。
Semantic importer fixture tests cover source packet, multilingual two-row input, hallucinated value/quote, wrong row, digest, quantity, unauthorized options, route gating and missing inquiry. These are manually constructed candidates, not actual model responses.
