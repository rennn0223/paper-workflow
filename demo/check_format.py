"""套入並驗證本案例的 HTML 測試模板。用法：python3 demo/check_format.py"""
from html import escape
from pathlib import Path
import re
from string import Template
from xml.etree import ElementTree

root = Path(__file__).resolve().parent
source = (root / "revised.md").read_text(encoding="utf-8").strip()
parts = re.fullmatch(r"# ([^\n]+)\s+## 設計\s+(.+?)\s+## 驗證\s+(.+)", source, re.S)
if not parts:
    raise ValueError("測試稿須包含稿名、設計與驗證兩節")
title, design, evaluation = parts.groups()

def paragraphs(value):
    return "".join("<p>" + escape(p.strip()) + "</p>" for p in value.split("\n\n") if p.strip())

template = (root / "template.html").read_text(encoding="utf-8")
slots = re.sub(r"\{\{(\w+)\}\}", r"$\1", template)
result = Template(slots).substitute(title=escape(title), design=paragraphs(design),
                                    evaluation=paragraphs(evaluation))
output = root / "formatted.html"
output.write_text(result, encoding="utf-8")
saved = output.read_text(encoding="utf-8")
document = ElementTree.fromstring(saved.split("\n", 1)[1].replace('<meta charset="utf-8">', '<meta charset="utf-8"/>'))
assert document.findtext("head/title") == document.findtext("body/h1") == title
sections = document.findall("body/section")
assert [s.findtext("h2") for s in sections] == ["設計", "驗證"]
for section, original in zip(sections, (design, evaluation)):
    assert [p.text for p in section.findall("p")] == [p.strip() for p in original.split("\n\n") if p.strip()]
style = document.findtext("head/style")
assert "@page { size: A4; margin: 25mm; }" in style and "text-align: center" in style
assert "{{" not in saved
print("通過：稿名、節序、兩節逐段內容、A4 與頁邊設定、標題對齊設定、欄位填滿。")
