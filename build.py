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
        cat="AI Research &amp; Adoption", title="AI Voice, Privacy &amp; Adoption",
        desc="Human-AI interaction, behavioral research and technology adoption.",
        stat="50%+", note="Of high-priority items in a subsequent planning cycle directly informed by research.",
        tags=["AI Adoption", "Behavioral Observability", "Research"]),
    "wealth-migration-continuity": dict(
        cat="Technology Implementation", title="Offline Account Balances",
        desc="Systems integration, implementation, operational risk and reliability.",
        stat="Zero", note="Financial losses across three data migration weekends.",
        tags=["Systems Integration", "Risk Management", "Delivery"]),
    "healthcare-feedback-platform": dict(
        cat="Process Improvement", title="Digitizing Customer Feedback",
        desc="Workflow transformation, process improvement and customer experience.",
        stat="1,000+", note="Provider sites digitized for near real-time feedback.",
        tags=["Process Improvement", "Research", "Technology Delivery"]),
    "mortgage-document-governance": dict(
        cat="Process Transformation", title="Mortgage Document Governance",
        desc="Business process re-engineering, information management and technology delivery.",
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
# Insights: add entries here as articles are published. Nothing renders until then.
INSIGHT_ARTICLES = []   # e.g. [("Title", "/insights/slug/", "One-line summary")]
INSIGHTS_URL = None     # set to the Insights index URL once it exists; the CTA appears only then
insight_articles = ""
if INSIGHT_ARTICLES:
    insight_articles = '<ul class="insight-list">' + "".join(
        '<li><a href="%s">%s</a><span>%s</span></li>' % (u, t, d) for t, u, d in INSIGHT_ARTICLES) + "</ul>"
insight_cta = '<div class="actions" style="margin-top:28px"><a class="btn" href="%s">Explore Insights</a></div>' % INSIGHTS_URL if INSIGHTS_URL else ""

home = f"""<section class="hero"><div class="wrap">
<h1 style="text-wrap:balance">AI Transformation &amp; Workflow Architecture</h1>
<p class="hero-sub">Designing better ways for people, processes and technology to work together.</p>
<p class="lede">With more than 20 years of experience connecting business and technology, I bring together business process improvement, human-centered research and technology implementation to help organizations transform how work gets done.</p>
<p class="lede" style="margin-top:14px">My focus is on identifying meaningful opportunities for AI, designing and re-engineering workflows, and integrating technology in ways that improve business performance while managing risk.</p>
<div class="mchips hero-creds"><span class="mchip">MS HCI+D</span><span class="mchip">Six Sigma Black Belt</span><span class="mchip">AIGP</span></div>
<div class="actions"><a class="btn" href="/approach/">Explore My Approach</a><a class="btn ghost" href="/work/">View My Work</a></div>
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
<h2>From business opportunity to operational reality</h2>
<p class="lede">Effective AI transformation requires an understanding of how work gets done, where improvements can be made, and how people and technology can work together to achieve better outcomes.</p>
<div class="cyc">
<div class="card cyc-card c1"><span class="cyc-n">01</span><h3>Research &amp; Assessment</h3><p>Understand business objectives, existing processes, human behavior and organizational needs. Identify opportunities for improvement and assess where AI can provide meaningful value.</p></div>
<div class="card cyc-card c2"><span class="cyc-n">02</span><h3>Workflow Architecture</h3><p>Design and re-engineer business processes to make effective use of human and AI capabilities. Define how activities, decisions, information and responsibilities come together within a workflow.</p></div>
<div class="card cyc-card c3"><span class="cyc-n">03</span><h3>AI Implementation &amp; Enablement</h3><p>Translate business needs into practical technology solutions through workflow engineering, systems integration, testing and deployment. Address the human and organizational factors that influence successful adoption.</p></div>
<div class="card cyc-card c4"><span class="cyc-n">04</span><h3>Performance &amp; Continuous Improvement</h3><p>Establish meaningful measures of success, evaluate business and technical performance, identify opportunities for improvement and support the ongoing evolution of operational systems.</p></div>
</div>
<p class="cyc-caption">Four connected disciplines. What we learn in each informs the others.</p>
<div class="cyc-gov">Risk management &amp; governance support all four disciplines</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Integrated by design</p>
<h2>Building dependable AI systems</h2>
<div class="prose" style="margin-bottom:28px">
<p>AI governance is most effective when it informs how systems are designed, implemented and operated, rather than being introduced as a separate activity after decisions have been made.</p>
<p>My approach integrates risk management, privacy, accountability, operational controls and continuous evaluation throughout the workflow lifecycle.</p>
<p>The level of governance should reflect the purpose, complexity and potential consequences of the system.</p>
</div>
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
</svg></div><div><h3>Governance supports every stage</h3><p>Assessment, design, implementation and continuous improvement each draw on the same risk, privacy and accountability practices.</p><div class="mchips"><span class="mchip">AIGP</span><span class="mchip">CIPM</span><span class="mchip">ISO/IEC 42001 Lead Implementer</span></div></div>
<ul class="mcaps mcaps-five"><li>Risk management</li><li>Privacy</li><li>Accountability</li><li>Operational controls</li><li>Continuous evaluation</li></ul></div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Connecting disciplines</p>
<h2>Bridging the gap between business and technology</h2>
<div class="prose">
<p>Technology implementation requires more than technical expertise. It requires understanding business objectives, operational needs, human behavior and the constraints under which an organization operates.</p>
<p>Throughout my career, I have worked across these disciplines, bringing together business stakeholders, researchers, designers, engineers and operational teams to translate complex requirements into practical solutions.</p>
</div>
<div class="glue">
<ul class="glue-row glue-three"><li>Business and Operations</li><li>Research and Design</li><li>Engineering and Data Science</li></ul>
<div class="glue-bar" aria-hidden="true"></div>
<div class="glue-core"><span class="glue-pill">Workflow Architecture &amp; Transformation</span></div>
<div class="glue-bar up" aria-hidden="true"></div>
<ul class="glue-row glue-three glue-lower"><li>Product and Delivery</li><li>Risk and Compliance</li><li>Organizational Leadership</li></ul>
<blockquote class="quote glue-quote"><p>\u201cJohn has a great attention to detail and a unique ability to make complex topics easy to understand.\u201d</p><footer>Senior Manager, Project Development (ex-United Health Group), on the healthcare feedback platform</footer></blockquote>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Selected work</p>
<h2>Experience grounded in real business challenges</h2>
<p class="lede">Selected projects from across financial services, healthcare and technology demonstrate my approach to research, process improvement, systems implementation and operational effectiveness.</p>
<div class="grid two" style="margin-top:28px">{"".join(home_card(c) for c in HOME_CASES)}</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/work/">Explore All Case Studies</a></div>
</div></section>

<section class="band"><div class="wrap">
<div class="lab-strip">
<p class="eyebrow">From the Lab</p>
<h2>Exploring ideas through applied research and development</h2>
<p class="lede">The Lab is where I explore emerging AI capabilities, develop practical methodologies and experiment with how technology can improve the way we work.</p>
<p class="lab-areas-intro">The Lab will ultimately represent four areas of applied work:</p>
<div class="grid four lab-areas">
<div class="area"><h3>Agent Workflow Architecture</h3><p>Designing, documenting and evaluating dependable agentic workflows.</p></div>
<div class="area"><h3>AI Assessment Lab</h3><p>Exploring structured assessment, evidence and operational readiness.</p></div>
<div class="area"><h3>AI &amp; Agent Inventories</h3><p>Supporting visibility, accountability and lifecycle management.</p></div>
<div class="area"><h3>Applied AI &amp; Automation</h3><p>Experimenting with AI-assisted applications and workflow automation.</p></div>
</div>
<p class="lab-now">Projects available now</p>
<div class="grid four lab-grid">{lab_mini}</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Insights</p>
<h2>Perspectives on AI transformation</h2>
<p class="lede">Exploring the intersection of business process improvement, human-centered design, AI implementation and governance.</p>
<div class="prose"><p>My writing focuses on the practical challenges organizations face as they move from exploring AI capabilities to integrating AI into everyday operations.</p></div>
<div class="card insight-card"><p class="tag">Featured article series</p><h3>AI Enablement &mdash; Moving Forward with Confidence</h3><p>A series exploring how organizations can identify meaningful opportunities for AI, redesign workflows and implement dependable systems.</p>{insight_articles}</div>
{insight_cta}
</div></section>

<section class="band"><div class="wrap">
<div class="callout"><h2 style="font-size:24px;text-wrap:balance;margin:0 0 .4em">Better technology begins with a better understanding of the work.</h2><p>Meaningful AI transformation starts with understanding what an organization wants to accomplish, how work gets done, and where people and technology can contribute to better outcomes.</p><p>Explore my approach to workflow architecture, process improvement and responsible AI implementation.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/approach/">Explore My Approach</a><a class="btn ghost" href="/contact/">Get in Touch</a></div>
</div></section>"""
page(
    "/",
    "John Molendyk | AI Transformation &amp; Workflow Architecture",
    "AI transformation, workflow architecture and business process improvement. Combining human-centered research, technology implementation and integrated AI governance to design effective, dependable workflows.",
    home,
    og={
        "title": "John Molendyk | AI Transformation &amp; Workflow Architecture",
        "desc": "AI transformation, workflow architecture and business process improvement, with human-centered research, technology implementation and integrated AI governance.",
        "site_name": "John Molendyk",
        "image": SITE + "/assets/og-home.png",
        "width": 1200,
        "height": 630,
        "alt": "John Molendyk: AI Implementation and Process Improvement. Research, Process, Technology, Delivery.",
    },
)

# ---------------------------------------------------------------- work
work = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">Selected Work</p>
<h1 style="text-wrap:balance">Transforming business processes through research, design and technology</h1>
<p class="lede">Selected projects from across financial services, healthcare and technology demonstrate my approach to understanding complex business challenges, redesigning workflows and implementing effective technology solutions.</p>
<p class="lede" style="margin-top:14px">These projects reflect the professional disciplines that inform my current work in AI transformation and workflow architecture: research, process improvement, human-centered design, systems implementation and operational risk management.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap">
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
approach = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">My approach</p>
<h1 style="text-wrap:balance">Transforming how work gets done</h1>
<p class="hero-sub">Connecting business objectives, human capabilities and technology through thoughtful workflow architecture.</p>
<div class="prose">
<p>Effective AI transformation begins with understanding the work an organization performs, the outcomes it needs to achieve and the challenges that prevent it from operating effectively.</p>
<p>My approach brings together business process improvement, human-centered research and technology implementation to identify meaningful opportunities, design better workflows and establish the conditions for dependable operations.</p>
<p>Rather than treating AI as an isolated technology initiative, I approach it as part of a broader effort to improve how people, information, decisions and technology work together.</p>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Foundational principles</p>
<h2>Three perspectives on effective transformation</h2>
<p class="lede">Improving organizational performance through technology requires understanding the business, the people performing the work and the systems that support them. Each perspective contributes to a more complete understanding of the problem and the opportunities for improvement.</p>
<div class="found2">
<div class="found2-text">
<h3>Connecting Business and Technology</h3>
<p>Technology decisions should be informed by what an organization is trying to accomplish.</p>
<p>Throughout my career, I have worked across business and technical disciplines, translating organizational needs into requirements, evaluating implementation alternatives and helping teams make informed decisions about technology.</p>
<p>This requires understanding existing processes, operational dependencies, information requirements, business constraints and the measures that define success.</p>
<p>The objective is to ensure that technology capabilities contribute to meaningful business outcomes.</p>
<h3>Understanding People and Their Work</h3>
<p>The effectiveness of technology depends in part on how well it supports the people using it.</p>
<p>Human-centered research helps uncover how people perform their work, make decisions, manage exceptions and interact with existing systems. It also helps identify differences between how a process is intended to operate and how it actually operates.</p>
<p>When introducing AI, understanding these interactions becomes particularly important. AI may change responsibilities, introduce new decisions, create additional dependencies or alter how people move through a workflow.</p>
<p>These changes need to be understood and deliberately designed rather than left to emerge during implementation.</p>
<h3>Designing for Operational Effectiveness</h3>
<p>A successful demonstration of technology does not necessarily represent a successful operational solution.</p>
<p>Implementation requires consideration of integration, reliability, information quality, performance, exceptions, ownership, maintenance and the ability to manage change over time.</p>
<p>My approach draws from business process improvement, systems implementation and product delivery to address these requirements throughout the lifecycle.</p>
<p>The objective is to develop solutions that can operate effectively within the environment for which they are intended.</p>
</div>
<figure class="found2-visual" role="img" aria-label="Three overlapping perspectives, Business and Process, People and Research, and Technology and Implementation, intersecting at Effective AI Transformation">
<svg viewBox="0 0 420 400" aria-hidden="true">
<circle cx="158" cy="150" r="118" fill="#1f46c9" fill-opacity=".16" stroke="#1f46c9" stroke-width="2"/>
<circle cx="262" cy="150" r="118" fill="#f2a516" fill-opacity=".26" stroke="#c98500" stroke-width="2"/>
<circle cx="210" cy="240" r="118" fill="#17359a" fill-opacity=".18" stroke="#17359a" stroke-width="2"/>
<g font-family="IBM Plex Sans, Inter, system-ui, sans-serif" font-weight="600" font-size="15" fill="#12151b" text-anchor="middle">
<text x="104" y="112">Business</text><text x="104" y="131">and Process</text>
<text x="316" y="112">People</text><text x="316" y="131">and Research</text>
<text x="210" y="300">Technology</text><text x="210" y="319">and Implementation</text>
<g fill="#12307f" font-size="13.5"><text x="210" y="168">Effective</text><text x="210" y="185">AI</text><text x="210" y="202">Transformation</text></g>
</g>
</svg>
<figcaption>Complementary perspectives, not separate stages or services.</figcaption>
</figure>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Workflow architecture</p>
<h2>Designing the workflow, not just the automation</h2>
<div class="prose">
<p>Introducing AI into an existing process creates an opportunity to reconsider how the work itself is structured.</p>
<p>Automating an individual activity may improve its efficiency, but it does not necessarily improve the effectiveness of the broader process. In some cases, introducing automation without examining the surrounding workflow can create new dependencies, transfer work elsewhere or introduce additional operational risks.</p>
<p>Workflow architecture examines the activities, information, decisions, responsibilities and technology that contribute to an operational outcome.</p>
<p>This includes determining where human judgment is valuable, where AI can perform work effectively, where conventional software remains appropriate and how these different capabilities should interact.</p>
<p>The objective is to design a workflow that performs effectively as a whole, rather than optimizing individual activities in isolation.</p>
</div>
<h3 class="sub-h">Elements of workflow architecture</h3>
<div class="wa" role="group" aria-label="Six interconnected elements of workflow architecture surrounding the intended business outcome">
<div class="wa-col wa-left"><div class="wa-el"><h3>Activities</h3><p>The work required to achieve the intended outcome.</p></div><div class="wa-el"><h3>Information</h3><p>The data, documents and contextual information needed throughout the workflow.</p></div><div class="wa-el"><h3>Decisions</h3><p>The rules, judgments and conditions that determine how work progresses.</p></div></div>
<div class="wa-core"><span>Intended Business Outcome</span></div>
<div class="wa-col wa-right"><div class="wa-el"><h3>Responsibilities</h3><p>The allocation of work and accountability across people, AI and conventional systems.</p></div><div class="wa-el"><h3>Technology</h3><p>The applications, integrations, AI capabilities and tools that support execution.</p></div><div class="wa-el"><h3>Controls &amp; Measures</h3><p>The operational boundaries, performance measures and mechanisms for managing failures and risk.</p></div></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Transformation methodology</p>
<h2>An iterative approach to AI implementation</h2>
<div class="prose">
<p>AI transformation benefits from a structured but adaptable approach. The depth of assessment, design, testing and oversight should reflect the complexity and potential consequences of the workflow.</p>
<p>The following five activities describe how I approach the transformation lifecycle.</p>
</div>
<figure class="lifecycle lc-five" role="group" aria-label="Five-activity lifecycle with feedback from monitoring into assessment and design, and governance throughout">
<div class="lc-panel">
<div class="lc-gov">Integrated governance &amp; risk management, throughout</div>
<ol class="lc-steps">
<li><span class="lc-n">1</span>Research &amp; Assess</li>
<li><span class="lc-n">2</span>Design &amp; Re-engineer</li>
<li><span class="lc-n">3</span>Implement &amp; Validate</li>
<li><span class="lc-n">4</span>Deploy &amp; Enable</li>
<li><span class="lc-n">5</span>Monitor &amp; Improve</li>
</ol>
<div class="lc-fb" aria-hidden="true"><span class="lc-line"></span><span class="lc-tick t2"></span><span class="lc-fb-label">Monitoring feeds back into assessment and design</span></div>
<p class="lc-note">&#8634; Operational monitoring feeds back into assessment and design.</p>
</div>
<figcaption>Implementation is iterative and informed by evidence, not a strictly linear sequence.</figcaption>
</figure>
<div class="phases">
<details class="phase"><summary><span class="ph-n">01</span><span class="ph-t"><h3>Research &amp; Assess</h3><span class="ph-s">Understand the existing environment before determining what should change.</span></span></summary><div class="ph-body"><ul><li>Establish business objectives and intended outcomes.</li><li>Examine existing processes, information flows and dependencies.</li><li>Investigate user needs, behaviors and operational challenges.</li><li>Establish baseline measures of process performance.</li><li>Identify opportunities where AI or other technologies may provide meaningful value.</li><li>Assess feasibility, constraints and potential risks.</li></ul><p class="ph-out"><strong>Intended outcome:</strong> A clear understanding of the problem, opportunity and conditions for success.</p></div></details>
<details class="phase"><summary><span class="ph-n">02</span><span class="ph-t"><h3>Design &amp; Re-engineer</h3><span class="ph-s">Develop a future-state workflow informed by the findings of the assessment.</span></span></summary><div class="ph-body"><ul><li>Redesign activities, responsibilities and information flows.</li><li>Determine the appropriate roles of people, AI and conventional software.</li><li>Define decision logic, business rules and exception handling.</li><li>Identify technical requirements and integration dependencies.</li><li>Establish performance criteria and operational boundaries.</li><li>Incorporate risk management and governance requirements into the design.</li></ul><p class="ph-out"><strong>Intended outcome:</strong> A documented workflow architecture with defined requirements, responsibilities and success criteria.</p></div></details>
<details class="phase"><summary><span class="ph-n">03</span><span class="ph-t"><h3>Implement &amp; Validate</h3><span class="ph-s">Translate the workflow architecture into a working solution and gather evidence of its effectiveness.</span></span></summary><div class="ph-body"><ul><li>Develop, configure or integrate the required technology.</li><li>Establish controlled testing environments.</li><li>Evaluate individual components and end-to-end workflow performance.</li><li>Test normal conditions, exceptions and failure scenarios.</li><li>Validate human interactions and operational handoffs.</li><li>Assess performance against established acceptance criteria.</li></ul><p class="ph-out"><strong>Intended outcome:</strong> Evidence that the solution can perform its intended function within defined conditions.</p></div></details>
<details class="phase"><summary><span class="ph-n">04</span><span class="ph-t"><h3>Deploy &amp; Enable</h3><span class="ph-s">Introduce the solution into its intended operating environment with appropriate controls and support.</span></span></summary><div class="ph-body"><ul><li>Establish operational ownership and responsibilities.</li><li>Define deployment scope and capacity.</li><li>Prepare users and operators for changes to their work.</li><li>Establish monitoring, escalation and fallback procedures.</li><li>Evaluate pilot results against production readiness criteria.</li><li>Expand deployment as evidence supports increased use.</li></ul><p class="ph-out"><strong>Intended outcome:</strong> An operational solution with defined ownership, appropriate controls and evidence supporting its deployment.</p></div></details>
<details class="phase"><summary><span class="ph-n">05</span><span class="ph-t"><h3>Monitor &amp; Improve</h3><span class="ph-s">Evaluate performance over time and adapt the workflow as business needs, technology and operating conditions change.</span></span></summary><div class="ph-body"><ul><li>Monitor business and technical performance.</li><li>Evaluate adoption and human-AI interactions.</li><li>Investigate failures, exceptions and unexpected outcomes.</li><li>Monitor operating costs and resource consumption.</li><li>Reassess risks and controls as conditions change.</li><li>Identify and validate opportunities for continuous improvement.</li></ul><p class="ph-out"><strong>Intended outcome:</strong> A workflow that can be evaluated, managed and improved throughout its operational life.</p></div></details>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Human-AI interaction</p>
<h2>Designing around the strengths and limitations of people and AI</h2>
<div class="prose">
<p>The introduction of AI changes more than the technology available to an organization. It can change how people perform their work, the decisions they make and the responsibilities they hold.</p>
<p>Effective workflow design requires determining how different capabilities can contribute to the intended outcome.</p>
<p>AI may be appropriate for activities involving information extraction, classification, synthesis, pattern identification or assistance with decision-making. People may be required to provide contextual understanding, exercise judgment, resolve ambiguity or take responsibility for consequential decisions.</p>
<p>Conventional software and deterministic business rules also remain important where consistency, predictability or precise execution is required.</p>
<p>The appropriate allocation of work depends on the purpose of the workflow, the capabilities of its components and the consequences of errors or unexpected outcomes.</p>
</div>
<h3 class="sub-h">Designing the interactions</h3>
<div class="prose">
<p>Human-AI workflow architecture should consider:</p>
<ul>
<li>What information people and AI require to perform their responsibilities.</li>
<li>How work moves between people, AI agents and conventional applications.</li>
<li>Where human judgment, review or authorization is required.</li>
<li>How uncertainty, exceptions and failures are communicated.</li>
<li>Whether users can understand, challenge or correct AI-generated outcomes.</li>
<li>How the system supports effective adoption without introducing unnecessary friction.</li>
</ul>
<p>Human oversight should be designed into the workflow where it serves a meaningful operational or risk management purpose, rather than added indiscriminately.</p>
</div>
<figure class="lanes-fig">
<div class="lanes" role="group" aria-label="Illustrative workflow showing handoffs between human judgment, AI assistance and conventional software">
<div class="lane-bg l1"></div><div class="lane-bg l2"></div><div class="lane-bg l3"></div>
<div class="lane-label ll1">Human judgment &amp; accountability</div>
<div class="lane-label ll2">AI capabilities &amp; assistance</div>
<div class="lane-label ll3">Conventional software &amp; business rules</div>
<div class="step s-sw" style="grid-row:3;grid-column:2"><span class="lane-tag">Software &amp; rules</span><b>1</b><p>Receives the request and applies business rules and validation.</p><span class="handoff">Hands off to AI</span></div>
<div class="step s-ai" style="grid-row:2;grid-column:3"><span class="lane-tag">AI</span><b>2</b><p>Extracts information, classifies the request and drafts a recommendation.</p><span class="handoff">Returns to rules</span></div>
<div class="step s-sw" style="grid-row:3;grid-column:4"><span class="lane-tag">Software &amp; rules</span><b>3</b><p>Routes by rule: routine items continue, while exceptions and consequential items go to a person.</p><span class="handoff">Hands off to a person</span></div>
<div class="step s-hu" style="grid-row:1;grid-column:5"><span class="lane-tag">Human</span><b>4</b><p>Reviews the recommendation, resolves ambiguity and authorizes consequential decisions.</p><span class="handoff">Returns to software</span></div>
<div class="step s-sw" style="grid-row:3;grid-column:6"><span class="lane-tag">Software &amp; rules</span><b>5</b><p>Records the outcome, triggers the next steps and feeds measures to monitoring.</p></div>
</div>
<figcaption>An illustrative example only. Different workflows allocate responsibilities differently, depending on their purpose and the consequences of error.</figcaption>
</figure>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Governance integrated by design</p>
<h2>Matching governance to consequence</h2>
<div class="prose">
<p>Governance should help organizations make informed decisions about how AI is designed, implemented and operated.</p>
<p>The effort required to govern an AI system should reflect its purpose, complexity, operating environment and potential consequences. Applying the same level of oversight to every use of AI can create unnecessary cost and friction, while insufficient oversight can expose an organization to avoidable risks.</p>
<p>My Progressive AI Governance approach establishes a foundation of visibility, accountability and responsible use, with additional controls and evidence introduced as the significance of an AI system increases.</p>
</div>
<div class="gov-levels" role="group" aria-label="Three levels of governance with progressively increasing oversight, evidence and control">
<div class="gl gl1"><span class="gl-meter" aria-hidden="true"><i class="on"></i><i></i><i></i></span><h3>Foundational Governance</h3><p class="gl-lead">Establish organizational visibility and the basic conditions for responsible AI use.</p><p>This includes policies, inventories, ownership, acceptable use, information handling and appropriate boundaries for experimentation.</p></div>
<div class="gl gl2"><span class="gl-meter" aria-hidden="true"><i class="on"></i><i class="on"></i><i></i></span><h3>Managed AI</h3><p class="gl-lead">Introduce structured oversight for AI-enabled workflows that contribute to business operations.</p><p>This includes documented requirements, risk assessments, performance criteria, operational controls, testing, monitoring and defined responsibilities.</p></div>
<div class="gl gl3"><span class="gl-meter" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i></span><h3>Assured AI</h3><p class="gl-lead">Apply greater rigor to consequential systems where failures or unintended outcomes could have significant impacts.</p><p>This may include more extensive validation, independent review, traceability, evidence requirements, formal change controls and ongoing assurance activities.</p></div>
</div>
<p class="gl-caption">Oversight, evidence and operational control increase with the significance of the system. The levels are not organizational maturity stages: different AI systems within the same organization may call for different levels.</p>
<div class="prose">
<p>These levels represent a practical, adaptable governance approach rather than a replacement for legal requirements or formal management system standards.</p>
<p>Applicable laws, regulations, contractual obligations and organizational policies must be considered independently of the governance level assigned to a workflow.</p>
<p>My approach draws from established AI governance and risk management practices, including the NIST AI Risk Management Framework and ISO/IEC 42001, with consideration of applicable requirements such as the EU AI Act.</p>
<p class="note">Progressive AI Governance is my own working approach. It is not a certified or independently validated framework.</p>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Performance &amp; business value</p>
<h2>Connecting technical performance with business outcomes</h2>
<div class="prose">
<p>AI implementation should be evaluated against the outcomes the organization intends to achieve.</p>
<p>Technical measures are important for understanding the performance of individual AI capabilities, but they do not independently establish whether the surrounding business process has improved.</p>
<p>My approach connects business performance, workflow performance and technical performance to provide a more complete understanding of the effectiveness of a solution.</p>
</div>
<div class="layers" role="group" aria-label="Technical performance contributes to workflow performance, which contributes to business outcomes">
<div class="layer lay1"><h3>Technical Performance</h3><p class="lay-lead">Evaluate whether individual technical components perform within their defined requirements.</p><p class="lay-ex">Example measures</p><ul><li>Accuracy and task-specific evaluation results</li><li>Latency</li><li>Reliability and availability</li><li>Resource consumption</li><li>Cost per execution</li><li>Compliance with operational boundaries</li></ul></div>
<div class="lay-arrow" aria-hidden="true">&rarr;</div>
<div class="layer lay2"><h3>Workflow Performance</h3><p class="lay-lead">Evaluate how effectively the complete workflow operates.</p><p class="lay-ex">Example measures</p><ul><li>Successful workflow completion</li><li>Exception frequency</li><li>Escalation and intervention rates</li><li>Handoff effectiveness</li><li>Human review effort</li><li>Workflow reliability</li></ul></div>
<div class="lay-arrow" aria-hidden="true">&rarr;</div>
<div class="layer lay3"><h3>Business Performance</h3><p class="lay-lead">Evaluate whether the solution contributes to meaningful organizational outcomes.</p><p class="lay-ex">Example measures</p><ul><li>Process cycle time</li><li>Service quality</li><li>Operational cost</li><li>Error and rework rates</li><li>Customer experience</li><li>Capacity and throughput</li></ul></div>
</div>
<p class="gl-caption">Technical performance contributes to workflow effectiveness, which in turn contributes to business outcomes. Improvement at one level does not automatically guarantee improvement at another.</p>
<div class="prose">
<p>Measures should be selected according to the intended purpose of the system. Wherever practical, baseline performance should be established before implementation so that changes can be evaluated against meaningful evidence.</p>
<p>Performance measures should also inform decisions about deployment readiness, changes in operating capacity and continued investment in the solution.</p>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Operational readiness</p>
<h2>Establishing the conditions for dependable operations</h2>
<div class="prose">
<p>A prototype demonstrates that an idea may be technically feasible. Moving that idea into production requires evidence that it can operate effectively within its intended environment.</p>
<p>Production readiness involves understanding not only whether a system works, but also the conditions under which it works, how failures will be managed and who is responsible for its ongoing operation.</p>
<p>For AI-enabled and agentic workflows, this requires particular attention to operational boundaries, uncertainty, information quality, tool permissions, human intervention, monitoring and the management of unexpected behavior.</p>
</div>
<h3 class="sub-h">Operational readiness considerations</h3>
<ul class="ready-list">
<li>Clearly defined purpose and intended use</li>
<li>Business and technical acceptance criteria</li>
<li>Documented responsibilities and ownership</li>
<li>Operational boundaries and authorization controls</li>
<li>Evidence from testing and evaluation</li>
<li>Exception handling and fallback procedures</li>
<li>Monitoring, observability and traceability</li>
<li>Operating cost and capacity management</li>
<li>Change management and continuous evaluation</li>
</ul>
<div class="prose" style="margin-top:28px">
<p>Deployment decisions should be informed by evidence. Pilot programs provide an opportunity to evaluate performance under controlled conditions before increasing operational scope or capacity.</p>
<p>A solution should be designed not only to perform its intended function, but also to be understood, monitored, managed and improved by the organization responsible for it.</p>
<div class="actions"><a class="btn" href="/lab/">Explore Applied Workflow Research</a></div>
</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Applied research &amp; development</p>
<h2>Developing practical methods for AI transformation</h2>
<div class="prose">
<p>My ongoing research and development explores how these principles can be translated into practical tools, methodologies and working examples.</p>
<p>Current areas of exploration include agent workflow architecture, structured AI assessments, operational readiness, AI inventories and continuous evaluation.</p>
<p>These projects provide opportunities to investigate implementation challenges, evaluate design alternatives and develop methods that connect business process improvement with responsible AI implementation.</p>
</div>
<div class="grid four lab-areas" style="margin-top:28px">
<div class="area"><h3>Agent Workflow Architecture</h3></div>
<div class="area"><h3>Structured AI Assessment</h3></div>
<div class="area"><h3>AI and Agent Inventories</h3><p><a href="/lab/ai-register/">See the Agent Register &rarr;</a></p></div>
<div class="area"><h3>Operational Readiness and Continuous Evaluation</h3></div>
</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div></section>

<section class="band"><div class="wrap">
<div class="callout"><h2 style="font-size:24px;text-wrap:balance;margin:0 0 .4em">Understanding the work. Designing the workflow. Improving the outcome.</h2>
<p>AI transformation is an opportunity to reconsider how people, processes and technology work together.</p>
<p>By combining business process improvement, human-centered research, technology implementation and integrated governance, organizations can make more informed decisions about where AI belongs, how it should be implemented and how its effectiveness should be evaluated.</p>
<p>My approach is grounded in understanding the work, designing for the intended outcome and continuously improving based on evidence.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/work/">Explore My Work</a><a class="btn ghost" href="/lab/">Explore the Lab</a><a class="btn ghost" href="/contact/">Get in Touch</a></div>
</div></section>"""
page("/approach/", "My Approach | AI Transformation & Workflow Architecture | John Molendyk", "An approach to AI transformation that integrates workflow architecture, business process improvement, human-centered research, technology implementation, progressive AI governance and continuous evaluation.", approach, "/approach/")

# ---------------------------------------------------------------- about
about = f"""<section class="hero" style="padding-bottom:24px"><div class="wrap">
<p class="eyebrow">About me</p>
<h1 style="text-wrap:balance">Connecting Business, People &amp; Technology</h1>
<p class="hero-sub">AI Transformation &amp; Workflow Architect</p>
<div class="prose">
<p>Throughout my career, I have worked at the intersection of business operations, human behavior and technology. My work has focused on understanding complex problems, improving how organizations operate and translating business and human needs into practical technology solutions.</p>
<p>My experience spans business process improvement, systems implementation, product delivery and human-centered research across financial services, healthcare and technology.</p>
<p>Today, I apply these disciplines to AI transformation, workflow architecture and the implementation of systems that make effective use of both human and artificial intelligence.</p>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Professional experience</p>
<h2>A foundation built across disciplines</h2>
<p class="lede">My professional experience has developed through several complementary areas of practice. Each has strengthened my understanding of how organizations operate, how people interact with technology and what it takes to implement effective solutions.</p>
<div class="grid two xp-grid">
<div class="card xp"><h3>Business Operations &amp; Process Improvement</h3>
<p>My background in business operations and Six Sigma established a foundation in understanding how work gets done, identifying sources of inefficiency and improving process performance.</p>
<p>Working within financial services, I developed experience assessing business requirements, evaluating technology solutions, redesigning processes and addressing the operational challenges associated with systems implementation.</p>
<p>These experiences continue to inform how I approach workflow architecture, performance measurement and continuous improvement.</p>
<a class="more" href="/work/mortgage-document-governance/">Mortgage Document Governance &rarr;</a></div>
<div class="card xp"><h3>Technology Implementation &amp; Product Delivery</h3>
<p>Much of my career has involved connecting business requirements with technology capabilities.</p>
<p>Working across business and technical teams, I have supported systems integration, requirements development, solution evaluation, software testing and implementation.</p>
<p>My experience with project management, product ownership and Agile practices has strengthened my ability to connect strategic objectives with the practical decisions required to deliver effective solutions.</p>
<a class="more" href="/work/wealth-migration-continuity/">Offline Account Balances &rarr;</a></div>
<div class="card xp"><h3>Human-Centered Design &amp; Research</h3>
<p>My graduate education in Human-Computer Interaction and Design expanded my understanding of the relationship between people, technology and organizational outcomes.</p>
<p>Through research, I investigate how people work, what they need from technology and the factors that influence whether a solution becomes a meaningful part of their activities.</p>
<p>This perspective is particularly important when designing AI-enabled workflows, where the effectiveness of a system depends not only on its technical capabilities but also on how people interact with it.</p>
<a class="more" href="/work/healthcare-feedback-platform/">Digitizing Customer Feedback &rarr;</a></div>
<div class="card xp"><h3>AI Research, Implementation &amp; Adoption</h3>
<p>Building on my earlier work with emerging technologies, my research at Meta focused on voice-enabled interactions, assistant capabilities, privacy and technology adoption.</p>
<p>Working with product, design, engineering and data science teams, I helped investigate how people engage with AI-enabled capabilities, what influences adoption and where technology creates friction within existing activities.</p>
<p>This work reinforced the importance of behavioral measurement, understanding interactions within the context of complete workflows and evaluating technology against the outcomes people are trying to achieve.</p>
<a class="more" href="/work/ai-voice-privacy-research/">AI Voice, Privacy &amp; Adoption &rarr;</a></div>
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
</div></section>

<section><div class="wrap">
<p class="eyebrow">Education &amp; qualifications</p>
<h2>A multidisciplinary professional foundation</h2>
<p class="lede">My education and professional development reflect the different disciplines involved in improving business processes and implementing technology effectively.</p>
<div class="grid two qual-grid">
<div class="card qcard primary">{icon("person")}<h3>Human-Centered Design &amp; Research</h3>
<ul class="qual-list"><li class="main"><strong>Master&rsquo;s in Human-Computer Interaction and Design</strong><span>University of California, Irvine</span></li></ul></div>
<div class="card qcard primary">{icon("cog")}<h3>Business Process Improvement</h3>
<ul class="qual-list"><li class="main"><strong>Six Sigma Black Belt</strong><span>Qualtec</span></li><li><strong>B.A., Organizational Leadership</strong><span>Chapman University, Orange, CA</span></li></ul></div>
<div class="card qcard">{icon("layers")}<h3>Product &amp; Technology Delivery</h3>
<ul class="qual-list"><li><strong>Certified ScrumMaster (CSM)</strong><span>Scrum Alliance certification</span></li><li><strong>Certified Scrum Product Owner (CSPO)</strong><span>Mountain Goat Software</span></li></ul></div>
<div class="card qcard primary">{icon("shield")}<h3>AI Governance, Risk &amp; Privacy</h3>
<ul class="qual-list"><li class="main"><strong>Artificial Intelligence Governance Professional (AIGP)</strong><span>IAPP certification</span></li><li><strong>Certified Information Privacy Manager (CIPM)</strong><span>IAPP certification</span></li><li><strong>ISO/IEC 42001 Lead Implementer training</strong><span>BSI training course certificate</span></li></ul></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Technical fluency</p>
<h2>Connecting requirements with implementation</h2>
<div class="prose">
<p>Understanding technology is an important part of designing effective business processes and AI-enabled workflows.</p>
<p>My technical experience allows me to explore solutions directly, communicate with engineering and data science teams, evaluate implementation alternatives and develop working prototypes to investigate ideas.</p>
</div>
<div class="grid two tf-grid">
<div class="tf"><h3>Software &amp; Data</h3><ul><li>Python</li><li>SQL</li><li>JavaScript</li><li>HTML and CSS</li><li>Data analysis and visualization</li><li>Application prototyping</li></ul></div>
<div class="tf"><h3>Workflow Engineering &amp; Automation</h3><ul><li>Workflow design and orchestration</li><li>API and application integration</li><li>Process automation</li><li>n8n</li><li>Zapier</li><li>Microsoft Power Platform</li></ul></div>
<div class="tf"><h3>AI-Assisted Development</h3><ul><li>Large language model integration</li><li>Agentic workflow design</li><li>AI-assisted software development</li><li>Application prototyping</li><li>Testing and evaluation</li></ul></div>
<div class="tf"><h3>Systems Implementation</h3><ul><li>Business and system requirements</li><li>Solution and vendor assessment</li><li>Systems integration</li><li>Software testing</li><li>Implementation readiness</li><li>Performance measurement</li></ul></div>
</div>
<div class="actions" style="margin-top:28px"><a class="btn" href="/lab/">Explore the Lab</a></div>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Current focus</p>
<h2>Designing effective AI-enabled workflows</h2>
<div class="prose">
<p>AI introduces new opportunities to improve how organizations operate, but realizing those opportunities requires more than introducing new technology into existing processes.</p>
<p>My current work focuses on understanding where AI can provide meaningful value, designing and re-engineering workflows around human and AI capabilities, and establishing the measures and controls that support dependable operations.</p>
<p>I bring together research, process improvement, workflow engineering and technology implementation to address both the effectiveness of AI-enabled systems and the conditions required for their successful adoption.</p>
<p>Risk management, governance, privacy and continuous evaluation are integrated into this work, with the level of oversight reflecting the purpose and potential consequences of each system.</p>
</div>
<p class="focus-lbl">Areas of focus</p>
<ul class="focus-list">
<li>AI transformation and implementation</li>
<li>Workflow architecture and process re-engineering</li>
<li>Human-AI interaction and adoption</li>
<li>Agentic workflow design and evaluation</li>
<li>Business and technical performance measurement</li>
<li>Integrated risk management and AI governance</li>
</ul>
</div></section>

<section class="band"><div class="wrap">
<div class="callout"><h2 style="font-size:24px;text-wrap:balance;margin:0 0 .4em">Bringing disciplines together</h2><p>Effective technology implementation requires an understanding of business objectives, human needs, technical capabilities and operational constraints.</p><p>My approach draws from these different perspectives to help organizations design better ways of working and implement technology with greater confidence.</p></div>
<div class="actions" style="margin-top:32px"><a class="btn" href="/approach/">Explore My Approach</a><a class="btn ghost" href="/work/">View My Work</a></div>
</div></section>"""
page("/about/", "About John Molendyk | AI Transformation & Workflow Architect", "Explore John Molendyk's background in AI transformation, workflow architecture, business process improvement, human-centered research, technology implementation and integrated AI governance.", about, "/about/")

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
