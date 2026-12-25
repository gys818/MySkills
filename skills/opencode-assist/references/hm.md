# HM 中的 OpenCode 经验

以下是 2026-12-25 验证过的协作烹饪（CC）配置。先定位当前工作树的 src/RSL_HM，核对清单、teacher-runtime.json、运行状态和实际回执。旧 PD、RWS 和其他项目可能使用不同入口。

| 场景 | 实际职责 | 核查入口 |
|---|---|---|
| 独立审查 | 将必要代码片段交给只读代理，Codex 用反例和回归验证 | 本地临时 agent，权限全部 deny |
| cc-teacher | 归因、写卡、归纳分别请求。学生回放和完整配对由宿主执行 | rsl_hm/layered/cc_teacher.py、scripts/run_cc_long.py |
| cc-repair | 诊断故障，提出受限补丁或返回恢复决定 | scripts/cc_watchdog_repair.py、scripts/supervise_cc_long.py |
| 日常汇报 | Watchdog 从记录更新同一进展页 | scripts/cc_live_report.py |

当时教师使用 `opencode-go/deepseek-v4.1-flash#max`、600 秒超时，修复代理使用同一基础模型、240 秒超时。两者均禁止工具。历史 RWS 曾用命令白名单，CC 由宿主执行固定恢复命令。模型标识不能靠昵称推断。

## 核验恢复链路

1. 对齐 status.json、state.json、runner.log、watchdog/heartbeat.json、repair-starts.json、incidents/ 和轮次内的 teacher/ 原件。找出最后有效步骤。分清正常按计划暂停与故障退出。
2. 确认 STOP、watchdog/WATCHDOG_STOP、运行锁、在途进程、账本和授权。CC 由巡检调用 cc-repair。不得自行跳过代理拉起故障任务。每轮最多三次修复，原始拒绝、失败和重投均保留。
3. restart 由宿主复核状态后执行。inspect 只提供白名单解析函数。repair_and_restart 仅在受限补丁通过隔离回归并复核源码后执行。blocked 保留现场。未知用量不能按零结算。
4. 核对重启 PID、轮次、真实请求与步数。若仅教师归纳失败，验证原提案、回放、配对记录和输入哈希均未变化，避免重复对局。跨实验交接另核对 handoff.json 和下一组首条有效回复。
5. 从 RSL_HM 根目录使用项目 Python 运行 `python -m unittest tests.test_cc_network tests.test_cc_watchdog tests.test_cc_restart tests.test_cc_teacher_variant`。真实演练用隔离目录、合成故障和独立进展页。检查能否在失效代理环境下完成真实回复和结算。

## 已验证的故障案例

第一轮 12 对对局已完成，教师归纳两次、修复代理三次都只收到 provider.no-route。OpenCode 自身日志显示获取供应商配置时连接被拒绝。巡检已派发，后台继承了依赖转发的本地代理。学生通过本机 vLLM 且 trust_env=False，继续正常完成对局。

针对该环境，rsl_hm/layered/cc_transport.py 仅清除 OpenCode 子进程中的大小写 HTTP_PROXY、HTTPS_PROXY、ALL_PROXY、NO_PROXY 和 npm 代理变量。主终端设置不变。唯一未路由事件进入 network-wait，按 60、120、240、300 秒间隔探测，之后保持 300 秒。可达后原样重投，不额外消耗格式重试或修复次数。需外网代理的其他主机应使用稳定代理。长期无法路由时检查模型配置和授权，不能把所有网络故障都当作未送达。
