index_path = r"C:\Users\naren\.gemini\antigravity\scratch\psg-cse-digital-hub\index.html"

with open(index_path, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add AI Work Mode meta & JSON-LD to <head>
head_target = '<meta content="width=device-width, initial-scale=1.0" name="viewport"/>'
head_replacement = """<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
  <meta name="ai-work-mode" content="active"/>
  <meta name="llms-txt" content="/llms.txt"/>
  <link rel="alternate" type="text/plain" href="/llms.txt" title="LLM Documentation"/>
  <!-- Machine-Readable Schema for AI Agents & Search Crawlers -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "EducationalOrganization",
    "name": "PSG College of Technology — Department of Computer Science and Engineering",
    "url": "https://endif-alleged-attempt-seat.trycloudflare.com",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "Peelamedu, Coimbatore",
      "addressRegion": "Tamil Nadu",
      "postalCode": "641004",
      "addressCountry": "IN"
    },
    "mentor": {
      "@type": "Person",
      "name": "Mr. Roopak C M",
      "jobTitle": "Assistant Professor",
      "identifier": "AICTE: 1-422722650, AU-FIN: 2666781996"
    },
    "developer": {
      "@type": "Person",
      "name": "Narayanan S",
      "identifier": "GitHub: Naren2309"
    }
  }
  </script>"""

if head_target in html and 'ai-work-mode' not in html:
    html = html.replace(head_target, head_replacement)
    print("Added AI metadata & JSON-LD schema to <head>")

# 2. Add visible Work Mode badge next to Academic Year Live
badge_target = """<div class="text-label-sm font-label-sm bg-surface-container px-3 py-1 rounded-full text-primary border border-outline-variant/40 hidden sm:flex items-center gap-1.5">

<span class="w-2 h-2 rounded-full bg-emerald-600 animate-pulse"></span>

          Academic Year 2024–2025 Live

        </div>"""

badge_replacement = """<div class="flex items-center gap-2">
        <a href="/work-mode.html" target="_blank" class="text-label-sm font-label-sm bg-emerald-50 hover:bg-emerald-100 text-emerald-800 px-3 py-1 rounded-full border border-emerald-300 hidden sm:flex items-center gap-1.5 transition-colors shadow-sm font-semibold" title="View Machine-Readable AI Work Mode & Architecture Specification">
          <span class="w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span>
          <span>Work Mode: Active ↗</span>
        </a>

        <div class="text-label-sm font-label-sm bg-surface-container px-3 py-1 rounded-full text-primary border border-outline-variant/40 hidden sm:flex items-center gap-1.5">

<span class="w-2 h-2 rounded-full bg-emerald-600 animate-pulse"></span>

          Academic Year 2024–2025 Live

        </div>
      </div>"""

if badge_target in html:
    html = html.replace(badge_target, badge_replacement)
    print("Added visible Work Mode badge to top sub-bar")

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Work mode successfully integrated into index.html!")
