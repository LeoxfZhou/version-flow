# version-flow

面向 AI 编程助手的**版本化规划与文档门禁 Skill**，解决中大型改动中“还没聊清需求就急着写代码”、“改完代码文档就过时”的问题。

兼容通用 Agent Skills 规范（适用于 Claude Code、Codex、Antigravity、Cursor 等支持 `SKILL.md` 的 AI 编程客户端），内置零外部依赖的 Python 3 硬门禁脚本。

---

## 核心特性

- **按场景分流，不过度流程化**：
  - `standard`：带 UI/交互改动，按 4 阶段显式确认：功能方案确认 → 只读调研与选型（技术栈/架构/开源轮子 Pros & Cons + UI 风格）拍板 → PRD 落盘与静态 HTML Demo 验收冻结 → 实施计划与基线回写。
  - `backend`：纯后端或无界面改动，跳过 UI 风格、Demo 与 UI 冻结，保留功能确认、轮子/架构 Pros & Cons 拍板与规格文档。
  - `bugfix`：集中修 Bug，采用问题清单 + 修复方案确认 + 修复计划，跳过 Demo 与轮子对比。
  - `补基线`：只读扫描老项目代码，逆向生成 `docs/CURRENT.md`（含 Mermaid 架构图），不改业务代码。
  - 小文案、纯样式微调、普通单点 Bug 不触发本流程。
- **先给方案、确认再动（4 阶段显式停顿）**：拒绝“问完问题直接开干”。先对齐白话功能方案与项目画像，再做纯只读调研列出架构师视角选型（技术栈/架构/开源轮子 Pros & Cons）与 UI 风格选项，逐项拍板后再落盘 PRD 与制作 Demo。
- **项目定位与量级画像驱动选型**：新项目或首次接手老项目时先确认 6 项画像（用途定位、业务域、并发量级、一致性/可用性、预算、维护规模）并沉淀到 `CURRENT.md` 复用；架构选型紧扣画像评估**业务域核心痛点承载力**（如 ERP 强一致/审计 vs 电商防超卖/削峰）、**量级匹配与 10× 演进路径**，吸收业界成熟架构模式并以中性工程决策落地。
- **横向能力对齐、存量回归与回滚留痕**：`CURRENT.md` 维护项目级「横向全站能力清单」（如多语言/i18n、登录/访客态、统一壳层、移动端适配）与「关键架构取舍（Why-Not）」；阶段 2 强制核对新模块的「继承 / 显式豁免」并沿调用链列出跨模块影响，`03-plan.md` 附必要的回滚/降级预案，阶段 4 收尾同步抽查关联存量模块回归。
- **七维需求核对**：从目标与非目标、角色与权限、数据与持久化、异常与边界态、外部依赖与成本、老数据兼容/迁移、验收场景 7 个维度前置排雷，不涉及项直接标“不适用”，避免查户口式盘问。
- **结构化规格 + 增量清晰**：融合 OpenSpec 风格的 `ADDED / MODIFIED / REMOVED` 增量清单、Mermaid 业务/架构图、Given / When / Then 可测验收场景（强制至少一条异常/失败场景）。
- **纯静态 HTML Demo 拍板**：无构建依赖、无 `node_modules`，浏览器双击即可评审交互后再动代码。
- **三阶段硬门禁脚本**：[scripts/validate_version.py](scripts/validate_version.py) 仅依赖 Python 3 标准库，在 `prd`、`plan`、`closeout` 三个节点强制校验结构完整度，不通过则阻断进入下一阶段。

---

## 工作流一览

```mermaid
flowchart LR
    A[阶段 1: 需求/项目画像与功能方案] --> P1{用户确认功能}
    P1 --> B[阶段 2: 只读调研与架构师选型 Pros/Cons + UI 风格]
    B --> P2{用户拍板方案}
    P2 --> C[阶段 3: 落盘 01-prd.md]
    C --> G1{prd 门禁}
    G1 -->|通过| D[制作静态 HTML Demo]
    D --> P3{用户验收并冻结 02-ui.md}
    P3 --> E[阶段 4: 生成 03-plan.md]
    E --> G2{plan 门禁}
    G2 -->|通过| F[编码 / 测试 / 验收]
    F --> H[回写 docs/CURRENT.md]
    H --> G3{closeout 门禁}
    G3 -->|通过| I[版本完成]
```

---

## 生成的文档资产结构

执行过程中会在目标项目的 `docs/` 目录下沉淀以下文件（纳入 Git 管理）：

```text
docs/
├── CURRENT.md                     # 当前系统事实基线（验收后回写）
└── versions/
    └── v<N>-<slug>/
        ├── 01-prd.md              # 版本需求（bugfix 模式为 01-issues.md）
        ├── 02-ui.md               # UI 冻结记录（backend/bugfix 或跳过时可省）
        ├── demo/                  # 纯静态 HTML Demo（无 node_modules）
        └── 03-plan.md             # 轮子对比、架构图、任务拆分与验收映射
```

仓库内附带一份可直接跑通全部门禁的完整示例，见 [examples/docs/](examples/docs/)。

---

## 安装方式

将本仓库克隆到你的 AI 客户端对应的 Skills 目录即可生效：

### Claude Code
```bash
# 全局安装
git clone https://github.com/LeoxfZhou/version-flow.git ~/.claude/skills/version-flow

# 或仅当前项目安装
git clone https://github.com/LeoxfZhou/version-flow.git .claude/skills/version-flow
```

### Codex
```bash
git clone https://github.com/LeoxfZhou/version-flow.git ~/.codex/skills/version-flow
```

### Antigravity / Gemini
```bash
git clone https://github.com/LeoxfZhou/version-flow.git ~/.gemini/config/skills/version-flow
```

### Cursor
```bash
git clone https://github.com/LeoxfZhou/version-flow.git ~/.cursor/skills/version-flow
```

---

## 快速上手

安装完成后，在对话中用自然语言触发即可：

- **开启完整版本流**：
  > “走版本流：给现有的待办应用新增标签管理和按标签筛选功能。”
- **给老项目逆向建档**：
  > “帮我补基线，扫描当前代码生成 `docs/CURRENT.md`。”
- **纯后端改动**：
  > “走版本流（backend 模式）：重构订单导出接口为异步队列任务。”
- **集中修 Bug**：
  > “走版本流（bugfix 模式）：集中修复这 4 个登录态和回调边界问题。”

---

## 硬门禁脚本使用与自测

脚本只需 Python 3，无需安装任何第三方包：

```bash
python3 scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage prd
python3 scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage plan
python3 scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage closeout
```

你可以直接用仓库自带的 `examples/` 样例体验三阶段门禁：

```bash
python3 scripts/validate_version.py --version-dir examples/docs/versions/v1-tag-filter --mode standard --stage prd
python3 scripts/validate_version.py --version-dir examples/docs/versions/v1-tag-filter --mode standard --stage plan
python3 scripts/validate_version.py --version-dir examples/docs/versions/v1-tag-filter --mode standard --stage closeout
```

当且仅当用户在 `standard` 模式下明确授权跳过静态 Demo 与 `02-ui.md` 时，可在 `plan` 阶段附带 `--skip-demo`。

---

## 仓库目录说明

```text
version-flow/
├── SKILL.md                  # 核心 Skill 指令
├── README.md                 # 使用说明
├── LICENSE                   # MIT 开源协议
├── agents/openai.yaml        # 客户端展示元数据
├── scripts/
│   └── validate_version.py   # 三阶段文档硬门禁脚本
├── templates/                # 5 份标准文档模板
└── examples/                 # 可跑通门禁的完整成品示例
```

## License

[MIT](LICENSE)
