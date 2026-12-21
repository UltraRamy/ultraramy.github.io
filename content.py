"""All public portfolio content. Edit here, then run: python build.py"""

SITE = "https://ultraramy.github.io"
NAME = "Ramy Ardya"
HEADLINE = "Offensive Security & Vulnerability Research"
INTRO = ("I help organizations identify and address security vulnerabilities, combining technical "
         "expertise with an understanding of business risk and impact.")

EMAIL = "mailto:ramyardya@gmail.com"
PROFILES = [
    ("HackerOne", "https://hackerone.com/ultramyofficial?type=user"),
    ("GitHub", "https://github.com/UltraRamy"),
    ("LinkedIn", "https://www.linkedin.com/in/ultramygamer/"),
]

# Ordered by severity.
FINDINGS = [
    {
        "name": "Vercel",
        "type": "Remote Code Execution (RCE)",
        "severity": "Critical",
        "cvss": None,
        "bounty": "$$$$",
        "date": ("2026-08", "August 2026"),
        "project": None,
        "disclosure": "Private report",
        "links": [("HackerOne activity", "https://hackerone.com/ultramyofficial/hacktivity?type=user")],
    },
    {
        "name": "CVE-2026-128040",
        "type": "Stored Cross-Site Scripting (XSS)",
        "severity": "High",
        "cvss": "CVSS v4.0: 8.4",
        "bounty": None,
        "date": None,
        "project": "OpenMage (magento-lts)",
        "disclosure": "Public disclosure",
        "article": "/findings/cve-2026-128040/",
        "links": [
            ("CVE record", "https://www.cve.org/CVERecord?id=CVE-2026-128040"),
            ("Security Advisory", "https://github.com/OpenMage/magento-lts/security/advisories/GHSA-m858-x59w-rmp5"),
            ("OSV record", "https://osv.dev/vulnerability/CVE-2026-128040"),
        ],
    },
]

# Ongoing roles first, then completed roles, newest first.
JOBS = [
    {
        "company": "HackerOne",
        "logo": "hackerone.png",
        "role": "Independent Security Researcher · Freelance",
        "start": ("2026-07", "July 2026"),
        "end": None,  # None renders as "Present"
        "duration": None,
        "summary": [
            "Conduct independent vulnerability research through responsible disclosure and bug bounty programs "
            "as a verified HackerOne researcher, identifying, validating, and reporting security vulnerabilities.",
        ],
        "link": ("HackerOne profile", "https://hackerone.com/ultramyofficial?type=user"),
        "projects": [],
    },
    {
        "company": "ITSEC Asia",
        "logo": "itsec.png",
        "role": "Penetration Testing Intern — Infrastructure Division",
        "start": ("2026-02", "February 2026"),
        "end": None,
        "duration": None,
        "summary": [
            "Conducted infrastructure penetration testing retests for multiple banking institutions in "
            "Indonesia, covering identity and domain infrastructure, operating systems, network services, "
            "internal applications, databases, and virtualization environments.",
            "Responsibilities included security configuration assessment, vulnerability remediation "
            "validation, and contextual risk evaluation based on exploitability and network exposure.",
        ],
        "link": None,
        "projects": [],
    },
    {
        "company": "Shipd",
        "logo": "shipd.png",
        "role": "AI Security Research Contributor · Freelance",
        "start": ("2026-04", "April 2026"),
        "end": ("2026-06", "June 2026"),
        "duration": "3 months",
        "summary": [
            "Contributed to Project Cipher as an invited freelance researcher, developing cybersecurity "
            "challenges and controlled vulnerability scenarios designed to evaluate the offensive security "
            "capabilities of AI agents.",
        ],
        "link": ("Shipd website", "https://shipd.ai/"),
        "projects": [],
    },
    {
        "company": "Aurora Solusi Perdana",
        "logo": "aurora.png",
        "role": "IT Consultant",
        "start": ("2025-07", "July 2025"),
        "end": ("2025-12", "December 2025"),
        "duration": "6 months",
        "summary": [
            "Contributed to the development and delivery of enterprise technology solutions across "
            "government and pharmaceutical sectors.",
        ],
        "link": None,
        "projects": [
            {
                "name": "BAPPENAS — Drive Management System",
                "challenge": "The existing enterprise storage system lacked granular storage management "
                             "across organizational roles and divisions.",
                "solution": "Developed an administrative dashboard for role-based upload and storage quotas, "
                            "enforcing limits without deleting existing files. Presented the solution and "
                            "User Acceptance Testing (UAT) results to client stakeholders.",
            },
            {
                "name": "CKD Otto Pharmaceuticals — IoT Monitoring Dashboard",
                "challenge": "Industrial equipment lacked a dedicated monitoring dashboard and experienced "
                             "intermittent data transmission failures.",
                "solution": "Developed a centralized monitoring dashboard that collected and processed machine "
                            "data through encrypted local network communication, with automated notifications "
                            "for data transmission failures.",
            },
        ],
    },
]

LEADERSHIP_ORG = "RISTEK — Network Security & Operating Systems (NetSOS)"
LEADERSHIP = [
    ("Lead", ("2025-03", "March 2025"), ("2026-02", "February 2026")),
    ("Member", ("2024-03", "March 2024"), ("2025-02", "February 2025")),
]

BACKGROUND = [
    "My background spans offensive security, enterprise technology, and finance. My experience in penetration "
    "testing and IT consulting is complemented by qualifications in financial analysis and financial technology.",
    "I approach security findings in the context of the affected business process, the potential operational "
    "and financial impact, and the practical priorities for remediation.",
]

EDUCATION = {
    "school": "Universitas Indonesia",
    "faculty": "Faculty of Computer Science",
    "degree": "Bachelor of Computer Science",
    "start": ("2023-07", "July 2023"),
    "end": ("2026-12", "December 2026"),
    "note": "Cum Laude · 3.5 years",
}

CERTIFICATIONS = [
    ("CompTIA Security+", "CompTIA", "Cybersecurity",
     "https://www.credly.com/badges/4180c8bc-4bd3-423b-a348-d7019dd55d61/public_url"),
    ("Financial Modeling & Valuation Analyst (FMVA)", "Corporate Finance Institute",
     "Financial analysis and valuation",
     "https://credentials.corporatefinanceinstitute.com/2e871494-f234-4c54-9705-b20a07c5848f"),
    ("FinTech Industry Professional (FTIP)", "Corporate Finance Institute", "Financial technology",
     "https://credentials.corporatefinanceinstitute.com/2d582c5e-a559-4126-b79e-f26590355982"),
]

# Not yet earned. Move to CERTIFICATIONS only once the result is confirmed.
IN_PROGRESS = [("Offensive Security Certified Professional (OSCP)", "OffSec", ("2027-03", "March 2027"))]

LANGUAGES = [("Indonesian", "Native"), ("English", "TOEFL iBT 105/120")]
OUTSIDE = "Mobile Legends: Mythic Immortal, former Global Balmond."
