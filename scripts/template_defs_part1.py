"""Bespoke design system definitions for Templates 01-05."""

TEMPLATES_PART1 = [
    {
        "slug": "01-neon-glow",
        "number": "01",
        "category": "Neon & Glow",
        "category_ar": "نيون وإضاءة",
        "brand": "Lumina Pulse",
        "brand_ar": "لومينا بالس",
        "tagline": "Real-time signal telemetry & luminous developer workflows.",
        "tagline_ar": "منصة تتبع الإشارات الفورية وأدوات المطورين المضيئة.",
        "industry": "Developer Platform / Audio-Visual Telemetry",
        "mode": "dark",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap",
        "primary_btn": "001-prismatic-capsule",
        "secondary_btn": "003-ion-latch",
        "cta_btn": "006-aurora-sign-up",
        "tokens": {
            "--bg": "#080c14",
            "--bg-elevated": "#0f1624",
            "--surface": "#121b2d",
            "--surface-2": "#182338",
            "--text": "#eef5ff",
            "--text-muted": "#93a7c6",
            "--border": "rgba(98, 217, 255, 0.2)",
            "--border-strong": "rgba(98, 217, 255, 0.42)",
            "--accent": "#38d9ff",
            "--accent-2": "#ff6b6b",
            "--accent-ink": "#041621",
            "--success": "#2ee59d",
            "--warning": "#ffb84d",
            "--danger": "#ff5c77",
            "--radius": "14px",
            "--radius-sm": "8px",
            "--radius-pill": "999px",
            "--font-display": "'Space Grotesk', system-ui, sans-serif",
            "--font-body": "'Space Grotesk', system-ui, sans-serif",
            "--font-mono": "'JetBrains Mono', monospace",
            "--shadow-card": "0 16px 40px rgba(2, 6, 18, 0.65), inset 0 1px 0 rgba(140, 232, 255, 0.14)",
            "--shadow-hover": "0 20px 50px rgba(56, 217, 255, 0.16), inset 0 1px 0 rgba(140, 232, 255, 0.28)",
        },
        "extra_css": """
body {
  background: radial-gradient(circle at 15% 12%, rgba(56, 217, 255, 0.11), transparent 36%),
              radial-gradient(circle at 86% 18%, rgba(255, 107, 107, 0.08), transparent 32%),
              var(--bg);
}
.site-header { background: rgba(8, 12, 20, 0.84); backdrop-filter: blur(14px); }
.card, .kpi-card, .panel { border: 1px solid var(--border); position: relative; }
.card:hover { border-color: var(--border-strong); transform: translateY(-4px); }
.hero-badge { font-family: var(--font-mono); letter-spacing: 0.08em; text-transform: uppercase; font-size: 0.75rem; color: var(--accent); }
.kpi-value { font-family: var(--font-mono); }
""",
        "hero": {
            "eyebrow": "SIGNAL ENGINE v4.2",
            "title": "Build luminous interfaces that respond at sub-millisecond speed.",
            "subtitle": "Monitor live optical streams, orchestrate edge clusters, and ship precision-lit components with zero runtime overhead.",
            "cta_primary": "Launch Workspace",
            "cta_secondary": "Explore Cards",
            "stats": [
                {"value": "0.4ms", "label": "Edge latency"},
                {"value": "99.99%", "label": "Signal uptime"},
                {"value": "10", "label": "Neon components"},
            ],
        },
        "features": [
            {"title": "Optical Rim Precision", "desc": "Layered specular borders and controlled luminance calibrated for dark studio displays.", "tag": "OPTICS"},
            {"title": "Live Telemetry Stream", "desc": "Inspect node throughput, error budgets, and latency percentiles from a unified dashboard.", "tag": "METRICS"},
            {"title": "Zero-Dependency Kit", "desc": "Pure HTML, CSS, and vanilla JavaScript components ready to drop into any stack.", "tag": "CLEAN"},
        ],
        "dashboard": {
            "title": "Signal Operations",
            "subtitle": "Live cluster performance and node diagnostics",
            "kpis": {
                "7d": [
                    {"label": "Active Streams", "value": "14,820", "delta": "+12.4%", "up": True},
                    {"label": "Avg Latency", "value": "0.42ms", "delta": "-8.1%", "up": True},
                    {"label": "Packet Health", "value": "99.98%", "delta": "+0.04%", "up": True},
                    {"label": "Edge Alerts", "value": "3", "delta": "-2", "up": True},
                ],
                "30d": [
                    {"label": "Active Streams", "value": "58,410", "delta": "+24.8%", "up": True},
                    {"label": "Avg Latency", "value": "0.46ms", "delta": "-5.2%", "up": True},
                    {"label": "Packet Health", "value": "99.95%", "delta": "+0.11%", "up": True},
                    {"label": "Edge Alerts", "value": "11", "delta": "-6", "up": True},
                ],
                "90d": [
                    {"label": "Active Streams", "value": "182,900", "delta": "+41.2%", "up": True},
                    {"label": "Avg Latency", "value": "0.51ms", "delta": "-14.0%", "up": True},
                    {"label": "Packet Health", "value": "99.94%", "delta": "+0.18%", "up": True},
                    {"label": "Edge Alerts", "value": "29", "delta": "-19", "up": True},
                ],
            },
            "chart_series": {
                "7d": [42, 58, 51, 69, 74, 82, 91],
                "30d": [36, 48, 62, 57, 79, 85, 94],
                "90d": [28, 41, 53, 66, 72, 88, 96],
            },
            "rows": [
                {"id": "SIG-401", "name": "Frankfurt Optical Relay", "owner": "Tariq N.", "status": "Active", "metric": "0.38ms", "updated": "2m ago"},
                {"id": "SIG-402", "name": "Tokyo Edge Matrix", "owner": "Maya K.", "status": "Active", "metric": "0.44ms", "updated": "7m ago"},
                {"id": "SIG-403", "name": "Virginia Pulse Core", "owner": "Samir H.", "status": "Review", "metric": "0.71ms", "updated": "19m ago"},
                {"id": "SIG-404", "name": "London Mirror Bus", "owner": "Elena R.", "status": "Active", "metric": "0.41ms", "updated": "34m ago"},
                {"id": "SIG-405", "name": "Singapore Ion Gateway", "owner": "Omar Z.", "status": "Paused", "metric": "0.89ms", "updated": "1h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "CORE", "title": "Prismatic Edge Router", "desc": "Hardware-accelerated signal routing with automatic optical failover across 32 regions.", "price": "$79/mo", "meta": "99.99% SLA"},
            {"id": "c2", "category": "featured", "badge": "NEW", "title": "Ion Packet Inspector", "desc": "Decode encrypted telemetry frames in real time with zero-copy memory inspection.", "price": "$129/mo", "meta": "Sub-ms trace"},
            {"id": "c3", "category": "metrics", "badge": "METRIC", "title": "Global Throughput", "desc": "4.82 TB/s peak sustained bandwidth across luminous edge relays this week.", "price": "+28.4%", "meta": "32 Regions"},
            {"id": "c4", "category": "team", "badge": "LEAD", "title": "Tariq Nassar", "desc": "Principal Systems Architect — Designing optical telemetry pipelines and low-latency UI.", "price": "Online", "meta": "Berlin, DE"},
            {"id": "c5", "category": "pricing", "badge": "PRO", "title": "Pulse Studio Plan", "desc": "Unlimited streams, 90-day retention, custom neon alerts, and priority SRE support.", "price": "$199/mo", "meta": "Most Popular"},
            {"id": "c6", "category": "team", "badge": "DESIGN", "title": "Maya Khoury", "desc": "Lead Interaction Engineer — Crafting accessible high-contrast luminous interfaces.", "price": "Active", "meta": "Amman, JO"},
        ],
    },
    {
        "slug": "02-glassmorphism",
        "number": "02",
        "category": "Glassmorphism",
        "category_ar": "زجاج وشفافية",
        "brand": "Aether Glass",
        "brand_ar": "إيثر غلاس",
        "tagline": "Spatial wealth & cloud treasury built on translucent clarity.",
        "tagline_ar": "منصة إدارة الثروات السحابية بتصميم زجاجي شفاف وهادئ.",
        "industry": "Spatial Fintech / Cloud Treasury",
        "mode": "dark",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap",
        "primary_btn": "011-sapphire-lens",
        "secondary_btn": "015-ice-tile",
        "cta_btn": "019-aqua-aperture",
        "tokens": {
            "--bg": "#0b1724",
            "--bg-elevated": "rgba(255, 255, 255, 0.06)",
            "--surface": "rgba(255, 255, 255, 0.08)",
            "--surface-2": "rgba(255, 255, 255, 0.13)",
            "--text": "#f3f8fc",
            "--text-muted": "#b2c7d9",
            "--border": "rgba(255, 255, 255, 0.18)",
            "--border-strong": "rgba(255, 255, 255, 0.34)",
            "--accent": "#5eead4",
            "--accent-2": "#60a5fa",
            "--accent-ink": "#072129",
            "--success": "#4ade80",
            "--warning": "#fbbf24",
            "--danger": "#fb7185",
            "--radius": "20px",
            "--radius-sm": "12px",
            "--radius-pill": "999px",
            "--font-display": "'Plus Jakarta Sans', system-ui, sans-serif",
            "--font-body": "'Plus Jakarta Sans', system-ui, sans-serif",
            "--font-mono": "ui-monospace, monospace",
            "--shadow-card": "0 20px 48px rgba(4, 12, 24, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.24)",
            "--shadow-hover": "0 26px 56px rgba(4, 12, 24, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.38)",
        },
        "extra_css": """
body {
  background: radial-gradient(circle at 12% 18%, rgba(45, 212, 191, 0.24), transparent 40%),
              radial-gradient(circle at 84% 12%, rgba(59, 130, 246, 0.24), transparent 42%),
              radial-gradient(circle at 60% 88%, rgba(244, 114, 182, 0.14), transparent 42%),
              #091421;
  background-attachment: fixed;
}
.site-header, .card, .kpi-card, .panel, .auth-card, .sidebar {
  backdrop-filter: blur(22px) saturate(165%);
  -webkit-backdrop-filter: blur(22px) saturate(165%);
}
.card:hover { transform: translateY(-4px); background: rgba(255, 255, 255, 0.12); }
""",
        "hero": {
            "eyebrow": "SPATIAL TREASURY OS",
            "title": "See every liquid asset through calm, layered clarity.",
            "subtitle": "Unify multi-currency vaults, automated yield routing, and board-ready reporting inside a frosted spatial workspace.",
            "cta_primary": "Open Treasury",
            "cta_secondary": "View Glass Kit",
            "stats": [
                {"value": "$4.2B", "label": "Volume routed"},
                {"value": "48", "label": "Currencies"},
                {"value": "10", "label": "Glass controls"},
            ],
        },
        "features": [
            {"title": "Frosted Depth Hierarchy", "desc": "Balanced backdrop blur and specular inner rims keep dense financial figures effortlessly legible.", "tag": "DEPTH"},
            {"title": "Instant Liquidity Sweeps", "desc": "Schedule automated cross-account allocations with crystal-clear approval trails.", "tag": "TREASURY"},
            {"title": "Adaptive Ambient Surfaces", "desc": "Translucent panels respond gracefully across desktop monitors and mobile viewports.", "tag": "SPATIAL"},
        ],
        "dashboard": {
            "title": "Treasury Overview",
            "subtitle": "Consolidated multi-currency balances and yield positions",
            "kpis": {
                "7d": [
                    {"label": "Total Liquidity", "value": "$2,840,500", "delta": "+4.2%", "up": True},
                    {"label": "Net Yield APY", "value": "5.18%", "delta": "+0.12%", "up": True},
                    {"label": "Pending Transfers", "value": "18", "delta": "-4", "up": True},
                    {"label": "FX Savings", "value": "$12,480", "delta": "+16.3%", "up": True},
                ],
                "30d": [
                    {"label": "Total Liquidity", "value": "$3,120,900", "delta": "+9.8%", "up": True},
                    {"label": "Net Yield APY", "value": "5.24%", "delta": "+0.22%", "up": True},
                    {"label": "Pending Transfers", "value": "42", "delta": "-9", "up": True},
                    {"label": "FX Savings", "value": "$48,920", "delta": "+21.0%", "up": True},
                ],
                "90d": [
                    {"label": "Total Liquidity", "value": "$3,690,000", "delta": "+22.1%", "up": True},
                    {"label": "Net Yield APY", "value": "5.31%", "delta": "+0.35%", "up": True},
                    {"label": "Pending Transfers", "value": "104", "delta": "-18", "up": True},
                    {"label": "FX Savings", "value": "$139,400", "delta": "+33.5%", "up": True},
                ],
            },
            "chart_series": {
                "7d": [54, 59, 63, 61, 70, 76, 84],
                "30d": [45, 52, 58, 67, 73, 81, 89],
                "90d": [34, 46, 55, 64, 75, 84, 93],
            },
            "rows": [
                {"id": "VLT-201", "name": "USD Operating Reserve", "owner": "Layla M.", "status": "Active", "metric": "$1,420,000", "updated": "5m ago"},
                {"id": "VLT-202", "name": "EUR Settlement Pool", "owner": "Noah B.", "status": "Active", "metric": "€680,400", "updated": "14m ago"},
                {"id": "VLT-203", "name": "GBP Vendor Escrow", "owner": "Rami S.", "status": "Review", "metric": "£215,000", "updated": "42m ago"},
                {"id": "VLT-204", "name": "AED Regional Vault", "owner": "Dina A.", "status": "Active", "metric": "AED 940k", "updated": "1h ago"},
                {"id": "VLT-205", "name": "Treasury T-Bill Ladder", "owner": "Layla M.", "status": "Active", "metric": "$525,100", "updated": "2h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "VAULT", "title": "Sapphire Reserve Account", "desc": "Automated overnight sweeps into sovereign treasury yields with instant liquidity.", "price": "5.25% APY", "meta": "FDIC Insured"},
            {"id": "c2", "category": "featured", "badge": "FX", "title": "Zero-Spread FX Desk", "desc": "Convert across 48 currencies at live interbank rates with transparent audit logs.", "price": "0.05% fee", "meta": "Instant"},
            {"id": "c3", "category": "metrics", "badge": "FLOW", "title": "Monthly Cash Velocity", "desc": "98.4% of scheduled vendor payouts cleared within 3 minutes of approval.", "price": "+19.2%", "meta": "Auto-cleared"},
            {"id": "c4", "category": "team", "badge": "CFO", "title": "Layla Mansour", "desc": "VP of Treasury Operations — Overseeing global liquidity and compliance controls.", "price": "Verified", "meta": "Dubai, UAE"},
            {"id": "c5", "category": "pricing", "badge": "SCALE", "title": "Aether Enterprise", "desc": "Unlimited entities, custom approval policies, ERP sync, and dedicated advisor.", "price": "$349/mo", "meta": "Multi-entity"},
            {"id": "c6", "category": "team", "badge": "RISK", "title": "Noah Lindqvist", "desc": "Head of Financial Risk — Real-time hedging and multi-currency exposure modeling.", "price": "Online", "meta": "Zurich, CH"},
        ],
    },
    {
        "slug": "03-3d-physical",
        "number": "03",
        "category": "3D & Physical",
        "category_ar": "ثلاثي الأبعاد وملموس",
        "brand": "Tactile Lab",
        "brand_ar": "تاكتايل لاب",
        "tagline": "Precision hardware software with authentic physical press & depth.",
        "tagline_ar": "واجهة مستوحاة من الأجهزة الملموسة بعمق ثلاثي الأبعاد حقيقي.",
        "industry": "Industrial Design / Audio Hardware Studio",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap",
        "primary_btn": "025-ceramic-blue-cap",
        "secondary_btn": "028-ivory-return-key",
        "cta_btn": "027-safety-mushroom",
        "tokens": {
            "--bg": "#e9e6df",
            "--bg-elevated": "#f4f2ec",
            "--surface": "#f7f5f0",
            "--surface-2": "#e2dfd7",
            "--text": "#1b1c1e",
            "--text-muted": "#5c5e64",
            "--border": "#d0ccc2",
            "--border-strong": "#b6b1a4",
            "--accent": "#e5531f",
            "--accent-2": "#1d5fd6",
            "--accent-ink": "#ffffff",
            "--success": "#1c8c54",
            "--warning": "#c77d0a",
            "--danger": "#d63636",
            "--radius": "16px",
            "--radius-sm": "10px",
            "--radius-pill": "999px",
            "--font-display": "'DM Sans', system-ui, sans-serif",
            "--font-body": "'DM Sans', system-ui, sans-serif",
            "--font-mono": "'IBM Plex Mono', monospace",
            "--shadow-card": "0 6px 0 #cfc9bc, 0 12px 24px rgba(27, 28, 30, 0.10), inset 0 1px 0 #ffffff",
            "--shadow-hover": "0 8px 0 #c5bfb0, 0 18px 30px rgba(27, 28, 30, 0.14), inset 0 1px 0 #ffffff",
        },
        "extra_css": """
.card, .kpi-card, .panel, .auth-card {
  border: 1px solid #d4cfc4;
  background: linear-gradient(180deg, #faf9f5 0%, #f0ede5 100%);
}
.card:hover { transform: translateY(-2px); }
.card:active { transform: translateY(2px); box-shadow: 0 2px 0 #cfc9bc, 0 4px 10px rgba(27,28,30,0.08); }
.site-header { background: #f4f2ec; border-bottom: 2px solid #d0ccc2; }
.nav-link.active { background: #1b1c1e; color: #f7f5f0; box-shadow: 0 3px 0 #00000040; }
.hero-badge { font-family: var(--font-mono); background: #1b1c1e; color: #f7f5f0; padding: 5px 12px; border-radius: 6px; }
""",
        "hero": {
            "eyebrow": "MODEL TL-03 · INDUSTRIAL UI",
            "title": "Software that feels like machined ceramic and honest switches.",
            "subtitle": "Inspired by Dieter Rams and precision field recorders—tactile elevation, crisp mechanical feedback, and unmistakable affordances.",
            "cta_primary": "Inspect Console",
            "cta_secondary": "Browse Hardware Cards",
            "stats": [
                {"value": "2.4mm", "label": "Virtual travel"},
                {"value": "60fps", "label": "Spring physics"},
                {"value": "10", "label": "Tactile switches"},
            ],
        },
        "features": [
            {"title": "Physical Keycap Depth", "desc": "Multi-layer beveled shadows give every card and control a believable physical presence.", "tag": "CHASSIS"},
            {"title": "Mechanical Press Feedback", "desc": "Active states compress cleanly downward just like a real hardware switch.", "tag": "ACTUATION"},
            {"title": "High-Legibility Porcelain", "desc": "Warm daylight surfaces engineered to reduce glare in studio and workshop environments.", "tag": "FINISH"},
        ],
        "dashboard": {
            "title": "Production Bench",
            "subtitle": "Hardware batch assembly, QA tolerances, and firmware units",
            "kpis": {
                "7d": [
                    {"label": "Units Assembled", "value": "1,284", "delta": "+14.2%", "up": True},
                    {"label": "Pass Tolerance", "value": "99.4%", "delta": "+0.6%", "up": True},
                    {"label": "Active Benches", "value": "16 / 16", "delta": "100%", "up": True},
                    {"label": "Avg Cycle Time", "value": "4m 12s", "delta": "-18s", "up": True},
                ],
                "30d": [
                    {"label": "Units Assembled", "value": "5,410", "delta": "+19.8%", "up": True},
                    {"label": "Pass Tolerance", "value": "99.2%", "delta": "+0.4%", "up": True},
                    {"label": "Active Benches", "value": "16 / 16", "delta": "100%", "up": True},
                    {"label": "Avg Cycle Time", "value": "4m 20s", "delta": "-24s", "up": True},
                ],
                "90d": [
                    {"label": "Units Assembled", "value": "15,920", "delta": "+31.0%", "up": True},
                    {"label": "Pass Tolerance", "value": "99.1%", "delta": "+0.9%", "up": True},
                    {"label": "Active Benches", "value": "15 / 16", "delta": "94%", "up": True},
                    {"label": "Avg Cycle Time", "value": "4m 31s", "delta": "-38s", "up": True},
                ],
            },
            "chart_series": {
                "7d": [61, 66, 72, 68, 79, 85, 90],
                "30d": [50, 58, 64, 71, 77, 83, 88],
                "90d": [41, 49, 58, 66, 74, 82, 91],
            },
            "rows": [
                {"id": "HW-108", "name": "TL-03 Field Synthesizer", "owner": "Kareem F.", "status": "Active", "metric": "420 units", "updated": "6m ago"},
                {"id": "HW-109", "name": "Ceramic Encoder Dial", "owner": "Hana L.", "status": "Active", "metric": "1,150 units", "updated": "22m ago"},
                {"id": "HW-110", "name": "Ivory Mechanical Deck", "owner": "Zaid T.", "status": "Review", "metric": "180 units", "updated": "48m ago"},
                {"id": "HW-111", "name": "Anodized Audio Mixer", "owner": "Mona E.", "status": "Active", "metric": "310 units", "updated": "1h ago"},
                {"id": "HW-112", "name": "Safety Mushroom Switch", "owner": "Kareem F.", "status": "Paused", "metric": "95 units", "updated": "3h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "UNIT 01", "title": "TL-03 Field Recorder", "desc": "Machined aluminum enclosure with tactile rocker switches and 32-bit float capture.", "price": "$490", "meta": "In Stock"},
            {"id": "c2", "category": "featured", "badge": "UNIT 02", "title": "Ceramic Macro Pad", "desc": "Six hot-swappable porcelain keycaps with programmable MIDI and studio macros.", "price": "$165", "meta": "Batch #14"},
            {"id": "c3", "category": "metrics", "badge": "QA", "title": "Actuation Longevity", "desc": "Every tactile switch rated for 50 million cycles with zero wobble.", "price": "50M+", "meta": "ISO Tested"},
            {"id": "c4", "category": "team", "badge": "INDUSTRIAL", "title": "Kareem Fadel", "desc": "Lead Industrial Designer — Sculpting ceramic surfaces and acoustic enclosures.", "price": "Workshop A", "meta": "Stockholm"},
            {"id": "c5", "category": "pricing", "badge": "STUDIO", "title": "Hardware Dev Kit", "desc": "Complete CAD schematics, firmware SDK, and 5 prototype controller boards.", "price": "$890", "meta": "Ships 48h"},
            {"id": "c6", "category": "team", "badge": "FIRMWARE", "title": "Hana Lind", "desc": "Embedded DSP Engineer — Ultra-low-latency audio synthesis and USB-C MIDI.", "price": "Online", "meta": "Munich"},
        ],
    },
    {
        "slug": "04-gradient-mesh",
        "number": "04",
        "category": "Gradient & Mesh",
        "category_ar": "تدرجات وشبكات",
        "brand": "Chroma Flow",
        "brand_ar": "كروما فلو",
        "tagline": "Fluid chromatic brand systems & creative campaign studio.",
        "tagline_ar": "استوديو إبداعي للتدرجات اللونية السلسة والهويات البصرية.",
        "industry": "Creative AI / Brand Design Studio",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap",
        "primary_btn": "031-spectrum-bevel",
        "secondary_btn": "037-sunset-ribbon",
        "cta_btn": "034-botanical-current",
        "tokens": {
            "--bg": "#faf8f5",
            "--bg-elevated": "#ffffff",
            "--surface": "#ffffff",
            "--surface-2": "#f3eff7",
            "--text": "#171421",
            "--text-muted": "#5d5670",
            "--border": "rgba(23, 20, 33, 0.10)",
            "--border-strong": "rgba(23, 20, 33, 0.22)",
            "--accent": "#ff5e4d",
            "--accent-2": "#0ea5a4",
            "--accent-ink": "#ffffff",
            "--success": "#10b981",
            "--warning": "#f59e0b",
            "--danger": "#ef4444",
            "--radius": "22px",
            "--radius-sm": "12px",
            "--radius-pill": "999px",
            "--font-display": "'Outfit', system-ui, sans-serif",
            "--font-body": "'Plus Jakarta Sans', system-ui, sans-serif",
            "--font-mono": "ui-monospace, monospace",
            "--shadow-card": "0 14px 36px rgba(23, 20, 33, 0.07), 0 2px 6px rgba(23, 20, 33, 0.04)",
            "--shadow-hover": "0 22px 46px rgba(255, 94, 77, 0.14), 0 4px 12px rgba(14, 165, 164, 0.10)",
        },
        "extra_css": """
body {
  background: radial-gradient(circle at 8% 10%, rgba(255, 140, 105, 0.18), transparent 36%),
              radial-gradient(circle at 90% 14%, rgba(45, 212, 191, 0.18), transparent 38%),
              radial-gradient(circle at 50% 92%, rgba(251, 191, 36, 0.16), transparent 40%),
              var(--bg);
}
.site-header { background: rgba(255, 255, 255, 0.82); backdrop-filter: blur(16px); }
.hero-visual {
  background: linear-gradient(135deg, #fff1eb 0%, #e6faf8 52%, #fef3dc 100%);
}
.card:hover { transform: translateY(-5px); }
""",
        "hero": {
            "eyebrow": "CHROMATIC DESIGN STUDIO",
            "title": "Turn fluid color geometry into unforgettable digital products.",
            "subtitle": "Compose harmonious gradient meshes, interactive brand guidelines, and campaign landing pages in one radiant workspace.",
            "cta_primary": "Open Studio",
            "cta_secondary": "Explore Palettes",
            "stats": [
                {"value": "320+", "label": "Brand launches"},
                {"value": "4.9★", "label": "Client rating"},
                {"value": "10", "label": "Mesh buttons"},
            ],
        },
        "features": [
            {"title": "Organic Mesh Canvases", "desc": "Multi-point radial blends engineered for airy daylight legibility without visual clutter.", "tag": "COLOR"},
            {"title": "Campaign Asset Pipeline", "desc": "Track brand sprints, creative reviews, and export-ready assets from one dashboard.", "tag": "WORKFLOW"},
            {"title": "Expressive Motion Curves", "desc": "Smooth chromatic hover states that reward curiosity while honoring reduced-motion settings.", "tag": "MOTION"},
        ],
        "dashboard": {
            "title": "Creative Studio Pulse",
            "subtitle": "Active brand campaigns, asset approvals, and engagement lift",
            "kpis": {
                "7d": [
                    {"label": "Active Campaigns", "value": "24", "delta": "+5", "up": True},
                    {"label": "Assets Shipped", "value": "318", "delta": "+22.1%", "up": True},
                    {"label": "Avg Conversion Lift", "value": "+34.6%", "delta": "+4.1%", "up": True},
                    {"label": "Review Turnaround", "value": "3.2h", "delta": "-28%", "up": True},
                ],
                "30d": [
                    {"label": "Active Campaigns", "value": "68", "delta": "+14", "up": True},
                    {"label": "Assets Shipped", "value": "1,290", "delta": "+29.4%", "up": True},
                    {"label": "Avg Conversion Lift", "value": "+37.2%", "delta": "+6.4%", "up": True},
                    {"label": "Review Turnaround", "value": "3.0h", "delta": "-31%", "up": True},
                ],
                "90d": [
                    {"label": "Active Campaigns", "value": "194", "delta": "+41", "up": True},
                    {"label": "Assets Shipped", "value": "3,840", "delta": "+44.0%", "up": True},
                    {"label": "Avg Conversion Lift", "value": "+39.8%", "delta": "+9.2%", "up": True},
                    {"label": "Review Turnaround", "value": "2.8h", "delta": "-36%", "up": True},
                ],
            },
            "chart_series": {
                "7d": [48, 56, 65, 62, 74, 83, 92],
                "30d": [40, 51, 59, 68, 76, 86, 95],
                "90d": [31, 44, 57, 69, 78, 88, 97],
            },
            "rows": [
                {"id": "CMP-01", "name": "Solstice Summer Launch", "owner": "Nadia K.", "status": "Active", "metric": "94% ready", "updated": "4m ago"},
                {"id": "CMP-02", "name": "Botanical Packaging Kit", "owner": "Yusuf A.", "status": "Active", "metric": "100% done", "updated": "18m ago"},
                {"id": "CMP-03", "name": "Aurora Rebrand Deck", "owner": "Clara V.", "status": "Review", "metric": "78% ready", "updated": "39m ago"},
                {"id": "CMP-04", "name": "Mint Dispatch Microsite", "owner": "Sami D.", "status": "Active", "metric": "88% ready", "updated": "1h ago"},
                {"id": "CMP-05", "name": "Sunset Motion Reel", "owner": "Nadia K.", "status": "Paused", "metric": "52% ready", "updated": "2h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "IDENTITY", "title": "Chromatic Brand System", "desc": "Complete color tokens, mesh backdrops, typography scale, and interactive web templates.", "price": "$2,400", "meta": "2-week sprint"},
            {"id": "c2", "category": "featured", "badge": "LAUNCH", "title": "Interactive Product Microsite", "desc": "Responsive storytelling pages engineered for product drops and creative showcases.", "price": "$3,200", "meta": "Full code"},
            {"id": "c3", "category": "metrics", "badge": "IMPACT", "title": "Engagement Uplift", "desc": "Average +38% time-on-page across Chroma Flow client redesigns in Q4.", "price": "+38.0%", "meta": "Verified"},
            {"id": "c4", "category": "team", "badge": "DIRECTOR", "title": "Nadia Karimi", "desc": "Creative Director — Leading chromatic art direction and interactive brand worlds.", "price": "Available", "meta": "Paris, FR"},
            {"id": "c5", "category": "pricing", "badge": "RETAINER", "title": "Studio Partner Pass", "desc": "Dedicated senior designer, weekly design drops, and unlimited component iterations.", "price": "$4,500/mo", "meta": "2 spots left"},
            {"id": "c6", "category": "team", "badge": "MOTION", "title": "Yusuf Al-Mansoor", "desc": "Interactive Technologist — Translating expressive color studies into crisp CSS.", "price": "Online", "meta": "London, UK"},
        ],
    },
    {
        "slug": "05-minimal-luxury",
        "number": "05",
        "category": "Minimal & Luxury",
        "category_ar": "بسيط وفاخر",
        "brand": "Maison Véra",
        "brand_ar": "ميزون فيرا",
        "tagline": "Architectural minimalism & bespoke editorial hospitality.",
        "tagline_ar": "فخامة هادئة وتصميم معماري بسيط للعلامات الراقية.",
        "industry": "Luxury Atelier / Architectural Hospitality",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
        "primary_btn": "041-obsidian-invitation",
        "secondary_btn": "042-ink-seal",
        "cta_btn": "045-amethyst-stationery",
        "tokens": {
            "--bg": "#f6f3ee",
            "--bg-elevated": "#fbf9f6",
            "--surface": "#ffffff",
            "--surface-2": "#efeae1",
            "--text": "#181614",
            "--text-muted": "#665e55",
            "--border": "#e2dad0",
            "--border-strong": "#c4b6a4",
            "--accent": "#8c6b3f",
            "--accent-2": "#181614",
            "--accent-ink": "#ffffff",
            "--success": "#2e6f56",
            "--warning": "#9c6d24",
            "--danger": "#9b3434",
            "--radius": "4px",
            "--radius-sm": "2px",
            "--radius-pill": "2px",
            "--font-display": "'Cormorant Garamond', Georgia, serif",
            "--font-body": "'Inter', system-ui, sans-serif",
            "--font-mono": "ui-monospace, monospace",
            "--shadow-card": "0 1px 2px rgba(24, 22, 20, 0.04)",
            "--shadow-hover": "0 16px 36px rgba(24, 22, 20, 0.08)",
        },
        "extra_css": """
h1, h2, h3, .brand-name { font-family: var(--font-display); font-weight: 600; letter-spacing: -0.01em; }
h1 { font-size: clamp(2.6rem, 5vw, 4.2rem); line-height: 1.04; }
.site-header { background: rgba(246, 243, 238, 0.92); backdrop-filter: blur(10px); border-bottom: 1px solid var(--border); }
.hero-badge { letter-spacing: 0.22em; text-transform: uppercase; font-size: 0.72rem; color: var(--accent); background: transparent; border: none; padding: 0; }
.card, .kpi-card, .panel { border: 1px solid var(--border); background: var(--surface); }
.card:hover { border-color: var(--accent); transform: translateY(-2px); }
.btn-outline { letter-spacing: 0.12em; text-transform: uppercase; font-size: 0.78rem; }
""",
        "hero": {
            "eyebrow": "ATELIER COLLECTION · MMXXVI",
            "title": "Quiet precision crafted for enduring maisons.",
            "subtitle": "Editorial restraint, warm limestone tones, and bespoke digital salons for private clients, galleries, and architectural residences.",
            "cta_primary": "Enter Private Salon",
            "cta_secondary": "View Dossier",
            "stats": [
                {"value": "18", "label": "Global salons"},
                {"value": "1994", "label": "Founded"},
                {"value": "10", "label": "Atelier seals"},
            ],
        },
        "features": [
            {"title": "Editorial Proportions", "desc": "Generous margins and classical serif hierarchy elevate every photograph and statement.", "tag": "CRAFT"},
            {"title": "Private Client Concierge", "desc": "Manage appointments, bespoke commissions, and provenance records with quiet clarity.", "tag": "SALON"},
            {"title": "Timeless Materiality", "desc": "Alabaster, obsidian ink, and muted champagne bronze calibrated for effortless reading.", "tag": "PALETTE"},
        ],
        "dashboard": {
            "title": "Maison Ledger",
            "subtitle": "Private commissions, salon appointments, and archive provenance",
            "kpis": {
                "7d": [
                    {"label": "Private Commissions", "value": "34", "delta": "+6", "up": True},
                    {"label": "Salon Valuation", "value": "$640,000", "delta": "+11.2%", "up": True},
                    {"label": "VIP Appointments", "value": "19", "delta": "+4", "up": True},
                    {"label": "Client Retention", "value": "97.8%", "delta": "+0.9%", "up": True},
                ],
                "30d": [
                    {"label": "Private Commissions", "value": "128", "delta": "+18", "up": True},
                    {"label": "Salon Valuation", "value": "$2,480,000", "delta": "+15.6%", "up": True},
                    {"label": "VIP Appointments", "value": "74", "delta": "+12", "up": True},
                    {"label": "Client Retention", "value": "98.1%", "delta": "+1.2%", "up": True},
                ],
                "90d": [
                    {"label": "Private Commissions", "value": "362", "delta": "+49", "up": True},
                    {"label": "Salon Valuation", "value": "$7,120,000", "delta": "+24.3%", "up": True},
                    {"label": "VIP Appointments", "value": "218", "delta": "+31", "up": True},
                    {"label": "Client Retention", "value": "98.4%", "delta": "+1.7%", "up": True},
                ],
            },
            "chart_series": {
                "7d": [58, 62, 64, 70, 75, 81, 86],
                "30d": [52, 57, 63, 69, 74, 82, 89],
                "90d": [44, 51, 59, 67, 76, 85, 92],
            },
            "rows": [
                {"id": "MV-01", "name": "Villa Como Limestone Suite", "owner": "Claire D.", "status": "Active", "metric": "$185,000", "updated": "12m ago"},
                {"id": "MV-02", "name": "Kyoto Tea Pavilion Study", "owner": "Kenji T.", "status": "Active", "metric": "$142,000", "updated": "35m ago"},
                {"id": "MV-03", "name": "Geneva Private Gallery", "owner": "Salma H.", "status": "Review", "metric": "$210,000", "updated": "1h ago"},
                {"id": "MV-04", "name": "Paris Salon Exhibition", "owner": "Claire D.", "status": "Active", "metric": "$98,500", "updated": "2h ago"},
                {"id": "MV-05", "name": "Archive Monograph Print", "owner": "Luc M.", "status": "Paused", "metric": "$44,000", "updated": "4h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "EDITION I", "title": "Travertine Dining Table", "desc": "Hand-honed Roman travertine sculpted in limited numbered editions of twelve.", "price": "$14,800", "meta": "Made to order"},
            {"id": "c2", "category": "featured", "badge": "EDITION II", "title": "Obsidian Brass Lamp", "desc": "Brushed bronze stem paired with warm alabaster diffuser for quiet evening light.", "price": "$3,200", "meta": "Numbered"},
            {"id": "c3", "category": "metrics", "badge": "ARCHIVE", "title": "Provenance Registry", "desc": "Every commissioned piece is digitally sealed with craftsperson lineage.", "price": "1,420", "meta": "Certified"},
            {"id": "c4", "category": "team", "badge": "FOUNDER", "title": "Claire Delacroix", "desc": "Principal Architect — Curating tactile spaces across Milan, Paris, and Kyoto.", "price": "By Invite", "meta": "Paris"},
            {"id": "c5", "category": "pricing", "badge": "BESPOKE", "title": "Private Residence Advisory", "desc": "Full architectural curation, material sourcing, and custom furniture commissioning.", "price": "Inquire", "meta": "Q3 Availability"},
            {"id": "c6", "category": "team", "badge": "CURATOR", "title": "Salma Haddad", "desc": "Head of Material Archive — Sourcing rare stone, linen, and patinated metals.", "price": "Salon Open", "meta": "Milan"},
        ],
    },
]
