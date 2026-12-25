"""Build an editable DOCX using only Python's standard library."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape

base = Path(__file__).parent
lines = (base / "Modul_AI_Engineering.md").read_text(encoding="utf-8").splitlines()
paragraphs = []
in_code = False
first_h1 = True

def para(text, style=None, code=False, bullet=False):
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    if bullet:
        ppr = '<w:pPr><w:ind w:left="360"/><w:spacing w:after="80"/></w:pPr>'
        text = "•  " + text
    font = '<w:rPr><w:rFonts w:ascii="Menlo" w:hAnsi="Menlo"/><w:sz w:val="17"/><w:color w:val="17365D"/></w:rPr>' if code else ""
    paragraphs.append(f'<w:p>{ppr}<w:r>{font}<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')

for line in lines:
    if line.strip().startswith("```"):
        in_code = not in_code
        continue
    if in_code:
        para(line, code=True)
    elif line.startswith("# "):
        title = line[2:]
        if not first_h1:
            paragraphs.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        first_h1 = False
        para(title, "Heading1")
    elif line.startswith("## "):
        para(line[3:], "Heading2")
    elif line.startswith("### "):
        para(line[4:], "Heading3")
    elif line.startswith("- "):
        para(line[2:], bullet=True)
    elif line.startswith("| "):
        para(line, code=True)
    elif line.startswith("> "):
        para(line[2:], "Quote")
    elif line.strip():
        # Preserve readable text while removing common inline Markdown marks.
        text = line.replace("**", "").replace("`", "")
        para(text)
    else:
        paragraphs.append("<w:p/>")

document = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>''' + "".join(paragraphs) + '''
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="500" w:footer="500"/></w:sectPr>
</w:body></w:document>'''
styles = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="20"/><w:color w:val="24364B"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="280" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="360" w:after="200"/></w:pPr><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="102B4C"/><w:sz w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="280" w:after="140"/></w:pPr><w:rPr><w:b/><w:color w:val="1F5C91"/><w:sz w:val="26"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="200" w:after="100"/></w:pPr><w:rPr><w:b/><w:color w:val="087E83"/><w:sz w:val="22"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/><w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="300"/><w:spacing w:before="100" w:after="100"/></w:pPr><w:rPr><w:i/><w:color w:val="087E83"/></w:rPr></w:style></w:styles>'''
types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>'''
rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'''
docrels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'''
target = base.parent / "Modul_AI_Engineering.docx"
with ZipFile(target, "w", ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", document)
    z.writestr("word/styles.xml", styles)
    z.writestr("word/_rels/document.xml.rels", docrels)
print(target)
