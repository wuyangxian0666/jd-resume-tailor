---
name: jd-resume-tailor
description: Tailor a resume from a job description, screenshot, or link using an evidence bank and a locked editable Word template; draft a role-specific professional summary and relevant modules, request user approval, then deliver DOCX and PDF. Use for role-specific resume tailoring and verifiable document workflows.
---

# JD 简历定制器（公开示例版）

## 输入与配置

- 接收 JD 文字、截图或链接，识别岗位职责、必需条件、加分条件与岗位场景。截图不可读的内容不要猜。
- 先使用用户授权的真实经历素材库与最新确认简历。参考 [虚构素材库示例](references/experience-bank.example.md) 的结构，替换为自己的资料；禁止把虚构示例、JD 原文或不确定历史草稿当个人事实。
- 固定用户指定的可编辑 Word 母版；公开示例为 `assets/demo-template.docx`。不可把不同岗位的简历直接当作新母版。不覆盖原文件；保留页面尺寸、边距、字体、字号、项目符号、分隔线、对齐、图片及锚点。个人母版和素材只在私有工作环境管理。

## 分析与内容方案

1. 对 JD 的核心需求建立映射：要求 → 真实经历证据 → 可用简历模块 → 建议表达 → 缺口。
2. 首个正文模块是“综合评价”，固定放在姓名与联系方式下方、其余详细经历之前。默认真实渲染为 3–5 行、自然段表述，从最强岗位匹配优势开头，整合约 3 项有证据的能力、相关经历、可信成果及岗位价值；选择性加粗，逐岗位重写。缺少直接经历时明确可迁移能力，不能虚构。
3. 默认教育背景、实习经历、项目经历、校园经历、技能特长；按岗位选择、排序和精简模块，尽量保留原模板结构。只写有支持的数字，区分负责/参与/了解。
4. 提交简明 JD 画像、关键匹配理由、模块调整方案、待确认信息及完整可直接使用的正文；默认 1–2 页。等待用户确认，不把未确认文字写进正式文件。

## 生成与校验

- 先读取文档/PDF 操作指南，复制用户原本的 Word 母版。示例模板用 `python scripts/create_demo_template.py` 可重新生成。
- 使用 `python scripts/insert_summary.py assets/demo-template.docx working.docx --summary '经用户确认的**综合评价**'` 演示通过 OOXML 继承母版样式、插入两段而不改其他 XML 和包内文件；替换到不同实际母版前须核对脚本查找的原型。
- 在工作副本中修改经确认的模块，保留段落、运行格式与原生结构；不能通过改变母版字体/字号/边距/行距压页。若溢出两页，应先经确认精简内容。
- PDF 从最终可编辑 DOCX 导出，而非制作两套内容。渲染每页检查字体、强调、行距、日期对齐、重叠、裁切、孤行及第三页；字库缺失需如实说明。确保 PDF 可检索，文件名明确岗位，且不覆盖旧简历。
- 不自动发送或公开个人资料；提交前由用户确认。不把展示版虚构材料写入真实简历。
