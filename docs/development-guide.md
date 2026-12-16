# Development Guide v1.2
1. 从真实需求定义能力边界、输入与输出。
2. 查 registry，优先复用已有技能；按照 skill-lifecycle.md 和 open-source-policy.md 调研、分析并记录采用决策。先设计测试并采集基线。
3. 复制 templates/skill-template/SKILL.md，修改元数据、工作流及质量门槛。
4. 编写正常、边界与非触发案例；登记版本与依赖。
5. 运行 python3 scripts/validate.py；以独立上下文开展有/无技能对照测试、触发与压力测试并记录结果；未测保持 draft。
6. 从最新 develop 建短期分支，提交 PR 到 develop 并评审（见[分支流程](rd-collaboration-standard.md#分支流程)）；更新 CHANGELOG。发布 SemVer tag/release 前确认 CI 和行为测试。
7. 在目标平台安装或引用，收集反馈，迭代；必要时回滚到已知版本。

## 文档随模块演进
独立职责目录维护 README：定位、文件索引、输入输出/调用边界、当前实现与限制、相关协议。更新能力或流程时同步对应架构图与导航。纯夹具、缓存、短小资源目录不强制。正式规则留在协议与 SKILL.md，README 不重复维护规则全文。相对链接和 Mermaid 图在 PR 中检查。

## Definition of Done
依据 [工程原则](engineering-principles.md) 与 [文档规范](documentation-standard.md)，同一 PR 交付实现、必要 README/图、验收证据及变更记录。重大架构决策按 ADR 模板记录。运行 python3 scripts/validate_docs.py；人工核对事实、图和链接。未完成的行为或宿主验证须保留 draft，不得宣称发布完成。
