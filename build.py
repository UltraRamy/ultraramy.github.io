"""Generate the static site into docs/ from content.py. Standard library only."""
import json
from html import escape
from pathlib import Path

import article as art
import content as c

OUT = Path(__file__).parent / "docs"


def a(label, url, cls=""):
    cls = f' class="{cls}"' if cls else ""
    return f'<a href="{escape(url)}"{cls}>{escape(label)}</a>'


def when(pair):
    return f'<time datetime="{pair[0]}">{pair[1]}</time>'


def logo(file, size=40):
    return f'<img class="logo" src="/assets/{file}" alt="" width="{size}" height="{size}">'


def profile_links():
    items = c.PROFILES + [("Email", c.EMAIL)]
    return '<ul class="links">' + "".join(f"<li>{a(*p)}</li>" for p in items) + "</ul>"


def page(route, title, description, body, extra_head="", current="", indexable=True, og_type="website"):
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if href == current else ""}>{label}</a></li>'
        for label, href in [("Findings", "/findings/"), ("Experience", "/experience/"), ("About", "/about/")]
    )
    url = c.SITE + route
    seo = f"""<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{c.NAME}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{c.SITE}/assets/social.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">""" if indexable else '<meta name="robots" content="noindex">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
{seo}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap top">
<a class="brand" href="/">{c.NAME}.</a>
<nav aria-label="Main"><ul>{nav}<li><a href="{c.EMAIL}">Contact</a></li></ul></nav>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="wrap">
<p>© 2026 {c.NAME}</p>
{profile_links()}
</footer>
</body>
</html>
"""


def severity(f):
    cvss = f' <span class="cvss">{f["cvss"]}</span>' if f["cvss"] else ""
    return f'<p class="sev sev-{f["severity"].lower()}"><span class="vh">Severity: </span>{f["severity"]}{cvss}</p>'


def research(f):
    if not f.get("article"):
        return ""
    return (f'<p><a class="research" href="{f["article"]}" '
            f'aria-label="Read research: {f["name"]}">Read research</a></p>')


def title(f):
    return f'<a href="{f["article"]}">{f["name"]}</a>' if f.get("article") else f["name"]


def home():
    rows = ""
    for f in c.FINDINGS:
        bounty = f'<span>Bounty: {f["bounty"]}</span>' if f["bounty"] else ""
        rows += f"""<li class="row">
{severity(f)}
<div><h3>{title(f)}{" (OpenMage)" if f["project"] else ""}</h3>
<p>{f["type"]}</p>
<p class="meta"><span>{f["disclosure"]}</span>{bounty}</p>{research(f)}</div>
</li>"""
    jobs = "".join(
        f"""<li class="row"><p class="meta">{when(j["start"])} — {when(j["end"]) if j["end"] else "Present"}</p>
<div><h3>{j["company"]}</h3><p>{j["role"]}</p></div></li>"""
        for j in c.JOBS
    )
    body = f"""<section class="hero">
<h1>{c.NAME}</h1>
<p class="headline">{escape(c.HEADLINE)}</p>
<p class="lede">{c.INTRO}</p>
<p class="actions">{a("View Research", "/findings/", "button")} {a("Get in Touch", c.EMAIL)}</p>
{profile_links()}
</section>
<section>
<div class="head"><h2>Notable Findings</h2>{a("All findings", "/findings/")}</div>
<ul class="rows">{rows}</ul>
</section>
<section>
<div class="head"><h2>Experience</h2>{a("Professional Experience", "/experience/")}</div>
<ul class="rows">{jobs}</ul>
</section>"""
    return page("/", f"{c.NAME} — {c.HEADLINE}",
                "Ramy Ardya's professional portfolio covering offensive security, vulnerability research, "
                "penetration testing, enterprise IT consulting and business risk.", body)


def findings():
    rows = ""
    for f in c.FINDINGS:
        facts = [("Vulnerability type", f["type"])]
        if f["project"]:
            facts.append(("Affected project", f["project"]))
        if f["bounty"]:
            facts.append(("Bounty", f["bounty"]))
        if f["date"]:
            facts.append(("Date", when(f["date"])))
        facts.append(("Disclosure", f["disclosure"]))
        dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts)
        links = "".join(f"<li>{a(*x)}</li>" for x in f["links"])
        rows += f"""<li class="row">
{severity(f)}
<article><h2>{title(f)}</h2>
<dl>{dl}</dl>
{research(f)}<ul class="links">{links}</ul></article>
</li>"""
    body = f"""<h1>Notable Findings</h1>
<p class="lede">Selected findings from independent vulnerability research and responsible disclosure.</p>
<ul class="rows">{rows}</ul>
<p>{a("HackerOne profile", c.PROFILES[0][1])}</p>"""
    return page("/findings/", f"Notable Findings — {c.NAME}",
                "Selected vulnerability research and responsible disclosures by Ramy Ardya, including remote "
                "code execution and stored cross-site scripting.", body, current="/findings/")


def experience():
    jobs = ""
    for j in c.JOBS:
        end = when(j["end"]) if j["end"] else "Present"
        duration = f' · {j["duration"]}' if j["duration"] else ""
        summary = "".join(f"<p>{t}</p>" for t in j["summary"])
        link = f'<p>{a(*j["link"])}</p>' if j["link"] else ""
        projects = "".join(
            f'<div class="project"><h4>{x["name"]}</h4>'
            f'<p><strong>Challenge:</strong> {x["challenge"]}</p>'
            f'<p><strong>Solution:</strong> {x["solution"]}</p></div>'
            for x in j["projects"]
        )
        if projects:
            projects = "<h3>Selected Projects</h3>" + projects
        jobs += f"""<article class="entry">
