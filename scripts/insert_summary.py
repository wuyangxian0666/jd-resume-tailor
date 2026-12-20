#!/usr/bin/env python3
"""Insert one JD-adapted summary before the original first section of this template.
Keep all other DOCX parts and document-body children intact. Never overwrite source.
"""
import argparse
import copy
import re
from pathlib import Path
from zipfile import ZipFile
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML = "http://www.w3.org/XML/1998/namespace"
NS = {"w": W}
def w(name):
    return f"{{{W}}}{name}"

def plain(p):
    return "".join(p.xpath(".//w:t/text()", namespaces=NS)).strip()

def new_run(style, text, emph=None):
    run = etree.Element(w("r"))
    if style is not None:
        props = copy.deepcopy(style)
    else:
        props = etree.Element(w("rPr"))
    if emph is not None:
        for tag in ("b", "bCs"):
            for e in props.findall(w(tag)): props.remove(e)
        if emph:
            etree.SubElement(props,w("b"))
    if len(props):
        run.append(props)
    t = etree.SubElement(run,w("t"))
    if text != text.strip():
        t.set(f"{{{XML}}}space","preserve")
    t.text = text
    return run

def nonbold(rpr):
    if rpr is None: return False
    b=rpr.find(w("b"))
    return b is None or b.get(w("val")) in {"0","false","off"}

def add_paragraph(pstyle, line, run_style, summary=False):
    p=etree.Element(w("p"))
    if pstyle is not None:
        p.append(copy.deepcopy(pstyle))
    if summary:
        spans = re.split(r"(\*\*.+?\*\*)",line)
        for span in spans:
            if not span: continue
            bold=span.startswith("**") and span.endswith("**")
            p.append(new_run(run_style,span[2:-2] if bold else span,bold))
    else:
        p.append(new_run(run_style,line))
    return p

def insert(source,output,summary):
    source=Path(source).resolve(); output=Path(output).resolve()
    if source==output or output.exists():
        raise ValueError("Output must be a new file, different from the immutable template.")
    summary=" ".join(summary.split())
    if not summary:
        raise ValueError("Summary cannot be empty.")
    with ZipFile(source) as zin:
        path="word/document.xml"
        document=etree.fromstring(zin.read(path))
        body=document.find(w("body"))
        paragraphs=body.findall(w("p"))
        if any(plain(p)=="综合评价" for p in paragraphs):
            raise ValueError("Summary heading already exists; edit that copy instead.")
        heading=next((p for p in paragraphs if plain(p)=="教育背景"),None)
        example=next((p for p in paragraphs if plain(p).startswith("项目背景：")),None)
        if heading is None or example is None:
            raise ValueError("Required template styles/anchors not found; inspect the template first.")
        heading_rpr=next((r.find(w("rPr")) for r in heading.findall(w("r")) if plain(r)),None)
        body_rpr=next((r.find(w("rPr")) for r in example.findall(w("r")) if plain(r) and not plain(r).startswith("项目背景") and nonbold(r.find(w("rPr")))),None)
        if heading_rpr is None or body_rpr is None:
            raise ValueError("Could not resolve template run styles.")
        heading.addprevious(add_paragraph(heading.find(w("pPr")),"综合评价",heading_rpr))
        heading.addprevious(add_paragraph(example.find(w("pPr")),summary,body_rpr,True))
        patched=etree.tostring(document,encoding="UTF-8",xml_declaration=True,standalone=True)
        with ZipFile(output,"w") as zout:
            for item in zin.infolist():
                zout.writestr(item,patched if item.filename==path else zin.read(item.filename))
    return output

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--summary",required=True,help="Approved summary; **text** marks selective emphasis.")
    args=parser.parse_args()
    print(insert(args.source,args.output,args.summary))
