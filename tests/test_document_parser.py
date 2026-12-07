from __future__ import annotations

import hashlib
import zipfile

from scripts.document_parser import parse_document


def test_docx_parser_extracts_paragraphs_tables_and_source_hash(tmp_path):
    path = tmp_path / "spec.docx"
    xml = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
      <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Overview</w:t></w:r></w:p>
      <w:tbl><w:tr><w:tc><w:p><w:r><w:t>Signal</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
    </w:body></w:document>'''
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)
    result = parse_document(path)
    assert result["source"]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert result["blocks"][0]["locator"] == {"paragraph": 1}
    assert result["blocks"][0]["style"] == "Heading1"
    assert result["blocks"][1]["locator"] == {"table": 1}
    assert result["blocks"][1]["rows"][0]["cells"] == ["Signal"]
