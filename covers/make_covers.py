#!/usr/bin/env python3
"""Write the cover page templates in this folder (A4, one page each).

Every cover is original work of the WordKu project: rectangles, ellipses and text boxes drawn
here, no pictures, and only fonts WordKu ships (Antonio, Source Sans 3, Source Serif 4; OFL-1.1).
No font is embedded in the files. Run: python3 covers/make_covers.py
"""
import os
import zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
MM = 36000  # EMU per millimetre
A4_W, A4_H = 210, 297  # mm

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')


class Cover:
    def __init__(self):
        self.items = []

    def _anchor(self, x, y, w, h, body, behind):
        n = len(self.items) + 1
        self.items.append(
            f'<w:r><w:drawing><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" '
            f'relativeHeight="{n}" behindDoc="{1 if behind else 0}" locked="0" layoutInCell="1" allowOverlap="1">'
            f'<wp:simplePos x="0" y="0"/>'
            f'<wp:positionH relativeFrom="page"><wp:posOffset>{round(x * MM)}</wp:posOffset></wp:positionH>'
            f'<wp:positionV relativeFrom="page"><wp:posOffset>{round(y * MM)}</wp:posOffset></wp:positionV>'
            f'<wp:extent cx="{round(w * MM)}" cy="{round(h * MM)}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
            f'<wp:wrapNone/><wp:docPr id="{n}" name="Shape {n}"/><wp:cNvGraphicFramePr/>'
            f'<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">'
            f'<wps:wsp>{body}</wps:wsp></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>')

    def shape(self, x, y, w, h, fill=None, line=None, line_pt=1.0, kind="rect"):
        """A filled or outlined shape; positions and sizes in mm from the page's top left."""
        f = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
        ln = (f'<a:ln w="{round(line_pt * 12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
              if line else '<a:ln><a:noFill/></a:ln>')
        self._anchor(x, y, w, h,
                     f'<wps:cNvSpPr/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{round(w * MM)}" cy="{round(h * MM)}"/></a:xfrm>'
                     f'<a:prstGeom prst="{kind}"><a:avLst/></a:prstGeom>{f}{ln}</wps:spPr><wps:bodyPr/>', True)

    def text(self, x, y, w, h, paras):
        """A text box. paras: (text, font, size pt, colour, bold, align) each."""
        ps = ""
        for t, font, size, colour, bold, align in paras:
            b = "<w:b/>" if bold else ""
            ps += (f'<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="{align}"/></w:pPr><w:r><w:rPr>'
                   f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>{b}<w:color w:val="{colour}"/>'
                   f'<w:sz w:val="{round(size * 2)}"/><w:szCs w:val="{round(size * 2)}"/></w:rPr>'
                   f'<w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')
        self._anchor(x, y, w, h,
                     f'<wps:cNvSpPr txBox="1"/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{round(w * MM)}" cy="{round(h * MM)}"/></a:xfrm>'
                     f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></wps:spPr>'
                     f'<wps:txbx><w:txbxContent>{ps}</w:txbxContent></wps:txbx>'
                     f'<wps:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></wps:bodyPr>', False)

    def save(self, name, title):
        doc = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>'
               f'<w:p>{"".join(self.items)}</w:p>'
               f'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
               f'<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/></w:sectPr>'
               f'</w:body></w:document>')
        types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                 '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                 '</Types>')
        rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                '</Relationships>')
        core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/">'
                f'<dc:title>{escape(title)}</dc:title><dc:creator>WordKu project</dc:creator></cp:coreProperties>')
        path = os.path.join(HERE, name)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            # Fixed timestamps: the same script always writes the same bytes.
            for part, data in (("[Content_Types].xml", types), ("_rels/.rels", rels),
                               ("docProps/core.xml", core), ("word/document.xml", doc)):
                z.writestr(zipfile.ZipInfo(part, (2026, 12, 23, 0, 0, 0)), data)
        print("wrote", name)


ANT, SANS, SERIF = "Antonio", "Source Sans 3", "Source Serif 4"


def bisnis():
    c = Cover()
    navy, orange, grey = "1F3A5F", "E07A1F", "5B6770"
    c.shape(0, 0, 68, A4_H, fill=navy)
    c.shape(68, 0, 3, A4_H, fill=orange)
    c.shape(84, 62, 40, 2.5, fill=orange)
    c.text(84, 72, 112, 62, [("[JUDUL DOKUMEN]", ANT, 44, navy, True, "left")])
    c.text(84, 138, 112, 24, [("[Subjudul atau keterangan singkat dokumen]", SANS, 15, grey, False, "left")])
    c.text(84, 232, 112, 34, [("[Nama Penulis]", SANS, 14, navy, True, "left"),
                              ("[Jabatan]", SANS, 12, grey, False, "left"),
                              ("[Nama Perusahaan]", SANS, 12, grey, False, "left")])
    c.text(8, 238, 54, 30, [("[TAHUN]", ANT, 40, "FFFFFF", True, "left")])
    c.shape(8, 232, 22, 1.2, fill=orange)
    c.save("Bisnis.docx", "Cover: Bisnis")


