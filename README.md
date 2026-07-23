# 华政学位论文引注 Skill

根据《华东政法大学学位论文引注格式指南》生成和检查法学论文脚注。适用于 Codex、Claude Code 和 WorkBuddy。

规则以指南第一部分“学位论文引注格式简表”为准；简表没有规定的事项，再参考指南后文。项目不会自动改用 GB/T 7714、Bluebook、OSCOLA 或 Chicago 格式。

本项目为非官方工具，与华东政法大学无隶属、合作或背书关系。原指南 PDF 未收入仓库。

## 能做什么

- 整理中文和外文法律文献脚注
- 检查法规、案例、专著、论文、网络资料等常见文献
- 处理国际法、GATT/WTO、欧盟、古籍和档案文献
- 检查标点、括号、页码范围、缩写和斜体
- 在资料不完整时保留已确认信息，不编造缺失字段

项目收录了简表中的 182 条引注样例，并按文献类型建立模板和校验规则。

## 安装

安装后，Skill 目录中应直接包含 `SKILL.md`，不要多套一层同名文件夹。

### Codex

Codex 当前使用 `~/.agents/skills` 作为个人 Skill 目录：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/H2Aoi/ecupl-thesis-citation-skill.git \
  ~/.agents/skills/ecupl-thesis-citation
```

如果没有立即出现，重启 Codex。参见 [Codex Skills 文档](https://developers.openai.com/codex/skills)。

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
- 模板没有的日期、案号或其他字段不会因为用户提供了就自动添加。
- 只有正文观点依赖特定段落时才要求具体页码；孤立的一条引注不会被擅自补入页码占位符。
- 数字范围使用 `-`，中文副标题使用 `——`；WTO/GATT 争端名称和指南所列欧盟文件编号中的连接符按原例使用 `—`。
- 每条脚注完整著录，不使用“同上”“前引”“ibid.”或“supra”。

## 校验

检查一条引注：

```bash
python3 scripts/lint_citation.py --language en \
  'Smith v. Raytheon Co., 297 F.Supp. 2d 399, 403 (D. Mass. 2004).'
```

检查仓库中的全部简表样例：

```bash
python3 scripts/validate_summary_refs.py
```

当前校验基线：

- 182 条简表样例
- 71 条中文引注通过机械检查
- 111 条英文或其他外文引注通过机械检查

机械检查用于发现常见标点、缩写和斜体错误，不能代替与同类型简表样例的核对。

## 目录

```text
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── format-templates.md
│   ├── chinese-summary-examples.md
│   ├── english-summary-examples.md
│   ├── special-international-summary-examples.md
│   └── general-rules.md
└── scripts/
    ├── lint_citation.py
    └── validate_summary_refs.py
```

## 许可证

指南及其中既有内容的权利归相应权利人所有。MIT License 仅适用于本项目原创的 Skill 指令、模板整理和校验脚本。详见 [NOTICE](NOTICE) 和 [LICENSE](LICENSE)。
