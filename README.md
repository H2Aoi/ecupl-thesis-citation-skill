# 华政学位论文引注 Skill

根据《华东政法大学学位论文引注格式指南》生成和检查法学论文脚注。适用于 ChatGPT 桌面端的本地技能、Codex、Claude Code 和 WorkBuddy。

规则同时覆盖指南简表、总论及详细说明。简表用来快速定位，后文的条件、扩展字段和特别规则也须使用；内部差异单独记录。项目不会自动改用 GB/T 7714、Bluebook、OSCOLA 或 Chicago 格式。

本项目为非官方工具，与华东政法大学无隶属、合作或背书关系。公开仓库不附原指南PDF；本地安装可保留使用者自行提供的原件供精确核对。

## 能做什么

- 整理中文和外文法律文献脚注
- 检查法规、案例、专著、论文、网络资料等常见文献
- 处理国际法、GATT/WTO、欧盟、古籍和档案文献
- 检查标点、括号、页码范围、缩写和斜体
- 在资料不完整时保留已确认信息，不编造缺失字段

项目保留182条简表示例，新增六份详细规则、113个编号小节覆盖索引及完整原件，并记录规则与示例的差异。

## 安装

安装后，Skill 目录中应直接包含 `SKILL.md`，不要多套一层同名文件夹。

### ChatGPT 桌面端本地技能 / Codex

Codex 当前使用 `~/.agents/skills` 作为个人 Skill 目录：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/H2Aoi/ecupl-thesis-citation-skill.git \
  ~/.agents/skills/ecupl-thesis-citation
```

安装后可在后续会话中使用。参见 [官方技能文档](https://learn.chatgpt.com/docs/build-skills)。这是桌面端本地安装，不代表已上传到云端工作区技能。

### Claude Code

Claude Code 的个人 Skill 目录是 `~/.claude/skills`：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/H2Aoi/ecupl-thesis-citation-skill.git \
  ~/.claude/skills/ecupl-thesis-citation
```

在 Claude Code 中可用 `/ecupl-thesis-citation` 调用。参见 [Claude Code Skills 文档](https://code.claude.com/docs/en/skills)。

### WorkBuddy

将仓库放入 WorkBuddy 的个人 Skill 目录：

```bash
mkdir -p ~/.workbuddy/skills
git clone https://github.com/H2Aoi/ecupl-thesis-citation-skill.git \
  ~/.workbuddy/skills/ecupl-thesis-citation
```

安装后重启 WorkBuddy，并在技能管理页面确认该 Skill 已被识别和启用。

### 更新

根据实际安装位置执行其中一条：

```bash
git -C ~/.agents/skills/ecupl-thesis-citation pull --ff-only
git -C ~/.claude/skills/ecupl-thesis-citation pull --ff-only
git -C ~/.workbuddy/skills/ecupl-thesis-citation pull --ff-only
```

## 使用

Codex：

```text
使用 $ecupl-thesis-citation，把下面资料整理成华政学位论文脚注：
作者、题名、出版信息、年份、页码……
```

Claude Code：

```text
/ecupl-thesis-citation 检查下面的脚注，说明需要修改的地方。
```

WorkBuddy：

```text
请使用 ecupl-thesis-citation，按华政格式整理下面的脚注。
```

也可以直接粘贴已有脚注，要求逐条核对文献类型、字段顺序、标点和斜体。

## 处理原则

- 先判断文献类型，再选用对应模板。
- 字段依据简表与详细规则及适用条件决定；不把某个简表示例未展示的字段一律禁止，也不追加无关信息。
- 只有正文观点依赖特定段落时才要求具体页码；孤立的一条引注不会被擅自补入页码占位符。
- 数字范围使用 `-`，中文副标题使用 `——`；WTO/GATT 争端名称和指南所列欧盟文件编号中的连接符按原例使用 `—`。
- 默认完整著录；美国判例专门简写、法律/条约/档案集简称仅按详细规则条件处理，不使用普通“同上”“前引”“ibid.”或“supra”。

## 校验

检查一条引注：

```bash
python3 scripts/lint_citation.py --language en \
  'Smith v. Raytheon Co., 297 F.Supp. 2d 399, 403 (D. Mass. 2004).'
```

检查仓库中的全部简表样例：

```bash
python3 scripts/validate_summary_refs.py
python3 scripts/validate_guide_coverage.py
```

当前校验基线：

- 182 条简表样例
- 71 条中文引注通过机械检查
- 111 条英文或其他外文引注通过机械检查

机械检查用于发现常见标点、缩写、古籍栏位、重复句点和斜体错误，不能代替同类型详细规则及原页核对。中英混合整条脚注用 `--language mixed`；原指南已发现的事实错例见 `references/verified-example-corrections.md`，真实文献不能直接复制错误案号、日期或作者姓名。

## 目录

```text
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── format-templates.md
│   ├── chinese-summary-examples.md
│   ├── english-summary-examples.md
│   ├── special-international-summary-examples.md
│   ├── general-rules.md
│   ├── detailed-*.md
│   ├── guide-coverage.md / guide-coverage.json
│   ├── guide-conflicts.md
│   └── verified-example-corrections.md
├── CHANGELOG.md
├── tests/citation_regressions.py
└── scripts/
    ├── lint_citation.py
    ├── validate_summary_refs.py
    └── validate_guide_coverage.py
```

## 许可证

指南及其中既有内容的权利归相应权利人所有。MIT License 仅适用于本项目原创的 Skill 指令、模板整理和校验脚本。详见 [NOTICE](NOTICE) 和 [LICENSE](LICENSE)。


## 原指南与版本核对

本仓库完整提供详细规则、简表、113节索引及冲突说明。原PDF不公开分发；如需逐字核对原图，将自行取得的126页同版指南放到`references/source-guide.pdf`。

```bash
python3 scripts/validate_guide_coverage.py
python3 scripts/validate_guide_coverage.py --require-source
python3 scripts/validate_summary_refs.py
python3 tests/citation_regressions.py
```

第一条在未提供原件时验证规则与索引，并明确报告缺少PDF；第二条要求原件存在且校验值匹配，不允许用结构检查代替原件核对。其他相对引用缺失仍会报错。

## 本次更新

2026-10-09完成完整指南审查与真实文献应用测试的发布：491项用例、393项要求，简表63组和113节均有测试对应。最终478条引注的机械检查未发现剩余问题，另外13项为正文/版式或不生成引注的行为。原指南自身歧义、仅指南来源和未核实精确定位均分开记录；这些数字不代表491篇文献全文核实或全部来源事实通过。详见[更新记录](CHANGELOG.md)。
