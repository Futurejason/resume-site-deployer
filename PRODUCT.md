# Resume Site Deployer

这是一个可迁移的 AI 工作流技能，用于把 PDF、DOCX、Markdown 或文本简历转换为个人展示网站，并部署到腾讯 CloudBase。

## 完整流程

```text
简历输入 -> 内容分析 -> 网页生成 -> 本地 HTML 预览 -> 用户确认 -> CloudBase 部署 -> 线上验证
```

技能会读取简历中的姓名、职位、简介、技能、经历、项目、教育、联系方式和链接，并区分原文事实与推断内容，不擅自编造简历信息。

网页必须遵循 `references/design-system.md` 中的可执行页面蓝图：固定导航、深色个人 Hero、三列能力概览、最新三篇笔记、关于页双栏结构、笔记库分类与渐进加载、笔记详情返回和滚动恢复，以及 320ms 页面进入动画。不是只参考“简洁高级”的抽象风格。Markdown 详情页遵循 GitHub 风格，代码块支持深色高对比和窄屏横向滚动。

## 引入

### Codex

将目录复制到 `$CODEX_HOME/skills/`，然后调用：

```text
使用 $resume-site-deployer，将这份简历制作成个人展示网站，先生成本地预览，确认后再部署 CloudBase：/path/to/resume.pdf
```

### Claude Code、Cursor、Windsurf、Kiro

将目录放入项目技能目录、`.claude/skills/` 或 Rules/Steering 指定的规则目录，并让工具读取 `SKILL.md`。没有技能机制的工具，可将 `SKILL.md` 和 `references/design-system.md` 复制到项目级 Instructions。

## 使用输入

至少提供：

1. 简历文件路径或附件
2. 目标前端项目路径
3. 显示姓名、公开范围和设计限制
4. CloudBase 环境 ID，或允许技能在部署阶段询问

技能必须先构建并提供 `dist/index.html` 或本地静态服务器地址，等待用户确认后才部署。缺少 CloudBase 环境 ID、登录状态或权限时，只暂停部署阶段；用户补充信息后从部署步骤继续，不重复生成网页。

## 当前项目部署

```bash
cd packages/frontend
./scripts/deploy-static.sh
```

通用项目需要配置 `CLOUDBASE_ENV_ID`、`BUILD_COMMAND`、`DIST_DIR` 和 `SPA_ROUTES`，不要提交 CloudBase 密钥。

更多细节见 `references/cloudbase.md` 和 `references/portable-usage.md`。
