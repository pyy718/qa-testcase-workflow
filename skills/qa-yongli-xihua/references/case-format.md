# Case Format

Use this format when the user asks for the same style as prior Chinese QA deliverables.

## Columns

| 列名 | 说明 |
| --- | --- |
| 编号 | `TC001` 递增编号 |
| 模块 | 一级功能模块，如 `聊天窗口` |
| 子模块 | 二级功能块或状态，如 `语音发送`、`首次私聊限制` |
| 测试点 | 单条可执行验证点 |
| 前置/输入 | 前置条件、操作条件、输入组合 |
| 预期结果 | 明确结果，不写空泛句 |
| 优先级 | `P0` / `P1` / `P2` |

## Writing standard

- 一条用例只验证一个主要逻辑点。
- 预期结果尽量对应具体规则、状态、提示、跳转、限制、展示。
- 先写主功能，再写限制、异常、恢复、联动。
- 如果是聊天/发布/支付类流程，限制绕过、状态保持、失败反馈都应单独成例。
- 如果用户要求 150 或 260+，优先扩状态维度，而不是堆重复句式。

## Common module split patterns

- 页面进入
- 顶部栏/基础展示
- 输入/编辑
- 发送/提交/发布
- 限制规则
- 状态切换
- 异常处理
- 状态恢复
- Web/H5 适配
- 兼容建议
- 端到端链路

## Output rules

- CSV uses UTF-8 BOM so Excel opens Chinese correctly.
- Keep the header order fixed.
- If the user wants table/document style later, the CSV is still the source of truth.
