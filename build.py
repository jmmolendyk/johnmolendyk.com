#!/usr/bin/env python3
"""Builds the johnmolendyk.com static site. Usage: python3 build.py <output_dir>
Edit the content below, re-run, commit the output. No dependencies."""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://johnmolendyk.com"
CALENDLY = "https://calendly.com/johnmolendyk/1-1"
FLOWHAUS = "https://flowhaus.ai"
LINKEDIN = "https://www.linkedin.com/in/johnmolendyk"
FORM_KEY = "YOUR_WEB3FORMS_ACCESS_KEY"

# Set True when the Lab entries have real content: adds Lab to the nav, footer and sitemap and lets search engines index it.
SHOW_LAB = True

NAV = [("/work/", "Work")] + ([("/lab/", "Lab")] if SHOW_LAB else []) + [("/approach/", "Approach"), ("/about/", "About"), ("/contact/", "Contact")]



# ---------------------------------------------------------------- icons
# Layered glyphs on a gradient tile: each shape gets a soft offset shadow for depth.
import math

W, A = "#ffffff", "#f2a516"


def _shape(sh, shadow=False):
    kind, geo, col = sh[0], sh[1], sh[2]
    op = sh[3] if len(sh) > 3 else 1
    sw = sh[4] if len(sh) > 4 else 2.4
    c = "#0a1d66" if shadow else col
    o = op * (0.32 if shadow else 1)
    tr = ' transform="translate(0 1.6)"' if shadow else ""
    if kind == "path-f":
        return '<path d="%s" fill="%s" fill-opacity="%s"%s/>' % (geo, c, o, tr)
    if kind == "path-s":
        return '<path d="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"%s/>' % (geo, c, o, sw, tr)
    if kind == "rect":
        x, y, w, h = geo
        return '<rect x="%s" y="%s" width="%s" height="%s" rx="1.8" fill="%s" fill-opacity="%s"%s/>' % (x, y, w, h, c, o, tr)
    if kind == "circle-f":
        cx, cy, r = geo
        return '<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="%s"%s/>' % (cx, cy, r, c, o, tr)
    if kind == "circle-s":
        cx, cy, r = geo
        return '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="%s"%s/>' % (cx, cy, r, c, o, sw, tr)


def _teeth():
    out = []
    for k in range(8):
        a = math.radians(k * 45)
        x1, y1 = 16 + 9 * math.cos(a), 16 + 9 * math.sin(a)
        x2, y2 = 16 + 12.2 * math.cos(a), 16 + 12.2 * math.sin(a)
        out.append(("path-s", "M%.2f %.2f L%.2f %.2f" % (x1, y1, x2, y2), W, 1, 3.6))
    return out


GLYPHS = {
    "shield": [("path-f", "M16 3.5 L26 7.5 V15.5 C26 21.5 21.8 26 16 28.5 C10.2 26 6 21.5 6 15.5 V7.5 Z", W),
               ("path-s", "M11.3 16 L14.8 19.6 L21 12", A, 1, 2.9)],
    "flow": [("path-s", "M16 11 V15.5 M9 20.5 V15.5 H23 V20.5", W, .85, 2),
             ("rect", (11, 4.5, 10, 6.5), W), ("rect", (4, 20.5, 10, 7), W), ("rect", (18, 20.5, 10, 7), A)],
    "roadmap": [("rect", (4, 19, 6, 8), W), ("rect", (13, 14, 6, 13), W), ("rect", (22, 10, 6, 17), W),
                ("path-s", "M25 10 V3.8", W, 1, 1.7), ("path-f", "M25 3.6 L30.2 5.7 L25 7.8 Z", A)],
    "cog": [("circle-s", (16, 16, 6.6), W, 1, 3.4)] + _teeth() + [("circle-f", (16, 16, 2.5), A)],
    "layers": [("path-s", "M4 21 L16 27 L28 21", W, .75, 2.4), ("path-s", "M4 16 L16 22 L28 16", W, .9, 2.4),
               ("path-f", "M16 4.5 L28 10.5 L16 16.5 L4 10.5 Z", A)],
    "board": [("rect", (4, 5, 7, 7), W), ("rect", (4, 14.5, 7, 7), W), ("rect", (13, 5, 7, 11), W),
              ("rect", (13, 18.5, 7, 4.5), W, .7), ("rect", (22, 5, 7, 7), W, .7), ("rect", (22, 14.5, 7, 12), A)],
    "person": [("circle-f", (11, 10.5, 4.4), W), ("path-f", "M3.5 27.5 C3.5 20.5 7 17.5 11 17.5 C15 17.5 18.5 20.5 18.5 27.5 Z", W),
               ("path-s", "M21.5 9 H29 M21.5 15 H29 M21.5 21 H29", W, .85, 1.8), ("circle-f", (25.5, 15, 2.5), A)],
    "people": [("circle-f", (7.5, 12.5, 3.2), W, .7), ("path-f", "M1.5 27 C1.5 21 4 18.5 7.5 18.5 C9.5 18.5 11 19.2 12 20.4 L12 27 Z", W, .7),
               ("circle-f", (24.5, 12.5, 3.2), W, .7), ("path-f", "M30.5 27 C30.5 21 28 18.5 24.5 18.5 C22.5 18.5 21 19.2 20 20.4 L20 27 Z", W, .7),
               ("circle-f", (16, 10.5, 4.6), A), ("path-f", "M7.5 29 C7.5 22 11 18.2 16 18.2 C21 18.2 24.5 22 24.5 29 Z", W)],
    "pen": [("path-s", "M8 7.5 L6 25 M24 7.5 L26 25", W, .6, 1.3),
            ("path-s", "M6 25 C7 9 25 9 26 25", W, 1, 2.8),
            ("rect", (3.9, 23, 4.2, 4.2), W), ("rect", (23.9, 23, 4.2, 4.2), W),
            ("circle-f", (8, 7.5, 2.4), A), ("circle-f", (24, 7.5, 2.4), A)],
}


def icon(name, cls=""):
    shapes = GLYPHS[name]
    body = "".join(_shape(s, True) for s in shapes) + "".join(_shape(s) for s in shapes)
    return '<span class="icon %s" aria-hidden="true"><svg viewBox="0 0 32 32" width="35" height="35">%s</svg></span>' % (cls, body)


