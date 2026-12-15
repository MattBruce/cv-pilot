#!/usr/bin/env python3
"""
render_application_pdf.py — Convert a tailored CV or cover letter Markdown file into a PDF using Typst.

Usage:
    python3 scripts/render_application_pdf.py applications/2026-11_company_role/tailored-cv.md
    python3 scripts/render_application_pdf.py applications/2026-11_company_role/cover-letter.md
    python3 scripts/render_application_pdf.py applications/2026-11_company_role/tailored-cv.md [output.pdf]
"""

import argparse
import sys
import os
import re
import subprocess
from pathlib import Path


def escape_typst_text(text: str) -> str:
    """Escapes special Typst characters in normal body text."""
    # Escape characters that Typst treats as markup or code syntax
    for char in ("#", "@", "$", "<", ">", "[", "]"):
        text = re.sub(rf'(?<!\\){re.escape(char)}', rf'\\{char}', text)
    return text


def convert_inline_markdown(text: str) -> str:
    """Converts markdown bold, italic, and links into Typst inline markup."""
    # First extract and placeholder links to prevent their URLs from being corrupted
    links = []
    def link_repl(match):
        label = match.group(1)
        url = match.group(2)
        idx = len(links)
        links.append((label, url))
        return f"__LINK_PLACEHOLDER_{idx}__"
    
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link_repl, text)

    # Convert bold: **text** -> *text*
    text = re.sub(r'\*\*([^*]+)\*\*', r'*\1*', text)

    # Convert italic: *text* (that wasn't bold) -> _text_
    # Be careful not to match existing *bold* from above
    # We look for single *...* that are surrounded by whitespace or punctuation
    def italic_repl(match):
        inner = match.group(1)
        return f"_{inner}_"
    text = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', italic_repl, text)

    # Escape Typst special characters in the text
    text = escape_typst_text(text)

    # Restore links
    for idx, (_label, url) in enumerate(links):
        # Ensure url has scheme if needed or mailto
        if '@' in url and not url.startswith('mailto:') and not url.startswith('http'):
            link_url = f"mailto:{url}"
            display_url = url
        else:
            link_url = url
            display_url = url[len("mailto:"):] if url.startswith("mailto:") else url
        safe_link_url = link_url.replace("\\", "\\\\").replace('"', '\\"')
        typst_link = f'#link("{safe_link_url}")[{escape_typst_text(display_url)}]'
        text = text.replace(f"__LINK_PLACEHOLDER_{idx}__", typst_link)

    return text


def _is_contact_or_link(text: str) -> bool:
    """Return True if the text looks like a contact detail or link (email, phone, URL)
    rather than a location or right-to-work statement."""
    lower = text.lower()
    # Email address
    if '@' in lower:
        return True
    # URLs / domains
    if re.search(r'https?://', lower) or re.search(r'\b\w+\.\w+/', lower):
        return True
    # Known link platform names
    if any(k in lower for k in ('linkedin', 'github', 'stackoverflow', 'stack overflow',
                                 'portfolio', 'website')):
        return True
    # Phone number patterns (UK / international)
    if re.search(r'(?:\+\d{1,3}[\s-]?|\b0)\d[\d\s-]{7,}', text):
        return True
    if any(k in lower for k in ('tel:', 'phone:', 'mobile:')):
        return True
    return False


