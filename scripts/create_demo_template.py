#!/usr/bin/env python3
"""Create a fictional, privacy-safe template that demonstrates the layout conventions."""
from pathlib import Path
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import argparse

FONT = "Microsoft YaHei"
def fmt(run, size, bold=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"),"微软雅黑")
    return run

def para(doc, text, size=9, bold=False, align=None, before=0, after=0, line=15):
    p=doc.add_paragraph()
    p.paragraph_format.space_before=Pt(before)
    p.paragraph_format.space_after=Pt(after)
    p.paragraph_format.line_spacing=Pt(line)
    if align is not None: p.alignment=align
    fmt(p.add_run(text), size, bold)
    return p

def heading(doc, text):
    p=para(doc,text,11,True,before=8,line=16)
    p.paragraph_format.keep_with_next=True
    pr=p._p.get_or_add_pPr()
    b=OxmlElement("w:pBdr")
    bottom=OxmlElement("w:bottom")
    for key,val in {"val":"single","sz":"4","space":"0","color":"auto"}.items():
        bottom.set(qn("w:"+key),val)
    b.append(bottom); pr.append(b)
    return p

def detail(doc,label,text,bullet=True):
    p=doc.add_paragraph(style="List Bullet" if bullet else "Normal")
    p.paragraph_format.space_before=Pt(0)
    p.paragraph_format.space_after=Pt(0)
    p.paragraph_format.line_spacing=Pt(15)
    fmt(p.add_run(label+"："),9,True)
    fmt(p.add_run(" "+text),9,False)
    return p

def main(out):
    path=Path(out)
    if path.exists(): raise FileExistsError(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    d=Document()
    sec=d.sections[0]
    sec.page_width=Mm(215.9); sec.page_height=Mm(279.4)
    sec.top_margin=Mm(10); sec.bottom_margin=Mm(0)
    sec.left_margin=Mm(12); sec.right_margin=Mm(11)
    d.core_properties.author="Fictional demo"
    d.core_properties.last_modified_by="Fictional demo"
    d.core_properties.title="JD Resume Tailor - fictional template"
    d.core_properties.subject="Demonstration data only"
    para(d,"示例候选人",18,True,WD_ALIGN_PARAGRAPH.CENTER,before=12,after=4,line=20)
    para(d,"[电话]  |  candidate@example.com",10,False,WD_ALIGN_PARAGRAPH.CENTER,line=16)
    heading(d,"教育背景")
    para(d,"2021.09–2025.06       示例大学       信息工程       本科",10,True,line=16)
    detail(d,"课程","数据整理、工程项目协作与信息系统基础")
    heading(d,"实习经历")
    para(d,"2025.01–2025.05       示例科技公司       运营支持实习生",10,True,line=16)
    detail(d,"需求收集","整理业务同事的需求，按类型记录待办事项，并跟进处理状态。")
    detail(d,"数据维护","维护示例项目台账，对比处理进度，协助制作周期性汇总。")
    heading(d,"项目经历")
    para(d,"2025.03–2025.05       任务登记工具       虚构示例项目",10,True,line=16)
    detail(d,"项目背景","为展示流程改进方法而构造的练习案例，不代表任何真实业绩。",False)
    detail(d,"需求与方案","根据模拟需求设计登记字段、任务状态和复核规则。")
    detail(d,"测试与反馈","使用虚构样本验证字段完整性，并记录待改善场景。")
    heading(d,"校园经历")
    para(d,"2022.09–2024.06       示例社团       活动协作成员",10,True,line=16)
    detail(d,"协作","在练习场景中整理任务清单、活动材料与反馈。")
    heading(d,"技能特长")
    detail(d,"工具","Excel、Word；示例数据整理与流程设计。",False)
    d.save(path)
    return path

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",nargs="?",default="assets/demo-template.docx")
    args=parser.parse_args()
    print(main(args.output))