<div class="org">{logo(j["logo"])}<h2>{j["company"]}</h2></div>
<p class="role">{j["role"]}</p>
<p class="meta">{when(j["start"])} — {end}{duration}</p>
{summary}
{link}
{projects}
</article>"""
    roles = "".join(
        f'<tr><th scope="row">{role}</th><td>{when(s)} — {when(e)}</td></tr>' for role, s, e in c.LEADERSHIP
    )
    body = f"""<h1>Professional Experience</h1>
{jobs}
<section class="entry">
<h2>Leadership</h2>
<div class="org">{logo("ristek.png")}<h3>{escape(c.LEADERSHIP_ORG)}</h3></div>
<table><thead><tr><th scope="col">Role</th><th scope="col">Dates</th></tr></thead><tbody>{roles}</tbody></table>
</section>"""
    return page("/experience/", f"Professional Experience — {c.NAME}",
                "Ramy Ardya's professional experience in penetration testing, enterprise IT consulting and "
                "cybersecurity leadership.", body, current="/experience/")


def about():
    e = c.EDUCATION
    certs = "".join(
        f"""<li class="row"><p class="meta">{area}</p>
<div><h3>{escape(name)}</h3><p>{issuer}</p>
<p><a href="{url}" aria-label="Verify credential: {escape(name)}">Verify credential</a></p></div></li>"""
        for name, issuer, area, url in c.CERTIFICATIONS
    )
    langs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in c.LANGUAGES)
    in_progress = "".join(
        f'<h3 class="pending">In Progress</h3><p><strong>{name}</strong></p>'
        f'<p>{issuer} · Target completion: {when(target)}</p><p class="meta">Status: In progress</p>'
        for name, issuer, target in c.IN_PROGRESS
    )
    background = "".join(f"<p>{p}</p>" for p in c.BACKGROUND)
    body = f"""<h1>About</h1>
<section><h2>Background</h2>{background}</section>
<section><h2>Education</h2>
<div class="org">{logo("ui.png")}<h3>{e["school"]}</h3></div>
<p>{e["faculty"]}<br>{e["degree"]}</p>
<p class="meta">{when(e["start"])} — {when(e["end"])}</p>
<p>{e["note"]}</p>
</section>
<section><h2>Professional Certifications</h2><ul class="rows">{certs}</ul>
{in_progress}</section>
<section><h2>Languages</h2>
<table><thead><tr><th scope="col">Language</th><th scope="col">Proficiency</th></tr></thead><tbody>{langs}</tbody></table>
</section>
<section><h2>Outside of work</h2><p>{c.OUTSIDE}</p></section>"""
    data = {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "url": c.SITE + "/about/",
        "mainEntity": {
            "@type": "Person",
            "name": c.NAME,
            "description": c.INTRO,
            "url": c.SITE + "/",
            "sameAs": [url for _, url in c.PROFILES],
            "alumniOf": {"@type": "CollegeOrUniversity", "name": e["school"]},
        },
    }
    ld = f'<script type="application/ld+json">{json.dumps(data)}</script>\n'
    return page("/about/", f"About — {c.NAME}",
                "Ramy Ardya's background in Computer Science at Universitas Indonesia, cybersecurity, "
                "financial analysis and financial technology.", body, extra_head=ld, current="/about/")


def article():
    facts = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in art.FACTS)
    body = f"""<article class="post">
<nav class="crumb" aria-label="Breadcrumb">{a("← Notable Findings", "/findings/")}</nav>
<h1>{art.TITLE}</h1>
<p class="lede">{art.SUBTITLE}</p>
<p class="meta">{c.NAME} · Vulnerability Research · Patch Review · {when(art.PUBLISHED)}</p>
<table class="facts"><tbody>{facts}</tbody></table>
{art.BODY}
<p class="back">{a("← Back to Notable Findings", "/findings/")}</p>
</article>"""
    url = c.SITE + art.ROUTE
    data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": art.TITLE,
        "description": art.DESCRIPTION,
        "datePublished": art.PUBLISHED[0],
        "author": {"@type": "Person", "name": c.NAME, "url": c.SITE + "/about/"},
        "mainEntityOfPage": url,
        "url": url,
        "image": c.SITE + "/assets/social.png",
    }
    ld = f'<script type="application/ld+json">{json.dumps(data)}</script>\n'
    return page(art.ROUTE, f"{art.TITLE} — {c.NAME}", art.DESCRIPTION, body, extra_head=ld, og_type="article")


def not_found():
    body = f'<h1>Page not found</h1><p>{a("Return to the home page", "/")}</p>'
    return page("/404.html", f"Page not found — {c.NAME}", "Page not found.", body, indexable=False)


def main():
    pages = {
        "index.html": home(),
        "findings/index.html": findings(),
        "experience/index.html": experience(),
        "about/index.html": about(),
        "findings/cve-2026-128040/index.html": article(),
        "404.html": not_found(),
    }
    routes = ["/", "/findings/", art.ROUTE, "/experience/", "/about/"]
    urls = "".join(f"  <url><loc>{c.SITE}{r}</loc></url>\n" for r in routes)
    pages["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    pages["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {c.SITE}/sitemap.xml\n"
    pages[".nojekyll"] = ""
    for name, text in pages.items():
        path = OUT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Built {len(pages)} files into {OUT}")


if __name__ == "__main__":
    main()