def page(path, title, desc, body, current="", og=None):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == current else "", t) for h, t in NAV
    )
    lab_link = '<a href="/lab/">Lab</a>' if SHOW_LAB else ""
    noindex = '<meta name="robots" content="noindex">\n' if path.startswith("/lab/") and not SHOW_LAB else ""
    og_title = og["title"] if og else title
    og_desc = og["desc"] if og else desc
    og_extra = ""
    if og:
        og_extra = f"""<meta property="og:site_name" content="{og['site_name']}">
<meta property="og:image" content="{og['image']}">
<meta property="og:image:width" content="{og['width']}">
<meta property="og:image:height" content="{og['height']}">
<meta property="og:image:alt" content="{og['alt']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{og_desc}">
<meta name="twitter:image" content="{og['image']}">
<meta name="twitter:image:alt" content="{og['alt']}">
"""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
{noindex}<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{SITE}{path}">
{og_extra}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="/">John Molendyk</a>
<nav class="nav" aria-label="Main">{nav}<a class="nav-cta" href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai &#8599;</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<div>&copy; 2026 John Molendyk</div>
<div class="foot-links"><a href="/work/">Work</a>{lab_link}<a href="/approach/">Approach</a><a href="/about/">About</a><a href="/contact/">Contact</a><a href="{LINKEDIN}">LinkedIn</a><a href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai</a></div>
</div></footer>
</body>
</html>
"""
    write(path, html)


def write(path, content):
    target = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"):
        target = os.path.join(target, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- case studies
CASES = [
    {
        "slug": "mortgage-document-governance",
        "logo": ("union-bank", "Union Bank"),
        "short": "Mortgage document governance",
        "title": "Bringing controls to mortgage document inventory",
        "client": "Union Bank, mortgage banking",
        "years": "2017–2018",
        "role": "Senior Consultant, Document Governance",
        "tags": [("Governance", ""), ("Process", ""), ("Human-Centered", "d")],
        "card_stat": "<5 months",
        "card_stat_note": "delivered against an 18-month IT estimate",
        "summary": "Alongside a loan origination system (LOS) document compliance API implementation, I led the work to identify a controlled library of mortgage documentation. I implemented an IT-approved no-code solution with role-based access and basic mortgage scenarios to support audit functions. The application supported version control and let Operations view documents within their scope.",
        "stats": [
            ("<5 months", "against an 18-month IT estimate"),
            ("5,000+", "records audited and rationalized"),
            ("100%", "of in-scope documents validated and versioned"),
        ],
        "sections": [
            ("The situation",
             "<p>Audit findings highlighted an opportunity to bring more consistency to how mortgage documents were managed. Documents were stored across inboxes, personal drives and shared locations, which made it harder to confirm which version was current for a given state and loan type, and finding the right one often relied on experienced staff.</p>"),
            ("My role",
             "<p>I investigated the findings, led the cross-functional work with Operations, Legal and Compliance, and owned research, design and project delivery. I built the solution to enterprise IT standards and handed administration and development capability to internal teams so the bank could own it afterward.</p>"),
            ("What I did",
             "<ul><li><strong>Audited the population.</strong> Reviewed 5,000+ records to find the real set of controlled documents, validating each finding with compliance, operations and administration.</li>"
             "<li><strong>Designed the control model.</strong> Role-based access by job and operational need; metadata for loan type, state applicability and version; a standard versioning schema with archiving so only current documents stay active.</li>"
             "<li><strong>Built it without code.</strong> Delivered the repository in SharePoint and InfoPath, including filtering by state, loan type and compliance role.</li>"
             "<li><strong>Modeled mortgage scenarios.</strong> Determined which documents are required for a given state, loan amount and other factors. The model supported internal and third-party audits.</li></ul>"),
            ("Outcome",
             "<p>Every in-scope document was validated and versioned, so only current documents entered loan processing. The inventory shrank by roughly 90%, retrieval got faster, and audit conversations got easier because the answer to “which version is authoritative?” was now a lookup instead of a debate. Administration moved to internal teams, which kept the controls alive after the project ended.</p>"),
        ],
        "design": "Stakeholder and site maps, wireframes and usability testing are why people followed the controls. A governance model that is hard to use gets worked around; this one was designed around how Operations and Compliance actually search for documents.",
    },
    {
        "slug": "wealth-migration-continuity",
        "logo": ("wells-fargo", "Wells Fargo"),
        "short": "Offline account balances",
        "title": "Maintaining wealth-management account balances offline through three migration weekends",
        "client": "Wells Fargo / Wachovia, wealth management",
        "years": "2010–2011",
        "role": "Senior Consultant / Product Owner",
        "tags": [("Delivery", ""), ("Governance", ""), ("Human-Centered", "d")],
        "card_stat": "Zero",
        "card_stat_note": "financial losses across three data-migration weekends",
        "summary": "Core transaction systems went offline during a bank conversion, but wealth clients still expected to move large sums. I designed and led the continuity solution that kept balances accurate and fraud controls intact.",
        "stats": [
            ("0", "financial losses"),
            ("3", "migration weekends"),
            ("100%", "of accounts balanced after each weekend"),
            ("9.5", "satisfaction rating from personal bankers"),
        ],
        "sections": [
            ("The situation",
             "<p>During the data migration, the systems that manage transactions against account balances were offline and most customers lost access. Wealth-management clients were an exception: they expect to transact at any time, one bad experience could put millions in deposits at risk, and the outage was public, so fraud and IT-security teams were watching for active threats.</p>"),
            ("My role",
             "<p>I designed and led implementation of the transactional continuity solution and drove migration readiness, operational controls and execution across Wealth Management, Risk, Fraud, Compliance, IT, Data Administration and Operations, including controlled decommissioning after the conversion succeeded.</p>"),
            ("What I did",
             "<ul><li><strong>Set goals up front:</strong> accurate real-time balances to prevent overdrafts, minimal disruption for personal bankers, fraud prevention, and compliance with privacy, security and regulatory standards.</li>"
             "<li><strong>Discovered the real process.</strong> Interviews and surveys with personal bankers (who represented client needs), a journey map of migration pain points, current-state flows of compliance steps and business rules for wires, withdrawals and deposits, and analysis of past transactions and escalations.</li>"
             "<li><strong>Led design and development of an internal application</strong> for withdrawals and deposits against live balances, impacted-account lookup, and transaction review with the ability to pause updates.</li></ul>"),
            ("Outcome",
             "<p>The three weekends delivered no financial losses and no customer-reported disruption. Accounts were balanced with wire transactions at the end of every weekend, and surveys and interviews after the first weekend found the application worked well, with no findings that required changes. Personal bankers rated the experience 9.5.</p>"),
        ],
        "design": "The application was designed from current-state flows and tested with the bankers who would use it under weekend pressure. In a high-risk event, a tool that people can use correctly the first time is itself a control.",
    },
    {
        "slug": "healthcare-feedback-platform",
        "logo": ("alliance-healthcare", "Alliance Healthcare Services"),
        "short": "Digitizing customer feedback",
        "title": "Digitizing the customer experience: from mailed paper surveys to a scalable feedback platform",
        "client": "Alliance Healthcare Services",
        "years": "2015–2017",
        "role": "Technical Product Owner / Lead Product Designer",
        "tags": [("Process", ""), ("Delivery", ""), ("Human-Centered", "d")],
        "card_stat": "1,000+",
        "card_stat_note": "provider sites digitized for near real-time feedback",
        "summary": "Customer feedback depended on a 53-question paper survey mailed after the appointment, and the requests inside it moved through spreadsheets and email. We digitized it: a customer experience platform built on the Qualtrics API and Salesforce data, giving teams near real-time access to feedback.",
        "stats": [
            ("1,000+", "provider sites with branded digital surveys"),
            ("64%", "less time to log and manage each request"),
            ("100%", "of contact requests routed to operations within 24 hours"),
            ("86%", "of requests answered within 48 hours"),
        ],
        "sections": [
            ("The situation",
             "<p>A 53-question paper survey was mailed to participants after their appointment and arrived up to two weeks after service. Research found that over 70% of contact requests went unaddressed, lost to illegibility or timing. Teams tracked requests across email, spreadsheets and phone calls, staff spent up to 18 minutes logging a single request across several systems, and there was no scalable way to manage branding or devices for 1,000+ sites. The inconsistency also created compliance risk.</p>"),
            ("My role",
             "<p>As interim Product Owner across 15+ applications, I led the digital transformation, working with engineering, sales and operations through a phased approach.</p>"),
            ("What I did",
             "<ul><li><strong>Mapped before building.</strong> Interviews and shadowing across sales, customer experience and regional operations, then a sitemap of the full survey lifecycle that defined roles, data sources and system responsibilities.</li>"
             "<li><strong>Digitized the survey end to end.</strong> Built the platform with an API integration to Qualtrics and Salesforce data for near real-time access to customer feedback, with hardware and training delivered to client sites and technical administration of the Qualtrics survey platform.</li>"
             "<li><strong>Piloted first.</strong> A desktop pilot for program and operations admins proved the enrollment and request flows before the tablet and phone version for field teams.</li>"
             "<li><strong>Standardized the workflow.</strong> A platform for customer communications and hardware replacement requests, with device replacement tickets and history, contact requests that minimize free text, and API-driven enrollment of clients and sites with branding and metadata. Multiple teams moved off spreadsheets and email.</li></ul>"),
            ("Outcome",
             "<p>Time to document and manage a request dropped 64%, saving 13 minutes each, and every contact request now reached operations within 24 hours of service. Sites got self-service branded surveys, and survey data was shared across CX, operations, sales and compliance.</p>"),
        ],
        "quotes": {
            0: ("John\u2019s influence, creativity and resourcefulness regularly made the difference.", "Senior Manager, Project Development (ex-United Health Group)"),
            3: ("John has a great attention to detail and a unique ability to make complex topics easy to understand.", "Senior Manager, Project Development (ex-United Health Group)"),
        },
    },
    {
        "slug": "ai-voice-privacy-research",
        "logo": ("meta", "Meta"),
        "short": "AI voice, privacy and disclosure",
        "title": "Research behind AI voice features: privacy, disclosure and adoption",
        "client": "Meta / Reality Labs",
        "years": "2021–2023",
        "role": "Senior UX Researcher, AI / Voice",
        "tags": [("Governance", ""), ("Human-Centered", "d")],
        "card_stat": "30%",
        "card_stat_note": "new voice users estimated (based on internal testing)",
        "summary": "Adopting voice-driven messaging meant a spectrum of AI features, privacy disclosures and cross-platform applications. I led research that shaped adoption and roadmap decisions across product, privacy, legal and compliance.",
        "stats": [
            ("30%", "new voice users estimated (based on internal testing)"),
            ("1/3", "of high-priority roadmap driven by novel research findings"),
        ],
        "sections": [
            ("The situation",
             "<p>Voice messaging in VR for Facebook Messenger depended on speech-to-text and AI features. As part of the foundational research team, we focused on open questions around adoption and retention of voice users. The work improved the overall user experience by focusing on feature implementation and appropriate privacy messaging in disclaimer notices.</p>"),
            ("My role",
             "<p>I led the biannual research strategy across voice, speech-to-text, AI, AR/VR and smart communication experiences, partnering with product managers, designers, engineers, data scientists, and the Privacy, Legal and Compliance teams. I also coordinated governance for studies involving AI, voice and sensitive user data.</p>"),
            ("What I did",
             "<ul><li><strong>Tested disclosure with real users.</strong> Redesigned speech-to-text disclosures so they preserved regulatory intent while increasing user trust and first-time voice adoption.</li>"
             "<li><strong>Translated research into decisions.</strong> Connected findings to quarterly KPIs, roadmap priorities and longer-term strategy, and gave stakeholders direction on privacy and legal concerns.</li>"
             "<li><strong>Paired behavior with qualitative data</strong> to establish behavior-based benchmarks.</li>"
             "<li><strong>Made the work reusable.</strong> Contributed studies to research libraries; the findings became a reference for voice-based design in AR and wearables.</li></ul>"),
            ("Outcome",
             "<p>Research informed 12 of 21 high-priority initiatives for the second half of 2022. A single UI finding the team had not previously identified increased new voice usage by an estimated 30% in internal testing. The disclosure redesign showed that disclaimer language mattered more than originally thought and could be a driver of adoption. The studies became foundational for multiple voice-based design implementations.</p>"),
        ],
    },
]
_order = ["ai-voice-privacy-research", "wealth-migration-continuity", "healthcare-feedback-platform", "mortgage-document-governance"]
CASES.sort(key=lambda c: _order.index(c["slug"]))  # Meta first, then chronological: Work page, home and prev/next
HOME_CASES = list(CASES)
for i, c in enumerate(CASES):
    c["prev"] = CASES[i - 1] if i > 0 else None
    c["next"] = CASES[i + 1] if i < len(CASES) - 1 else None


def tags_html(tags):
    return '<div class="tags">' + "".join('<span class="%s">%s</span>' % (k, t) for t, k in tags) + "</div>"


CARD_CTX = {
    "ai-voice-privacy-research": "AI and voice features",
    "wealth-migration-continuity": "Wealth management, fraud, risk and compliance",
    "healthcare-feedback-platform": "Healthcare services",
    "mortgage-document-governance": "Mortgage banking",
}


def work_card(c):
    lg, lg_alt = c["logo"]
    return f"""<a class="card work-card" href="/work/{c['slug']}/">
