# JD Resume Tailor | JD 简历定制器

**把反复按岗位重写简历的工作，抽象为一套可复用、可确认、可验证的 AI Skill 工作流。**

## 项目背景

传统求职场景中，同一位候选人需要面向采购、运营、项目管理、技术等不同岗位调整简历。单纯让 AI 改写容易出现关键词堆叠、经历夸大、版式漂移和重复制作 Word/PDF 的问题。

本项目将 JD 分析、事实素材库、岗位匹配、模块取舍、内容确认及文档交付拆分为明确步骤，并将固定模板与内容解耦。核心目标不是生成华丽模板，而是在保持原版式的前提下，形成针对岗位的高信息密度表达。

## 工作流程

```mermaid
flowchart TD
  A[JD 文本 / 截图] --> B[提取职责与硬性要求]
  C[经确认的个人经历素材库] --> D[岗位要求与真实证据映射]
  B --> D
  D --> E[顶部综合评价与模块取舍]
  E --> F{候选人确认内容}
  F -- 修改 --> E
  F -- 确认 --> G[复制固定 Word 母版]
  G --> H[继承格式插入综合评价及正文]
  H --> I[逐页检查与 PDF 导出]
```

## 核心设计

| 问题 | 解决方案 |
|---|---|
| 每个岗位都要重新思考如何表达 | JD → 证据 → 表述的映射，素材库模块化复用 |
| HR 难以快速看到岗位匹配点 | 联系方式下方生成 3–5 行定制综合评价，后文展开证据 |
| AI 写入未经确认的经历 | 证据来源与确认状态分离，缺口标记、人工确认 |
| 修改 Word 容易破坏格式 | 母版不可覆盖，通过 OOXML 复制既有段落及运行格式 |
| Word 与 PDF 可能不一致 | 从最终 Word 导出 PDF，逐页检查内容、分页与视觉版式 |

## 演示（全部为虚构数据）

**示例 JD：** 运营支持岗位，要求梳理需求、维护进度台账、跨团队推进任务并推动流程改进。

**综合评价示例：** 信息工程学习背景，具备需求梳理、台账维护与任务推进的实践思路。能够结合模拟运营支持场景整理需求、跟踪事项及复核信息；在流程练习项目中设计结构化字段与状态规则，并通过虚构测试样本验证信息完整性。擅长从记录和反馈中发现改进点，适用于需要协作、数据整理和流程优化的运营支持工作。该段示例并非任何真实候选人的经历证明。

- [脱敏 Word 母版](assets/demo-template.docx)
- [顶部综合评价示例 Word](assets/demo-tailored.docx)
- [顶部综合评价示例 PDF](assets/demo-tailored.pdf)
- [Skill 定义](SKILL.md)
- [虚构经历素材库](references/experience-bank.example.md)

## 运行示例

此仓库是 AI Skill 工作流与可复现的 Word 格式操作示例，不是一个独立运行的大模型服务或招聘系统。JD 理解与个性化内容撰写由调用 Skill 的 AI 完成；Python 脚本负责确定性的模板和综合评价插入步骤。

```bash
pip install -r requirements.txt
python scripts/create_demo_template.py working/demo.docx
python scripts/insert_summary.py working/demo.docx working/tailored.docx --summary "具备**需求梳理与数据维护**实践，能够跟踪任务并优化流程。"
python scripts/test_insert_summary.py
```

可使用 Word 或 LibreOffice 打开最终 DOCX，检查版式后导出 PDF。若指定中文字体未安装，实际渲染可能出现字体替换，需人工检查。

## 验证与隐私

测试验证：母版哈希不变、只插入评价标题和正文两个段落、无关 DOCX XML 及包内文件保持一致、加粗标记正确、脚本拒绝覆盖母版及重复插入。示例文档采用新生成的虚构数据，无真实姓名、照片、电话、邮件、公司内部数据或私人工作记录。私人模板和真实素材库不进入本仓库。

## 技术栈

AI Skill · Python · python-docx · lxml/OOXML · Word · PDF

