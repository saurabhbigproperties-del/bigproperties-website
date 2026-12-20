"""Extra project details for landing pages: photos, prices, trends, future growth.
Prices: BIG PROPERTIES market rate where marked 'bp'; otherwise indicative ranges from public listings / portal data (dated).
"""

METRO = ("Gurugram Metro: Millennium City Centre to Cyber City",
         "Approved 28.5 km elevated line with 27 stations and a spur to Dwarka Expressway (Sector 101). Haryana cleared the Phase 2 civil works tender (Sector 9 to Cyber City) in October 2026.")
PACHGAON = ("Proposed Sector 56 to Pachgaon metro",
            "A planned 35 km corridor with about 28 stations, linking Golf Course Extension Road, Southern Peripheral Road, Dwarka Expressway, Global City and Manesar.")
GLOBAL = ("Global City (HSIIDC), Sectors 36–37B",
          "A 1,000+ acre government township of offices, retail and homes along Dwarka Expressway. An August 2026 review put Phase 1 infrastructure at about 80% complete.")
TRUMPET = ("₹923 crore Dwarka Expressway interchange",
           "NHAI's underground trumpet interchange will give signal-free access to Global City and the 121-acre Vision City in Sector 88.")
DXP = ("Dwarka Expressway, fully open",
       "The 8-lane access-controlled expressway links New Gurgaon to Dwarka, IGI Airport and Delhi, and is the main driver of prices along this corridor.")
ISBT = ("Kherki Daula transport hub (proposed)",
        "The Gurgaon-Manesar Master Plan 2031 proposes an inter-state bus terminal near Kherki Daula, close to the Dwarka Expressway / NH-48 junction.")