<div class="card-logo"><img class="logo-{lg}" src="/assets/logos/{lg}.png" alt="{lg_alt} logo"></div>
{tags_html(c['tags'])}
<h3>{c['short']}</h3>
<div class="stat">{c['card_stat']}<small>{c['card_stat_note']}</small></div>
<p class="muted">{CARD_CTX[c['slug']]}</p>
<span class="more">Read the case &rarr;</span>
</a>"""


HOME_CARD = {
    "ai-voice-privacy-research": dict(
        cat="AI Research &amp; Adoption", title="Understanding AI Adoption &amp; Human-AI Interaction",
        desc="Investigating how system performance, workflow completeness, privacy and trust influence the adoption of AI-enabled voice experiences.",
        stat="50%+", note="Of high-priority items in a subsequent planning cycle directly informed by research.",
        tags=["AI Adoption", "Behavioral Observability", "Research"]),
    "wealth-migration-continuity": dict(
        cat="Technology Implementation", title="Offline Account Balances",
        desc="Addressing operational risk and maintaining access to critical account information during complex data migrations.",
        stat="Zero", note="Financial losses across three data migration weekends.",
        tags=["Systems Integration", "Risk Management", "Delivery"]),
    "healthcare-feedback-platform": dict(
        cat="Process Improvement", title="Digitizing Customer Feedback",
        desc="Improving the collection and availability of customer feedback through the digitization of an existing business process.",
        stat="1,000+", note="Provider sites digitized for near real-time feedback.",
        tags=["Process Improvement", "Research", "Technology Delivery"]),
    "mortgage-document-governance": dict(
        cat="Process Transformation", title="Mortgage Document Management",
        desc="Addressing document management needs through business process redesign and technology implementation.",
        stat="Under 5 months", note="Delivered against an original 18-month IT estimate.",
        tags=["Process Design", "Technology Implementation"]),
}


def home_card(c):
    h = HOME_CARD[c["slug"]]
    lg, lg_alt = c["logo"]
    pills = '<div class="tags">' + "".join("<span>%s</span>" % t for t in h["tags"]) + "</div>"
    return f"""<a class="card work-card home-card" href="/work/{c['slug']}/">
<div class="card-logo"><img class="logo-{lg}" src="/assets/logos/{lg}.png" alt="{lg_alt} logo"></div>
<span class="tag">{h['cat']}</span>
<h3>{h['title']}</h3>
<p class="muted">{h['desc']}</p>
<div class="stat">{h['stat']}<small>{h['note']}</small></div>
{pills}
<span class="more">Read the case &rarr;</span>
</a>"""


for c in CASES:
    stats = "".join('<div class="stat-box"><b>%s</b><span>%s</span></div>' % s for s in c["stats"])
    def quote(q):
        return '<blockquote class="quote"><p>\u201c%s\u201d</p><footer>%s</footer></blockquote>' % q
    qs = c.get("quotes", {})
    secs = ""
    for idx, sec in enumerate(c["sections"]):
        if idx in qs:
            secs += quote(qs[idx])
        secs += "<h2>%s</h2>%s" % sec
    nav_prev = '<a href="/work/%s/">&larr; %s</a>' % (c["prev"]["slug"], c["prev"]["short"]) if c["prev"] else '<a href="/work/">&larr; All work</a>'
    nav_next = '<a href="/work/%s/">%s &rarr;</a>' % (c["next"]["slug"], c["next"]["short"]) if c["next"] else '<a href="/work/">All work &rarr;</a>'
    lg, lg_alt = c["logo"]
    logo = '<img class="client-logo logo-%s" src="/assets/logos/%s.png" alt="%s logo">' % (lg, lg, lg_alt)
    design_html = ('<div class="callout amber"><h3>Where design mattered</h3><p>%s</p></div>' % c["design"]) if c.get("design") else ""
    body = f"""<section class="case-head"><div class="wrap">
<div class="case-top"><p class="eyebrow">Case study</p>{logo}</div>
<h1>{c['title']}</h1>
<p class="lede">{c['summary']}</p>
{tags_html(c['tags'])}
<div class="meta-row"><span><strong>Client</strong> {c['client']}</span><span><strong>When</strong> {c['years']}</span><span><strong>Role</strong> {c['role']}</span></div>
<div class="stats">{stats}</div>
</div></section>
<section style="padding-top:24px"><div class="wrap"><div class="prose">
{secs}
{design_html}
<div class="case-nav">{nav_prev}{nav_next}</div>
</div></div></section>"""
    page(
        "/work/%s/" % c["slug"],
        "%s | John Molendyk" % c["title"],
        c["summary"],
        body,
        "/work/",
    )

LAB = [
    {
        "slug": "email-automation",
        "name": "Email Automation",
        "fullname": "Email Automation Router and Analysis",
        "tile": "flow",
        "blurb": "Email routing and analysis",
        "tags": ["Client project", "Automation", "Email"],
        "summary": "A deployed AI-enabled email router for a small business that classifies incoming communications, identifies the appropriate owner, and assesses sentiment, urgency and business relevance. Configurable keywords support additional filtering based on the operational needs of the business.",
        "lede": "A deployed AI-enabled email router for a small business that classifies incoming communications, identifies the appropriate owner, and assesses sentiment, urgency and business relevance. Configurable keywords support additional filtering based on the operational needs of the business.",
        "links": "Client project. Additional details available upon request.",
        "lead_svg": ("email-automation-flow", "Email flow: Gmail to Zapier to the OpenAI API, then out to Gmail labels, HubSpot and Google Sheets", "Connected tools: Gmail, Zapier, the OpenAI API, HubSpot and Google Sheets."),
        "thumb": "thumb-email",
        "body": """<h2>What it is</h2>
