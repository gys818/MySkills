# MySkills

个人常用的 Agent Skills。每个 Skill 都是独立目录，带有 `SKILL.md` 和需要的模板、脚本或工具配置。

## 需求澄清与设计

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | 实现前把目标、边界和验收条件问清楚，并记录稳定术语和关键设计决策。依赖 `grilling` 和 `domain-modeling`。 |
| [`grilling`](skills/grilling/SKILL.md) | 分轮提出有依赖关系的设计问题，并给出推荐答案；适合检验一个还没想透的方案。 |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | 用边界案例厘清术语、核对代码，必要时更新术语表 `GLOSSARY.md` 和架构决策记录（ADR）。 |
| [`in-your-own-words`](skills/in-your-own-words/SKILL.md) | 执行前让 Agent 用自己的话重述你的目标和待解决的问题，快速确认理解是否一致。适合日常任务，不替代深入的需求澄清。 |

## 调试与回归

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | 遇到难复现的 bug、间歇性故障或性能退化，先构造能稳定发现问题的检查，再缩小范围、验证假设、修复并补回归测试。 |

## 规格与任务拆分

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`setup-matt-pocock-skills`](skills/setup-matt-pocock-skills/SKILL.md) | 首次在某个项目用这套工程 Skills 时，设置任务追踪位置和术语/决策文档布局。按项目执行一次，不需要在本 Skill 仓库执行。 |
| [`to-spec`](skills/to-spec/SKILL.md) | 需求已经谈清楚时，把对话整理成可验收的规格，按项目配置发布到任务追踪器。 |
| [`to-tickets`](skills/to-tickets/SKILL.md) | 把规格拆成可独立验证的端到端任务，标清阻塞关系，经确认后再发布。 |

## 任务分配与长程监督

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`opencode-assist`](skills/opencode-assist/SKILL.md) | 将子任务交给 OpenCode 并验收结果，或为长程任务配置网络和 Watchdog，处理异常唤醒与断点恢复。 |

## 跨会话交接

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`handoff`](skills/handoff/SKILL.md) | 换会话、换 Agent 或换机器时，把当前目标、进度、关键决定、下一步和相关文件整理成一份交接文档；不打包代码、依赖或运行环境。默认写到临时目录，跨机器需要主动传文件。 |

## 课程学习与复习

| Skill | 什么时候用 / 做什么 |
| --- | --- |
| [`course-learning`](skills/course-learning/SKILL.md) | 基于 PPT、PDF 和讲义进行理工科课程学习、章节复习、期末复习、专项练习及模拟考试。按课件详细讲解、标注页码和公式编号、覆盖原课件例题、检查推导与错误，安排概念、推导、计算和综合测试，并根据答题反馈复习。 |

使用示例：上传课件后输入 `$course-learning 辅助我学习这章课程`、`$course-learning 从课件第54页开始讲解` 或 `$course-learning 生成期末模拟试卷`。也可以直接描述学习需求，由 Agent 按任务选择学习模式。选择题默认不选中答案。

## 安装与更新

- **Codex**：对内置的 `skill-installer` 说：「从 `gys818/MySkills` 安装 `skills/grill-with-docs`、`skills/grilling` 和 `skills/domain-modeling`。」其他 Skill 同理，按需选装。已存在的同名副本先比较再更新，不要覆盖自定义版本。新开会话后可尝试输入 `$grill-with-docs` 或 `$handoff`。
- 安装课程学习 Skill：对 Codex 说「从 `gys818/MySkills` 安装 `skills/course-learning`」，安装后按上述示例调用。
- **其他支持 Agent Skills 的工具**：克隆仓库，把所需的整个 `skills/<名称>/` 放进对应工具的 Skill 目录，不要只复制 `SKILL.md`。
- **同步**：这个仓库是分发源，不会自动更新各设备已经安装的副本。对仓库副本执行 `git pull`，再更新已安装的副本。不要提交生成的交接文档、实验日志或密钥。

## 来源与许可

其中 8 个 Skill 原样收录自 [Matt Pocock 的 skills 仓库](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf)，固定到提交 `dc4eb4d`；每个目录均附带上游 MIT 许可证。

- `in-your-own-words` 来自 [Lauren Tan（@poteto）的 pstack](https://github.com/cursor/plugins/tree/48669ee2546d78385e7ef9373fa389050f03b910/pstack/skills/in-your-own-words)，固定到提交 `48669ee`；保留原始 SKILL.md 和 MIT 许可证，另附 Codex 手动调用配置。

- `course-learning` 根据个人课程辅导与复习规范整理，属于本仓库自定义 Skill。
