# CLI 调用与回执验收

## 本机纯文本小测

从当前环境确认 `command -v opencode` 或 `~/.opencode/bin/opencode`，检查 `--version`、`run --help`。下例沿用曾验证过的独立调用参数。运行前核对版本、模型和调用授权。用运行配置提供的 OPENCODE_MODEL，勿将凭据放入模型名。以下示例仅发送固定算术题，关闭全部工具。

```python
import json, os, shutil, subprocess, tempfile
from pathlib import Path

cli = shutil.which("opencode") or str(Path.home()/".opencode/bin/opencode")
agent = "local-review"
config = {"agent": {agent: {"mode": "primary", "permission": {"*": "deny"}}}}
env = dict(os.environ, OPENCODE_CONFIG_CONTENT=json.dumps(config))
argv = [cli, "--standalone", "run", "--model", os.environ["OPENCODE_MODEL"],
        "--agent", agent, "--format", "json", "--archived"]
folder = Path(tempfile.mkdtemp(prefix="opencode-check-"))
with (folder/"events.jsonl").open("w") as out, (folder/"stderr.log").open("w") as err:
    result = subprocess.run(argv, cwd=folder, env=env, text=True, timeout=90,
        input="只回答 12+30 的结果，不调用工具。", stdout=out, stderr=err)
print(folder, result.returncode)
```

检查最终文本确为 42。该结果只适用于此次模型、权限和网络。真实业务还要检查输入长度、输出格式、权限和应用行为。

## 回执验收

- 大提示通过标准输入传入。每次调用单独保存受限访问的请求、原始 JSONL、stderr、返回码、耗时、模型与用量。不要把密钥写进命令或归档。重试追加记录，保留失败原件。
- 验收依次检查进程退出、事件流结束、文本可解析、领域契约和实际结果。启动 PID、HTTP 200、退出码 0 都不能单独证明成功。按顺序拼接 text，将 step_finish 的 reason=stop 与业务 JSON 校验分开。
- 纯文本回执可用 `python3 <技能目录>/scripts/check_receipt.py <原始.jsonl> --exit-code 0 --json-object` 离线检查。填入实际退出码，未知时省略。自由文本去掉 `--json-object`。脚本只给诊断，不执行模型返回的命令。
- 已完整结算的任务不重复派发。复用前比对输入摘要、模型、采样设置、版本及案例身份。多次独立调用需要显式传递上下文，不能假定会继承之前会话。