def parse_markdown_to_typst(
    md_content: str,
    paper: str = "a4",
    lang: str = "en",
    region: str = "gb",
    document_type: str = "cv",
    base_dir: Path = None,
) -> str:
    if document_type not in ("cv", "cover-letter"):
        raise ValueError(f"Unsupported document type: {document_type}")

    if document_type == "cover-letter":
        return parse_cover_letter_to_typst(
            md_content, paper=paper, lang=lang, region=region, base_dir=base_dir
        )

    lines = md_content.splitlines()
    
    name = "[Your Name]"  # Fallback — overridden by the `# Heading` in tailored-cv.md
    headline = ""
    specialisms_line = ""
    contact_lines = []
    
    i = 0
    # 1. Parse header block
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("# ") and not line.startswith("## "):
            name = line[2:].strip()
            i += 1
            break
        i += 1
        
    # Find headline, specialisms, and contact info
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("## ") or line == "---":
            break
        if line.startswith("**") and line.endswith("**") and not headline:
            headline = line.strip("*").strip()
        elif line.startswith("- "):
            # Bulleted contact items
            raw_contact = line[2:].strip()
            contact_lines.append(raw_contact)
        elif line:
            # Unbulleted header line: could be specialisms line or contact line
            if not specialisms_line and not any(k in line.lower() for k in ["linkedin", "github", "http", "@", "right to work", "visa", "citizen", "tel:", "+44"]):
                specialisms_line = line
            else:
                contact_lines.append(line)
        i += 1

    # Skip any separator
    while i < len(lines) and (lines[i].strip() == "---" or not lines[i].strip()):
        i += 1

    # Defensive: if headline contains a pipe separator and no specialisms were
    # detected, split headline into title + specialisms (handles agents that
    # merge them into one bold line, e.g. **Title | Spec, Spec, Spec**)
    if headline and '|' in headline and not specialisms_line:
        parts = headline.split('|', 1)
        headline = parts[0].strip()
        specialisms_line = parts[1].strip()

    # Process remaining sections
    body_elements = []
    current_role_lines = []
    in_role_block = False

    def flush_role_block():
        nonlocal current_role_lines, in_role_block
        if current_role_lines:
            body_elements.append("#block(breakable: true)[\n" + "\n".join(current_role_lines) + "\n]\n#v(5pt)")
            current_role_lines = []
            in_role_block = False

    while i < len(lines):
        line = lines[i]
        sline = line.strip()

        if sline in ("<!-- pagebreak -->", "<pagebreak>", "\\pagebreak"):
            flush_role_block()
            body_elements.append("\n#pagebreak()\n")
            i += 1
            continue

        if sline.startswith("## "):
            flush_role_block()
            section_title = sline[3:].strip().upper()
            body_elements.append(f"""
#v(10pt)
#block(width: 100%, stroke: (bottom: 0.8pt + rgb("#d0d7de")), inset: (bottom: 4pt))[
  #text(size: 15pt, weight: "bold", fill: rgb("#1f2328"))[{section_title}]
]
#v(4pt)
""")
            i += 1
            continue

        elif sline.startswith("### "):
            flush_role_block()
            in_role_block = True
            role_title = convert_inline_markdown(sline[4:].strip())
            header_lines = [f"#text(weight: \"bold\", size: 10.5pt, fill: rgb(\"#1f2328\"))[{role_title}] \\"]
            i += 1
            # Check if next line is dates (e.g. *2026-04 – Present | Permanent*)
            if i < len(lines) and lines[i].strip().startswith("*") and lines[i].strip().endswith("*"):
                date_str = lines[i].strip().strip("*").strip()
                date_str = convert_inline_markdown(date_str)
                header_lines.append(f"#text(style: \"italic\", size: 9pt, fill: rgb(\"#57606a\"))[{date_str}]")
                i += 1
            current_role_lines.append("#block(breakable: false, width: 100%)[\n" + "\n".join(header_lines) + "\n]\n#v(2pt)")
            continue

        elif sline.startswith("#### "):
            # Sub-heading (e.g. achievement title)
            sub_title = convert_inline_markdown(sline[5:].strip())
            target = current_role_lines if in_role_block else body_elements
            target.append(f"\n#text(weight: \"semibold\", size: 9.5pt, fill: rgb(\"#1f2328\"))[{sub_title}]\n")
            i += 1
            continue

        elif sline.startswith("- "):
            bullet_text = convert_inline_markdown(sline[2:].strip())
            target = current_role_lines if in_role_block else body_elements
            target.append(f"- {bullet_text}\n")
            i += 1
            continue

        elif sline == "---":
            flush_role_block()
            i += 1
            continue

        elif sline:
            # Normal paragraph text
            para = convert_inline_markdown(sline)
            target = current_role_lines if in_role_block else body_elements
            target.append(f"{para}\n\n")
            i += 1
            continue

        else:
            # Blank line
            i += 1

    flush_role_block()

    # Format header elements
    header_parts = [
        f'#text(size: 24pt, weight: "bold", fill: rgb("#1f2328"))[{escape_typst_text(name)}] \\'
    ]

    if headline:
        header_parts.append('#v(3pt)')
        header_parts.append(f'#text(size: 14.5pt, weight: "medium", fill: rgb("#0969da"))[{escape_typst_text(headline)}] \\')

    if specialisms_line:
        # Normalise separators in specialisms line
        spec_items = [convert_inline_markdown(part.strip()) for part in re.split(r'[\u2022|]', specialisms_line) if part.strip()]
        spec_formatted = " #h(5pt) • #h(5pt) ".join(spec_items)
        header_parts.append('#v(4pt)')
        header_parts.append(f'#text(size: 11pt, weight: "medium", fill: rgb("#57606a"))[{spec_formatted}] \\')

    if contact_lines:
        header_parts.extend([
            '#v(14pt)',
            '#line(length: 100%, stroke: 0.8pt + rgb("#b7c3d0"))',
            '#v(12pt)',
        ])
        # Flatten all contact items and classify into two tiers:
        #   Tier 1 (location): Location, right-to-work, visa, nationality
        #   Tier 2 (links):    Email, phone, LinkedIn, GitHub, portfolio, etc.
        location_items = []
        link_items = []
        for cline in contact_lines:
            items = [part.strip() for part in re.split(r'[\u2022|]', cline) if part.strip()]
            for item in items:
                if _is_contact_or_link(item):
                    link_items.append(item)
                else:
                    location_items.append(item)

        tiers = []
        if location_items:
            rendered = " #h(6pt) • #h(6pt) ".join(
                [convert_inline_markdown(it) for it in location_items]
            )
            tiers.append(rendered)
        if link_items:
            rendered = " #h(6pt) • #h(6pt) ".join(
                [convert_inline_markdown(it) for it in link_items]
            )
            tiers.append(rendered)

        contact_block_inner = " \\\n    ".join(tiers)
        header_parts.append(f'#text(size: 10pt, fill: rgb("#57606a"))[\n    {contact_block_inner}\n  ]')
        header_parts.extend([
            '#v(12pt)',
            '#line(length: 100%, stroke: 0.8pt + rgb("#b7c3d0"))',
        ])

    header_typst = "\n  ".join(header_parts)

    region_line = f'\n  region: "{region}",' if region else ""

    typst_doc = f"""// Auto-generated by CV-Pilot Typst Compiler
#set page(
  paper: "{paper}",
  margin: (x: 1.5cm, top: 1.4cm, bottom: 1.4cm),
  footer: context [
    #align(center)[
      #text(fill: rgb("#6e7781"), size: 8pt)[
        {escape_typst_text(name)} — Curriculum Vitae #h(6pt) | #h(6pt) Page #counter(page).display("1 of 1", both: true)
      ]
    ]
  ]
)

#set text(
  font: ("Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans"),
  size: 9pt,
  fill: rgb("#1f2328"),
  lang: "{lang}",{region_line}
  spacing: 110%,
)

#set par(justify: false, leading: 0.52em)
#set list(spacing: 5pt, marker: text(fill: rgb("#57606a"))[•])

// Header
#align(left)[
  {header_typst}
]

#v(6pt)

{"".join(body_elements)}
"""
    return typst_doc