<p>An email router that classifies each incoming message for sentiment, importance, urgency and topic, then sorts it so the right things surface at the right time. Zapier connects Gmail to the OpenAI API for analysis. Keywords update Gmail so messages are labeled and filtered, and the results are pushed to HubSpot and Google Sheets.</p>
<h2>Who it&rsquo;s for</h2>
<p>A small business owner who helps design and build high-end motorcycles and travels to multiple destinations throughout the year, staying for weeks and up to a month at a time. While on site, they need to stay focused on the work in front of them, with urgent items reaching them right away and everything else waiting until its time.</p>
<h2>How it works</h2>
<ol>
<li><strong>Email arrives.</strong> Zapier picks up each new message in Gmail.</li>
<li><strong>It&rsquo;s analyzed.</strong> The OpenAI API classifies sentiment, importance, urgency and topic.</li>
<li><strong>It&rsquo;s routed.</strong> Keywords update Gmail so messages are labeled and filtered, and urgent items stand out.</li>
<li><strong>It&rsquo;s recorded.</strong> Data is pushed to HubSpot and Google Sheets.</li>
</ol>
<h2>Result</h2>
<p>Email intake is low volume, at 50 to 100 messages a month, but the system lets my client focus on what they do best without worrying that something is being missed.</p>""",
    },
    {
        "slug": "insights",
        "thumb": "thumb-insight",
        "blurb": "AI governance research platform",
        "name": "Insight",
        "tags": ["Personal build", "AI governance", "Articles", "Knowledge center"],
        "summary": "An AI-powered research platform that collects, organizes and synthesizes news and articles about AI governance, helping turn a rapidly changing information landscape into actionable insights.",
        "what": "[Placeholder] Describe the app: a collection of AI governance articles presented under the Insights name. What can a visitor do with it?",
        "why": "[Placeholder] Why you built it and the gap it fills.",
        "how": "[Placeholder] How it was built: tools, the role AI played, what you decided versus what the AI drafted.",
        "links": "Personal project. Demonstration and additional details available upon request.",
        "lede": "An AI-powered news and research platform designed to make it easier to follow developments in AI governance, understand emerging trends and turn information into informed perspectives.",
        "stat": "2,500+ articles from 200+ active sources",
        "lead_img": ("insight-briefing", "Insight Daily Briefing: top stories, collection routes and source counts", "Daily Briefing"),
        "body": """<h2>What it is</h2>
<p>Insight collects articles and organizes them into common-sense themes. It highlights specific sources and brings forward the articles most relevant to what I&rsquo;m working on now.</p>
<p>A daily briefing gives me a quick snapshot, where I can expand the categories I care about and collapse the rest.</p>
<p>I can search the full library of collected articles and, from within any article, start developing ideas for my own writing while the tool surfaces other articles and sources worth considering.</p>
<p>I can also manage my sources and create new categories for the article taxonomy.</p>
<figure class="shot"><img src="/assets/lab/insight-library.jpg" alt="Insight Library: collected articles organized by governance category, with search and filters" loading="lazy"><figcaption>Library: every collected article, organized by governance category.</figcaption></figure>
<figure class="shot"><img src="/assets/lab/insight-writing.jpg" alt="Insight Writing ideas: start from a perspective to test and build a research brief" loading="lazy"><figcaption>Writing ideas: start with a perspective to test and build a research brief from the evidence.</figcaption></figure>
<h2>Why I built it</h2>
<p>Staying current in a field as fast-moving as AI governance is nearly impossible, and the pace keeps increasing. New threats, technologies, solutions, regulations, standards and practices emerge constantly across multiple disciplines.</p>
<p>I built Insight to keep me focused on information from core sources on a regular basis, while exposing me to new sources without inundating me.</p>
<p>It goes beyond a list of bookmarks or a spreadsheet. AI parses newsletters and traverses my sources for me, so I get a consolidated perspective quickly and know there is one place where the material I care about most lives.</p>
<p>I can add individual articles or sources, or drop in a newsletter and have the articles and new sources collected. I can also see how each source performs and decide whether it is meeting my needs or should be removed.</p>
<h2>Approach</h2>
<p>Insight was developed through an iterative, AI-assisted process. I defined the product requirements, information architecture, taxonomy, collection workflow and editorial experience, and used AI coding tools to help implement and refine the application.</p>
<p>The design emphasizes source quality, relevance and traceability. Rather than treating AI-generated summaries as authoritative, the platform supports research and judgment while preserving access to the original sources.</p>
<p>The project continues to evolve as I explore more effective ways to use AI for information management, research and content development.</p>
<h2>Planned updates</h2>
<h3>Quality review and update</h3>
<p>Now that I have collected enough articles and sources, I&rsquo;ll work with AI to assess the quality of both. Some of the early collection was incomplete, though the articles themselves are relevant, so rebuilding the content around each article is key to keeping it searchable and relevant.</p>
<h3>Personalization</h3>
<p>I want to tell Insight what I&rsquo;m currently working on and focused on, so my daily briefing is as relevant as possible.</p>
<h3>Diverse storage</h3>
<p>A home for white papers, frameworks, standards and other knowledge beyond articles that I want considered in my own writing. That includes documents I create myself and my own published articles, kept for reference in future work.</p>
<h3>Writing center</h3>
<p>Grounding with RAG in my voice and writing style, so suggested drafts start closer to how I write. I also plan more control over article creation: length, variability, topics, number of sources, number and placement of quotes, citations in a couple of useful formats, and multiple versions when needed.</p>""",
    },
    {
        "slug": "ai-register",
        "thumb": "thumb-agent-register",
        "blurb": "AI agent governance workspace",
        "name": "Agent Register",
        "tags": ["Personal build", "AI governance", "Workspace"],
        "summary": "An AI governance prototype that helps teams describe their agents, establish ownership and give reviewers a clearer picture of how AI is being used across an organization.",
        "lede": "An AI governance prototype that helps teams describe their agents, establish ownership and give reviewers a clearer picture of how AI is being used across an organization.",
        "links": "Personal project under active development. A populated demonstration and walkthrough are available upon request. Feedback from governance professionals, business owners and technical teams is welcome.",
        "lead_img": ("ai-register-overview", "Agent Register governance view: agents organized by department with review status counts", "Organizational oversight: explore agent ownership by department and team, then drill into individual agents and their review status."),
        "body": """<h2>What it is</h2>
<p>Agent Register brings business context and technical implementation into a shared governance workflow. Submitters begin with a simple user story: who will use the agent, what it will help them accomplish and why that outcome matters.</p>
<p>The intake then explores the platform, data sources, actions and human oversight involved. Questions adapt to how the agent is being built, allowing business teams to explain its purpose and technical owners to document its implementation.</p>
<p>The governance view organizes agents by department and business owner, with drill-downs into teams, submission statuses and individual records. Reviewers can identify missing information, request changes and record decisions. Indicators such as external data sharing, write access and human approval requirements help focus attention without assigning an automatic risk rating.</p>
<figure class="shot"><img src="/assets/lab/ai-register-drilldown.jpg" alt="Agent Register Finance drill-down showing subgroups, agents and submission statuses" loading="lazy"><figcaption>Drill-down: a department&rsquo;s subgroups, agents and submission statuses.</figcaption></figure>
<figure class="shot"><img src="/assets/lab/ai-register-review.jpg" alt="Agent Register review screen with platform and ownership details, review indicators and approval controls" loading="lazy"><figcaption>Informed review: examine data access, permitted actions and human approval requirements alongside technical details and governance decisions.</figcaption></figure>
<h2>Why I built it</h2>
<p>I built Agent Register to explore how governance can become part of the way teams create and deploy AI.</p>
<p>A useful review starts with a shared understanding of purpose, ownership, data and authority. Business users should be able to explain what they need in familiar language. Technical teams should be able to supply implementation details without asking the business owner to guess.</p>
<p>This project turns that idea into a working prototype. It gives me a practical way to test intake questions, review workflows and organizational views, and to explore how governance can provide useful guidance as AI adoption grows.</p>
<h2>How it was built</h2>
<p>I developed the prototype iteratively with AI-assisted coding. I defined the governance questions, ownership structure and review workflow, then used AI to help implement the interface, conditional forms and supporting logic. Each iteration added a specific capability, from user-story intake to technical review and departmental drill-downs.</p>
<p>The application uses HTML, CSS and JavaScript and is hosted as a private site. Records currently persist in the user&rsquo;s browser. The demonstration workspace contains 16 fictional agents across four departments, stored separately from other workspace records.</p>
<p>It is a working prototype for testing and feedback. Shared storage, authenticated roles and a production audit trail remain future work.</p>""",
    },
    {
        "slug": "personal-kanban",
        "thumb": "thumb-kanban",
        "blurb": "Personal planning tool",
        "name": "Personal Kanban Board",
        "tags": ["Personal build", "Productivity"],
        "summary": "A personal planning application I designed and built using AI-assisted development. It connects everyday tasks to personal values and priorities, exploring how thoughtful interface design can reduce cognitive load and support intentional action.",
        "lede": "A personal planning application I designed and built using AI-assisted development. It connects everyday tasks to personal values and priorities, exploring how thoughtful interface design can reduce cognitive load and support intentional action.",
        "links": "Personal project. Demonstration and additional details available upon request.",
        "lead_img": ("kanban-today", "Personal Kanban Board Today view showing a focused selection of five tasks from all three areas", "Today: a focused selection of tasks drawn from all three areas, retaining their categories and workflow status.", 785),
        "body": """<h2>What it is</h2>
