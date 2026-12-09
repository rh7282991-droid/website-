#!/usr/bin/env python3
"""Generate downloadable PDFs for notices and forms (no external dependencies).

Creates:
  assets/files/notice-1.pdf ... notice-N.pdf   (from data/content.json notices)
  assets/files/form-1.pdf   ... form-N.pdf     (blank printable forms)

The generated PDFs use the built-in Helvetica font, so all text is English
(the site's content.json values are English too). Run after editing notices:
    python3 make_files.py && python3 build.py
"""
import json
import os
import textwrap

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "content.json")
OUT_DIR = os.path.join(ROOT, "assets", "files")

ORG = "JHENAIDAH BAR ASSOCIATION"
ORG_BN = "Jhenaidah District Bar Association"
ADDRESS = "Jhenaidah, Bangladesh  -  Established 1883"
CONTACT = "Phone 01908309169  |  jhenidahdistrictbar@gmail.com  |  Office hours 10:00 AM - 4:00 PM"


def _esc(text):
    return str(text).replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")


class Page:
    """Very small PDF page builder: text lines + rules."""

    W, H = 595, 842  # A4 in points

    def __init__(self):
        self.ops = []

    def text(self, x, y, s, size=11, bold=False, color=(0.1, 0.1, 0.1)):
        font = "F2" if bold else "F1"
        r, g, b = color
        self.ops.append("BT %s %.1f Tf %.3f %.3f %.3f rg %.1f %.1f Td (%s) Tj ET"
                        % (font, size, r, g, b, x, y, _esc(s)))

    def rule(self, x1, y1, x2, y2, width=0.7, gray=0.75):
        self.ops.append("%.2f w %.2f %.2f %.2f G %.1f %.1f m %.1f %.1f l S"
                        % (width, gray, gray, gray, x1, y1, x2, y2))

    def wrapped(self, x, y, s, width_chars=88, size=11, bold=False, leading=16, color=(0.1, 0.1, 0.1)):
        for line in textwrap.wrap(str(s), width_chars) or [""]:
            self.text(x, y, line, size=size, bold=bold, color=color)
            y -= leading
        return y

    def data(self):
        return "\n".join(self.ops).encode("latin-1", "replace")


