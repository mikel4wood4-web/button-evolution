"""Bespoke design system definitions for Templates 06-10."""

TEMPLATES_PART2 = [
    {
        "slug": "06-animated-hover",
        "number": "06",
        "category": "Animated Hover",
        "category_ar": "حركة عند المرور",
        "brand": "Kinetic Works",
        "brand_ar": "كاينتك ووركس",
        "tagline": "Motion-first interactive design systems & digital product engineering.",
        "tagline_ar": "استوديو تفاعلي يركز على الحركة الدقيقة والاستجابة الفورية عند التمرير.",
        "industry": "Interactive Motion Studio / Digital Agency",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600&display=swap",
        "primary_btn": "051-switchline",
        "secondary_btn": "052-ink-curtain",
        "cta_btn": "055-violet-concierge",
        "tokens": {
            "--bg": "#f7f8fa",
            "--bg-elevated": "#ffffff",
            "--surface": "#ffffff",
            "--surface-2": "#eef1f5",
            "--text": "#111317",
            "--text-muted": "#555d6b",
            "--border": "#dde2ea",
            "--border-strong": "#111317",
            "--accent": "#059669",
            "--accent-2": "#111317",
            "--accent-ink": "#ffffff",
            "--success": "#059669",
            "--warning": "#d97706",
            "--danger": "#dc2626",
            "--radius": "14px",
            "--radius-sm": "8px",
            "--radius-pill": "999px",
            "--font-display": "'Syne', system-ui, sans-serif",
            "--font-body": "'Inter', system-ui, sans-serif",
            "--font-mono": "ui-monospace, monospace",
            "--shadow-card": "0 8px 24px rgba(17, 19, 23, 0.05)",
            "--shadow-hover": "0 20px 44px rgba(17, 19, 23, 0.14)",
        },
        "extra_css": """
.card, .kpi-card, .panel {
  transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.28s ease, border-color 0.28s ease;
}
.card:hover {
  transform: translateY(-6px);
  border-color: var(--text);
}
.nav-link {
  position: relative;
}
.nav-link::after {
  content: "";
  position: absolute;
  left: 12px; right: 12px; bottom: 4px; height: 2px;
  background: var(--accent);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1);
}
.nav-link:hover::after, .nav-link.active::after { transform: scaleX(1); }
.site-header { background: rgba(255, 255, 255, 0.9); backdrop-filter: blur(12px); }
""",
        "hero": {
            "eyebrow": "KINETIC INTERACTION LAB",
            "title": "Every hover tells a story. Every transition earns attention.",
            "subtitle": "Choreographed micro-interactions, curtain reveals, and responsive kinetic systems engineered at 60fps with pure CSS.",
            "cta_primary": "Open Motion Desk",
            "cta_secondary": "Test Kinetic Cards",
            "stats": [
                {"value": "16ms", "label": "Frame budget"},
                {"value": "0 KB", "label": "Animation lib"},
                {"value": "10", "label": "Hover patterns"},
            ],
        },
        "features": [
            {"title": "Ink Curtain Reveals", "desc": "Directional wipe transitions that guide visual focus cleanly without layout jitter.", "tag": "CHOREOGRAPHY"},
            {"title": "Magnetic Hover Physics", "desc": "Tuned cubic-bezier curves make cards and navigation links feel alive under the cursor.", "tag": "CURVES"},
            {"title": "Reduced-Motion Native", "desc": "Every kinetic effect gracefully steps down when users prefer reduced motion.", "tag": "A11Y"},
        ],
        "dashboard": {
            "title": "Motion Sprint Board",
            "subtitle": "Interactive prototype velocity, frame telemetry, and client handoffs",
            "kpis": {
                "7d": [
                    {"label": "Prototypes Shipped", "value": "42", "delta": "+16.7%", "up": True},
                    {"label": "Avg Frame Rate", "value": "60.0 fps", "delta": "0 drops", "up": True},
                    {"label": "Interaction Score", "value": "98 / 100", "delta": "+3 pts", "up": True},
                    {"label": "Active Clients", "value": "14", "delta": "+2", "up": True},
                ],
                "30d": [
                    {"label": "Prototypes Shipped", "value": "164", "delta": "+21.4%", "up": True},
                    {"label": "Avg Frame Rate", "value": "59.9 fps", "delta": "Stable", "up": True},
                    {"label": "Interaction Score", "value": "97 / 100", "delta": "+5 pts", "up": True},
                    {"label": "Active Clients", "value": "29", "delta": "+6", "up": True},
                ],
                "90d": [
                    {"label": "Prototypes Shipped", "value": "482", "delta": "+38.2%", "up": True},
                    {"label": "Avg Frame Rate", "value": "59.8 fps", "delta": "Stable", "up": True},
                    {"label": "Interaction Score", "value": "96 / 100", "delta": "+8 pts", "up": True},
                    {"label": "Active Clients", "value": "51", "delta": "+15", "up": True},
                ],
            },
            "chart_series": {
                "7d": [52, 61, 68, 72, 79, 86, 94],
                "30d": [46, 54, 63, 70, 77, 84, 92],
                "90d": [38, 48, 59, 68, 75, 85, 95],
            },
            "rows": [
                {"id": "KIN-01", "name": "Switchline Nav System", "owner": "Rami K.", "status": "Active", "metric": "60 fps", "updated": "3m ago"},
                {"id": "KIN-02", "name": "Ink Curtain Hero Pack", "owner": "Lina B.", "status": "Active", "metric": "60 fps", "updated": "15m ago"},
                {"id": "KIN-03", "name": "Wave Basin Checkout", "owner": "Adam S.", "status": "Review", "metric": "59 fps", "updated": "44m ago"},
                {"id": "KIN-04", "name": "Magnetic Pricing Grid", "owner": "Rami K.", "status": "Active", "metric": "60 fps", "updated": "1h ago"},
                {"id": "KIN-05", "name": "Scroll Reveal Archive", "owner": "Nour T.", "status": "Paused", "metric": "58 fps", "updated": "3h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "MOTION", "title": "Curtain Hero System", "desc": "High-impact directional reveals for agency portfolios and flagship product launches.", "price": "$1,200", "meta": "Pure CSS"},
            {"id": "c2", "category": "featured", "badge": "UI KIT", "title": "Kinetic Micro-Controls", "desc": "40 hover-responsive buttons, tabs, and toggles tuned for crisp tactile feedback.", "price": "$380", "meta": "Zero deps"},
            {"id": "c3", "category": "metrics", "badge": "BENCH", "title": "Interaction Engagement", "desc": "Users interact with 2.4x more secondary actions when clear hover affordances exist.", "price": "2.4x", "meta": "A/B Verified"},
            {"id": "c4", "category": "team", "badge": "MOTION", "title": "Rami Khoury", "desc": "Lead Motion Engineer — Designing GPU-composited transitions and kinetic typography.", "price": "In Sprint", "meta": "Beirut"},
            {"id": "c5", "category": "pricing", "badge": "AGENCY", "title": "Kinetic System License", "desc": "Commercial license for unlimited client sites plus source tokens and QA tests.", "price": "$690", "meta": "One-time"},
            {"id": "c6", "category": "team", "badge": "DESIGN", "title": "Lina Barakat", "desc": "Interaction Designer — Prototyping expressive micro-states and tactile gestures.", "price": "Online", "meta": "Toronto"},
        ],
    },
    {
        "slug": "07-ecommerce-cta",
        "number": "07",
        "category": "E-commerce & CTA",
        "category_ar": "تجارة إلكترونية ودعوة لاتخاذ إجراء",
        "brand": "Verve Market",
        "brand_ar": "فيرف ماركت",
        "tagline": "High-converting modern storefront & commerce operations.",
        "tagline_ar": "متجر إلكتروني حديث مصمم لرفع المبيعات وتحسين تجربة الشراء.",
        "industry": "Modern E-commerce / DTC Retail",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=DM+Sans:wght@400;500;600&display=swap",
        "primary_btn": "061-submit-stamp",
        "secondary_btn": "062-violet-boarding-pass",
        "cta_btn": "065-download-track",
        "tokens": {
            "--bg": "#f8f7f4",
            "--bg-elevated": "#ffffff",
            "--surface": "#ffffff",
            "--surface-2": "#f1efe9",
            "--text": "#14211e",
            "--text-muted": "#52635e",
            "--border": "#e3e0d8",
            "--border-strong": "#14453d",
            "--accent": "#d9532f",
            "--accent-2": "#14453d",
            "--accent-ink": "#ffffff",
            "--success": "#15803d",
            "--warning": "#ca8a04",
            "--danger": "#dc2626",
            "--radius": "16px",
            "--radius-sm": "10px",
            "--radius-pill": "999px",
            "--font-display": "'Plus Jakarta Sans', system-ui, sans-serif",
            "--font-body": "'DM Sans', system-ui, sans-serif",
            "--font-mono": "ui-monospace, monospace",
            "--shadow-card": "0 8px 24px rgba(20, 33, 30, 0.06)",
            "--shadow-hover": "0 18px 36px rgba(20, 69, 61, 0.12)",
        },
        "extra_css": """
.site-header { background: #ffffff; border-bottom: 1px solid var(--border); }
.hero-badge { background: rgba(20, 69, 61, 0.1); color: #14453d; }
.card-price { color: var(--accent-2); font-weight: 800; }
.card:hover { transform: translateY(-4px); border-color: var(--accent-2); }
""",
        "hero": {
            "eyebrow": "DIRECT-TO-CONSUMER COMMERCE",
            "title": "Storefronts engineered to turn curiosity into checkout.",
            "subtitle": "Crisp product merchandising, trust-first call-to-action controls, and live merchant analytics built for modern retail brands.",
            "cta_primary": "Open Store Admin",
            "cta_secondary": "Shop Featured Cards",
            "stats": [
                {"value": "4.8%", "label": "Avg conversion"},
                {"value": "1.1s", "label": "Checkout load"},
                {"value": "10", "label": "CTA buttons"},
            ],
        },
        "features": [
            {"title": "Conversion-First CTAs", "desc": "High-contrast primary actions and clear value framing lift add-to-cart rates.", "tag": "CONVERSION"},
            {"title": "Live Merchant Dashboard", "desc": "Monitor GMV, order fulfillment, and repeat customer cohorts in real time.", "tag": "COMMERCE"},
            {"title": "Merchandising Card Kit", "desc": "Product cards, bundle pricing, badges, and quick-view drawers ready for any catalog.", "tag": "CATALOG"},
        ],
        "dashboard": {
            "title": "Merchant Command",
            "subtitle": "Daily gross merchandise value, fulfillment queue, and conversion funnel",
            "kpis": {
                "7d": [
                    {"label": "Gross Sales", "value": "$84,920", "delta": "+18.4%", "up": True},
                    {"label": "Orders Fulfilled", "value": "1,412", "delta": "+12.1%", "up": True},
                    {"label": "Conversion Rate", "value": "4.82%", "delta": "+0.44%", "up": True},
                    {"label": "Avg Order Value", "value": "$60.14", "delta": "+$3.20", "up": True},
                ],
                "30d": [
                    {"label": "Gross Sales", "value": "$342,600", "delta": "+23.9%", "up": True},
                    {"label": "Orders Fulfilled", "value": "5,680", "delta": "+17.5%", "up": True},
                    {"label": "Conversion Rate", "value": "4.74%", "delta": "+0.52%", "up": True},
                    {"label": "Avg Order Value", "value": "$60.31", "delta": "+$4.10", "up": True},
                ],
                "90d": [
                    {"label": "Gross Sales", "value": "$1,084,500", "delta": "+36.2%", "up": True},
                    {"label": "Orders Fulfilled", "value": "17,920", "delta": "+29.8%", "up": True},
                    {"label": "Conversion Rate", "value": "4.68%", "delta": "+0.71%", "up": True},
                    {"label": "Avg Order Value", "value": "$60.52", "delta": "+$5.40", "up": True},
                ],
            },
            "chart_series": {
                "7d": [55, 62, 59, 71, 78, 88, 95],
                "30d": [48, 56, 65, 72, 80, 87, 94],
                "90d": [39, 49, 58, 69, 77, 86, 96],
            },
            "rows": [
                {"id": "ORD-882", "name": "Nordic Pour-Over Kit", "owner": "Sara A.", "status": "Active", "metric": "$128.00", "updated": "1m ago"},
                {"id": "ORD-883", "name": "Linen Weekender Tote", "owner": "Omar B.", "status": "Active", "metric": "$94.00", "updated": "9m ago"},
                {"id": "ORD-884", "name": "Ceramic Espresso Set", "owner": "Maha R.", "status": "Review", "metric": "$76.00", "updated": "27m ago"},
                {"id": "ORD-885", "name": "Brass Desk Organizer", "owner": "Fadi N.", "status": "Active", "metric": "$112.00", "updated": "45m ago"},
                {"id": "ORD-886", "name": "Matte Insulated Flask", "owner": "Tala K.", "status": "Paused", "metric": "$48.00", "updated": "1h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "BESTSELLER", "title": "Nordic Pour-Over Kit", "desc": "Borosilicate carafe with precision gooseneck kettle and walnut drip stand.", "price": "$128", "meta": "4.9★ (312)"},
            {"id": "c2", "category": "featured", "badge": "LIMITED", "title": "Linen Weekender Tote", "desc": "Heavyweight washed Belgian linen with reinforced leather handles and laptop sleeve.", "price": "$94", "meta": "Free shipping"},
            {"id": "c3", "category": "metrics", "badge": "CART", "title": "Checkout Recovery", "desc": "Automated 1-click boarding pass reminders recovered 24.6% of abandoned carts.", "price": "+24.6%", "meta": "Last 30 days"},
            {"id": "c4", "category": "team", "badge": "MERCHANT", "title": "Sara Al-Khatib", "desc": "Head of Merchandising — Curating everyday design objects with ethical makers.", "price": "Verified", "meta": "Amman"},
            {"id": "c5", "category": "pricing", "badge": "BUNDLE", "title": "Complete Desk Ritual", "desc": "Save 20% when bundling the Ceramic Espresso Set, Brass Organizer, and Flask.", "price": "$189", "meta": "Save $47"},
            {"id": "c6", "category": "team", "badge": "OPS", "title": "Omar Bakr", "desc": "Fulfillment Lead — Same-day dispatch across 18 regional warehouses.", "price": "Active", "meta": "Riyadh"},
        ],
    },
    {
        "slug": "08-cyberpunk-gaming",
        "number": "08",
        "category": "Cyberpunk & Gaming",
        "category_ar": "سايبربانك وألعاب",
        "brand": "Nexus Grid",
        "brand_ar": "نيكسوس غريد",
        "tagline": "Tactical esports HUD, tournament telemetry & gaming command.",
        "tagline_ar": "واجهة ألعاب وسايبربانك عالية التباين للبطولات والأنظمة التكتيكية.",
        "industry": "Esports Platform / Gaming HUD",
        "mode": "dark",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap",
        "primary_btn": "072-arcade-ignition",
        "secondary_btn": "075-voxel-console",
        "cta_btn": "071-purple-circuit-gate",
        "tokens": {
            "--bg": "#090c10",
            "--bg-elevated": "#10151d",
            "--surface": "#121822",
            "--surface-2": "#192230",
            "--text": "#f1f5f9",
            "--text-muted": "#94a3b8",
            "--border": "rgba(243, 230, 0, 0.28)",
            "--border-strong": "#f3e600",
            "--accent": "#f3e600",
            "--accent-2": "#00e5ff",
            "--accent-ink": "#090c10",
            "--success": "#22c55e",
            "--warning": "#f3e600",
            "--danger": "#ff2a55",
            "--radius": "4px",
            "--radius-sm": "2px",
            "--radius-pill": "2px",
            "--font-display": "'Chakra Petch', system-ui, sans-serif",
            "--font-body": "'Chakra Petch', system-ui, sans-serif",
            "--font-mono": "'JetBrains Mono', monospace",
            "--shadow-card": "0 0 0 1px rgba(243, 230, 0, 0.16), 0 14px 32px rgba(0, 0, 0, 0.65)",
            "--shadow-hover": "0 0 0 1px #00e5ff, 0 18px 40px rgba(0, 229, 255, 0.16)",
        },
        "extra_css": """
.card, .kpi-card, .panel, .auth-card {
  clip-path: polygon(0 0, calc(100% - 14px) 0, 100% 14px, 100% 100%, 14px 100%, 0 calc(100% - 14px));
}
.site-header { background: rgba(9, 12, 16, 0.92); border-bottom: 1px solid rgba(243, 230, 0, 0.35); }
.hero-badge { font-family: var(--font-mono); background: var(--accent); color: var(--accent-ink); font-weight: 700; }
.kpi-value, .card-price { font-family: var(--font-mono); color: var(--accent); }
.card:hover { transform: translateY(-3px); }
""",
        "hero": {
            "eyebrow": "SECTOR 08 // LIVE ARENA HUD",
            "title": "Command every match with zero-lag tactical clarity.",
            "subtitle": "Chamfered HUD containers, live tournament leaderboards, squad authentication, and arcade-grade interactive controls.",
            "cta_primary": "Enter Command HUD",
            "cta_secondary": "Inspect Loadout Cards",
            "stats": [
                {"value": "128Hz", "label": "Tick telemetry"},
                {"value": "48K", "label": "Live players"},
                {"value": "10", "label": "Cyber controls"},
            ],
        },
        "features": [
            {"title": "Chamfered HUD Geometry", "desc": "Angled tactical silhouettes inspired by cyberdecks and broadcast esports overlays.", "tag": "HUD"},
            {"title": "Live Match Telemetry", "desc": "Track squad K/D ratios, server ping, and tournament brackets in real time.", "tag": "ARENA"},
            {"title": "High-Contrast Readouts", "desc": "Acid-yellow and laser-cyan accents keep mission-critical metrics unmistakable.", "tag": "OPTICS"},
        ],
        "dashboard": {
            "title": "Arena Telemetry HUD",
            "subtitle": "Active tournament lobbies, regional server ping, and squad rankings",
            "kpis": {
                "7d": [
                    {"label": "Live Matches", "value": "1,842", "delta": "+19.5%", "up": True},
                    {"label": "Avg Server Ping", "value": "14 ms", "delta": "-3 ms", "up": True},
                    {"label": "Prize Pool Pool", "value": "$125,000", "delta": "+$25k", "up": True},
                    {"label": "Anti-Cheat Shield", "value": "99.97%", "delta": "Nominal", "up": True},
                ],
                "30d": [
                    {"label": "Live Matches", "value": "7,410", "delta": "+27.1%", "up": True},
                    {"label": "Avg Server Ping", "value": "15 ms", "delta": "-4 ms", "up": True},
                    {"label": "Prize Pool Pool", "value": "$480,000", "delta": "+$90k", "up": True},
                    {"label": "Anti-Cheat Shield", "value": "99.96%", "delta": "Nominal", "up": True},
                ],
                "90d": [
                    {"label": "Live Matches", "value": "22,900", "delta": "+45.0%", "up": True},
                    {"label": "Avg Server Ping", "value": "16 ms", "delta": "-6 ms", "up": True},
                    {"label": "Prize Pool Pool", "value": "$1,250,000", "delta": "+$310k", "up": True},
                    {"label": "Anti-Cheat Shield", "value": "99.98%", "delta": "Nominal", "up": True},
                ],
            },
            "chart_series": {
                "7d": [60, 68, 64, 79, 84, 89, 97],
                "30d": [52, 60, 69, 75, 81, 88, 95],
                "90d": [42, 54, 62, 71, 80, 90, 98],
            },
            "rows": [
                {"id": "NX-01", "name": "MENA Champions Qualifier", "owner": "Viper_07", "status": "Active", "metric": "12 ms", "updated": "LIVE"},
                {"id": "NX-02", "name": "EU-West Cyber Cup", "owner": "Kira_X", "status": "Active", "metric": "16 ms", "updated": "4m ago"},
                {"id": "NX-03", "name": "Tokyo Voxel Showdown", "owner": "Ren_99", "status": "Review", "metric": "22 ms", "updated": "17m ago"},
                {"id": "NX-04", "name": "NA Pro Scrim Lobby", "owner": "Dante_Z", "status": "Active", "metric": "14 ms", "updated": "31m ago"},
                {"id": "NX-05", "name": "Legacy Cartridge League", "owner": "Nova_K", "status": "Paused", "metric": "19 ms", "updated": "1h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "TOURNAMENT", "title": "Cyber Grid Masters", "desc": "64-squad tactical bracket with live spectator telemetry and instant replay clips.", "price": "$50K PRIZE", "meta": "Register Open"},
            {"id": "c2", "category": "featured", "badge": "GEAR", "title": "Arcade Ignition Pass", "desc": "Unlock custom HUD skins, 128Hz priority matchmaking, and verified squad badges.", "price": "$14/mo", "meta": "Season 08"},
            {"id": "c3", "category": "metrics", "badge": "RANK", "title": "Global Squad Rating", "desc": "Top 0.4% worldwide win velocity across tactical arena maps this split.", "price": "2,840 ELO", "meta": "Apex Tier"},
            {"id": "c4", "category": "team", "badge": "CAPTAIN", "title": "Zayd 'Viper' Salem", "desc": "In-Game Leader — Tactical strategist with 4 regional championship titles.", "price": "ONLINE", "meta": "Server: EU"},
            {"id": "c5", "category": "pricing", "badge": "CLAN", "title": "Esports Org License", "desc": "Dedicated scrim servers, coach replay analytics, and branded broadcast overlays.", "price": "$199/mo", "meta": "Up to 25 players"},
            {"id": "c6", "category": "team", "badge": "ANALYST", "title": "Kira Sato", "desc": "Performance Analyst — Heatmaps, economy tracking, and round-by-round VOD drills.", "price": "IN MATCH", "meta": "Server: APAC"},
        ],
    },
    {
        "slug": "09-experimental-creative",
        "number": "09",
        "category": "Experimental & Creative",
        "category_ar": "تجريبي وإبداعي",
        "brand": "Forma Studio",
        "brand_ar": "فورما ستوديو",
        "tagline": "Neo-brutalist editorial art, exhibitions & avant-garde web craft.",
        "tagline_ar": "تصميم تجريبي جريء بطابع فني وإبداعي للمعارض والوكالات.",
        "industry": "Avant-Garde Art Studio / Creative Collective",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap",
        "primary_btn": "081-heart-keepsake",
        "secondary_btn": "082-chromatic-signature",
        "cta_btn": "085-peek-orbit",
        "tokens": {
            "--bg": "#f4efe6",
            "--bg-elevated": "#fffdf9",
            "--surface": "#fffdf9",
            "--surface-2": "#ebe3d3",
            "--text": "#141414",
            "--text-muted": "#4a4640",
            "--border": "#141414",
            "--border-strong": "#141414",
            "--accent": "#1f4fff",
            "--accent-2": "#ff4d2e",
            "--accent-ink": "#ffffff",
            "--success": "#0d8a52",
            "--warning": "#d97706",
            "--danger": "#e11d48",
            "--radius": "6px",
            "--radius-sm": "4px",
            "--radius-pill": "999px",
            "--font-display": "'Space Grotesk', system-ui, sans-serif",
            "--font-body": "'Space Grotesk', system-ui, sans-serif",
            "--font-mono": "'IBM Plex Mono', monospace",
            "--shadow-card": "5px 5px 0 #141414",
            "--shadow-hover": "8px 8px 0 #1f4fff",
        },
        "extra_css": """
.card, .kpi-card, .panel, .auth-card {
  border: 2px solid #141414;
}
.site-header { background: #fffdf9; border-bottom: 2px solid #141414; }
.hero-badge {
  font-family: var(--font-mono);
  background: #ff4d2e;
  color: #ffffff;
  border: 2px solid #141414;
  box-shadow: 3px 3px 0 #141414;
}
.card:hover { transform: translate(-2px, -2px); }
.btn-outline { border: 2px solid #141414; box-shadow: 3px 3px 0 #141414; }
.btn-outline:hover { transform: translate(-1px, -1px); box-shadow: 5px 5px 0 #1f4fff; }
""",
        "hero": {
            "eyebrow": "ISSUE 09 // EXPERIMENTAL ARCHIVE",
            "title": "Break polite templates. Ship unapologetically human interfaces.",
            "subtitle": "Ink-black framing, warm newsprint paper, bold cobalt accents, and playful experimental interactions for studios and exhibitions.",
            "cta_primary": "Open Exhibition Desk",
            "cta_secondary": "Browse Art Cards",
            "stats": [
                {"value": "42", "label": "Exhibitions"},
                {"value": "12", "label": "Design awards"},
                {"value": "10", "label": "Playful buttons"},
            ],
        },
        "features": [
            {"title": "Print-Inspired Ink Rules", "desc": "Crisp 2px ink borders and hard offset shadows bring zine energy to the browser.", "tag": "EDITORIAL"},
            {"title": "Playful Micro-Delight", "desc": "Unexpected hover physics and tactile keepsake buttons reward exploration.", "tag": "DELIGHT"},
            {"title": "Exhibition-Ready Layouts", "desc": "Structured grids keep bold creative work scannable across every screen size.", "tag": "SYSTEM"},
        ],
        "dashboard": {
            "title": "Exhibition Studio",
            "subtitle": "Gallery attendance, print editions, and residency submissions",
            "kpis": {
                "7d": [
                    {"label": "Gallery Visitors", "value": "3,420", "delta": "+26.4%", "up": True},
                    {"label": "Print Editions Sold", "value": "186", "delta": "+31%", "up": True},
                    {"label": "Open Residencies", "value": "8", "delta": "+2", "up": True},
                    {"label": "Avg Dwell Time", "value": "6m 40s", "delta": "+1m 12s", "up": True},
                ],
                "30d": [
                    {"label": "Gallery Visitors", "value": "14,190", "delta": "+34.2%", "up": True},
                    {"label": "Print Editions Sold", "value": "742", "delta": "+28%", "up": True},
                    {"label": "Open Residencies", "value": "24", "delta": "+5", "up": True},
                    {"label": "Avg Dwell Time", "value": "6m 22s", "delta": "+54s", "up": True},
                ],
                "90d": [
                    {"label": "Gallery Visitors", "value": "41,800", "delta": "+52.0%", "up": True},
                    {"label": "Print Editions Sold", "value": "2,190", "delta": "+47%", "up": True},
                    {"label": "Open Residencies", "value": "64", "delta": "+19", "up": True},
                    {"label": "Avg Dwell Time", "value": "6m 10s", "delta": "+48s", "up": True},
                ],
            },
            "chart_series": {
                "7d": [45, 58, 72, 66, 81, 88, 93],
                "30d": [40, 52, 64, 70, 79, 85, 92],
                "90d": [32, 46, 59, 68, 77, 86, 95],
            },
            "rows": [
                {"id": "EX-091", "name": "Paper Cascade Installation", "owner": "Laila Z.", "status": "Active", "metric": "1,240 visits", "updated": "8m ago"},
                {"id": "EX-092", "name": "Chromatic Signature Zine", "owner": "Badr M.", "status": "Active", "metric": "250 copies", "updated": "24m ago"},
                {"id": "EX-093", "name": "Interactive Sound Wall", "owner": "Sora K.", "status": "Review", "metric": "92% tested", "updated": "51m ago"},
                {"id": "EX-094", "name": "Risograph Poster Series", "owner": "Laila Z.", "status": "Active", "metric": "180 copies", "updated": "2h ago"},
                {"id": "EX-095", "name": "Autumn Residency Open Call", "owner": "Tarek H.", "status": "Paused", "metric": "64 entries", "updated": "4h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "SHOW 01", "title": "Paper Cascade Exhibit", "desc": "Interactive kinetic sculpture blending folded printmaking with generative audio.", "price": "Free Entry", "meta": "Hall A"},
            {"id": "c2", "category": "featured", "badge": "PRINT", "title": "Issue 09 Monograph", "desc": "160-page risograph anthology featuring 10 experimental interface studies.", "price": "$42", "meta": "Signed"},
            {"id": "c3", "category": "metrics", "badge": "ARCHIVE", "title": "Open-Source Artifacts", "desc": "Every exhibition web experiment is published under MIT for community remixing.", "price": "100%", "meta": "MIT License"},
            {"id": "c4", "category": "team", "badge": "CURATOR", "title": "Laila Zaki", "desc": "Exhibition Director — Bridging print typography and experimental web craft.", "price": "In Studio", "meta": "Cairo / Berlin"},
            {"id": "c5", "category": "pricing", "badge": "WORKSHOP", "title": "Weekend Creative Lab", "desc": "Two-day hands-on workshop on expressive CSS, motion, and editorial web systems.", "price": "$180", "meta": "12 seats"},
            {"id": "c6", "category": "team", "badge": "ARTIST", "title": "Badr Mansour", "desc": "Creative Coder — Building interactive posters and browser-native instruments.", "price": "Online", "meta": "Amsterdam"},
        ],
    },
    {
        "slug": "10-modern-saas",
        "number": "10",
        "category": "Modern SaaS",
        "category_ar": "تطبيقات SaaS الحديثة",
        "brand": "Orbit Cloud",
        "brand_ar": "أوربت كلاود",
        "tagline": "Fast, crisp B2B SaaS workspace for modern engineering & product teams.",
        "tagline_ar": "منصة SaaS عصرية ونظيفة لإدارة فرق المنتجات والتحليلات.",
        "industry": "B2B SaaS / Product Analytics & Workspace",
        "mode": "light",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap",
        "primary_btn": "091-porcelain-access",
        "secondary_btn": "095-terminal-dispatch",
        "cta_btn": "093-green-document-submit",
        "tokens": {
            "--bg": "#f8fafc",
            "--bg-elevated": "#ffffff",
            "--surface": "#ffffff",
            "--surface-2": "#f1f5f9",
            "--text": "#0f172a",
            "--text-muted": "#475569",
            "--border": "#e2e8f0",
            "--border-strong": "#cbd5e1",
            "--accent": "#2563eb",
            "--accent-2": "#0f172a",
            "--accent-ink": "#ffffff",
            "--success": "#10b981",
            "--warning": "#f59e0b",
            "--danger": "#ef4444",
            "--radius": "12px",
            "--radius-sm": "8px",
            "--radius-pill": "999px",
            "--font-display": "'Inter', system-ui, sans-serif",
            "--font-body": "'Inter', system-ui, sans-serif",
            "--font-mono": "'JetBrains Mono', monospace",
            "--shadow-card": "0 1px 3px rgba(15, 23, 42, 0.05), 0 1px 2px rgba(15, 23, 42, 0.03)",
            "--shadow-hover": "0 12px 28px rgba(15, 23, 42, 0.08), 0 2px 6px rgba(37, 99, 235, 0.06)",
        },
        "extra_css": """
.site-header { background: rgba(255, 255, 255, 0.9); backdrop-filter: blur(12px); border-bottom: 1px solid var(--border); }
.card, .kpi-card, .panel, .auth-card { border: 1px solid var(--border); }
.card:hover { border-color: #93c5fd; transform: translateY(-2px); }
.hero-badge { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
""",
        "hero": {
            "eyebrow": "ENTERPRISE WORKSPACE v3",
            "title": "Ship product roadmaps with calm, measurable velocity.",
            "subtitle": "Linear-inspired clarity, real-time revenue and usage dashboards, SSO-ready authentication, and modular UI cards built for scale.",
            "cta_primary": "Open Workspace",
            "cta_secondary": "Explore UI Cards",
            "stats": [
                {"value": "12K+", "label": "Teams active"},
                {"value": "99.99%", "label": "Cloud SLA"},
                {"value": "10", "label": "SaaS controls"},
            ],
        },
        "features": [
            {"title": "High-Clarity Information Density", "desc": "Crisp borders, balanced whitespace, and tabular numbers make complex SaaS data effortless to scan.", "tag": "WORKSPACE"},
            {"title": "Role-Based Access Ready", "desc": "Clean login, signup, and SSO flows designed for enterprise onboarding.", "tag": "SECURITY"},
            {"title": "Composable Component System", "desc": "KPI tiles, pricing tiers, team cards, and tables share one predictable token layer.", "tag": "SCALE"},
        ],
        "dashboard": {
            "title": "Workspace Analytics",
            "subtitle": "Monthly recurring revenue, active seats, and deployment velocity",
            "kpis": {
                "7d": [
                    {"label": "Monthly Recurring Rev", "value": "$148,200", "delta": "+8.4%", "up": True},
                    {"label": "Active Workspaces", "value": "3,842", "delta": "+142", "up": True},
                    {"label": "Net Dollar Retention", "value": "124%", "delta": "+2.1%", "up": True},
                    {"label": "Open Support Tickets", "value": "12", "delta": "-5", "up": True},
                ],
                "30d": [
                    {"label": "Monthly Recurring Rev", "value": "$162,900", "delta": "+14.2%", "up": True},
                    {"label": "Active Workspaces", "value": "4,210", "delta": "+488", "up": True},
                    {"label": "Net Dollar Retention", "value": "126%", "delta": "+3.4%", "up": True},
                    {"label": "Open Support Tickets", "value": "34", "delta": "-14", "up": True},
                ],
                "90d": [
                    {"label": "Monthly Recurring Rev", "value": "$194,500", "delta": "+29.8%", "up": True},
                    {"label": "Active Workspaces", "value": "5,120", "delta": "+1,290", "up": True},
                    {"label": "Net Dollar Retention", "value": "128%", "delta": "+5.0%", "up": True},
                    {"label": "Open Support Tickets", "value": "89", "delta": "-31", "up": True},
                ],
            },
            "chart_series": {
                "7d": [56, 61, 67, 73, 78, 85, 92],
                "30d": [49, 57, 64, 71, 79, 86, 94],
                "90d": [40, 50, 61, 70, 80, 89, 97],
            },
            "rows": [
                {"id": "WS-901", "name": "Acme Robotics Cloud", "owner": "Yazan A.", "status": "Active", "metric": "$4,800/mo", "updated": "3m ago"},
                {"id": "WS-902", "name": "Helios FinTech Ops", "owner": "Mina R.", "status": "Active", "metric": "$3,200/mo", "updated": "11m ago"},
                {"id": "WS-903", "name": "Nordic Bio Systems", "owner": "Daniel K.", "status": "Review", "metric": "$6,400/mo", "updated": "29m ago"},
                {"id": "WS-904", "name": "Vanguard Logistics", "owner": "Sama H.", "status": "Active", "metric": "$2,900/mo", "updated": "52m ago"},
                {"id": "WS-905", "name": "Delta Retail Core", "owner": "Yazan A.", "status": "Paused", "metric": "$1,500/mo", "updated": "2h ago"},
            ],
        },
        "cards": [
            {"id": "c1", "category": "featured", "badge": "PLATFORM", "title": "Real-Time Event Stream", "desc": "Ingest millions of product events per minute with instant funnel and cohort queries.", "price": "$99/mo", "meta": "SOC2 Type II"},
            {"id": "c2", "category": "featured", "badge": "AUTOMATION", "title": "Workflow Dispatch", "desc": "Trigger webhooks, Slack digests, and billing alerts from any workspace metric.", "price": "$149/mo", "meta": "99.99% SLA"},
            {"id": "c3", "category": "metrics", "badge": "VELOCITY", "title": "Release Cadence", "desc": "Teams using Orbit Cloud ship 1.9x more weekly releases with 40% fewer rollbacks.", "price": "1.9x", "meta": "Benchmark"},
            {"id": "c4", "category": "team", "badge": "PRODUCT", "title": "Mina Rashed", "desc": "VP of Product — Leading enterprise analytics and self-serve onboarding.", "price": "Online", "meta": "San Francisco"},
            {"id": "c5", "category": "pricing", "badge": "GROWTH", "title": "Orbit Business Plan", "desc": "Unlimited dashboards, SAML SSO, audit logs, and dedicated solutions engineer.", "price": "$299/mo", "meta": "Popular"},
            {"id": "c6", "category": "team", "badge": "ENGINEERING", "title": "Daniel Kim", "desc": "Staff Infrastructure Engineer — Distributed query engine and edge caching.", "price": "Active", "meta": "Seattle"},
        ],
    },
]
