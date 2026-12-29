# repo-auditor 自审 · 2026 年 12 月 29 日

本次核对的是 [`ea9cb8db65aa9adc6b631a4f195285f47187c80b`](https://github.com/CochraneK/repo-auditor/commit/ea9cb8db65aa9adc6b631a4f195285f47187c80b)。保持 **CONTINUE · P2-PLANNED · 65**。65 表示维护优先级。

## 核对结果

| 范围 | 实际结果 |
| --- | --- |
| [基础版本检查](https://github.com/CochraneK/repo-auditor/actions/runs/52440954792) | 基础版本通过了 103 项测试，另已检查公开清单、结构化报告、展示入口和网页脚本。 |
| [公开工作台](https://cochranek.github.io/repo-auditor/) | [基础版本部署成功](https://github.com/CochraneK/repo-auditor/actions/runs/52440952427)。清单中有 6 个项目，另有 15 个展示入口。两个更名项目已经比对仓库 ID 和公开状态。 |
| [小屏复核](https://github.com/CochraneK/repo-auditor/actions/runs/52441759739) | 在基础版本上调整了筛选栏和证据链接的样式。复核了 320 至 1440 像素之间的 88 种宽度，另在 5 种宽度下操作筛选器、排序并点开报告。 |
| GitHub 暂时无法访问 | 实测报告仍显示两条待处理事项。版本显示为待核实。报告文件缺失时，页面提示结果可能不完整。 |
| 旧版 CRIS 入口 | 浏览器在禁止网络写入的条件下走通本地演示。带找回码的链接等访客明确选择后才会进入正式版。 |
| [账户扫描](https://github.com/CochraneK/repo-auditor/actions/runs/52440123312) | 访问检查返回 HTTP 401，工作流跳过采集。保留 2026 年 10 月 1 日的部分清单，覆盖状态仍为 `PARTIAL`。 |

## 仍待处理

- **RA-P1-004 · external-blocked**　按[访问恢复手册](../docs/runbooks/private-scan-401.md)更新只读凭据后重跑，检查新的采集日期、覆盖范围和告警。公开构建成功只能证明公开步骤完成。
- **RA-P1-001 · owner-choice**　仓库尚未指定复用许可，具体条款由仓库所有者决定。

## 复核范围

本次仅核对公开工作台、相关发布流程与旧演示入口。浏览器测试使用 Chromium。未写入真实答卷，也未核验所有展示项目的内部逻辑。

[结构化报告](./repo-auditor-2026-12-29.json)列明本次允许的元数据路径。只在完整的向前比较中核对这些路径，重命名同时看新旧文件名。更改脚本、工作流或页面后要重新核对。