def build_pdf(pages):
    """pages: list of Page objects -> pdf bytes"""
    objs = []                                    # (index, bytes)
    n_pages = len(pages)
    page_ids = [3 + i * 2 for i in range(n_pages)]
    content_ids = [4 + i * 2 for i in range(n_pages)]

    objs.append((1, b"<< /Type /Catalog /Pages 2 0 R >>"))
    kids = " ".join("%d 0 R" % pid for pid in page_ids)
    objs.append((2, ("<< /Type /Pages /Kids [%s] /Count %d >>" % (kids, n_pages)).encode()))
    for i, pg in enumerate(pages):
        objs.append((page_ids[i],
                     ("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] "
                      "/Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> >> "
                      "/Contents %d 0 R >>"
                      % (pg.W, pg.H, 3 + n_pages * 2, 4 + n_pages * 2, content_ids[i])).encode()))
        body = pg.data()
        objs.append((content_ids[i], b"<< /Length %d >>\nstream\n" % len(body) + body + b"\nendstream"))

    font_regular = 3 + n_pages * 2
    font_bold = 4 + n_pages * 2
    objs.append((font_regular, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"))
    objs.append((font_bold, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"))
    objs.sort(key=lambda o: o[0])

    out = bytearray(b"%PDF-1.4\n")
    offsets = {}
    for num, payload in objs:
        offsets[num] = len(out)
        out += ("%d 0 obj\n" % num).encode() + payload + b"\nendobj\n"

    xref_at = len(out)
    count = max(offsets) + 1
    out += ("xref\n0 %d\n" % count).encode()
    out += b"0000000000 65535 f \n"
    for num in range(1, count):
        out += ("%010d 00000 n \n" % offsets.get(num, 0)).encode()
    out += ("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (count, xref_at)).encode()
    return bytes(out)


def header(page, subtitle):
    page.text(56, 792, ORG, size=17, bold=True, color=(0.05, 0.3, 0.45))
    page.text(56, 774, subtitle, size=10, color=(0.35, 0.42, 0.46))
    page.text(56, 760, ADDRESS, size=9, color=(0.45, 0.5, 0.54))
    page.rule(56, 748, 539, 748, width=1.0, gray=0.55)
    page.rule(56, 744, 539, 744, width=0.4, gray=0.8)


def footer(page):
    page.rule(56, 84, 539, 84, width=0.4, gray=0.8)
    page.text(56, 70, CONTACT, size=8, color=(0.45, 0.5, 0.54))
    page.text(56, 58, "This document was generated from the association website.", size=8, color=(0.55, 0.6, 0.63))


def notice_pdf(title, date, desc):
    page = Page()
    header(page, "Official Notice")
    y = page.wrapped(56, 700, title, width_chars=58, size=15, bold=True, leading=19, color=(0.08, 0.13, 0.17))
    page.text(56, y - 4, "Date: %s" % date, size=10, color=(0.3, 0.42, 0.48))
    page.rule(56, y - 14, 300, y - 14, width=0.4, gray=0.8)
    y = y - 34
    page.text(56, y, "NOTICE", size=10, bold=True, color=(0.18, 0.55, 0.62))
    y = page.wrapped(56, y - 20, desc, width_chars=92, size=11, leading=17)
    y -= 18
    page.text(56, y, "By order of the Executive Committee", size=10, bold=True)
    page.text(56, y - 18, "Jhenaidah Bar Association", size=10, color=(0.3, 0.42, 0.48))
    page.rule(120, y - 66, 300, y - 66, width=0.4, gray=0.8)
    page.text(120, y - 82, "General Secretary", size=9, color=(0.35, 0.42, 0.46))
    footer(page)
    return build_pdf([page])


FORM_FIELDS = {
    "Internship Form (New)": ["Full name (Bangla)", "Full name (English)", "Father's name",
                              "Mother's name", "Date of birth", "NID number", "Bar Council roll no",
                              "Law degree / university", "Present address", "Mobile", "Email"],
    "Internship Form (Renewal)": ["Full name", "Bar Council roll no", "Previous internship year",
                                  "Supervising advocate", "Chamber address", "Mobile", "Email"],
    "Membership Certificate Form": ["Full name", "Membership number", "Date of enrolment",
                                    "Bar Council roll no", "Purpose of certificate", "Mobile"],
    "Life Member Application Form": ["Full name", "Membership number", "Date of enrolment",
                                     "Years of practice", "Present address", "Mobile", "Nominee name",
                                     "Relation with nominee"],
    "Member Number Restoration Form": ["Full name", "Previous member number", "Date of cancellation",
                                       "Reason for restoration", "Present address", "Mobile"],
}


def form_pdf(name, fields):
    page = Page()
    header(page, "Application Form")
    page.text(56, 700, name, size=15, bold=True, color=(0.08, 0.13, 0.17))
    page.text(56, 682, "Please fill in block letters and submit at the association office with attested copies.",
              size=9, color=(0.45, 0.5, 0.54))
    y = 650
    for f in fields:
        page.text(56, y, f, size=10, color=(0.25, 0.32, 0.36))
        page.rule(56, y - 14, 539, y - 14, width=0.5, gray=0.7)
        y -= 38
    y -= 10
    page.text(56, y, "Signature of applicant", size=9, color=(0.35, 0.42, 0.46))
    page.rule(56, y - 14, 230, y - 14, width=0.5, gray=0.7)
    page.text(330, y, "Date", size=9, color=(0.35, 0.42, 0.46))
    page.rule(330, y - 14, 470, y - 14, width=0.5, gray=0.7)
    footer(page)
    return build_pdf([page])


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(DATA, encoding="utf-8") as f:
        content = json.load(f)

    made = []
    for i, n in enumerate(content.get("notices", []), start=1):
        path = "assets/files/notice-%d.pdf" % i
        with open(os.path.join(ROOT, path), "wb") as f:
            f.write(notice_pdf(n.get("title", "Notice"), n.get("date", ""), n.get("desc", "")))
        n["file"] = path
        made.append(path)

    for i, form in enumerate(content.get("forms", []), start=1):
        path = "assets/files/form-%d.pdf" % i
        fields = FORM_FIELDS.get(form.get("title"), ["Full name", "Membership number", "Mobile", "Email"])
        with open(os.path.join(ROOT, path), "wb") as f:
            f.write(form_pdf(form.get("title", "Form"), fields))
        form["url"] = path
        made.append(path)

    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(content, f, indent=1, ensure_ascii=False)

    print("generated %d files:" % len(made))
    for m in made:
        print("  ", m)
    print("content.json updated (notices[].file, forms[].url)")


if __name__ == "__main__":
    main()