<p>The board brings Personal, Professional and Home tasks into one view, with work moving through Backlog, Ready, In progress and Done. A separate Today view lets me choose a manageable set of tasks from any area without losing their place on the full board.</p>
<p>Each area has an editable values statement. Tasks can include notes, a definition of done and one small next step. A &ldquo;Needs clarity&rdquo; flag marks work that needs more thought or exploration before I know how to approach it. The board is available on my Mac and iPad, with tasks saved online.</p>
<figure class="shot" style="width:785px;max-width:calc(100vw - 48px)"><img src="/assets/lab/kanban-board.jpg" alt="Personal Kanban Board full board view: Personal, Professional and Home rows with Backlog, Ready, In progress and Done columns" loading="lazy"><figcaption>Full board: twelve cells organize Personal, Professional and Home tasks by status. Values statements connect each area to a broader intention, while &ldquo;Needs clarity&rdquo; flags identify tasks that need exploration.</figcaption></figure>
<p class="note">Both screenshots use fictitious demonstration tasks and the quote &ldquo;As I think, so I feel. As I feel, so I do. As I do, so I become.&rdquo;</p>
<h2>Why I built it</h2>
<p>I wanted a way to plan my day that recognized the relationship between my own needs, my work and my home. Personal comes first deliberately: taking care of myself helps me show up in the other areas of my life.</p>
<p>I also wanted to make unfamiliar work easier to approach. Naming what I don&rsquo;t yet understand, describing what done looks like and finding one small next step give me a practical way to move forward. The values statements and rotating quotes keep those daily choices connected to longer-term intentions.</p>
<h2>How it was built</h2>
<p>I directed the design and development through an iterative collaboration with ChatGPT and Codex. I defined the workflow, priorities, interactions and visual direction, and AI drafted and revised the implementation. Using the board between iterations helped me decide what to improve next.</p>
<p>The application uses React and TypeScript, with a Cloudflare Worker and D1 database for persistent storage, hosted through ChatGPT Sites. It includes responsive layouts, Calm and Energy themes, editable values and a personal quote collection. The current Calm palette draws from a watercolor my sister painted, with a frog and reed adapted into a floating illustration.</p>""",
    },
]

def thumb_html(e):
    if e.get("thumb"):
        return '<div class="card-thumb%s"><img src="/assets/lab/%s.jpg" alt="" loading="lazy"></div>' % (" fit" if e["thumb"] == "thumb-email" else "", e["thumb"])
    return '<div class="card-thumb tile">%s</div>' % icon(e["tile"])


LAB_HOME = {
    "email-automation": ("Applying AI classification and workflow automation to improve the routing and handling of incoming business communications.", ["AI Integration", "Process Automation"]),
    "insights": ("A research and knowledge management application designed to collect, organize and synthesize information across the evolving AI landscape.", ["Research", "Knowledge Management"]),
    "ai-register": ("Exploring how organizations can establish visibility, accountability and lifecycle management for AI systems and agents.", ["AI Inventory", "Lifecycle Management"]),
    "personal-kanban": ("A human-centered productivity application exploring task organization, prioritization and interaction design.", ["Human-Centered Design", "Workflow Design"]),
}
lab_mini = "".join(
    f"""<a class="lab-mini" href="/lab/{e['slug']}/">
{thumb_html(e)}
<h3>{e['name']}</h3>
<p class="muted">{LAB_HOME[e['slug']][0]}</p>
<div class="tags">{"".join("<span>%s</span>" % t for t in LAB_HOME[e['slug']][1])}</div>
</a>"""
    for e in LAB
)

# ---------------------------------------------------------------- home
home = f"""<section class="hero"><div class="wrap">
<p class="eyebrow">Research &middot; process &middot; technology &middot; delivery</p>
<h1 style="text-wrap:balance">AI Implementation &amp; Process Improvement</h1>
<p class="lede">I bring together research, business process improvement and technology implementation to help organizations design effective workflows, adopt AI and achieve measurable outcomes.</p>
<p class="hero-exp">20+ years of experience across financial services, healthcare and technology.</p>
<div class="actions"><a class="btn" href="/work/">Explore my work</a><a class="btn ghost" href="/approach/">My approach</a></div>
</div></section>

<section class="proof" aria-label="Experience"><div class="wrap">
<p class="proof-label">Where I&rsquo;ve been</p>
<ul class="proof-logos">
<li><img class="client-logo logo-meta" src="/assets/logos/meta.png" alt="Meta"></li>
<li><img class="client-logo logo-wells-fargo" src="/assets/logos/wells-fargo.png" alt="Wells Fargo"></li>
<li><img class="client-logo logo-union-bank" src="/assets/logos/union-bank.png" alt="Union Bank"></li>
<li><img class="client-logo logo-alliance-healthcare" src="/assets/logos/alliance-healthcare.png" alt="Alliance Healthcare Services"></li>
<li><img class="client-logo logo-b-braun" src="/assets/logos/b-braun.png" alt="B. Braun Medical"></li>
</ul>
<p class="proof-intro">My experience spans business process improvement, enterprise technology implementation, product development and applied AI research across financial services, healthcare and technology.</p>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">What I do</p>
<h2>Connecting research, process and technology</h2>
<p class="lede">Effective implementation begins with understanding how people work, how processes operate and how technology performs. I bring these perspectives together to inform design, implementation and continuous improvement.</p>
<figure class="model">
<ol class="model-steps">
<li class="mstep"><span class="mnum">01</span><div class="mart"><img src="/assets/step-research.png" alt="" width="270" height="130"></div><h3>Research &amp; Analysis</h3><p class="mkick">Understand the problem.</p><p>Investigate user needs, behavioral patterns and system performance. Establish the evidence needed to understand problems, evaluate opportunities and inform decisions.</p><span class="mchip">Human-Computer Interaction &amp; Design</span></li>
<li class="marrow" aria-hidden="true">&rarr;</li>
<li class="mstep center"><span class="mnum">02</span><div class="mart"><img src="/assets/step-process.png" alt="" width="270" height="122"></div><h3>Process &amp; Workflow Design</h3><p class="mkick">Improve how work gets done.</p><p>Assess existing processes, identify improvement opportunities and design workflows that account for human needs, operational requirements and technology capabilities.</p><span class="mchip">Six Sigma Black Belt</span></li>
<li class="marrow" aria-hidden="true">&rarr;</li>
<li class="mstep"><span class="mnum">03</span><div class="mart"><img src="/assets/step-delivery.png" alt="" width="298" height="128"></div><h3>AI &amp; Technology Implementation</h3><p class="mkick">Translate opportunities into outcomes.</p><p>Connect business needs with technology solutions, assess implementation readiness and support delivery, adoption and ongoing evaluation.</p><span class="mchip">CSM &middot; CSPO</span></li>
</ol>
<div class="mloop" aria-hidden="true"><span class="up"></span><span class="label">Continuous learning</span><span class="down"></span></div>
<div class="mbase"><div class="mpanel" aria-hidden="true"><svg viewBox="0 0 340 150" role="presentation">
<defs>
<linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f9fd"/><stop offset="1" stop-color="#c7d4e7"/></linearGradient>
<linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd988"/><stop offset="1" stop-color="#f0a014"/></linearGradient>
<filter id="gb" x="-20%" y="-100%" width="140%" height="300%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<ellipse cx="170" cy="130" rx="150" ry="8" fill="#17355f" opacity=".22" filter="url(#gb)"/>
<g stroke="#17355f" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">
<rect x="16" y="36" width="78" height="76" rx="8" fill="url(#gv)"/><rect x="106" y="36" width="78" height="76" rx="8" fill="url(#gv)"/><rect x="196" y="36" width="78" height="76" rx="8" fill="url(#gv)"/>
<rect x="8" y="62" width="290" height="24" rx="7" fill="url(#ga)"/>
<path d="M304 44 L329 54 V76 C329 92 318 101 304 107 C290 101 279 92 279 76 V54 Z" fill="url(#gv)"/>
<path d="M293 75 L301 83 L317 64" fill="none" stroke="#f2a516" stroke-width="5.5"/>
</g>
<g stroke="#ffffff" stroke-width="2" stroke-linecap="round" opacity=".85"><path d="M26 46 H70 M116 46 H160 M206 46 H250 M26 102 H60 M116 102 H150 M206 102 H240" /></g>
</svg></div><div><h3>Risk Management &amp; AI Governance <span>Integrated throughout the implementation lifecycle.</span></h3><p>Effective implementation requires an understanding of risk, clear accountability and evidence that solutions perform as intended. I integrate governance into design, implementation and ongoing operation, with controls and evaluation practices proportionate to the intended use and potential consequences.</p><div class="mchips"><span class="mchip">AIGP</span><span class="mchip">CIPM</span><span class="mchip">ISO/IEC 42001 Lead Implementer</span></div></div>
<ul class="mcaps"><li>Risk &amp; impact assessment</li><li>Accountability &amp; oversight</li><li>Operational controls</li><li>Continuous evaluation</li></ul></div>
</figure>
<div class="glue">
<h3>Connecting disciplines to inform better decisions</h3>
<p>Complex implementation challenges rarely belong to a single team. I work across disciplines to establish a shared understanding of problems, connect evidence with requirements and inform decisions that account for business, technical and human needs.</p>
<ul class="glue-row glue-four"><li>Leadership</li><li>Product</li><li>Engineering</li><li>Data Science</li></ul>
<div class="glue-bar" aria-hidden="true"></div>
<div class="glue-core"><span class="glue-pill">Evidence</span><span class="glue-arrow" aria-hidden="true">&rarr;</span><span class="glue-pill">Requirements</span><span class="glue-arrow" aria-hidden="true">&rarr;</span><span class="glue-pill">Decisions</span></div>
<div class="glue-bar up" aria-hidden="true"></div>
<ul class="glue-row glue-four glue-lower"><li>Risk &amp; Compliance</li><li>Operations</li><li>Research</li><li>Design</li></ul>
<blockquote class="quote glue-quote"><p>\u201cJohn has a great attention to detail and a unique ability to make complex topics easy to understand.\u201d</p><footer>Senior Manager, Project Development (ex-United Health Group), on the healthcare feedback platform</footer></blockquote>
</div>
<p style="margin-top:28px">Organization-level engagements, including fractional AI governance, run through <a href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai</a>.</p>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Selected work</p>
<h2>Professional experience. Demonstrable impact.</h2>
<p class="lede">Selected work spanning applied AI research, business process improvement and enterprise technology implementation.</p>
<div class="grid two" style="margin-top:28px">{"".join(home_card(c) for c in HOME_CASES)}</div>
<p style="margin-top:24px"><a href="/work/">All case studies &rarr;</a></p>
</div></section>

