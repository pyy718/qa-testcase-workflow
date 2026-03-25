# Telegram 使用说明

## 1. 安装 skill

如果你要在 OpenClaw 里复用这个 skill，先把仓库中的 skill 目录放到以下任一位置：

- `~/.openclaw/skills/qa-yongli-xihua`
- `<workspace>/skills/qa-yongli-xihua`

如果你直接用打包文件，也可以下载：

- `packages/QA用例细化.skill`

然后解压到上述目录之一。

## 2. 机器人接入 Telegram

最小配置示例：

```json5
{
  channels: {
    telegram: {
      enabled: true,
      botToken: "你的_bot_token",
      dmPolicy: "pairing",
      groups: { "*": { requireMention: true } }
    }
  }
}
```

启动后：

```bash
openclaw gateway
openclaw pairing list telegram
openclaw pairing approve telegram <CODE>
```

## 3. 在 TG 中调用

推荐方式一：自然语言触发

```text
根据这个 Axure 链接生成 150 条中文测试用例，输出 csv，按 编号/模块/子模块/测试点/前置/输入/预期结果/优先级
```

推荐方式二：显式指定 skill

```text
/skill qa-yongli-xihua 根据这个 Axure 链接生成 150 条测试用例，要求不要通用烂大街，输出 csv
```

## 4. 典型复用话术

### 测试用例

```text
/skill qa-yongli-xihua
根据这个原型链接输出测试用例。
要求：
1. 中文
2. csv格式
3. 不要通用用例
4. 按需求规则、状态、边界、联动来写
```

### 测试报告套件

```text
/skill qa-yongli-xihua
根据这个测试服和需求，输出：
1. 测试用例
2. 测试报告
3. bug描述
测试用例用 csv，报告和 bug 用 markdown
```

## 5. 复用建议

- 如果想多 agent 共用，放到 `~/.openclaw/skills`
- 如果只想给某个 workspace 用，放到 `<workspace>/skills`
- 如果 Telegram 原生命令过多，优先使用 `/skill qa-yongli-xihua ...`
