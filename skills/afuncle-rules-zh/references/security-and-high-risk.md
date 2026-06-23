# Security and high-risk changes

## 1. 默认保守区域

- authentication / authorization；
- payment / billing；
- secrets / tokens / signing；
- personal or private data；
- file/data deletion；
- database migrations；
- production config and deploy；
- public API compatibility；
- admin operations；
- background jobs and bulk writes；
- dependency and supply-chain changes。

## 2. 风险登记

HIGH-RISK 计划必须写：

```text
资产/用户：谁会受影响？
失败模式：最可能和最严重的问题是什么？
检测：如何及时知道失败？
预防：代码/测试/权限如何降低概率？
回滚：如何恢复，多久能恢复？
确认点：哪个不可逆动作必须人工批准？
```

## 3. 权限和数据

- 默认最小权限；
- 服务端再次验证，不信任前端；
- 明确 tenant/user/resource 边界；
- 不在日志、错误、测试 fixture 泄露敏感信息；
- 批量写入要有范围限制、幂等、事务或补偿；
- 删除优先软删除/预览/确认，仅在业务允许时；
- 数据导出、上传和路径必须验证。

## 4. 迁移

迁移计划至少包括：

- 向前兼容和向后兼容；
- expand → migrate/backfill → contract（适用时）；
- 数据量和锁风险；
- 重跑/幂等；
- dry-run 或抽样验证；
- 备份和恢复；
- 应用版本与 schema 的部署顺序。

编写迁移文件不等于允许执行生产迁移。

## 5. 生产动作

以下动作执行前要求明确确认：

- 部署或流量切换；
- 生产迁移；
- 删除或批量修改生产数据；
- 凭证轮换；
- 修改生产权限；
- 合并/推送到受保护主分支；
- 真实收费、付款或通知发送。

在确认前可以完成代码、测试、预览、dry-run 和回滚准备。

## 6. 依赖和供应链

新增或升级依赖时检查：

- 官方来源和包名；
- 锁文件变化；
- transitive dependencies；
- 已知漏洞；
- 安装脚本；
- 许可证；
- 维护状态；
- 是否需要网络、系统或高权限。

不要执行来源不明的第三方 Skill 脚本。先审查其内容和权限。

## 7. 安全审查结果

发现问题按严重度报告，给出：文件/位置、攻击或失败路径、影响、证据、最小修复和验证方式。不要只给抽象“加强安全”。
