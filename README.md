# ECUPL Thesis Citation Skill

按照《华东政法大学学位论文引注格式指南》生成、转换和核查法学学位论文脚注引注的 Codex Skill。

本项目以指南第一部分“学位论文引注格式简表”为控制依据；只有简表没有解决的问题，才使用指南后续通用规则补充。重点严格保留字段顺序、标点、括号、空格、缩写、大小写和斜体边界，不会自动套用 GB/T 7714、Bluebook、OSCOLA、Chicago 等其他引注体系。

> 本项目是独立制作的非官方工具，与华东政法大学不存在隶属、合作或背书关系。原指南 PDF 未收录在仓库中。

## 覆盖范围

- 中文法律、法规规章、司法解释、规范性文件和法院案例
- 港澳台地区立法与案例
- 中文专著、译著、编著析出文献、论文、报纸和网络资源
- 美国、英国及英联邦法律、法规和法院案例
- 英文图书、期刊论文、学位论文、研究报告、辞书和网络资源
- 古籍、中英文档案
- 国际条约、国际法院、国际仲裁和国际组织文件
- GATT/WTO 与欧盟文献
- 引注信号、转引、脚注位置、引文和通用标点规则

仓库逐条固化了简表中的 182 条引注样例，其中包括 55 条英文原始文献和英文次级文献样例。

## 严格格式原则

- 先识别文献小类，再匹配一个同类型简表样例；不得自由拼接相邻模板。
- 只替换作者、题名、年份、案号、页码等事实字段，保留样例的格式骨架。
- 英文案例当事人名称使用正体；简表中只有 *Aramco*、*In re*、*ex parte* 等特定内容使用斜体。
- WTO/GATT 争端名称依简表使用斜体，国际法院、国际仲裁和欧盟案件名称保持正体。
- 严格区分 `F.Supp. 2d`、`W.L.R.`、`E.C.R.`、`p.`、`pp.`、`para.`、`paras.` 等缩写。
- 严格区分中文标题中的 `——`、数字范围中的 `-` 和 WTO/GATT 争端名称中的 `—`。
- 不编造缺失的作者、版本、案号、文书称谓、文件编号、页码或访问日期。
- 每条脚注完整著录，不使用“同上”“前引”“ibid.”或“supra”等交叉引注简称。

## 安装

将仓库克隆到 Codex 的个人 Skill 目录：

```bash
git clone https://github.com/H2Aoi/ecupl-thesis-citation-skill.git \
  ~/.codex/skills/ecupl-thesis-citation
```

如果 Codex 已在运行，请重新载入 Skill 或新建任务，使其发现新安装的 Skill。

## 使用

在请求中调用 `$ecupl-thesis-citation`，并提供已有的书目信息：

```text
使用 $ecupl-thesis-citation，把下面资料整理成华政学位论文脚注：
作者、题名、出版信息、年份、页码……
```

也可以要求核查已有脚注：

```text
使用 $ecupl-thesis-citation，逐条检查下面的脚注，尤其核对英文标点和斜体。
```

示例：

```text
王泽鉴：《债法原理——基本理论：债之发生、契约、无因管理》（增订新版），2021年作者自版，第92页。
```

```text
Smith v. Raytheon Co., 297 F.Supp. 2d 399, 403 (D. Mass. 2004).
```

## 校验工具

检查一条高风险英文引注中的机械格式错误：

```bash
python3 scripts/lint_citation.py --language en \
  'Smith v. Raytheon Co., 297 F.Supp. 2d 399, 403 (D. Mass. 2004).'
```

检查简表逐条样例的覆盖数量、英文标点和脆弱格式约束：

```bash
python3 scripts/validate_summary_refs.py
```

当前完整性基线：

- 182 条简表样例均已纳入逐类别校验
- 55 条英文原始/次级样例通过机械格式检查
- Skill 结构通过 Codex `quick_validate.py` 校验

机械检查只能发现全角标点、错误缩写、斜体标记不平衡等常见问题，不能代替与同类型简表样例的逐字符比较。

## 项目结构

```text
ecupl-thesis-citation-skill/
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

## 说明与许可证

本仓库不包含原始《华东政法大学学位论文引注格式指南》PDF。指南及其中既有内容的权利归相应权利人所有；MIT License 仅适用于本项目原创的 Skill 指令、模板整理和校验脚本。详见 [NOTICE](NOTICE) 与 [LICENSE](LICENSE)。
