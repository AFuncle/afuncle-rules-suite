# Completion contract

最终回复要短而可审计。使用适合任务复杂度的详细程度，但不要省略证据和限制。

## 标准格式

### 结论

实际解决了什么结果；若只完成部分，直接说清边界。

### 项目逻辑

为什么这项改动符合当前项目主线，以及策略结论是 DO NOW / NARROW / VALIDATE FIRST / DEFER / DO NOT DO 中的哪一个。

### 改动

列出关键文件和行为变化，不逐行复述 diff。

### 验证证据

写本次实际执行的命令/操作及结果，例如：

```text
pytest tests/foo/test_bar.py -q — 12 passed
npm run typecheck — passed
Playwright: create → edit → error retry flow — passed; console 0 errors
```

### 未验证

没有就写“无”；有则说明原因、风险和精确后续命令。

### 风险与回滚

STANDARD 只写真实剩余风险；HIGH-RISK 写回滚和监控信号。

### 下一步最高价值目标

最多一个。说明为什么它比其他后续更有价值。没有明显收益时写“暂无必要扩展”。

## 禁止表达

没有相应证据时不要说：

- 已完全解决；
- 肯定正确；
- 所有测试通过；
- 无风险；
- 已使用某工具；
- 已验证所有场景。
