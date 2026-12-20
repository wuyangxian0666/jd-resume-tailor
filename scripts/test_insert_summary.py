#!/usr/bin/env python3
"""Verify the summary patch is strictly additive and leaves the original DOCX unchanged."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from create_demo_template import main
from insert_summary import insert

NS={"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
XML="word/document.xml"

class SummaryTests(unittest.TestCase):
    def test_additive_patch_and_duplicate_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=main(Path(tmp)/"template.docx")
            original=hashlib.sha256(src.read_bytes()).hexdigest()
            dst=Path(tmp)/"tailored.docx"
            insert(src,dst,"示例候选人具备**需求梳理**与台账维护实践，关注任务推进、协同与复核。")
            self.assertEqual(hashlib.sha256(src.read_bytes()).hexdigest(),original)
            with ZipFile(src) as a, ZipFile(dst) as b:
                self.assertEqual(a.namelist(),b.namelist())
                for n in a.namelist():
                    if n!=XML: self.assertEqual(a.read(n),b.read(n),n)
                baseline=etree.fromstring(a.read(XML)).find("w:body",NS)
                edited=etree.fromstring(b.read(XML)).find("w:body",NS)
                heads=[c for c in edited if c.tag.endswith("}p") and "".join(c.xpath(".//w:t/text()",namespaces=NS)).strip()=="综合评价"]
                self.assertEqual(len(heads),1)
                head=heads[0]; idx=edited.index(head); summary=edited[idx+1]
                self.assertIn("需求梳理","".join(summary.xpath(".//w:t/text()",namespaces=NS)))
                self.assertTrue(summary.xpath(".//w:r[w:rPr/w:b]/w:t[text()='需求梳理']",namespaces=NS))
                edited.remove(summary); edited.remove(head)
                self.assertEqual(etree.tostring(baseline,method="c14n"),etree.tostring(edited,method="c14n"))
            with self.assertRaises(ValueError): insert(dst,Path(tmp)/"again.docx","不应重复添加")
            with self.assertRaises(ValueError): insert(src,src,"不应覆盖母版")

if __name__=="__main__":
    unittest.main()