def parse_cover_letter_to_typst(
    md_content: str,
    paper: str = "a4",
    lang: str = "en",
    region: str = "gb",
    base_dir: Path = None,
) -> str:
    """Render a cover letter using the repository's structured letter format."""
    lines = md_content.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(
            "Cover letters must start with YAML frontmatter containing sender, recipient, "
            "date, salutation, and sign-off details. See prompts/cover-letter.md for the format."
        )

    try:
        frontmatter_end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration as exc:
        raise ValueError("Cover letter YAML frontmatter is missing its closing '---'.") from exc

    metadata = {}
    for line in lines[1:frontmatter_end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise ValueError(f"Invalid cover letter frontmatter line: {line}")
        metadata[key.strip()] = value.strip().strip("\"'")

    required_fields = (
        "sender_name", "sender_location", "sender_email", "sender_phone", "letter_date",
        "recipient_name", "recipient_company", "salutation", "signoff",
    )
    missing_fields = [field for field in required_fields if not metadata.get(field)]
    if missing_fields:
        raise ValueError("Cover letter frontmatter is missing: " + ", ".join(missing_fields))

    def typst_link(url: str, label: str) -> str:
        safe_url = url.replace("\\", "\\\\").replace('"', '\\"')
        return f'#link("{safe_url}")[{escape_typst_text(label)}]'

    contact_line = " #h(5pt) • #h(5pt) ".join((
        convert_inline_markdown(metadata["sender_location"]),
        typst_link("mailto:" + metadata["sender_email"], metadata["sender_email"]),
        convert_inline_markdown(metadata["sender_phone"]),
    ))
    social_links = []
    for field in ("sender_linkedin", "sender_portfolio"):
        if metadata.get(field):
            social_links.append(typst_link(metadata[field], metadata[field]))
    social_line = " #h(5pt) • #h(5pt) ".join(social_links)

    body_elements = []
    for line in lines[frontmatter_end + 1:]:
        sline = line.strip()
        if not sline:
            body_elements.append("#v(8pt)\n")
        elif sline in ("<!-- pagebreak -->", "<pagebreak>", "\\pagebreak"):
            body_elements.append("#pagebreak()\n")
        elif sline.startswith("- "):
            body_elements.append(f'- {convert_inline_markdown(sline[2:].strip())}\n')
        else:
            body_elements.append(f'{convert_inline_markdown(sline)}\n\n')

    region_line = f'\n  region: "{region}",' if region else ""
    sender_name = escape_typst_text(metadata["sender_name"])
    recipient_parts = [escape_typst_text(metadata["recipient_name"])]
    if metadata.get("recipient_title"):
        recipient_parts.append(escape_typst_text(metadata["recipient_title"]))
    recipient_parts.append(escape_typst_text(metadata["recipient_company"]))
    recipient_block = " #linebreak() ".join(recipient_parts)
    header_parts = [
        f'#text(size: 18pt, weight: "bold", fill: rgb("#1f2328"))[{sender_name}]\\',
        '#v(3pt)',
        f'#text(size: 9pt, fill: rgb("#57606a"))[{contact_line}]\\',
    ]
    if social_line:
        header_parts.append(f'#text(size: 9pt, fill: rgb("#57606a"))[{social_line}]\\')
    header_rendered = "\n".join(header_parts)
    body_rendered = "".join(body_elements)
    date_display = escape_typst_text(metadata["letter_date"])
    salutation = escape_typst_text(metadata["salutation"])
    signoff = escape_typst_text(metadata["signoff"])

    if base_dir is not None and (base_dir / "signature.svg").exists():
        signature_block = '#v(4pt)\n#image("signature.svg", height: 1.2cm)\n#v(2pt)'
    else:
        signature_block = "#v(4pt)"

    return f"""// Auto-generated by CV-Pilot Typst Compiler
#set page(
  paper: "{paper}",
  margin: (x: 2.2cm, top: 2cm, bottom: 2cm),
)

#set text(
  font: ("Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans"),
  size: 10.5pt,
  fill: rgb("#1f2328"),
  lang: "{lang}",{region_line}
  spacing: 115%,
)

#set par(justify: false, leading: 0.65em)
#set list(spacing: 5pt, marker: text(fill: rgb("#57606a"))[•])

#align(left)[
{header_rendered}
#v(18pt)
#align(right)[#text(size: 10pt)[{date_display}]]
#v(10pt)
#text(size: 10pt)[{recipient_block}]
#v(14pt)
{salutation}
#v(8pt)
{body_rendered}
#v(8pt)
{signoff}\\
{signature_block}
#text(weight: "bold")[{sender_name}]
]
"""


def compile_md_to_pdf(
    md_path: Path,
    output_pdf_path: Path = None,
    paper: str = "a4",
    lang: str = "en",
    region: str = "gb",
    document_type: str = "auto",
) -> Path:
    if not md_path.exists():
        raise FileNotFoundError(f"Input file not found: {md_path}")

    if output_pdf_path is None:
        output_pdf_path = md_path.with_suffix(".pdf")

    typ_path = md_path.with_suffix(".typ")

    md_content = md_path.read_text(encoding="utf-8")
    if document_type == "auto":
        document_type = "cover-letter" if md_path.stem == "cover-letter" else "cv"
    typst_content = parse_markdown_to_typst(
        md_content,
        paper=paper,
        lang=lang,
        region=region,
        document_type=document_type,
        base_dir=typ_path.parent,
    )

    typ_path.write_text(typst_content, encoding="utf-8")

    # Run typst compile
    cmd = ["typst", "compile", str(typ_path), str(output_pdf_path)]
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"Typst compilation failed:\n{result.stderr}")

    return output_pdf_path