<section class="band"><div class="wrap">
<div class="lab-strip">
<div class="lab-strip-head"><div><p class="eyebrow">From the Lab</p><h2>Applied AI &amp; Experimentation</h2><p class="lede">A collection of practical projects exploring how AI and technology can improve workflows, support research and address operational challenges.</p></div><a href="/lab/">Explore the Lab &rarr;</a></div>
<div class="grid four lab-grid">{lab_mini}</div>
</div>
</div></section>

<section><div class="wrap">
<div class="callout"><h3 style="text-wrap:balance">Understand the problem. Improve the process. Implement with purpose.</h3><p>Effective implementation begins with understanding what needs to improve and why. My approach combines research, process analysis and technology evaluation to inform decisions about what to implement, how to implement it and how to determine whether it is delivering its intended value.</p><p>Risk, human needs and operational requirements inform those decisions throughout the lifecycle.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/approach/">Explore my approach</a><a class="btn ghost" href="/contact/">Get in touch</a></div>
</div></section>"""
page(
    "/",
    "John Molendyk | AI Implementation &amp; Process Improvement",
    "AI implementation and business process improvement professional with 20+ years of experience in research, workflow design, technology delivery and AI governance.",
    home,
    og={
        "title": "John Molendyk | AI Implementation &amp; Process Improvement",
        "desc": "Connecting research, business process improvement and technology implementation to achieve measurable outcomes.",
        "site_name": "John Molendyk",
        "image": SITE + "/assets/og-home.png",
        "width": 1200,
        "height": 630,
        "alt": "John Molendyk: AI Implementation and Process Improvement. Research, Process, Technology, Delivery.",
    },
)

# ---------------------------------------------------------------- work
work = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Work</p>
<h1>Enablement, process and delivery in practice</h1>
<p class="lede">Four projects from banking, healthcare and big tech. Each began with a control, compliance or adoption problem and ended in something the organization could run on its own.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap">
<div class="grid two">{"".join(work_card(c) for c in CASES)}</div>
<p class="note" style="margin-top:28px">These are past engagements from my work at the organizations named, not Flowhaus.ai client work.</p>
</div></section>"""
page("/work/", "Work | John Molendyk", "Case studies in responsible AI adoption, privacy and document controls, migration delivery and process redesign.", work, "/work/")