EXTRA = {
 "godrej-air": dict(
   imgs=["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"],
   caps=["Pool and club deck", "Landscaped central greens", "Swimming pool", "Club with vertical greens", "Double-height entrance lobby"],
   launch=("December 2018", "Phase I RERA registered 7 Dec 2018. Phases now ready to move, with later towers under construction."),
   now=("₹14,000 – ₹14,500 per sq ft", "bp", "Same rate for 2 BHK, 3 BHK, 3 BHK + utility and 4 BHK (resale, super area)."),
   bars=[("Sep 2024", 12900, "Listings average"), ("Sep 2025", 13850, "Portal average"), ("Dec 2026", 14250, "BIG PROPERTIES rate")],
   trend="Godrej Air Phase I prices rose about 62% over three years, and Sector 85 about 158% over five years, per Housing.com data (2025).",
   examples=[("2 BHK", "1,406 sq ft", "≈ ₹1.97 – 2.04 Cr"), ("3 BHK", "1,829 sq ft", "≈ ₹2.56 – 2.65 Cr"), ("3 BHK + Utility", "2,129 sq ft", "≈ ₹2.98 – 3.09 Cr"), ("4 BHK", "2,599 sq ft", "≈ ₹3.64 – 3.77 Cr")],
   rent=[("2 BHK", "₹40,000 – 45,000"), ("3 BHK", "₹50,000"), ("3 BHK + Utility", "₹55,000"), ("4 BHK", "₹60,000")],
   growth=[DXP, METRO, TRUMPET, GLOBAL, ISBT],
   map=None),
 "smartworld-gems": dict(
   imgs=[], caps=[],
   launch=("October 2021", "Launched as low-rise independent floors; possession started 2025."),
   now=("≈ ₹11,000 – ₹12,500 per sq ft", "web", "Indicative resale range from listings (late 2025). Ask us for today's verified rate."),
   bars=[("2024", 9700, "Listings average"), ("Late 2025", 11700, "Listings mid-range")],
   trend="Resale rates moved from around ₹9,700 per sq ft in 2024 to ₹11,000–12,900 by late 2025 as possession began.",
   examples=[("2.5 BHK floor", "1,067 – 1,123 sq ft", "≈ ₹1.15 – 1.35 Cr"), ("3.5 BHK floor", "1,423 – 1,500 sq ft", "≈ ₹1.55 – 1.80 Cr")],
   rent=[],
   growth=[DXP, METRO, TRUMPET, PACHGAON, ISBT],
   map=None),
 "ss-cendana": dict(
   imgs=["1.jpg", "2.jpg", "3.jpg"],
   caps=["Pools and clubhouse lawns", "Tennis court and garden walk", "Master bedroom (sample)"],
   launch=("July 2023", "Launched at about ₹8,480 per sq ft — a 1,450 sq ft 3 BHK was around ₹1.23 Cr."),
   now=("≈ ₹11,000 per sq ft (resale)", "bp", "BIG PROPERTIES resale rate. Fresh units from the builder are quoted higher, around ₹14,000 per sq ft."),
   bars=[("Launch 2023", 8480, "Launch price"), ("Dec 2026", 11000, "Resale, BIG PROPERTIES"), ("Builder today", 14000, "New booking")],
   trend="Early buyers are up about 30% on resale, while the builder's own price has risen about 65% since launch.",
   examples=[("3 BHK", "1,450 sq ft", "≈ ₹1.60 Cr resale"), ("3.5 BHK", "1,850 sq ft", "≈ ₹2.04 Cr resale")],
   rent=[],
   growth=[DXP, METRO, TRUMPET, GLOBAL, ISBT],
   map=None),
 "krisumi-waterfall-residences": dict(
   imgs=["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg", "6.jpg"],
   caps=["Waterfall Residences towers", "Japanese-style water garden", "Clubhouse", "Grand main entrance", "Banquet hall", "Triple-height tower lobby"],
   launch=("2018", "Phase 1 RERA registered in 2018; possession started in 2024."),
   now=("≈ ₹19,000 – ₹21,000 per sq ft", "web", "Indicative from portal data (2025). Ask us for today's verified rate."),
   bars=[("Q1 2025", 18750, "Portal average"), ("Q2 2025", 19150, "Portal average"), ("Asking 2025", 21000, "Builder / asking")],
   trend="Sector 36A is now among New Gurgaon's highest-priced pockets, at around ₹19,800 per sq ft on average.",
   examples=[("2 BHK (2 LDK)", "from 1,448 sq ft", "from ≈ ₹2.8 – 3.0 Cr"), ("3 BHK", "1,946 – 2,528 sq ft", "≈ ₹3.7 – 5.3 Cr"), ("4 BHK & penthouses", "up to 6,353 sq ft", "on request")],
   rent=[],
   growth=[GLOBAL, TRUMPET, ("Sector 36A link road (proposed)", "Planners are considering a 30-metre road from Sector 36A to the Central Peripheral Road for faster Dwarka Expressway access."), METRO, DXP],
   map=None),
 "ashiana-amarah": dict(
   imgs=[], caps=[],
   launch=("October 2022", "Phase 1 (224 homes) sold out on launch day — about ₹242 Cr for 3.95 lakh sq ft, roughly ₹6,100 per sq ft of saleable area."),
   now=("≈ ₹14,000 – ₹15,000 per sq ft (saleable)", "web", "Indicative resale average (mid-2025). Phase 5 (2025) is priced ₹2.49 – 2.87 Cr for 3 BHK and about ₹4.21 Cr for 4 BHK."),
   bars=[("Phase 1, 2022", 6100, "Launch (saleable basis)"), ("Mid 2025", 14750, "Resale average")],
   trend="Each new phase has launched higher than the last; resale prices have more than doubled since the 2022 launch.",
   examples=[("3 BHK + 2T", "1,000 sq ft carpet", "≈ ₹2.49 Cr (Phase 5)"), ("3 BHK + 3T", "1,205 sq ft carpet", "≈ ₹2.87 Cr (Phase 5)"), ("4 BHK + 4T + Deck", "1,444 sq ft carpet", "≈ ₹4.21 Cr (Phase 5)")],
   rent=[],
   growth=[DXP, PACHGAON, METRO, ISBT],
   map=None),
 "m3m-golf-hills": dict(
   imgs=["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg", "6.jpg", "7.jpg"],
   caps=["Towers across the golf greens", "Balcony views over central greens", "Rooftop club deck", "Resort-style pool and clubhouse", "Grand tower entrance", "Sports courts", "Clubhouse gym"],
   launch=("April 2023", "Registered sales in late 2023 were around ₹11,300 – 12,900 per sq ft."),
   now=("≈ ₹14,300 – ₹14,900 per sq ft", "web", "Indicative from portal data (2025–26). Ask us for today's verified rate."),
   bars=[("Oct 2023", 12000, "Registered sales"), ("Q2 2025", 14850, "Portal average"), ("Aug 2026", 14300, "Market average")],
   trend="Prices are up roughly 20–25% since launch, with the project still under construction (RERA possession 2031).",
   examples=[("2.5 BHK", "≈ 1,420 sq ft", "from ≈ ₹2.1 – 2.2 Cr"), ("3.5 BHK", "≈ 1,900 – 2,260 sq ft", "≈ ₹2.75 – 3.3 Cr"), ("4.5 BHK", "≈ 2,400 – 2,700 sq ft", "≈ ₹3.5 – 3.9 Cr")],
   rent=[],
   growth=[("Narangpur road upgrade", "The arterial road upgrade near Sectors 76–80 will shorten the link to NH-48 and the Southern Peripheral Road."), ("Southern Peripheral Road boom", "SPR has drawn tens of thousands of crores of new projects, pulling demand towards Sectors 76–80."), PACHGAON, METRO, ISBT],
   map="map.jpg"),
}
