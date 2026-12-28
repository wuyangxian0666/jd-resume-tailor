# JD Resume Tailor | JD 简历定制器

**把反复按岗位重写简历的工作，抽象为一套可复用、可确认、可验证的 AI Skill 工作流。**

## 项目背景

传统求职场景中，同一位候选人需要面向采购、运营、项目管理、技术等不同岗位调整简历。单纯让 AI 改写容易出现关键词堆叠、经历夸大、版式漂移和重复制作 Word/PDF 的问题。

本项目将 JD 分析、事实素材库、岗位匹配、模块取舍、内容确认及文档交付拆分为明确步骤，并将固定模板与内容解耦。核心目标不是生成华丽模板，而是在保持原版式的前提下，形成针对岗位的高信息密度表达。

## 工作流程

```mermaid
flowchart TD
  A[JD 文本 / 截图] --> J[确认目标公司并背调]
  J --> B[提取职责与硬性要求]
  C[经确认的个人经历素材库] --> D[岗位要求与真实证据映射]
  B --> D
  D --> E[顶部综合评价与模块取舍]
  E --> F{候选人确认内容}
  F -- 修改 --> E
  F -- 确认 --> G[复制固定 Word 母版]
  G --> H[继承格式插入综合评价及正文]
  H --> I[逐页检查与 PDF 导出]
  I --> K[按最终简历附 BOSS 开场白]
```

## 使用原则

- 每次投递先确认目标公司。截图里已有公司名就直接查，缺失时再问。背调建议附来源，单独交给求职者。
- 自然写完整经历，不默认压成一页。第一页展示最相关经历，第二页可以继续展开项目和技能。只在用户或招聘方明确要求时按一页优化。
- 预览时提供岗位证据及附件建议，确认后排版。交付 Word 和 PDF 时，根据当次定稿自动附一段 50–100 字的 BOSS 开场白，前 15 字突出优势。定稿含相关作品集链接时提醒 HR 查看。示例数据仅用于演示。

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

## 安装与使用（主分支最新版）

### ChatGPT（支持自定义 Skill 的环境）

1. [下载主分支 ZIP](https://github.com/wuyangxian0666/jd-resume-tailor/archive/refs/heads/main.zip)，解压后将包含 SKILL.md 的根目录改名为 `jd-resume-tailor`，将该目录重新压缩为 ZIP。也可查看 [Releases](https://github.com/wuyangxian0666/jd-resume-tailor/releases) 中的版本说明与安装包。
2. 在支持 Skill 导入/安装的 ChatGPT 环境中上传 ZIP，告诉 AI “请检查并安装这个 Skill”。安装完成后在新对话中选择或 @ 调用 `jd-resume-tailor`。如果当前账户没有 Skill 功能，可解压并将 `SKILL.md`、模板与素材一同交给支持文件处理的 AI，按其工作流运行（非永久安装）。
3. 首次使用提供自己的 Word 母版、匿名或真实但仅在私有环境中的经历素材、历史简历，要求仅使用已确认的事实。参考虚构素材库格式建立个人素材库；不要把虚构资料混入真实简历。
4. 每次申请新岗位时，发送 JD 文字或截图，例如：“使用 @jd-resume-tailor，基于我的母版和经历匹配这份 JD，先给我调整方案和完整内容，确认后输出 Word 和 PDF。”
5. 审核综合评价和各模块；明确回复确认后，获取 DOCX/PDF。需要支持 Word/PDF 文件生成和渲染检查的环境；不支持时仅提供文本方案或 DOCX，不能承诺自动导出 PDF。

### Codex

解压后将完整 `jd-resume-tailor/` 文件夹（含 SKILL.md、assets、references、scripts）放到项目的 `.agents/skills/` 或用户的 `~/.agents/skills/`。在新会话中调用该 Skill。脚本需要 Python 及 requirements.txt 中的依赖；PDF 还需可用的 Word 或 LibreOffice 渲染环境。

**注意：** 公共安装包只含虚构示例与可复用工作流，不是独立 APP，也不会内置任何候选人的真实信息或私有模板。用户需自行提供个人资料。固定模板适配脚本是演示原型，对其他母版使用前必须核对锚点和样式。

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