# ---------------------------------------------------------------- approach
approach = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Approach</p>
<h1>Optimize then automate. Build governance in so teams can move faster.</h1>
<p class="lede">The principle came from a Six Sigma engagement over twenty years ago and still holds for AI: fix the process, then add the technology, and keep controls proportionate to the risk so teams can adopt AI with confidence.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap">
<ol class="steps">
<li><div><h3>Define and measure</h3><p>Start by identifying the problem or opportunity. Understand what it is, what solving it means for the business, and how we&rsquo;ll measure success once it&rsquo;s in place.</p></div></li>
<li><div><h3>Optimize, then automate</h3><p>Fix the process first, then build the solution around the new needs and the technology available, including AI. Responsibility is built in from the start.</p></div></li>
<li><div><h3>Manage and improve</h3><p>Once it&rsquo;s live, we manage it against the measures set at the start, reviewing results and making small, iterative improvements.</p></div></li>
<li><div><h3>Hand over ownership</h3><p>Transfer the solution to its owner with the tools needed to maintain ownership, including documentation, training and a clear view of how it&rsquo;s performing.</p></div></li>
</ol>
</div></section>
<section class="band"><div class="wrap">
<div class="grid two">
<div class="card accent">{icon("shield")}<h3>Governance as enabler</h3><p>Good governance is how teams say yes to AI with confidence. Lightweight, proportionate controls speed adoption because people know where the lines are.</p></div>
<div class="card design">{icon("people")}<h3>Design to support adoption</h3><p>Human-centered design drives adoption by making expectations clear to everyone: disclosures people can read, workflows that feel intuitive and controls that fit the context.</p></div>
</div>
<p style="margin-top:28px">For fractional AI governance and focused engagements, see <a href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai</a>.</p>
<div class="actions"><a class="btn" href="{CALENDLY}">Book a discovery call</a></div>
</div></section>"""
page("/approach/", "Approach | John Molendyk", "Optimize then automate: a pilot-first, adaptive approach to enabling AI adoption with governance built in.", approach, "/approach/")

# ---------------------------------------------------------------- about
about = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">About me</p>
<h1 style="text-wrap:balance">Understanding problems. Designing better ways to work.</h1>
<div class="about-id">
<p class="about-name">John Molendyk</p>
<p class="about-title">AI Implementation &amp; Process Improvement</p>
<div class="mchips"><span class="mchip">MS HCI+D</span><span class="mchip">Six Sigma Black Belt</span><span class="mchip">AIGP</span></div>
</div>
</div></section>
<section style="padding-top:24px"><div class="wrap"><div class="prose">
<p>Throughout my career, I&rsquo;ve been interested in understanding how people work, how organizations operate and how technology can improve both.</p>
<p>Over more than 20 years, that interest has taken me through business process improvement, enterprise technology implementation, human-centered design and applied AI research across financial services, healthcare and technology.</p>
<p>Research and business process improvement are central to my approach. They help me understand problems, challenge assumptions and establish the evidence needed to make informed decisions about design and implementation.</p>
<p>Today, I apply that experience to AI implementation, bringing together workflow design, technology delivery, evaluation and risk management to help organizations achieve effective, reliable and responsible outcomes.</p>
</div></div></section>

<section class="band"><div class="wrap">
<h2>The foundations of my work</h2>
<p class="lede">My approach draws on two complementary disciplines: research and analysis, and business process improvement. Both emphasize understanding problems through evidence before making decisions about solutions.</p>
<div class="grid two found-grid">
<div class="card found-card"><h3>Research &amp; Analysis</h3>
<p>My background in human-computer interaction and design has shaped how I investigate problems, understand human behavior and evaluate interactions with technology.</p>
<p>Combining qualitative and quantitative evidence helps me understand not only what is happening, but why it is happening and what opportunities exist for improvement.</p>
<span class="mchip">Master&rsquo;s in Human-Computer Interaction &amp; Design</span></div>
<div class="card found-card"><h3>Business Process Improvement</h3>
<p>My experience in business process improvement has shaped how I examine operational performance, identify sources of inefficiency and evaluate opportunities for change.</p>
<p>Six Sigma provides a structured approach to problem definition, measurement, analysis and improvement, with an emphasis on understanding causes rather than addressing symptoms.</p>
<span class="mchip">Six Sigma Black Belt</span></div>
</div>
<div class="callout found-join"><h3>Bringing these perspectives together</h3>
<p>A process can meet its technical requirements and still fail to meet the needs of the people using it. Similarly, a well-designed user experience may not deliver the operational outcomes an organization needs.</p>
<p>Bringing these perspectives together helps me evaluate solutions in the context of human needs, business objectives and system performance.</p></div>
</div></section>

<section style="padding-bottom:16px"><div class="wrap">
<div class="prose">
<h2>Connecting business needs with technology</h2>
<p>My experience in financial services and healthcare has given me a practical understanding of the relationship between business operations, organizational requirements and technology implementation.</p>
<p>Beginning in operational management and progressing into technology-focused roles, I&rsquo;ve worked on challenges involving process redesign, enterprise systems, data integration and product delivery. These experiences have reinforced the importance of understanding the environment in which a solution will operate, rather than evaluating technology in isolation.</p>
</div>
<div class="grid three impl-grid">
<div class="card">{icon("flow")}<h3>Business Process &amp; Requirements</h3><p>Understanding existing workflows, identifying improvement opportunities and translating business and operational needs into requirements that inform solution design.</p></div>
<div class="card">{icon("layers")}<h3>Technology &amp; Systems Integration</h3><p>Evaluating technology capabilities and supporting implementation within environments shaped by existing systems, data dependencies and operational constraints.</p></div>
<div class="card">{icon("roadmap")}<h3>Delivery &amp; Operational Readiness</h3><p>Connecting requirements, testing, risk management and stakeholder needs to support effective implementation and operational continuity.</p></div>
</div>
<div class="prose impl-close">
<p>These experiences continue to inform my approach to AI implementation. While the technology has evolved, many of the underlying challenges remain: understanding requirements, managing dependencies, preparing organizations for change and establishing whether a solution delivers its intended outcomes.</p>
<div class="actions"><a class="btn" href="/work/">Explore my professional work</a></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<div class="case-top"><p class="eyebrow">Meta &middot; Applied AI research</p><img class="client-logo logo-meta" src="/assets/logos/meta.png" alt="Meta logo"></div>
<div class="prose">
<h2>Understanding how people adopt and interact with AI</h2>
<p>At Meta, my research focused on voice-enabled experiences, assistant interactions and the factors influencing adoption across emerging computing platforms.</p>
<p>My work extended beyond evaluating individual interactions. It involved understanding how people incorporate AI capabilities into their workflows, how system behavior influences trust and how the availability and reliability of capabilities affect adoption.</p>
<p>Working across research, product, design, engineering and data science, I helped connect qualitative findings with quantitative evidence to inform research priorities, product decisions and implementation readiness.</p>
</div>
<div class="grid two meta-grid">
<div class="card">{icon("board")}<h3>Behavioral Measurement &amp; Observability</h3><p>Collaborating with data science to establish greater visibility into user behavior, engagement patterns and interaction sequences, connecting observed behavior with qualitative research findings.</p></div>
<div class="card">{icon("cog")}<h3>Workflow Effectiveness &amp; Adoption</h3><p>Investigating how the availability, completeness and reliability of voice capabilities influenced people&rsquo;s ability and willingness to complete tasks using AI-enabled interactions.</p></div>
<div class="card">{icon("shield")}<h3>Trust &amp; Human Control</h3><p>Examining how uncertainty, system responsiveness, privacy and the ability to intervene influenced people&rsquo;s confidence in AI-enabled experiences.</p></div>
<div class="card">{icon("roadmap")}<h3>Research Strategy &amp; Product Readiness</h3><p>Developing research roadmaps, aligning research priorities with product needs and helping teams establish the evidence necessary to inform product development and release decisions.</p></div>
</div>
<div class="prose meta-close">
<p>This experience continues to inform my approach to AI implementation, particularly the relationship between technical performance, human behavior, operational effectiveness and adoption.</p>
<div class="actions"><a class="btn" href="/work/ai-voice-privacy-research/">Explore the Meta case study</a></div>
</div>
</div></section>

<section style="padding-bottom:16px"><div class="wrap">
<div class="prose">
<h2>Applying experience to the challenges of AI implementation</h2>
<p>My current work brings together research, business process improvement and technology implementation to address the practical challenges of adopting and operating AI.</p>
<p>I&rsquo;m particularly interested in how organizations can design effective AI-enabled workflows, establish evidence of their performance and manage the risks associated with their use.</p>
<p>This includes developing practical methodologies, building applications and exploring how established implementation disciplines can be adapted to the characteristics of AI systems.</p>
</div>
<div class="grid two now-grid">
<div class="card">{icon("flow")}<h3>AI Implementation &amp; Workflow Design</h3><p>Designing AI-enabled processes that account for business objectives, human needs, system capabilities and operational requirements.</p></div>
<div class="card">{icon("board")}<h3>Assessment &amp; Evaluation</h3><p>Developing structured approaches to evaluating AI solutions, identifying gaps, establishing acceptance criteria and assessing implementation readiness.</p></div>
<div class="card">{icon("cog")}<h3>Applied AI &amp; Automation</h3><p>Building applications and integrating AI capabilities to explore practical solutions to business, research and productivity challenges.</p></div>
<div class="card">{icon("shield")}<h3>Risk Management &amp; AI Governance</h3><p>Integrating risk assessment, accountability, operational controls and continuous evaluation into the design and operation of AI systems.</p></div>
</div>
<div class="prose now-close">
<p>The objective is not simply to implement AI, but to understand where it creates value, establish whether it performs as intended and develop the practices necessary to sustain that value over time.</p>
<div class="actions"><a class="btn" href="/approach/">Explore my approach</a><a class="btn ghost" href="/lab/">Explore the Lab</a></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Education &amp; Professional Qualifications</h2>
<p class="lede">My education and professional qualifications reflect the disciplines that shape my approach to research, process improvement, technology delivery and responsible AI implementation.</p>
<div class="grid two qual-grid">
<div class="card">{icon("person")}<h3>Research &amp; Human-Centered Design</h3>
<ul class="qual-list"><li><strong>Master of Human-Computer Interaction &amp; Design</strong><span>University of California, Irvine</span></li></ul>
<p>Human-centered research, interaction design, behavioral analysis and evaluation.</p></div>
<div class="card">{icon("cog")}<h3>Business Process Improvement</h3>
<ul class="qual-list"><li><strong>Six Sigma Black Belt</strong><span>Qualtec</span></li></ul>
<p>Structured problem-solving, process measurement, analysis and performance improvement.</p></div>
<div class="card">{icon("layers")}<h3>Product &amp; Technology Delivery</h3>
<ul class="qual-list"><li><strong>Certified ScrumMaster (CSM)</strong><span>Scrum Alliance certification</span></li><li><strong>Certified Scrum Product Owner (CSPO)</strong><span>Mountain Goat Software</span></li></ul>
<p>Product development, prioritization, iterative delivery and cross-functional collaboration.</p></div>
<div class="card">{icon("shield")}<h3>AI Governance, Risk &amp; Privacy</h3>
<ul class="qual-list"><li><strong>Artificial Intelligence Governance Professional (AIGP)</strong><span>IAPP certification</span></li><li><strong>Certified Information Privacy Manager (CIPM)</strong><span>IAPP certification</span></li><li><strong>ISO/IEC 42001 Lead Implementer</strong><span>BSI training course certificate</span></li></ul>
<p>AI governance, privacy management, organizational accountability and AI management systems.</p></div>
</div>
<p class="qual-also">Also: B.A., Organizational Leadership, Chapman University, Orange, CA</p>
</div></section>

<section style="padding-top:56px"><div class="wrap"><div class="prose">
<h2>Experience</h2>
<ul>
<li><strong>Flowhaus.ai</strong>, Principal Consultant, AI Enablement and Governance (2023&ndash;present)</li>
<li><strong>Meta / Reality Labs</strong>, Senior UX Researcher, AI / Voice (2021&ndash;2023)</li>
<li><strong>Union Bank</strong>, Senior Consultant, Document Governance (2017&ndash;2018)</li>
<li><strong>Alliance Healthcare Services</strong>, Technical Product Owner (2015&ndash;2017)</li>
<li><strong>Plaza Home Mortgage</strong>, Program Manager / LOS Product Owner (2012&ndash;2015)</li>
<li><strong>B. Braun Medical</strong>, Senior Consultant, Safety Compliance (2011&ndash;2012)</li>
<li><strong>Wells Fargo / Wachovia</strong>, Senior Consultant / Product Owner (2010&ndash;2011)</li>
<li><strong>Independent consultant</strong>, small business management consulting (2008&ndash;2021)</li>
<li>Earlier: New Century Mortgage, H&amp;R Block and Lender Processing Services</li>
</ul>

<h2>Technical fluency</h2>
<p>My technical background spans software development, data analysis, systems integration and product delivery, built through close collaboration with engineering, data science, design and other stakeholders.</p>
<p>Today I bring that experience to an AI-assisted development practice, using tools such as Codex and Claude Code to accelerate development, test ideas and improve solutions iteratively.</p>
<p>I have worked with Python, SQL, JavaScript and HTML/CSS, and with automation and low-code tools including n8n, Zapier and Microsoft Power Platform.</p>

<div class="actions"><a class="btn" href="{CALENDLY}">Book a discovery call</a><a class="btn ghost" href="{LINKEDIN}">LinkedIn</a></div>
</div></div></section>"""
page("/about/", "About | John Molendyk", "AI enablement and governance consultant, founder of Flowhaus.ai, with 20+ years delivering process and technology in regulated industries.", about, "/about/")

