---
name: qa-testcase-workflow
description: Generate requirement-based QA test cases and test deliverables from Axure, Figma, PRD, wiki, or app flows. Use when the user wants Chinese test cases in CSV/table style, high-volume functional cases (for example 100-300+), actual requirement logic instead of generic coverage, or a deliverable set such as 测试用例/测试报告/bug描述. Package output in the established case format with columns 编号/模块/子模块/测试点/前置/输入/预期结果/优先级.
---

# QA Testcase Workflow

Use this skill when the user wants testing artifacts rather than code changes.

## Scope

- Generate Chinese test cases from Axure, Figma, PRD, wiki, screenshots, or live app flows.
- Keep the cases requirement-based, logic-based, and association-based.
- Prefer functional coverage first. Add compatibility/performance/security only when the requirement or user request justifies it.
- Output CSV by default when the user asks for spreadsheet-style delivery.

## Deliverable contract

Default case format:

- `编号`
- `模块`
- `子模块`
- `测试点`
- `前置/输入`
- `预期结果`
- `优先级`

If the user asks for a report set, deliver:

- test cases
- test report
- bug descriptions

Read [references/case-format.md](references/case-format.md) before writing cases.

## Workflow

1. Read only the relevant requirement pages or screens. Do not invent unsupported product rules.
2. Extract explicit rules, states, constraints, and cross-page associations.
3. Group cases by feature module, then by submodule or state.
4. Write cases around actual boundaries and business restrictions:
   - required fields
   - state switching
   - permission gates
   - time rules
   - quantity limits
   - first-time restrictions
   - exception recovery
   - cross-end behavior when explicitly required
5. Avoid generic filler such as “page opens successfully” unless it is a meaningful gate in the flow.
6. If the user wants CSV, use `scripts/generate_testcase_csv.py` to emit UTF-8 BOM CSV.

## Case writing rules

- Use Chinese.
- Keep each row concrete and executable.
- Prefer real nouns from the requirement over abstract wording.
- Do not write broad “系统正常” expectations when a specific result is available.
- Use `P0/P1/P2`:
  - `P0`: core flow, hard rule, permission/restriction, money/risk, publish/send/pay path
  - `P1`: important branch, state recovery, cross-state consistency
  - `P2`: secondary usability, compatibility suggestion, non-core edge case
- When asked for 100+ or 200+ cases, expand from actual states and combinations, not from repetitive synonym rows.

## CSV generation

Use the helper script:

```bash
python3 scripts/generate_testcase_csv.py --spec /path/to/spec.json --out /path/to/output.csv
```

JSON shape:

```json
{
  "rows": [
    {
      "编号": "TC001",
      "模块": "聊天窗口",
      "子模块": "页面进入",
      "测试点": "从消息列表进入聊天窗口",
      "前置/输入": "用户已登录，存在与“赵二狗”的会话，点击会话项",
      "预期结果": "成功进入对应聊天窗口，页面标题、消息列表、输入区完整展示",
      "优先级": "P0"
    }
  ]
}
```

## References and templates

- Format rules: [references/case-format.md](references/case-format.md)
- Example seed data: [references/chat-window-example.json](references/chat-window-example.json)
- CSV generator: [scripts/generate_testcase_csv.py](scripts/generate_testcase_csv.py)

## Practical defaults

- If the user says “要求一致”, keep the previous column set and tone.
- If the user says “不要烂大街的通用的”, bias toward requirement constraints, state gates, and module associations.
- If the source includes both product background and detailed screens, prioritize feature requirements and front-end logic first.
- If the user gives Axure plus app target, derive cases from requirement notes first, then from visible controls and state variants.