def tesis():
    c = Cover()
    green, dark, grey = "1F4D3A", "1B1B1B", "555555"
    c.shape(12, 12, A4_W - 24, A4_H - 24, line=green, line_pt=2.25)
    c.shape(15, 15, A4_W - 30, A4_H - 30, line=green, line_pt=0.5)
    c.text(30, 38, 150, 22, [("[NAMA UNIVERSITAS]", SERIF, 16, green, True, "center"),
                             ("[Fakultas / Program Studi]", SERIF, 12, grey, False, "center")])
    c.text(30, 88, 150, 56, [("[Judul Tesis atau Karya Ilmiah]", SERIF, 26, dark, True, "center")])
    c.shape(101, 150, 8, 8, fill=green, kind="diamond")
    c.shape(60, 153.6, 36, 0.5, fill=green)
    c.shape(114, 153.6, 36, 0.5, fill=green)
    c.text(30, 166, 150, 16, [("Diajukan untuk memenuhi persyaratan memperoleh gelar [Gelar]", SERIF, 11, grey, False, "center")])
    c.text(30, 198, 150, 26, [("[Nama Penulis]", SERIF, 15, dark, True, "center"),
                              ("[Nomor Induk]", SERIF, 12, grey, False, "center")])
    c.text(30, 256, 150, 14, [("[Kota], [Tahun]", SERIF, 13, green, True, "center")])
    c.save("Tesis.docx", "Cover: Tesis")


def teknik():
    c = Cover()
    coal, yellow, grey, steel = "263238", "F2B705", "546E7A", "37474F"
    c.shape(0, 0, A4_W, 118, fill=coal)
    for i in range(6):  # a ruled field at the right of the block
        c.shape(150 + i * 9, 0, 0.5, 118, fill=steel)
    for i in range(5):
        c.shape(150, 20 + i * 20, 60, 0.5, fill=steel)
    c.shape(0, 118, A4_W, 5, fill=yellow)
    c.text(20, 30, 125, 16, [("[JENIS DOKUMEN TEKNIK]", SANS, 12, yellow, True, "left")])
    c.text(20, 44, 125, 62, [("[JUDUL PROYEK]", ANT, 42, "FFFFFF", True, "left")])
    rows = [("Disusun oleh", "[Nama / Tim]"), ("Instansi", "[Nama Instansi]"),
            ("Nomor dokumen", "[Nomor]"), ("Tanggal", "[Tanggal]")]
    for i, (k, v) in enumerate(rows):
        y = 150 + i * 16
        c.text(20, y, 45, 8, [(k, SANS, 11, grey, False, "left")])
        c.text(68, y, 120, 8, [(v, SANS, 12, coal, True, "left")])
        c.shape(20, y + 10, 170, 0.3, fill="B0BEC5")
    for i in range(4):
        c.shape(20 + i * 9, 262, 6, 6, fill=yellow if i == 0 else None, line=coal, line_pt=0.75)
    c.text(120, 261, 70, 10, [("[Revisi 0]", SANS, 11, grey, False, "right")])
    c.save("Teknik.docx", "Cover: Teknik")


def modern():
    c = Cover()
    teal, sand, ink, grey = "0E7C7B", "F4A259", "17252A", "5F6B6D"
    c.shape(96, 0, 114, 114, fill=teal, kind="ellipse")
    c.shape(150, 96, 44, 44, fill=sand, kind="ellipse")
    c.shape(18, 214, 26, 26, fill=ink, kind="ellipse")
    c.shape(36, 228, 54, 54, line=teal, line_pt=2.0, kind="ellipse")
    c.text(20, 132, 128, 50, [("[Judul Dokumen]", SANS, 38, ink, True, "left")])
    c.text(20, 184, 128, 20, [("[Subjudul atau ringkasan satu kalimat]", SANS, 14, grey, False, "left")])
    c.text(110, 250, 82, 26, [("[Nama Penulis]", SANS, 13, ink, True, "right"),
                              ("[Nama Instansi]", SANS, 12, grey, False, "right"),
                              ("[Tahun]", SANS, 12, teal, True, "right")])
    c.save("Modern.docx", "Cover: Modern")


def sederhana():
    c = Cover()
    red, ink, grey = "C8102E", "1B1B1B", "666666"
    c.shape(22, 44, 12, 12, fill=red)
    c.text(22, 66, 160, 50, [("[Judul Dokumen]", SERIF, 34, ink, True, "left")])
    c.shape(22, 122, 166, 0.5, fill=ink)
    c.text(22, 128, 160, 20, [("[Subjudul]", SANS, 15, grey, False, "left")])
    c.text(22, 246, 160, 26, [("[Nama Penulis]", SANS, 13, ink, True, "left"),
                              ("[Nama Instansi]", SANS, 12, grey, False, "left"),
                              ("[Tanggal]", SANS, 12, grey, False, "left")])
    c.shape(22, 276, 40, 1.5, fill=red)
    c.save("Sederhana.docx", "Cover: Sederhana")


if __name__ == "__main__":
    for make in (bisnis, tesis, teknik, modern, sederhana):
        make()