# ---------------------------------------------------------------- contact
contact = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Contact</p>
<h1>Let's talk about your project</h1>
<p class="lede">The quickest path is a 30-minute discovery call. Or send a note below and I will reply. I work remotely and on-site in or near Orange County, California.</p>
<div class="actions"><a class="btn" href="{CALENDLY}">Book a discovery call</a><a class="btn ghost" href="{LINKEDIN}">Connect on LinkedIn</a></div>
</div></section>
<section style="padding-top:24px"><div class="wrap">
<form action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{FORM_KEY}">
<input type="hidden" name="subject" value="Message from johnmolendyk.com">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input type="text" name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Message<textarea name="message" required></textarea></label>
<button class="btn" type="submit">Send message</button>
</form>
<p class="note" style="margin-top:24px">Looking for organization-level AI governance? Start at <a href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai</a>.</p>
</div></section>"""
page("/contact/", "Contact | John Molendyk", "Book a discovery call or send a message.", contact, "/contact/")


# ---------------------------------------------------------------- lab


def lab_tags(tags):
    return '<div class="tags">' + "".join("<span>%s</span>" % t for t in tags) + "</div>"


lab_cards = "".join(
    f"""<a class="card work-card" href="/lab/{e['slug']}/">
{thumb_html(e)}
<h3>{e['name']}</h3>
<p class="muted">{e['summary']}</p>
{lab_tags(e['tags'])}
<span class="more">Details &rarr;</span>
</a>"""
    for e in LAB
)
page("/lab/", "Lab | John Molendyk", "Apps built with AI and governed by design: working examples of building AI responsibly.",
     f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Lab</p>
<h1>Things I build and make</h1>
<p class="lede">Current projects built with modern AI tools: support tools, governance tools and personal projects.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap"><div class="grid two">{lab_cards}</div>
<div class="prose" style="margin-top:48px"><h2>Technical fluency</h2>
<p>My technical background spans software development, data analysis, systems integration and product delivery, built through close collaboration with engineering, data science, design and other stakeholders.</p>
<p>Today I bring that experience to an AI-assisted development practice, using tools such as Codex and Claude Code to accelerate development, test ideas and improve solutions iteratively.</p>
<p>I have worked with Python, SQL, JavaScript and HTML/CSS, and with automation and low-code tools including n8n, Zapier and Microsoft Power Platform.</p></div>
<p class="note" style="margin-top:28px">For organization-level engagements and resources, see <a href="{FLOWHAUS}" target="_blank" rel="noopener">Flowhaus.ai</a>.</p></div></section>""",
     "/lab/")

for e in LAB:
    if e.get("body"):
        lab_stat = '<p class="lab-stat">%s</p>' % e["stat"] if e.get("stat") else ""
        li = e.get("lead_img")
        ls = e.get("lead_svg")
        lead_html = ('<section style="padding-top:8px"><div class="wrap">\n<figure class="shot lead" style="%s"><img src="/assets/lab/%s.jpg" alt="%s"><figcaption>%s</figcaption></figure>\n</div></section>' % (("max-width:%dpx" % li[3]) if len(li) > 3 else "", li[0], li[1], li[2])) if li else ""
        if ls:
            lead_html = '<section style="padding-top:8px"><div class="wrap">\n<figure class="shot lead"><img src="/assets/lab/%s.svg" alt="%s"><figcaption>%s</figcaption></figure>\n</div></section>' % ls
        page("/lab/%s/" % e["slug"], "%s | Lab | John Molendyk" % e["name"], e["lede"],
             f"""<section class="case-head"><div class="wrap">
<p class="eyebrow">Lab</p>
<h1>{e.get('fullname', e['name'])}</h1>
<p class="lede">{e['lede']}</p>
{lab_tags(e['tags'])}
{lab_stat}
</div></section>
{lead_html}
<section style="padding-top:24px"><div class="wrap"><div class="prose">
{e['body']}
<h2>Links</h2><p>{e['links']}</p>
<div class="case-nav"><a href="/lab/">&larr; Lab</a><a href="/contact/">Questions? Get in touch &rarr;</a></div>
</div></div></section>""", "/lab/")
        continue
    shots = "".join('<div class="shot-placeholder">Screenshot placeholder %d</div>' % i for i in (1, 2))
    page("/lab/%s/" % e["slug"], "%s | Lab | John Molendyk" % e["name"], e["summary"],
         f"""<section class="case-head"><div class="wrap">
<p class="eyebrow">Lab</p>
<h1>{e['name']}</h1>
<p class="lede">{e['summary']}</p>
{lab_tags(e['tags'])}
</div></section>
<section style="padding-top:24px"><div class="wrap"><div class="prose">
<h2>What it is</h2><p>{e['what']}</p>
<h2>Why I built it</h2><p>{e['why']}</p>
<div class="grid two" style="margin:28px 0">{shots}</div>
<h2>How it was built</h2><p>{e['how']}</p>
<h2>Links</h2><p>{e['links']}</p>
<div class="case-nav"><a href="/lab/">&larr; Lab</a><a href="/contact/">Questions? Get in touch &rarr;</a></div>
</div></div></section>""",
         "/lab/")

# ---------------------------------------------------------------- 404 and redirects of old Webflow URLs
page("/404.html", "Page not found | John Molendyk", "Page not found.",
     '<section class="hero"><div class="wrap"><h1>Page not found</h1><p class="lede">That page has moved or does not exist.</p><div class="actions"><a class="btn" href="/">Home</a><a class="btn ghost" href="/work/">Work</a></div></div></section>')

REDIRECTS = {
    "/qualtrics-api/": "/work/healthcare-feedback-platform/",
    "/offline-authorization/": "/work/wealth-migration-continuity/",
    "/doc-respository/": "/work/mortgage-document-governance/",
    "/meta-quest-ai/": "/work/ai-voice-privacy-research/",
    "/about-me/": "/about/",
}
for old, new in REDIRECTS.items():
    write(old, f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting&hellip;</title>
<link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}"><meta name="robots" content="noindex">
</head><body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>
""")

# ---------------------------------------------------------------- site files
urls = ["/", "/work/", "/approach/", "/about/", "/contact/"] + ["/work/%s/" % c["slug"] for c in CASES]
if SHOW_LAB:
    urls += ["/lab/"] + ["/lab/%s/" % e["slug"] for e in LAB]
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join("<url><loc>%s%s</loc></url>\n" % (SITE, u) for u in urls) + "</urlset>\n")
write("/robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
write("/CNAME", "johnmolendyk.com\n")
write("/.nojekyll", "")
print("built", len(urls) + len(REDIRECTS) + 1, "pages into", OUT)
