#!/usr/bin/env python3
"""Usage: build_rebuttal.py case.json out_dir  (image paths are relative to case.json)"""
import json, re, shutil, subprocess, sys
from pathlib import Path
from docx import Document
from docx.shared import Inches

def add_section(doc, sec, base, heading):
    doc.add_heading(heading, level=2)
    if sec.get("text"):
        doc.add_paragraph(sec["text"])
    for b in sec.get("bullets", []):
        doc.add_paragraph(b, style="List Bullet")
    for img in sec.get("images", []):
        if not img.get("path"):
            continue
        path = base / img["path"]
        if not path.is_file():
            sys.exit(f"Missing image: {path}")
        pic = doc.add_picture(str(path), width=Inches(6))
        if pic.height > Inches(7.5):
            pic.width = int(pic.width * Inches(7.5) / pic.height)
            pic.height = Inches(7.5)
        doc.add_paragraph(img.get("caption", ""), style="Caption")

def header(doc, title, o):
    doc.add_heading(title, level=1)
    doc.add_paragraph(f"Order {o['number']} | Customer: {o['customer']}")

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    case_path, out = Path(sys.argv[1]), Path(sys.argv[2])
    case = json.loads(case_path.read_text(encoding="utf-8"))
    o, m, base = case["order"], case["merchant"], case_path.parent
    out.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9-]", "", o["number"]) or "case"

    doc = Document()
    header(doc, "Proof of Service / Chargeback Rebuttal", o)
    doc.add_paragraph(f"Order date: {o['date']}\nDelivered: {o['delivered']} | Chargeback filed: {o['filed']}\nReason: Fraudulent\nAmount: {o['amount']} (fee {o['fee']})\nResponse deadline: {o['deadline']}")
    doc.add_paragraph("Dear Dispute Resolution Team,")
    doc.add_paragraph(case["opening"])
    for i, sec in enumerate(case["sections"], 1):
        add_section(doc, sec, base, f"{i}. {sec['title']}")
    add_section(doc, {"bullets": case["summary"]}, base, "Summary of Evidence")
    doc.add_paragraph(case["closing"])
    doc.add_paragraph("Sincerely,\n" + "\n".join(v for v in (m.get("name"), m.get("email"), m.get("website")) if v))
    files = [out / f"Chargeback_Rebuttal_Order_{slug}.docx"]
    doc.save(files[0])

    tracking = [s for s in case["sections"] if s.get("tracking")]
    if tracking:
        ex = Document()
        header(ex, "Exhibit - Shipping / Tracking Documentation", o)
        ex.add_paragraph(f"Tracking number: {o['tracking']}")
        for sec in tracking:
            add_section(ex, sec, base, sec["title"])
        if case.get("timeline"):
            add_section(ex, {"bullets": case["timeline"]}, base, "Timeline Summary")
        files.append(out / f"Shipping_Documentation_Order_{slug}.docx")
        ex.save(files[-1])

    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    pdfa = 'pdf:writer_pdf_Export:{"SelectPdfVersion":{"type":"long","value":"2"}}'
    for f in files:
        print(f)
        if soffice:
            subprocess.run([soffice, "--headless", "--convert-to", pdfa, "--outdir", str(out), str(f)], check=True, stdout=subprocess.DEVNULL)
            pdf = f.with_suffix(".pdf")
            size = pdf.stat().st_size / 1e6
            print(f"{pdf} ({size:.1f} MB)" + ("  WARNING: over 2.5 MB, shrink the screenshots" if size > 2.5 else ""))
        else:
            print("LibreOffice not found: export to PDF/A yourself")

if __name__ == "__main__":
    main()
