# Development Guide v1.0
1. 从真实需求定义能力边界、输入与输出。
2. 查 registry，优先复用已有技能。
3. 复制 templates/skill-template/SKILL.md，修改元数据、工作流及质量门槛。
4. 编写正常、边界与非触发案例；登记版本与依赖。
5. 运行 python3 scripts/validate.py；按案例进行真实模型对话测试并记录结果。
6. 提交分支、PR 评审；更新 CHANGELOG。发布 SemVer tag/release 前确认 CI 和行为测试。
7. 在目标平台安装或引用，收集反馈，迭代；必要时回滚到已知版本。