def main():
    parser = argparse.ArgumentParser(
        description="Convert a tailored CV or cover letter Markdown file into a PDF using Typst."
    )
    parser.add_argument("input_md", help="Path to tailored-cv.md")
    parser.add_argument("output_pdf", nargs="?", default=None, help="Optional output PDF path")
    parser.add_argument("--paper", default="a4", help="Typst page size (e.g. a4, us-letter)")
    parser.add_argument("--lang", default="en", help="ISO 639-1 language code (e.g. en, de, fr)")
    parser.add_argument("--region", default="gb", help="ISO 3166-1 alpha-2 region code (e.g. gb, us; empty to omit)")
    parser.add_argument(
        "--type", choices=("auto", "cv", "cover-letter"), default="auto",
        help="Document layout (default: infer cover-letter from filename, otherwise cv)",
    )
    args = parser.parse_args()

    md_path = Path(args.input_md).resolve()
    pdf_path = Path(args.output_pdf).resolve() if args.output_pdf else None

    try:
        out = compile_md_to_pdf(
            md_path, pdf_path, paper=args.paper, lang=args.lang, region=args.region,
            document_type=args.type,
        )
        print(f"Successfully compiled {args.type if args.type != 'auto' else ('cover letter' if md_path.stem == 'cover-letter' else 'CV')} PDF: {out}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
