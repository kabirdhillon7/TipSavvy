#!/usr/bin/env python3
"""Writes site/privacy.html, site/support.html and site/404.html from docs/privacy-policy.md,
docs/support.md and Tools/site-page.html, so the site never drifts from the docs.

Run after changing any of them: python3 Tools/build-site-pages.py
"""
import html
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
template = (root / "Tools/site-page.html").read_text()


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[(.+?)\]\(((?:https?|mailto):[^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def build(source, target, description, current):
    out, items, title = [], [], ""
    for line in (root / source).read_text().splitlines() + [""]:
        if line.startswith("- "):
            items.append(f"<li>{inline(line[2:])}</li>")
            continue
        if items:
            out.append("<ul>" + "".join(items) + "</ul>")
            items = []
        if line.startswith("# "):
            title = line[2:].replace("TipSavvy ", "")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    page = (template.replace("{{title}}", html.escape(title))
            .replace("{{description}}", html.escape(description))
            .replace("{{body}}", "\n".join(out))
            .replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">'))
    (root / target).write_text(page)
    print("wrote", target)


build("docs/privacy-policy.md", "site/privacy.html",
      "TipSavvy does not require you to create an account. Information you enter into the app is stored "
      "on your device, and the app does not include third-party analytics or crash reporting.",
      "privacy.html")
build("docs/support.md", "site/support.html",
      "Help with TipSavvy: splitting a bill, rounding, tax, saved tips, and how to get in touch.",
      "support.html")

# The page Cloudflare shows for an address that doesn't exist (wrangler.jsonc: not_found_handling).
# It's served at whatever address was asked for, so its links start at the site root.
root_template = (template.replace('src="img/', 'src="/img/').replace('href="img/', 'href="/img/')
                 .replace('href="favicon.ico"', 'href="/favicon.ico"').replace('href="./"', 'href="/"')
                 .replace('href="privacy.html"', 'href="/privacy.html"').replace('href="support.html"', 'href="/support.html"'))
(root / "site/404.html").write_text(
    root_template.replace("{{title}}", "Page not found")
    .replace("{{description}}", "This page isn't on the receipt.")
    .replace("{{body}}", '<p>This page isn\'t on the receipt. Try the <a href="/">home page</a>, '
                         'the <a href="/support.html">support page</a>, or the <a href="/privacy.html">privacy policy</a>.</p>'))
print("wrote site/404.html")
