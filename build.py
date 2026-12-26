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
        "short": "Transforming Mortgage Document Management",
        "cat": "Process Re-engineering &amp; Information Management",
        "title": "Transforming Mortgage Document Management",
        "sub": "Business process re-engineering, information management and integrated operational controls.",
        "desc": "Redesigning how mortgage documents were identified, validated, maintained and accessed through a controlled information management workflow.",
        "meta_title": "Workflow Design &amp; Mortgage Document Management | Union Bank Case Study | John Molendyk",
        "labels": ["Workflow Design", "Business Process Improvement", "Information Management", "Operational Controls"],
        "client": "Union Bank, mortgage banking",
        "years": "2017–2018",
        "role": "Senior Consultant, Document Governance",
        "card_stat": "Under 5 months",
        "card_stat_note": "Delivered against an original 18-month IT estimate.",
        "stats": [
            ("<5 months", "against an 18-month IT estimate"),
            ("5,000+", "records reviewed"),
            ("100%", "of in-scope documents validated and versioned"),
            ("~90%", "reduction in the document inventory"),
        ],
        "sections": [
            ("Project Overview",
             "<p>Mortgage document management involved information distributed across multiple locations, inconsistent document versioning and substantial reliance on individual employee knowledge.</p>"
             "<p>I led the assessment, design and implementation of a controlled document management solution that established greater visibility, consistency and accountability across the mortgage documentation lifecycle. It ran alongside a loan origination system (LOS) document compliance API implementation.</p>"),
            ("Business Challenge",
             "<p>Audit findings highlighted an opportunity to bring more consistency to how mortgage documents were managed. Documents were stored across inboxes, personal drives and shared locations, which made it harder to confirm which version was current for a given state and loan type, and finding the right one often relied on experienced staff.</p>"
             "<p>The project was framed as improving the complete process through which mortgage documentation was identified, validated, maintained and accessed, not just tidying a repository.</p>"),
            ("My Role &amp; Responsibilities",
             "<p>I investigated the findings, led the cross-functional work with Operations, Legal and Compliance, and owned research, design and project delivery. I built the solution to enterprise IT standards and handed administration and development capability to internal teams so the bank could own it afterward.</p>"),
            ("Research &amp; Assessment",
             "<ul><li><strong>Assessed the document population.</strong> Reviewed 5,000+ records to find the real set of controlled documents.</li>"
             "<li><strong>Identified operational and compliance requirements</strong> and analyzed how documents were used and where they applied, by state, loan type and role.</li>"
             "<li><strong>Validated findings with the teams involved.</strong> Each finding was confirmed with compliance, operations and administration.</li>"
             "<li><strong>Looked for duplication and complexity</strong> that could be removed from the inventory.</li></ul>"),
            ("Solution Design &amp; Implementation",
             "<ul><li><strong>Information architecture and classification.</strong> Metadata for loan type, state applicability and version.</li>"
             "<li><strong>Workflow, responsibility and lifecycle design.</strong> A standard versioning schema with archiving, so only current documents stay active.</li>"
             "<li><strong>Role-based access</strong> by job and operational need, with filtering by state, loan type and compliance role.</li>"
             "<li><strong>Applicability business rules.</strong> Basic mortgage scenarios determined which documents are required for a given state, loan amount and other factors, which supported internal and third-party audits.</li>"
             "<li><strong>No-code implementation.</strong> Delivered the repository in SharePoint and InfoPath, an IT-approved approach.</li>"
             "<li><strong>Usability evaluation and handover.</strong> Ongoing ownership transitioned to internal teams.</li></ul>"
             '<div class="callout amber"><h3>Where design mattered</h3><p>Stakeholder and site maps, wireframes and usability testing are why people followed the controls. A governance model that is hard to use gets worked around; this one was designed around how Operations and Compliance actually search for documents.</p></div>'),
            ("Outcomes &amp; Impact",
             "<p>Every in-scope document was validated and versioned, so only current documents entered loan processing. The inventory shrank by approximately 90%, retrieval got faster, and audit conversations got easier because the answer to “which version is authoritative?” was now a lookup instead of a debate. The solution was delivered in under five months against an original 18-month IT estimate, and administration moved to internal teams, which kept the controls alive after the project ended.</p>"),
            ("Professional Perspective",
             "<p>Operational controls are most effective when they are supported by the way people perform their work.</p>"
             "<p>By integrating document management requirements, access controls and versioning into a usable workflow, the project established a more dependable approach to managing mortgage documentation.</p>"
             "<p>This experience informs my current perspective on integrating governance and accountability into workflow architecture rather than treating them as separate administrative activities.</p>"),
        ],
    },
    {
        "slug": "wealth-migration-continuity",
        "logo": ("wells-fargo", "Wells Fargo"),
        "short": "Designing for Operational Continuity",
        "cat": "Workflow Architecture &amp; Implementation",
        "title": "Designing for Operational Continuity",
        "sub": "Workflow architecture, systems implementation and operational risk management during a complex banking systems migration.",
        "desc": "Designing and implementing a transactional continuity solution that maintained access to critical account information during complex banking systems migrations.",
        "meta_title": "Workflow Architecture &amp; Operational Continuity | Wells Fargo Case Study | John Molendyk",
        "labels": ["Workflow Architecture", "Systems Integration", "Operational Readiness", "Risk Management"],
        "client": "Wells Fargo / Wachovia, wealth management",
        "years": "2010–2011",
        "role": "Senior Consultant / Product Owner",
        "card_stat": "Zero",
        "card_stat_note": "Financial losses across three data migration weekends.",
        "stats": [
            ("0", "financial losses"),
            ("3", "migration weekends"),
            ("100%", "of accounts balanced after each weekend"),
            ("9.5", "satisfaction rating from personal bankers"),
        ],
        "sections": [
            ("Project Overview",
             "<p>A major banking systems migration created a temporary interruption to the systems supporting account transactions. Wealth management operations required an alternative solution that would maintain access to account balance information, support transaction processing and preserve essential operational controls.</p>"
             "<p>I led the design and implementation of a transactional continuity solution that addressed these requirements across business and technical teams.</p>"),
            ("Business Challenge",
             "<p>During the data migration, the systems that manage transactions against account balances were offline and most customers lost access. Wealth-management clients were an exception: they expect to transact at any time, one bad experience could put millions in deposits at risk, and the outage was public, so fraud and IT-security teams were watching for active threats.</p>"
             "<p>The challenge was to design a temporary operating workflow that could function effectively while essential systems were unavailable.</p>"),
            ("My Role &amp; Responsibilities",
             "<p>I designed and led implementation of the transactional continuity solution and drove migration readiness, operational controls and execution across Wealth Management, Risk, Fraud, Compliance, IT, Data Administration and Operations, including controlled decommissioning after the conversion succeeded.</p>"),
            ("Research &amp; Assessment",
             "<ul><li><strong>Set goals up front:</strong> accurate real-time balances to prevent overdrafts, minimal disruption for personal bankers, fraud prevention, and compliance with privacy, security and regulatory standards.</li>"
             "<li><strong>Interviews and surveys with personal bankers,</strong> who represented client needs, plus a journey map of migration pain points.</li>"
             "<li><strong>Analysis of existing transaction processes:</strong> current-state flows of compliance steps and business rules for wires, withdrawals and deposits.</li>"
             "<li><strong>Analysis of past transactions and escalations</strong> to understand operational dependencies and where things had gone wrong before.</li></ul>"),
            ("Solution Design &amp; Implementation",
             "<p>I led design and development of an internal application that put a controlled, future-state workflow in place while core systems were offline:</p>"
             "<ul><li>Withdrawals and deposits against live balances, built on the balance and transaction information bankers needed.</li>"
             "<li>Impacted-account lookup, and transaction review with the ability to pause updates.</li>"
             "<li>Business rules and operational controls carried over from the current-state flows, including fraud and compliance steps.</li>"
             "<li>Coordination across business, technology and risk teams, with migration readiness driven through to each weekend.</li>"
             "<li>Execution across three migration weekends, followed by controlled decommissioning.</li></ul>"
             '<div class="callout amber"><h3>Where design mattered</h3><p>The application was designed from current-state flows and tested with the bankers who would use it under weekend pressure. In a high-risk event, a tool that people can use correctly the first time is itself a control.</p></div>'),
            ("Outcomes &amp; Impact",
             "<p>The three weekends delivered zero financial losses and no customer-reported disruption. Accounts were balanced with wire transactions at the end of every weekend, and surveys and interviews after the first weekend found the application worked well, with no findings that required changes. Personal bankers rated the experience 9.5.</p>"),
            ("Professional Perspective",
             "<p>Operational readiness requires more than confirming that an application performs its intended technical function.</p>"
             "<p>The surrounding workflow must account for information availability, user responsibilities, operational dependencies, business rules and the consequences of failure.</p>"
             "<p>This project demonstrates the importance of designing and validating the complete operating environment, a principle that also informs my approach to AI-enabled workflows.</p>"),
        ],
    },
    {
        "slug": "healthcare-feedback-platform",
        "logo": ("alliance-healthcare", "Alliance Healthcare Services"),
        "short": "Transforming Customer Feedback Workflows",
        "cat": "Digital Transformation &amp; Process Improvement",
        "title": "Transforming Customer Feedback Workflows",
        "sub": "Business process re-engineering, digital transformation and scalable technology implementation.",
        "desc": "Re-engineering a paper-based customer feedback process into a scalable digital platform that improved information availability, operational responsiveness and process efficiency.",
        "meta_title": "Process Re-engineering &amp; Digital Transformation | Healthcare Case Study | John Molendyk",
        "labels": ["Process Re-engineering", "Digital Transformation", "Product Delivery", "Systems Integration"],
        "client": "Alliance Healthcare Services",
        "years": "2015–2017",
        "role": "Technical Product Owner / Lead Product Designer",
        "card_stat": "64%",
        "card_stat_note": "Reduction in time required to document and manage customer requests.",
        "stats": [
            ("1,000+", "provider sites with branded digital surveys"),
            ("64%", "less time to document and manage each request"),
            ("100%", "of contact requests routed to operations within 24 hours"),
            ("86%", "of requests answered within 48 hours"),
        ],
        "sections": [
            ("Project Overview",
             "<p>An existing paper-based customer feedback process created delays in information availability, required substantial manual effort and made it difficult to consistently address customer requests.</p>"
             "<p>I led the transformation of this process into a digital platform integrating survey technology, customer information and operational workflows.</p>"),
            ("Business Challenge",
             "<p>A 53-question paper survey was mailed to participants after their appointment and arrived up to two weeks after service. Research found that over 70% of contact requests went unaddressed, lost to illegibility or timing. Teams tracked requests across email, spreadsheets and phone calls, staff spent up to 18 minutes logging a single request across several systems, and there was no scalable way to manage branding or devices for 1,000+ sites. The inconsistency also created compliance risk.</p>"
             "<p>The challenge extended beyond digitizing a survey. The broader opportunity was improving how customer information was collected, distributed, acted upon and managed across the organization.</p>"),
            ("My Role &amp; Responsibilities",
             "<p>As interim Product Owner across 15+ applications, I led the digital transformation, working with engineering, sales and operations through a phased approach.</p>"),
            ("Research &amp; Assessment",
             "<ul><li><strong>Mapped the full feedback lifecycle before building.</strong> A sitemap of the survey lifecycle defined roles, data sources and system responsibilities.</li>"
             "<li><strong>Listened to different participants.</strong> Interviews and shadowing across sales, customer experience and regional operations.</li>"
             "<li><strong>Identified sources of manual effort and delay,</strong> from the mailing lag to the time spent logging a single request.</li>"
             "<li><strong>Understood existing system dependencies</strong> and the requirements for a scalable operating model across 1,000+ sites.</li></ul>"),
            ("Solution Design &amp; Implementation",
             "<ul><li><strong>Digitized the survey end to end.</strong> Built the platform with an API integration to Qualtrics and Salesforce data for near real-time access to customer feedback, with hardware and training delivered to client sites and technical administration of the Qualtrics survey platform.</li>"
             "<li><strong>Re-engineered request management and routing.</strong> Contact requests that minimize free text, routed to operations, with device replacement tickets and history and API-driven enrollment of clients and sites with branding and metadata.</li>"
             "<li><strong>Piloted first.</strong> A desktop pilot for program and operations admins proved the enrollment and request flows before the tablet and phone version for field teams.</li>"
             "<li><strong>Deployed across provider locations</strong> and moved multiple teams off disconnected spreadsheets and email.</li></ul>"),
            ("Outcomes &amp; Impact",
             "<p>Time to document and manage a request dropped 64%, saving 13 minutes each, and every contact request now reached operations within 24 hours of service, with 86% of requests answered within 48 hours. More than 1,000 provider sites got self-service branded surveys, and survey data was shared across CX, operations, sales and compliance.</p>"),
            ("Professional Perspective",
             "<p>Digital transformation creates the greatest opportunity for improvement when it addresses the underlying process rather than simply replacing an existing interface or activity.</p>"
             "<p>This project demonstrates how research, workflow design, systems integration and phased implementation can improve the effectiveness of an operational process.</p>"
             "<p>The same principle applies to AI transformation: understanding and redesigning the work is often as important as selecting the technology.</p>"),
        ],
        "quotes": {
            "Business Challenge": ("John\u2019s influence, creativity and resourcefulness regularly made the difference.", "Senior Manager, Project Development (ex-United Health Group)"),
            "Outcomes &amp; Impact": ("John has a great attention to detail and a unique ability to make complex topics easy to understand.", "Senior Manager, Project Development (ex-United Health Group)"),
        },
    },
    {
        "slug": "ai-voice-privacy-research",
        "logo": ("meta", "Meta"),
        "short": "Understanding AI Adoption &amp; Human-AI Interaction",
        "cat": "AI Research &amp; Adoption",
        "title": "Understanding AI Adoption &amp; Human-AI Interaction",
        "sub": "Research informing the design, implementation and adoption of AI-enabled voice experiences.",
        "desc": "Investigating how system performance, workflow completeness, privacy and human behavior influence the adoption of AI-enabled voice capabilities.",
        "meta_title": "AI Adoption &amp; Human-AI Interaction | Meta Case Study | John Molendyk",
        "labels": ["AI Research", "Human-AI Interaction", "Behavioral Observability", "Technology Adoption"],
        "client": "Meta / Reality Labs",
        "years": "2021–2023",
        "role": "Senior UX Researcher, AI / Voice",
        "card_stat": "12 of 21",
        "card_stat_note": "High-priority initiatives informed by research during the second half of 2022.",
        "stats": [
            ("12 of 21", "high-priority initiatives informed by research, H2 2022"),
            ("~30%", "estimated increase in new voice usage (internal testing, not a production measurement)"),
        ],
        "sections": [
            ("Project Overview",
             "<p>The adoption of voice-enabled communication in virtual reality depended on more than the availability of speech recognition and AI capabilities. It also depended on how effectively those capabilities supported user activities, how people understood the technology and whether they could incorporate it into their existing interactions.</p>"
             "<p>As a senior researcher, I investigated these relationships and helped inform product direction, feature implementation and adoption strategies.</p>"),
            ("Business Challenge",
             "<p>Voice messaging in VR for Facebook Messenger depended on speech-to-text and AI features. As part of the foundational research team, we focused on open questions around adoption and retention of voice users. The work improved the overall user experience by focusing on feature implementation and appropriate privacy messaging in disclaimer notices.</p>"
             "<p>Understanding adoption required investigating both the capabilities of the technology and how those capabilities supported complete user activities.</p>"),
            ("My Role &amp; Responsibilities",
             "<p>As a Senior UX Researcher, I worked across product managers, designers, engineers, data scientists, and the Privacy, Legal and Compliance teams, covering voice, speech-to-text, AI, AR/VR and smart communication experiences. My responsibilities included:</p>"
             "<ul><li>Developing and prioritizing research roadmaps, with a biannual research strategy.</li>"
             "<li>Identifying research needs based on product objectives and team readiness.</li>"
             "<li>Designing and executing research studies.</li>"
             "<li>Synthesizing and communicating findings.</li>"
             "<li>Collaborating with data science to strengthen behavioral measurement.</li>"
             "<li>Translating findings into product and implementation decisions.</li>"
             "<li>Coordinating governance for studies involving AI, voice and sensitive user data.</li></ul>"),
            ("Research &amp; Assessment",
             "<h3>Understanding adoption</h3><p>Investigating why people adopted or discontinued voice-enabled interactions, including the features and capabilities they expected to be available.</p>"
             "<h3>Behavioral observability</h3><p>Connecting qualitative research with behavioral data to better understand engagement, interaction patterns and the progression of user activities. Pairing the two established behavior-based benchmarks.</p>"
             "<h3>Workflow completeness</h3><p>Examining how the availability of complementary voice capabilities and changes in interaction modality influenced the effectiveness of user activities.</p>"
             "<h3>Privacy and trust</h3><p>Investigating how privacy disclosures and communication about system behavior influenced understanding, confidence and adoption. Redesigned speech-to-text disclosures were tested with real users.</p>"),
            ("Solution Design &amp; Implementation",
             "<p>My primary contribution was research that informed implementation decisions. Product, design and engineering teams owned feature design and delivery, and the research gave them evidence to work from.</p>"
             "<ul><li><strong>Feature and disclosure design.</strong> Findings informed redesigned speech-to-text disclosures that preserved regulatory intent while increasing user trust and first-time voice adoption.</li>"
             "<li><strong>Roadmaps and KPIs.</strong> Findings were connected to quarterly KPIs, roadmap priorities and longer-term strategy, with direction for stakeholders on privacy and legal concerns.</li>"
             "<li><strong>Subsequent research.</strong> Studies were contributed to research libraries and became a reference for later voice-based design in AR and wearables.</li></ul>"),
            ("Outcomes &amp; Impact",
             "<p><strong>Research influence.</strong> Research informed 12 of 21 high-priority initiatives for the second half of 2022. The disclosure work showed that disclaimer language mattered more than originally thought and could be a driver of adoption.</p>"
             "<p><strong>Internal-testing estimate.</strong> A single UI finding the team had not previously identified was associated with an estimated 30% increase in new voice usage in internal testing. This is an estimate from internal testing, not a measured production outcome.</p>"
             "<p><strong>Reuse.</strong> The studies became foundational for multiple voice-based design implementations.</p>"),
            ("Professional Perspective",
             "<p>AI adoption depends on more than the performance of an individual technical capability.</p>"
             "<p>People need systems that support the activities they are trying to complete. Understanding how AI capabilities interact with one another, how people move between interaction methods and where friction occurs can provide valuable direction for implementation.</p>"
             "<p>This experience informs my approach to designing human-AI workflows and evaluating technology within the context of its intended use.</p>"),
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


def work_card(c):
    lg, lg_alt = c["logo"]
    pills = '<div class="tags">' + "".join("<span>%s</span>" % t for t in c["labels"]) + "</div>"
    return f"""<a class="card work-card home-card" href="/work/{c['slug']}/">
<div class="card-logo"><img class="logo-{lg}" src="/assets/logos/{lg}.png" alt="{lg_alt} logo"></div>
<span class="tag">{c['cat']}</span>
<h3>{c['title']}</h3>
<p class="muted">{c['desc']}</p>
<div class="stat">{c['card_stat']}<small>{c['card_stat_note']}</small></div>
{pills}
<span class="more">Read the Case Study &rarr;</span>
</a>"""


HOME_CARD = {
    "ai-voice-privacy-research": dict(
        cat="AI Research &amp; Adoption", title="Understanding AI Adoption &amp; Human-AI Interaction",
        desc="Investigating how workflow completeness, system performance and trust influence AI adoption.",
        stat=None, note=None),
    "wealth-migration-continuity": dict(
        cat="Technology Implementation", title="Offline Account Balances",
        desc="Maintaining access to critical account information during complex data migrations.",
        stat="Zero", note="Financial losses across three migration weekends."),
    "healthcare-feedback-platform": dict(
        cat="Process Improvement", title="Digitizing Customer Feedback",
        desc="Improving the collection and availability of customer feedback.",
        stat="1,000+", note="Provider sites digitized."),
    "mortgage-document-governance": dict(
        cat="Process Transformation", title="Mortgage Document Management",
        desc="Redesigning document management processes and implementing a technology solution.",
        stat="Under 5 months", note="Against an original 18-month IT estimate."),
}


def home_card(c):
    h = HOME_CARD[c["slug"]]
    lg, lg_alt = c["logo"]
    stat = '<div class="stat">%s<small>%s</small></div>' % (h["stat"], h["note"]) if h["stat"] else ""
    return f"""<a class="card work-card home-card" href="/work/{c['slug']}/">
<div class="card-logo"><img class="logo-{lg}" src="/assets/logos/{lg}.png" alt="{lg_alt} logo"></div>
<span class="tag">{h['cat']}</span>
<h3>{h['title']}</h3>
<p class="muted">{h['desc']}</p>
{stat}
<span class="more">Read the case &rarr;</span>
</a>"""


for c in CASES:
    stats = "".join('<div class="stat-box"><b>%s</b><span>%s</span></div>' % s for s in c["stats"])
    def quote(q):
        return '<blockquote class="quote"><p>\u201c%s\u201d</p><footer>%s</footer></blockquote>' % q
    qs = c.get("quotes", {})
    secs = ""
    for idx, sec in enumerate(c["sections"]):
        if sec[0] in qs:
            secs += quote(qs[sec[0]])
        secs += "<h2>%s</h2>%s" % sec
    nav_prev = '<a href="/work/%s/">&larr; %s</a>' % (c["prev"]["slug"], c["prev"]["short"]) if c["prev"] else '<a href="/work/">&larr; All work</a>'
    nav_next = '<a href="/work/%s/">%s &rarr;</a>' % (c["next"]["slug"], c["next"]["short"]) if c["next"] else '<a href="/work/">All work &rarr;</a>'
    lg, lg_alt = c["logo"]
    logo = '<img class="client-logo logo-%s" src="/assets/logos/%s.png" alt="%s logo">' % (lg, lg, lg_alt)
    body = f"""<section class="case-head"><div class="wrap">
<div class="case-top"><p class="eyebrow">Case study</p>{logo}</div>
<h1>{c['title']}</h1>
<p class="lede">{c['sub']}</p>
<div class="tags">{"".join("<span>%s</span>" % t for t in c["labels"])}</div>
<div class="meta-row"><span><strong>Client</strong> {c['client']}</span><span><strong>When</strong> {c['years']}</span><span><strong>Role</strong> {c['role']}</span></div>
<div class="stats">{stats}</div>
</div></section>
<section style="padding-top:24px"><div class="wrap"><div class="prose">
{secs}
<div class="case-nav">{nav_prev}{nav_next}</div>
</div></div></section>"""
    page(
        "/work/%s/" % c["slug"],
        c["meta_title"],
        c["desc"],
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


# Email Automation stays built at its own URL but is unlisted: not on the Lab page, the home preview or the sitemap.
LAB_UNLISTED = {"email-automation"}
LAB_COPY = {
    "ai-register": dict(cat="AI Governance &amp; Workflow Management", title="AI Agent Register", cta="Explore the Agent Register",
        desc="A practical tool for documenting AI agents, establishing ownership and maintaining visibility into their purpose, capabilities and operational controls."),
    "insights": dict(cat="Information Management &amp; AI", title="Insight", cta="Explore Insight",
        desc="An application for organizing information, exploring emerging topics and developing ideas from curated content."),
    "personal-kanban": dict(cat="Productivity &amp; Application Design", title="Personal Kanban", cta="Explore Personal Kanban",
        desc="A personal task management application designed to organize priorities and support daily planning across different areas of life."),
}
LAB_BY_SLUG = {e["slug"]: e for e in LAB}
LAB_FEATURED = ["ai-register"]
LAB_MORE = ["insights", "personal-kanban"]
HOME_LAB = {
    "ai-register": ("Agent Register", "An application for documenting AI systems and agents, establishing ownership and supporting lifecycle management."),
    "insights": ("Insight", "Research and knowledge management."),
    "personal-kanban": ("Personal Kanban", "Personal workflow design and task management."),
}
lab_home = f"""<a class="lab-feature lab-feature-home" href="/lab/ai-register/">
<span class="lab-feature-media"><img src="/assets/lab/ai-register-overview.jpg" alt="Agent Register governance view showing agents organized by department" width="1280" height="720" loading="lazy"></span>
<span class="lab-feature-body"><h3>{HOME_LAB['ai-register'][0]}</h3><p>{HOME_LAB['ai-register'][1]}</p></span>
</a>
<div class="grid two lab-home-more">""" + "".join(
    f"""<a class="lab-mini" href="/lab/{k}/">
{thumb_html(LAB_BY_SLUG[k])}
<h3>{HOME_LAB[k][0]}</h3>
<p class="muted">{HOME_LAB[k][1]}</p>
</a>""" for k in ("insights", "personal-kanban")) + "</div>"

# ---------------------------------------------------------------- home
# Insights: add entries here as articles are published. Nothing renders until then.
INSIGHT_ARTICLES = []   # e.g. [("Title", "/insights/slug/", "One-line summary")]
INSIGHTS_URL = None     # set to the Insights index URL once it exists; the CTA appears only then
insight_articles = ""
if INSIGHT_ARTICLES:
    insight_articles = '<ul class="insight-list">' + "".join(
        '<li><a href="%s">%s</a><span>%s</span></li>' % (u, t, d) for t, u, d in INSIGHT_ARTICLES) + "</ul>"
insight_cta = '<div class="actions" style="margin-top:28px"><a class="btn" href="%s">Explore Insights</a></div>' % INSIGHTS_URL if INSIGHTS_URL else ""


# ---------------------------------------------------------------- capability matrix (home)
CM_STAGES = ["Discover", "Design", "Implement", "Improve"]
CM_LEVELS = {"p": ("primary", "Primary contribution", 3),
             "s": ("supporting", "Supporting contribution", 2),
             "c": ("context", "Context-dependent contribution", 1)}
# (discipline, emphasis per stage, [(activity, explanation) per stage])
CM_ROWS = [
    ("Business Process &amp; Workflow Design", "ppsp", [
        ("Current-state analysis", "Map how work is performed today, where it slows down and where errors, rework and handoffs occur."),
        ("Process re-engineering", "Redesign workflows to remove unnecessary steps and clarify roles, decisions and handoffs."),
        ("Operational integration", "Embed redesigned processes in daily operations, including roles, procedures and supporting tools."),
        ("Continuous improvement", "Monitor how processes perform and refine how work is done as needs and conditions change."),
    ]),
    ("Human-Centered Design &amp; Research", "ppsp", [
        ("Research &amp; discovery", "Learn how people work, what they need and where current tools and processes fall short."),
        ("Human-AI interaction", "Design how people review, question and act on AI outputs, with clear points for human judgment."),
        ("Adoption &amp; usability", "Test solutions with the people who will use them and address usability barriers during rollout."),
        ("Behavioral evaluation", "Observe how people actually use a solution and use those findings to guide refinements."),
    ]),
    ("Technology Implementation &amp; Transformation", "sspp", [
        ("Opportunity assessment", "Evaluate where technology, including AI, could address a business problem and whether it is worth pursuing."),
        ("Solution shaping", "Translate business needs into functional solution requirements."),
        ("Technology delivery", "Coordinate teams, vendors and priorities to deliver solutions that meet agreed requirements."),
        ("Value realization", "Assess whether a solution delivers its intended business results and adjust where it does not."),
    ]),
    ("Governance &amp; Operational Assurance", "sppp", [
        ("Risk assessment", "Identify how a solution could fail or cause harm, and how serious the consequences could be."),
        ("Control design", "Define oversight, accountability and controls proportionate to how the technology is used and the consequences of failure."),
        ("Operational readiness", "Confirm that ownership, procedures and monitoring are in place before a solution goes live."),
        ("Continuous evaluation", "Review performance, incidents and changes over time to keep controls effective."),
    ]),
    ("Solution Architecture &amp; Applied Development", "cpps", [
        ("Technical feasibility", "Determine whether a proposed solution can be built with the available data, systems and constraints."),
        ("Solution architecture", "Define how components, data and integrations fit together to meet the requirements."),
        ("Development &amp; integration", "Build and connect working solutions, including prototypes, workflows and AI-based applications."),
        ("Testing &amp; refinement", "Test performance and reliability, then refine the solution based on the results."),
    ]),
]
CM_DEFAULT = (2, 1)   # Technology Implementation & Transformation / Design

def cm_pips(n):
    return '<span class="cm-pips" aria-hidden="true">' + "".join(
        '<i class="%s"></i>' % ("on" if i < n else "") for i in range(3)) + "</span>"

def cm_plain(t):
    return t.replace("&amp;", "&")

def capability_matrix():
    head = "".join('<th scope="col"><span>%s</span></th>' % st for st in CM_STAGES)
    rows = []
    for r, (disc, emph, acts) in enumerate(CM_ROWS):
        cells = []
        for c, (act, desc) in enumerate(acts):
            cls, lvl, n = CM_LEVELS[emph[c]]
            sel = (r, c) == CM_DEFAULT
            label = "%s, %s: %s. %s." % (cm_plain(disc), CM_STAGES[c], cm_plain(act), lvl)
            cells.append(
                '<td><button type="button" class="cm-cell cm-%s" data-r="%d" data-c="%d" data-path="%s" '
                'data-act="%s" data-desc="%s" data-level="%s" data-mk="pips-%d" aria-pressed="%s" tabindex="%s" aria-label="%s">'
                '<span class="cm-act">%s</span>%s</button></td>' % (
                    cls, r, c, "%s / %s" % (disc, CM_STAGES[c]), act, desc, lvl, n,
                    "true" if sel else "false", "0" if sel else "-1", label.replace("&", "&amp;"), act, cm_pips(n)))
        rows.append('<tr><th scope="row">%s</th>%s</tr>' % (disc, "".join(cells)))
    dr, dc = CM_DEFAULT
    d_disc, _, d_acts = CM_ROWS[dr]
    d_act, d_desc = d_acts[dc]
    d_cls, d_lvl, d_n = CM_LEVELS[CM_ROWS[dr][1][dc]]

    legend = "".join(
        '<li><span class="cm-key cm-%s">%s</span>%s</li>' % (cls, cm_pips(n), lvl.replace(" contribution", ""))
        for cls, lvl, n in (CM_LEVELS["p"], CM_LEVELS["s"], CM_LEVELS["c"]))

    # mobile: stage tabs, five disciplines per stage listed vertically
    tabs, panels = [], []
    for c, st in enumerate(CM_STAGES):
        on = c == 0
        tabs.append('<button type="button" role="tab" class="cm-tab" id="cm-tab-%d" aria-controls="cm-panel-%d" aria-selected="%s" tabindex="%s">%s</button>'
                    % (c, c, "true" if on else "false", "0" if on else "-1", st))
        items = []
        for disc, emph, acts in CM_ROWS:
            cls, lvl, n = CM_LEVELS[emph[c]]
            act, desc = acts[c]
            items.append('<li class="cm-item cm-%s"><p class="cm-item-disc">%s</p><h3>%s</h3>'
                         '<p class="cm-item-level">%s<span>%s</span></p><p>%s</p></li>' % (cls, disc, act, cm_pips(n), lvl, desc))
        panels.append('<div role="tabpanel" class="cm-panel" id="cm-panel-%d" aria-labelledby="cm-tab-%d"%s><ul class="cm-list">%s</ul></div>'
                      % (c, c, "" if on else " hidden", "".join(items)))

    return f"""<div class="cm" id="cm">
<ul class="cm-legend" aria-label="Contribution levels">{legend}</ul>
<p class="cm-note">Typical contribution emphasis, not proficiency ratings.</p>
<div class="cm-desktop">
<table class="cm-table"><caption class="sr-only">Professional disciplines by implementation stage. Select a cell to read about that activity; arrow keys move between cells.</caption>
<thead><tr><td class="cm-corner"></td>{head}</tr></thead>
<tbody>{"".join(rows)}</tbody></table>
<div class="cm-detail cm-{d_cls}" id="cm-detail" aria-live="polite" aria-atomic="true">
<p class="cm-detail-path">{d_disc} / {CM_STAGES[dc]}</p>
<h3>{d_act}</h3>
<p class="cm-detail-desc">{d_desc}</p>
<p class="cm-detail-level">{cm_pips(d_n)}<span>{d_lvl}</span></p>
</div>
</div>
<div class="cm-mobile">
<div class="cm-tabs" role="tablist" aria-label="Implementation stage">{"".join(tabs)}</div>
{"".join(panels)}
</div>
</div>
<p class="cm-close"><span>Effective work.</span> <span>Dependable systems.</span> <span>Measurable business value.</span></p>
<script src="/assets/capability-matrix.js" defer></script>"""

cm_html = capability_matrix()

home = f"""<section class="hero"><div class="wrap">
<p class="eyebrow">Research &middot; Process &middot; Technology &middot; Delivery</p>
<h1 style="text-wrap:balance">AI Implementation &amp; Process Improvement</h1>
<p class="lede">I help organizations improve how work gets done through process redesign, AI implementation and human-centered solution design. My experience spans business operations, research, technology delivery, applied development and governance.</p>
<p class="lede" style="margin-top:14px">More than 20 years of experience across financial services, healthcare and technology.</p>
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
</div></section>

<section class="band cm-section"><div class="wrap">
<p class="eyebrow">Professional Capabilities</p>
<h2>From business opportunity to operational value</h2>
<p class="lede">Five complementary disciplines inform how I assess opportunities, design solutions, implement technology and evaluate performance.</p>
{cm_html}
</div></section>

<section><div class="wrap">
<h2>Working across professional disciplines</h2>
<div class="prose">
<p>Effective implementation requires collaboration across business operations, product, design, engineering, data science and governance. I work across these disciplines to translate business needs into practical solutions and evaluate their effectiveness.</p>
</div>
<div class="glue">
<ul class="glue-row glue-four"><li>Leadership</li><li>Product</li><li>Engineering</li><li>Data Science</li></ul>
<div class="glue-bar" aria-hidden="true"></div>
<div class="glue-core"><span class="glue-pill">Evidence</span><span class="glue-pill">Requirements</span><span class="glue-pill">Decisions</span></div>
<div class="glue-bar up" aria-hidden="true"></div>
<ul class="glue-row glue-four glue-lower"><li>Research</li><li>Design</li><li>Operations</li><li>Risk &amp; Compliance</li></ul>
<blockquote class="quote glue-quote"><p>\u201cJohn has a great attention to detail and a unique ability to make complex topics easy to understand.\u201d</p><footer>Senior Manager, Project Development (ex-United Health Group), on the healthcare feedback platform</footer></blockquote>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Selected Work</h2>
<div class="grid two" style="margin-top:28px">{"".join(home_card(c) for c in HOME_CASES)}</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/work/">Explore all case studies</a></div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">From the Lab</p>
<h2>Applied AI &amp; Experimentation</h2>
<p class="lede">Applications I&rsquo;ve built to address practical problems and explore the capabilities of AI and other technologies.</p>
<div class="lab-home" style="margin-top:28px">{lab_home}</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div></section>

<section class="band"><div class="wrap">
<div class="callout"><h2 style="font-size:24px;text-wrap:balance;margin:0 0 .4em">Adding AI to a process isn&rsquo;t necessarily improving it.</h2><p>Understanding how work is done, what needs to change and how we will measure improvement should inform where and how we implement AI.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/approach/">My approach</a><a class="btn ghost" href="/contact/">Get in touch</a></div>
</div></section>"""
page(
    "/",
    "John Molendyk | AI Implementation &amp; Process Improvement",
    "AI implementation and business process improvement professional with more than 20 years of experience in research, workflow design, technology delivery and AI governance.",
    home,
    og={
        "title": "John Molendyk | AI Implementation &amp; Process Improvement",
        "desc": "Improving how work is done through research, process improvement and effective technology implementation.",
        "site_name": "John Molendyk",
        "image": SITE + "/assets/og-home.png",
        "width": 1200,
        "height": 630,
        "alt": "John Molendyk: AI Implementation and Process Improvement. Research, Process, Technology, Delivery.",
    },
)


# ---------------------------------------------------------------- evidence matrix (work)
EV_COLS = [("Meta", "ai-voice-privacy-research"), ("Wells Fargo", "wealth-migration-continuity"),
           ("Alliance Healthcare", "healthcare-feedback-platform"), ("Union Bank", "mortgage-document-governance")]
assert [slug for _, slug in EV_COLS] == [c["slug"] for c in CASES], "evidence columns must match case routes and order"
EV_LEVELS = {"p": ("primary", "Primary contribution", "full"),
             "s": ("supporting", "Supporting contribution", "half"),
             "r": ("context", "Related experience", "ring")}
EV_ROWS = [
    ("Business Process &amp; Workflow Design", "sppp", [
        ("Workflow effectiveness", "Investigated task completion, interaction sequences and the effect of switching between voice and conventional input."),
        ("Operational continuity", "Analyzed existing banking processes and designed an alternative workflow to maintain access to account information during migration."),
        ("Business process transformation", "Redesigned the customer feedback process, replacing fragmented manual activities with an integrated digital workflow."),
        ("Process &amp; information redesign", "Reorganized mortgage document management around business requirements, document applicability and controlled distribution."),
    ]),
    ("Human-Centered Design &amp; Research", "pppp", [
        ("Human-AI interaction", "Researched voice and assistant interactions, privacy expectations, user behavior and barriers to adoption."),
        ("Human-centered operational design", "Investigated banker needs and evaluated usability in a time-sensitive operating environment."),
        ("Customer &amp; employee experience", "Used research and design to improve customer feedback collection and the staff experience of managing requests."),
        ("Research &amp; usability", "Translated stakeholder needs into an information architecture and evaluated the usability of the resulting application."),
    ]),
    ("Technology Implementation &amp; Transformation", "sppp", [
        ("AI implementation &amp; adoption", "Developed research roadmaps and findings that informed product priorities and implementation decisions."),
        ("Implementation &amp; operational readiness", "Supported solution delivery, operational preparation and continuity during a major systems migration."),
        ("Digital transformation", "Supported phased implementation of a digital feedback platform, connecting customer input with operational response processes."),
        ("Solution delivery &amp; ownership", "Delivered a working document management solution and transferred operational ownership to internal teams."),
    ]),
    ("Governance &amp; Operational Assurance", "spsp", [
        ("Privacy &amp; responsible adoption", "Investigated privacy disclosures, trust and user expectations in AI-enabled interactions."),
        ("Operational risk &amp; assurance", "Incorporated business rules, transaction safeguards and usability considerations into a continuity solution."),
        ("Controlled information flows", "Addressed information distribution, process accountability and response requirements within the feedback workflow."),
        ("Governance by design", "Implemented document versioning, access controls, applicability rules and clear operational ownership."),
    ]),
    ("Solution Architecture &amp; Applied Development", "rssp", [
        ("AI capability definition", "Research informed functional requirements and the design of AI-enabled voice and assistant capabilities."),
        ("Functional solution architecture", "Contributed to the design of an integrated solution supporting access to account information and operational continuity."),
        ("Platform design &amp; integration", "Defined functional requirements and integration needs for a digital customer feedback platform."),
        ("Applied software development", "Designed and built a functional solution using SharePoint and InfoPath, incorporating business logic, information architecture and controls."),
    ]),
]
EV_DEFAULT = (0, 2)   # Alliance Healthcare / Business Process & Workflow Design

def ev_sym(kind):
    return '<span class="cm-sym %s" aria-hidden="true"></span>' % kind

def evidence_matrix():
    head = "".join('<th scope="col"><span>%s</span></th>' % name for name, _ in EV_COLS)
    rows = []
    for r, (disc, emph, items) in enumerate(EV_ROWS):
        cells = []
        for c, (head_t, desc) in enumerate(items):
            cls, lvl, sym = EV_LEVELS[emph[c]]
            name, slug = EV_COLS[c]
            sel = (r, c) == EV_DEFAULT
            label = "%s, %s: %s. %s." % (name, cm_plain(disc), cm_plain(head_t), lvl)
            cells.append(
                '<td><button type="button" class="cm-cell cm-%s" data-r="%d" data-c="%d" data-path="%s / %s" data-act="%s" data-desc="%s" '
                'data-level="%s" data-mk="sym-%s" data-href="/work/%s/" data-cta="Read the %s case study" aria-pressed="%s" tabindex="%s" aria-label="%s">'
                '<span class="cm-act">%s</span>%s</button></td>' % (
                    cls, r, c, name, disc, head_t, desc, lvl, sym, slug, name,
                    "true" if sel else "false", "0" if sel else "-1", label.replace("&", "&amp;"), head_t, ev_sym(sym)))
        rows.append('<tr><th scope="row">%s</th>%s</tr>' % (disc, "".join(cells)))
    legend = "".join('<li><span class="cm-key cm-%s">%s</span>%s</li>' % (cls, ev_sym(sym), lvl.replace(" contribution", ""))
                     for cls, lvl, sym in (EV_LEVELS["p"], EV_LEVELS["s"], EV_LEVELS["r"]))
    dr, dc = EV_DEFAULT
    d_disc, _, d_items = EV_ROWS[dr]
    d_head, d_desc = d_items[dc]
    d_cls, d_lvl, d_sym = EV_LEVELS[EV_ROWS[dr][1][dc]]
    d_name, d_slug = EV_COLS[dc]

    acc = []
    for r, (disc, emph, items) in enumerate(EV_ROWS):
        on = r == 0
        li = []
        for c, (head_t, desc) in enumerate(items):
            cls, lvl, sym = EV_LEVELS[emph[c]]
            name, slug = EV_COLS[c]
            li.append('<li class="cm-item cm-%s"><p class="cm-item-disc">%s</p><h4>%s</h4><p class="cm-item-level">%s<span>%s</span></p>'
                      '<p>%s</p><p class="cm-item-link"><a href="/work/%s/">Read the %s case study&nbsp;<span aria-hidden="true">&rarr;</span></a></p></li>'
                      % (cls, name, head_t, ev_sym(sym), lvl, desc, slug, name))
        acc.append('<div class="cm-acc-item"><h3><button type="button" class="cm-acc-btn" id="ev-h-%d" aria-expanded="%s" aria-controls="ev-r-%d">'
                   '<span>%s</span><span class="cm-acc-ico" aria-hidden="true"></span></button></h3>'
                   '<div id="ev-r-%d" role="region" aria-labelledby="ev-h-%d"%s><ul class="cm-list">%s</ul></div></div>'
                   % (r, "true" if on else "false", r, disc, r, r, "" if on else " hidden", "".join(li)))

    return f"""<div class="cm cm-evidence" id="ev">
<ul class="cm-legend" aria-label="Contribution levels">{legend}</ul>
<p class="cm-note">Contribution levels describe the nature of my involvement in each project, rather than proficiency or seniority.</p>
<div class="cm-desktop">
<table class="cm-table"><caption class="sr-only">Professional disciplines by case study. Select a cell to read the supporting evidence; arrow keys move between cells.</caption>
<thead><tr><td class="cm-corner"></td>{head}</tr></thead>
<tbody>{"".join(rows)}</tbody></table>
<div class="cm-detail cm-{d_cls}" aria-live="polite" aria-atomic="true">
<p class="cm-detail-path">{d_name} / {d_disc}</p>
<h3>{d_head}</h3>
<p class="cm-detail-desc">{d_desc}</p>
<p class="cm-detail-level">{ev_sym(d_sym)}<span>{d_lvl}</span></p>
<p class="cm-detail-link"><a href="/work/{d_slug}/">Read the {d_name} case study&nbsp;<span aria-hidden="true">&rarr;</span></a></p>
</div>
</div>
<div class="cm-mobile"><div class="cm-acc">{"".join(acc)}</div></div>
</div>
<script src="/assets/capability-matrix.js" defer></script>"""

ev_html = evidence_matrix()

# ---------------------------------------------------------------- work
work = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Selected Work</p>
<h1 style="text-wrap:balance">Transforming business processes through research, design and technology</h1>
</div></section>
<section class="band cm-section"><div class="wrap">
<p class="eyebrow">Professional Experience</p>
<h2>Established disciplines. Demonstrated experience.</h2>
<p class="lede">Selected projects across financial services, healthcare and technology demonstrate how my professional disciplines come together in practice.</p>
{ev_html}
</div></section>
<section><div class="wrap">
<div class="grid two">{"".join(work_card(c) for c in CASES)}</div>
<p class="note" style="margin-top:28px">These projects represent work performed during previous employment and consulting engagements at the organizations identified, not client engagements delivered through Flowhaus.ai.</p>
</div></section>
<section class="band"><div class="wrap">
<p class="eyebrow">A Continuing Professional Foundation</p>
<div class="callout"><h2 style="font-size:24px;text-wrap:balance;margin:0 0 .4em">Established disciplines. Evolving capabilities.</h2>
<p>These projects reflect a consistent approach to understanding business challenges, investigating how work gets done, designing effective workflows and implementing technology that supports measurable outcomes.</p>
<p>AI introduces new capabilities and implementation challenges, but the foundations of effective transformation remain relevant.</p>
<p>My current work builds upon these disciplines through AI workflow architecture, agentic systems, human-AI interaction, operational readiness and integrated governance.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/approach/">Explore My Approach</a><a class="btn ghost" href="/lab/">Explore the Lab</a></div>
</div></section>"""
page("/work/", "Selected Work | Workflow Architecture &amp; AI Transformation | John Molendyk", "Professional case studies demonstrating business process improvement, workflow architecture, applied AI research, digital transformation and enterprise technology implementation.", work, "/work/")

# ---------------------------------------------------------------- approach
approach = f"""<section class="hero ap-hero"><div class="wrap">
<p class="eyebrow">My approach</p>
<h1 style="text-wrap:balance">Implementing the right solutions in the right way</h1>
<div class="prose">
<p>The intended business outcome should guide decisions about where and how we apply AI. Understanding the work, what needs to improve and what constitutes success informs both the investment in AI and the design of the solution.</p>
</div>
</div></section>

<section class="band ap"><div class="wrap">
<h2>Designing the workflow, not just the automation</h2>
<div class="prose">
<p>Start with the intended business outcome and examine how the work needs to change to achieve it. This establishes where AI can contribute, what other capabilities are needed and how they should work together.</p>
</div>
<h3 class="sub-h">Elements of workflow architecture</h3>
<div class="wa" role="group" aria-label="Six interconnected elements of workflow architecture surrounding the intended business outcome">
<div class="wa-col wa-left"><div class="wa-el"><h3>Activities</h3><p>The work required to achieve the intended outcome.</p></div><div class="wa-el"><h3>Information</h3><p>The data, documents and contextual information needed throughout the workflow.</p></div><div class="wa-el"><h3>Decisions</h3><p>The rules, judgments and conditions that determine how work progresses.</p></div></div>
<div class="wa-core"><span>Intended Business Outcome</span></div>
<div class="wa-col wa-right"><div class="wa-el"><h3>Responsibilities</h3><p>The allocation of work and accountability across people, AI and conventional systems.</p></div><div class="wa-el"><h3>Technology</h3><p>The applications, integrations, AI capabilities and tools that support execution.</p></div><div class="wa-el"><h3>Controls &amp; Measures</h3><p>The operational boundaries, performance measures and mechanisms for managing failures and risk.</p></div></div>
</div>
</div></section>

<section class="ap"><div class="wrap">
<h2>Designing around the strengths and limitations of people and AI</h2>
<div class="prose">
<p>Effective workflows account for what people and AI do well, where each has limitations and how they work together. Decisions about responsibilities, human judgment and intervention should reflect the nature of the work and the consequences of error.</p>
</div>
<figure class="lanes-fig">
<div class="lanes lanes-3" role="group" aria-label="Illustrative workflow: software validates the request, AI drafts a recommendation and a person reviews and authorizes">
<div class="lane-bg l1"></div><div class="lane-bg l2"></div><div class="lane-bg l3"></div>
<div class="lane-label ll1">Human judgment &amp; accountability</div>
<div class="lane-label ll2">AI capabilities &amp; assistance</div>
<div class="lane-label ll3">Conventional software &amp; business rules</div>
<div class="step s-sw" style="grid-row:3;grid-column:2"><span class="lane-tag">Software &amp; rules</span><b>1</b><p>Receives the request and applies business rules and validation.</p><span class="handoff">Hands off to AI</span></div>
<div class="step s-ai" style="grid-row:2;grid-column:3"><span class="lane-tag">AI</span><b>2</b><p>Extracts information and drafts a recommendation.</p><span class="handoff">Hands off to a person</span></div>
<div class="step s-hu" style="grid-row:1;grid-column:4"><span class="lane-tag">Human</span><b>3</b><p>Reviews, resolves ambiguity and authorizes consequential decisions.</p></div>
</div>
<figcaption>An illustrative example. Responsibilities vary with the purpose of the workflow and the consequences of error.</figcaption>
</figure>
</div></section>

<section class="band ap"><div class="wrap">
<h2>Matching governance to consequence</h2>
<div class="prose">
<p>The extent of governance should reflect how AI is used and the consequences of its failure. Integrating appropriate controls into workflow design and operation supports dependable performance without imposing unnecessary effort.</p>
</div>
<figure class="gscale" role="img" aria-label="Governance effort increases with the consequence of failure, exposure to sensitive information and the autonomy of the AI system">
<div class="gs-head"><span>Lighter governance</span><span class="gs-arrow" aria-hidden="true"></span><span>More rigorous governance</span></div>
<div class="gs-row"><div class="gs-label">Consequence of failure</div><div class="gs-track" aria-hidden="true"></div><div class="gs-ends"><span>Minor, easily corrected</span><span>Significant, hard to reverse</span></div></div>
<div class="gs-row"><div class="gs-label">Exposure to sensitive information</div><div class="gs-track" aria-hidden="true"></div><div class="gs-ends"><span>Public or non-sensitive</span><span>Sensitive or regulated</span></div></div>
<div class="gs-row"><div class="gs-label">Autonomy</div><div class="gs-track" aria-hidden="true"></div><div class="gs-ends"><span>Assists a person</span><span>Acts independently</span></div></div>
</figure>
</div></section>

<section class="ap"><div class="wrap">
<h2>Connecting technical performance with business outcomes</h2>
<div class="prose">
<p>Technical performance matters in the context of what the organization is trying to achieve. Establishing measures at both levels gives us a basis for determining whether an AI-enabled workflow is delivering its intended value.</p>
</div>
<div class="layers layers-sm" role="group" aria-label="A technical measure contributes to a workflow measure, which contributes to a business measure">
<div class="layer lay1"><h3>Technical performance</h3><p class="lay-ex">Example</p><p class="lay-m">Accuracy</p></div>
<div class="lay-arrow" aria-hidden="true">&rarr;</div>
<div class="layer lay2"><h3>Workflow performance</h3><p class="lay-ex">Example</p><p class="lay-m">Exception rate</p></div>
<div class="lay-arrow" aria-hidden="true">&rarr;</div>
<div class="layer lay3"><h3>Business performance</h3><p class="lay-ex">Example</p><p class="lay-m">Cycle time</p></div>
</div>
</div></section>

<section class="band ap"><div class="wrap">
<h2>Putting these principles into practice</h2>
<div class="prose">
<p>These principles inform my work in AI workflow design, implementation and evaluation.</p>
</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div></section>"""
page("/approach/", "My Approach | AI Transformation & Workflow Architecture | John Molendyk", "An approach to AI implementation that starts with the intended business outcome: designing the workflow, allocating work between people and AI, matching governance to consequence and measuring business value.", approach, "/approach/")

# ---------------------------------------------------------------- about
# About: set PHOTO = ("/assets/john-molendyk.jpg", "Alt text") once the photograph is provided (portrait ~3:4);
# set RESUME_URL once a résumé file exists. Neither is rendered while unset: no placeholders, no inactive buttons.
PHOTO = ("/assets/john-molendyk.jpg", "Portrait of John Molendyk")
RESUME_URL = None
_about_btns = ('<a class="btn" href="%s">View r&eacute;sum&eacute;</a><a class="btn ghost" href="/approach/">My approach</a>' % RESUME_URL
               if RESUME_URL else '<a class="btn" href="/approach/">My approach</a>')
_about_text = f"""<p class="eyebrow">About me</p>
<h1 style="text-wrap:balance">John Molendyk</h1>
<p class="hero-sub">AI Implementation &amp; Process Improvement</p>
<div class="prose">
<p>For two decades, my work has involved changing how organizations operate through the introduction of new technology.</p>
<p>From automated underwriting and the digitization of paper-based processes to applied AI research at Meta, I&rsquo;ve worked on projects that changed how people perform their work, make decisions and interact with technology.</p>
<p>Today, my work focuses on designing enterprise workflows that make effective use of AI and automation, drawing on my experience in business process improvement, human-centered design and technology implementation.</p>
</div>
<div class="actions">{_about_btns}</div>"""
if PHOTO:
    _about_intro = f"""<div class="about-intro"><div class="about-intro-text">{_about_text}</div><img class="about-photo" src="{PHOTO[0]}" alt="{PHOTO[1]}" width="763" height="1018"></div>"""
else:
    _about_intro = _about_text

about = f"""<section class="hero ab-hero"><div class="wrap">
{_about_intro}
</div></section>

<section class="band ab"><div class="wrap">
<h2>Professional experience &amp; qualifications</h2>
<div class="grid two disc-grid">
<div class="disc"><h3>Research &amp; Human-Centered Design</h3>
<p>Qualitative and quantitative research, behavioral analysis and technology evaluation. At Meta, my research examined how people interact with AI-enabled voice experiences and what influences their adoption.</p>
<p class="disc-l">Education</p>
<ul class="disc-q"><li><strong>Master of Human-Computer Interaction &amp; Design</strong><span>University of California, Irvine</span></li></ul></div>
<div class="disc"><h3>Business Process Improvement</h3>
<p>Operational management, quality control, process analysis and redesign, including the introduction of digital workflows where paper-based processes or limited capabilities previously existed.</p>
<p class="disc-l">Qualification</p>
<ul class="disc-q"><li><strong>Six Sigma Black Belt</strong><span>Qualtec</span></li></ul></div>
<div class="disc"><h3>Product &amp; Technology Delivery</h3>
<p>Business analysis, software development, systems integration and enterprise technology implementation. My experience includes automated decision-making systems and the organizational changes required to introduce new technology.</p>
<p class="disc-l">Qualifications</p>
<ul class="disc-q"><li><strong>Certified ScrumMaster (CSM)</strong><span>Scrum Alliance</span></li><li><strong>Certified Scrum Product Owner (CSPO)</strong><span>Mountain Goat Software</span></li></ul></div>
<div class="disc"><h3>Risk Management, AI Governance &amp; Privacy</h3>
<p>Experience managing operational and implementation risks, extended into AI governance, privacy management and the design of controls for AI-enabled workflows.</p>
<p class="disc-l">Qualifications</p>
<ul class="disc-q"><li><strong>Artificial Intelligence Governance Professional (AIGP)</strong><span>IAPP</span></li><li><strong>Certified Information Privacy Manager (CIPM)</strong><span>IAPP</span></li><li><strong>ISO/IEC 42001 Lead Implementer training</strong><span>BSI training course certificate</span></li></ul></div>
</div>
<h3 class="emp-h">Employment history</h3>
<div class="prose exp-list" style="margin-top:12px">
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
</div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/work/">Explore my professional portfolio</a></div>
</div></section>

<section class="ab"><div class="wrap">
<h2>Technical fluency</h2>
<div class="prose"><p>My technical background allows me to work directly with technology when investigating problems, evaluating solutions and developing prototypes.</p></div>
<div class="grid four tf-compact">
<div class="tf"><h3>Programming &amp; Data</h3><p>Proficient in HTML and CSS, with practical experience using SQL, Python and JavaScript.</p></div>
<div class="tf"><h3>Workflow Automation</h3><p>Hands-on experience designing and building workflows using n8n, Zapier and Microsoft Power Platform.</p></div>
<div class="tf"><h3>AI-Assisted Development</h3><p>Using OpenAI Codex and Claude Code to develop, test and refine applications.</p></div>
<div class="tf"><h3>AI Systems &amp; Integration</h3><p>Practical experience with AI APIs, application integration, agent workflows and evaluation.</p></div>
</div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div></section>"""
page("/about/", "About John Molendyk | AI Implementation &amp; Process Improvement", "Two decades of experience in technology-enabled business transformation, process improvement, enterprise technology implementation and applied AI research.", about, "/about/",
     og={
        "title": "About John Molendyk",
        "desc": "Professional experience and qualifications spanning business process improvement, human-centered design, technology implementation and AI governance.",
        "site_name": "John Molendyk",
        "image": SITE + "/assets/og-home.png",
        "width": 1200,
        "height": 630,
        "alt": "John Molendyk: AI Implementation and Process Improvement. Research, Process, Technology, Delivery.",
     })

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


def lab_feature(k):
    e = LAB_BY_SLUG[k]; c = LAB_COPY[k]
    img = e["lead_img"]
    return f"""<article class="lab-feature">
<a class="lab-feature-media" href="/lab/{k}/" tabindex="-1" aria-hidden="true"><img src="/assets/lab/{img[0]}.jpg" alt="" loading="eager"></a>
<div class="lab-feature-body">
<span class="tag">{c['cat']}</span>
<h2>{c['title']}</h2>
<p>{c['desc']}</p>
<div class="actions"><a class="btn" href="/lab/{k}/">{c['cta']}</a></div>
</div>
</article>"""


def lab_card(k):
    e = LAB_BY_SLUG[k]; c = LAB_COPY[k]
    return f"""<a class="card work-card lab-card" href="/lab/{k}/">
{thumb_html(e)}
<span class="tag">{c['cat']}</span>
<h3>{c['title']}</h3>
<p class="muted">{c['desc']}</p>
<span class="more">{c['cta']} &rarr;</span>
</a>"""


page("/lab/", "The Lab | Applied AI Research &amp; Development | John Molendyk", "Working applications and applied research exploring AI, workflow design, information management and productivity.",
     f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">The Lab</p>
<h1>Applied Research &amp; Development</h1>
<p class="lede">Exploring ideas through working applications, workflow design and practical experimentation with AI.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap">
{"".join(lab_feature(k) for k in LAB_FEATURED)}
</div></section>
<section class="band"><div class="wrap">
<h2>Applications &amp; Experiments</h2>
<div class="grid two lab-more" style="margin-top:24px">{"".join(lab_card(k) for k in LAB_MORE)}</div>
</div></section>""",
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
    urls += ["/lab/"] + ["/lab/%s/" % e["slug"] for e in LAB if e["slug"] not in LAB_UNLISTED]
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join("<url><loc>%s%s</loc></url>\n" % (SITE, u) for u in urls) + "</urlset>\n")
write("/robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
write("/CNAME", "johnmolendyk.com\n")
write("/.nojekyll", "")
print("built", len(urls) + len(REDIRECTS) + 1, "pages into", OUT)
