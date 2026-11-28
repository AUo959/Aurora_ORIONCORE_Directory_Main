
# Deep Research: How Worldbuilding Projects Handle Space Station Locations

**Timestamp: 2026-02-08 09:33 UTC-05**  
**Anchor: EOS_SEED_ORION | Ethics: Picard_Delta_3**

---

## Overview

This research surveys seven established worldbuilding traditions to extract patterns for formalizing Orion Station's L1 physical layout and L2 GUMAS galactic geography. Each tradition solves the same core problem: how to give a fictional spatial structure enough internal consistency that creators, players, or audiences can navigate it without contradictions, while leaving room for organic growth.

---

## Babylon 5: Color-Coded Sectors with Azimuthal Subdivision

Babylon 5 remains one of the most thoroughly documented fictional stations. Its habitation cylinder is divided into **six color-coded sectors** (Blue, Red, Green, Brown, Grey, Yellow), each with a distinct functional identity[^44]. The rotating carousel is further subdivided into **36 azimuthal regions** along 10-degree lines relative to the station core[^44]. This gives a simple two-coordinate address: **sector color + level number**, producing labels like "Blue-3," "Red-5," or "Grey-16" that appear on physical placards at corridor intersections[^44][^46].

Directional vocabulary uses four terms: **spinward** (direction of rotation), **retrograde** (against rotation), **forward** (toward the command sphere), and **aft** (toward the power plant)[^44]. This eliminates the ambiguity of "left" and "right" in a rotating cylinder. The corridors themselves carry **color-coded stripes** matching their sector, so a crew member in a hurry can glance at the wall to know roughly where they are[^44].

Yellow Sector is the critical edge case: it covers all **non-rotating zero-gravity** sections—the spinal cargo facility, variable-gravity labs, the fusion core, and fuel tanks[^44]. This is directly analogous to Orion's non-rotating core, and B5's solution is instructive: treat the non-rotating section as a single named zone with its own internal address scheme rather than forcing it into the rotating grid.

A worldbuilding detail worth noting: Brown and Grey Sectors were **deliberately left unfinished** in the station's backstory due to budget cuts[^44]. This created "Downbelow," an organic underclass area that became one of the show's richest narrative spaces. The lesson is that **incompleteness is itself a location feature**—gaps in the grid generate story.

### Key takeaway for Orion
A color-or-name-coded sector system with azimuthal subdivision and a fixed directional vocabulary (spinward/retrograde/forward/aft) would instantly resolve Orion's current ad-hoc labeling (7-Alpha, 8-Alpha, 12-Bravo) into a coherent scheme.

---

## Deep Space Nine: Concentric Rings with Functional Layering

DS9's Cardassian-built station uses a **concentric ring architecture**: a central core (Ops at top, Promenade below), an inner **habitat ring** connected by crossover bridges, and an outer **docking ring** connected to pylons[^63][^69]. Location addressing is simpler than B5—areas are identified by **ring name + functional zone** (e.g., "Habitat Ring, Level 12" or "Docking Pylon 3")[^72].

The Promenade is the station's social and commercial heart, forming a **circular thoroughfare around the upper core** lined with shops, the security office, and Quark's bar[^62][^69]. This demonstrates a principle: **social-gravity locations** (where people naturally gather) deserve named, memorable identities separate from the engineering grid. On Orion, "The Dome" (observation lounge) and the galley already serve this role.

DS9's modular design allowed for **expansion and adaptation**, with schematics showing how different areas could be repurposed as the station changed hands from Cardassian to Federation control[^66]. The station's Technical Manual provides detailed blueprint-level documentation including cross-sections and illustrated plans of key areas[^65].

### Key takeaway for Orion
Concentric organization (core → ring → exterior) with named functional zones and explicit crossover/transition points between zones is a proven, intuitive structure. Orion already has this (core + habitat ring); formalizing the transition points (ring-to-core junctions, docking bay entries) would complete the scheme.

---

## The Expanse: Swivel-Gravity Compartments and Industrial Realism

Tycho Station from *The Expanse* is a ring-and-sphere hybrid: a **manufacturing dome** (half-kilometer sphere) ringed by **two counter-rotating habitation rings** housing 15,000 workers and their families[^95]. Its most distinctive feature is a **compartment swivel system** that allows chambers to reorient when the rings stop spinning, switching from spin-gravity to thrust-gravity[^95].

Tycho's sections are grouped by broad function: the **habitat ring** (docks, offices, civilian life) and the **construction dome** (engineering, auxiliary engineering, the fusion reactor)[^95]. This is a coarser naming scheme than B5's—more like DS9's ring-based approach—but it works because the station's narrative role is as a **workplace**, not a diplomatic hub, so the distinction between "where you live" and "where you build" is the primary axis.

Ceres Station in the same universe demonstrates a different pattern: tunnels carved into an asteroid in **concentric layers**, where gravity varies by depth (stronger near the surface, weaker toward the center)[^98]. This creates a natural socioeconomic gradient—wealthier residents live in higher-gravity "upper" levels, while poorer populations settle in the low-g inner tunnels.

### Key takeaway for Orion
The swivel/dual-gravity concept is directly relevant since Orion has a rotating ring (0.3g) and a zero-g core. Explicitly documenting **how and where the gravity transition occurs** (the ring-core junction) would add both realism and narrative potential. Ceres's depth-as-status gradient is a pattern GUMAS could apply to L2 faction polities.

---

## Elite Dangerous: Economy-Driven Interior Typologies

Elite Dangerous implements three main station geometries (Coriolis, Ocellus, Orbis) with **six interior types** determined by the system's economy and population: Standard/Industrial, Wealthy/Service, Tourism, Refinery/Extraction, High Tech, and Agriculture[^68]. Each type changes the visual flavor and available services but not the fundamental layout.

The Coriolis station is a cube-like structure where the **exterior features inverted skyscrapers** with penthouses looking out into space[^74]. Fan calculations estimate a single Coriolis could house millions of people across roughly 2,000 square kilometers per face, with dense housing, social areas, and industrial zones layered through the structure[^71].

The important pattern here is **economy as location modifier**: the same structural template produces very different experiential spaces depending on what the station *does*. This is directly applicable to GUMAS L2 factions—a Zyphari Compact station (corporate oligarchy) and a Vorran Clans station (clan confederation) could share the same structural grammar but feel completely different based on their economic and cultural parameters.

### Key takeaway for Orion
L2 faction "locations" don't need physical coordinates—they need **typological descriptors** (economy type, population density, cultural flavor) that the simulation engine can use to generate consistent narrative details.

---

## Space Station 13: Department-Based Zoning with Adjacency Rules

Space Station 13 (SS13) takes a **gameplay-first** approach to station design. Its maps organize space around **departments** (Security, Medical, Engineering, Research, Command, Cargo, Botany, Chapel, Arrivals, Escape)[^91][^94]. Different map variants (BoxStation, Tramstation, Oshan) rearrange these departments but consistently follow **adjacency rules**: Command is centralized, Medical is near Science (for genetics), Security is near Cargo, Botany is near Medical (for chemistry)[^100].

In SS13's codebase, every tile belongs to an **Area** object that links it to power systems (APCs), atmospheric control, and gameplay mechanics[^97]. The construction workflow is structured as: **skeleton (walls/floors) → objects (machinery) → area placement → wiring → detail work**[^97]. This layered approach means the functional identity of a space is defined *after* its physical boundaries, not simultaneously.

The adjacency rules encode a deeper insight: **locations are defined as much by what they're near as by what they contain**. A medical bay next to the science wing enables one kind of story; the same medical bay isolated at the end of a corridor enables a very different one.

### Key takeaway for Orion
Formalizing adjacency relationships—what is near what, and what transition points connect them—is as important as naming the locations themselves. An "adjacency map" would complement a deck plan.

---

## NASA / ISS: Modular Racks, Quiet/Active Zoning, and Orientation Labels

The International Space Station's design philosophy rests on four principles: **modularity, maintainability, reconfigurability, and accessibility**[^112]. Interior layout uses the **International Standard Payload Rack (ISPR)**—refrigerator-sized standardized cabinets organized in groups of four around a square corridor cross-section[^116].

For the proposed Cis-Lunar Deep Space Habitat, NASA designers divided habitation functions into **"quiet" areas** (crew quarters, hygiene) and **"active" areas** (galley, wardroom, maintenance workstations), with explicit separation between public and private space[^116]. Orientation within modules uses arbitrary but consistent labels: **deck, overhead, port, starboard**—even though in microgravity "up" is a convention, not a physical reality[^116].

The **Random Access Frame (RAF)** concept is particularly interesting: corridor space and work volume are created on-the-fly by shuttling frame units out of the way during operations[^116]. This means the interior layout is *dynamic*—a corridor can become a workspace and back again. Safety design follows a **decentralized "safe haven" model**, where each module contains emergency provisions for the full crew rather than relying on a single centralized shelter[^119].

NASA's **Human Integration Design Handbook (HIDH)** provides guidance on crew interface with workstations, architecture, habitation facilities, and EVA systems[^113]. Chapter 8 specifically covers architecture—overall spacecraft size, configuration, and layout of locations—while emphasizing design cautions, applicable gravity environments, and conditions under which design features are appropriate[^113].

### Key takeaway for Orion
The quiet/active zoning principle, the standardized rack/module approach, and decentralized safety havens are all directly applicable and would add plausibility. Orion's 12 emergency shelters already fit the safe-haven model; documenting them as "one per sector" would formalize this.

---

## Tabletop RPGs: Procedural Generation and Gazetteer Formats

### Mothership RPG
Mothership uses a **"1 hull = 1 square"** philosophy where ship/station maps are drawn by outlining total hull, filling in functional rooms, and connecting them with corridors[^70]. Doors and airlocks are marked explicitly because depressurization events are core gameplay. The *Dead Planet* supplement provides random derelict ship generation tables, and *A Pound of Flesh* covers space station construction[^76].

### Stars Without Number
SWN generates galactic sectors on an **8×10 grid** with ~21–30 systems, each containing planets, moons, and stations[^115]. Factions are drawn over territory with borders placed through isolation points (wide jumps, low-tech worlds, black holes)[^121]. The community recommendation is to start sparse and fill in detail only where players interact—**progressive disclosure of location detail**[^121].

### World Anvil (Tool)
World Anvil organizes worldbuilding through **nested categories** in a parent/child hierarchy where "x contains y"[^86][^89]. Common structures include: Geographic Area → Region → Settlement → Building, or for space settings: Solar System → Planet → Station → Section[^93]. Interactive maps allow **pins linked to articles** and **maps linked to sub-maps**, creating drill-down navigation from world scale to room scale[^87].

### Gazetteer Format (Welsh Piper)
A community-developed gazetteer template suggests: **Map** (highest scale) → **Regions** (subdivisions) → **Fixed encounter descriptions** (capsule format noting prominent features without full stats) → **Players' guide** (starting points with NPC and service summaries)[^120]. The format explicitly includes a "setting elevator pitch" as the first contextual element.

### Key takeaway for Orion
The gazetteer format—**Name + Type + Parent + Coordinates + Notes**—is the right canonical structure for Orion's location registry. Progressive disclosure (start sparse, add detail on contact) matches the Space's "decide what is canon later" workflow perfectly.

---

## Cross-Cutting Patterns: Eight Design Principles

| # | Pattern | Examples | Orion Application |
|---|---------|----------|-------------------|
| 1 | **Hierarchical containment** | B5 sectors → regions → levels; WA nested categories; DS9 core → ring → pylon | Station → Frame (Ring/Core/Exo) → Sector → Deck → Room |
| 2 | **Functional zoning** | SS13 departments; NASA quiet/active; DS9 Promenade vs Ops | Group by purpose: habitation, command, industrial, docking, research, recreation |
| 3 | **Wayfinding cues** | B5 color stripes; DS9 ring names; SS13 department signage | Assign each sector a visual/naming cue that works in narrative |
| 4 | **Directional vocabulary** | B5 spinward/retrograde/forward/aft; NASA deck/overhead/port/starboard | Define and document 4–6 directional terms for the rotating ring and core |
| 5 | **Adjacency rules** | SS13 medbay-near-science; NASA public-private separation | Medical near Hydroponics; Command near Observatory; Quiet zones away from docking |
| 6 | **Dual-frame handling** | B5 Yellow Sector (non-rotating); Tycho swivel compartments; ISS rotating vs pressurized | Separate coordinate schemes for Ring frame vs Core frame, with defined transition points |
| 7 | **Designed incompleteness** | B5 Brown/Grey unfinished; DS9 repurposed alien station; SS13 maintenance tunnels | Reserve some hull-grid sectors as "unfinished" or "repurposed"—they generate story |
| 8 | **Gazetteer as canonical artifact** | WA article format; Welsh Piper template; LP-TSV historical gazetteer format | Each location gets: ID, Name, Type, Parent, Frame, Sector/Band, Deck, Failure Modes, Notes |

---

## Recommended Gazetteer Schema for Orion

Based on patterns across all surveyed traditions, here is a proposed **Location Record** format:

```
Location ID:      [e.g., LOC-R-04-OBS]
Name:             [e.g., "The Dome" / Observation Lounge]
Aliases:          [informal names used by crew]
Frame:            [RING | CORE | EXO]
Sector:           [1-12 azimuthal sector]
Band:             [Alpha, Bravo, Charlie... radial band]
Deck:             [number, relative to frame]
Type:             [Habitation | Command | Industrial | Docking | Research | Recreation | Safety | Logistics | Transition]
Parent:           [containing location ID]
Children:         [list of contained location IDs]
Adjacent To:      [list of neighboring location IDs + transition type]
Gravity:          [0.3g rotating | 0g | variable]
Failure Modes:    [at least one, per L1 constraint rule]
Verification:     [how this location's health is monitored]
Capacity:         [crew count or volume]
Canon Status:     [CANON | PROVISIONAL | DRAFT]
Notes:            [narrative flavor, cultural significance]
Source:           [document ID where first established]
```

This schema satisfies the L1 plausibility constraint (explicit failure modes), supports the L3 provenance requirement (source tracking), and provides enough structure for the sim to generate consistent location references without over-constraining the narrative.

---

## How This Maps to GUMAS L2

For L2 galactic-scale locations, the GUMAS engine deliberately avoids spatial coordinates—factions interact through trust, conflict, and event mechanics rather than physical distance[^95]. The Elite Dangerous pattern of **economy-as-typology** is the right model here: each faction's "location" is defined by its governance type, economic profile, cultural markers, and trust relationships rather than by coordinates on a star map.

If spatial distance ever becomes needed (for trade range, fleet travel time, or territorial borders), the Stars Without Number sector-grid approach offers the lightest-weight solution: place factions on a simple grid where adjacency = connection, and let distance be measured in "jumps" rather than light-years. This could be bolted onto the existing trust-topology without rewriting the engine.

---

## Next Steps (Proposed, Not Canon)

1. **Lock Hull Grid semantics**: Adopt 12 azimuthal sectors (matching existing 7-Alpha, 8-Alpha, 12-Bravo tokens) with Alpha/Bravo/Charlie radial bands.
2. **Define directional vocabulary**: Propose spinward/antispinward/coreward/rimward for the ring; fore/aft/port/starboard for the core.
3. **Build the first gazetteer page**: Register all known locations from canonical docs using the schema above, marking each as CANON or PROVISIONAL.
4. **Place The Observatory**: Assign it a specific core deck adjacent to the Command Deck, with documented failure modes and access controls.
5. **Draft adjacency map**: Show which major locations connect to which, and what kind of transition (hatch, corridor, elevator, EVA) links them.


---

## References

44. [The Babylon Project - Babylon 5 Wiki](https://babylon5.fandom.com/wiki/Babylon_5) - Babylon 5 was the fifth and final space station in the Babylon Project, located in neutral space in ...

46. [Babylon 5 - Exploring the Station - OoCities](https://www.oocities.org/davesb5page/xplor.htm)

62. [Promenade | Memory Alpha | Fandom](https://memory-alpha.fandom.com/wiki/Promenade) - A fold-out section at the back of the Star Trek: Deep Space Nine Technical Manual (p. 182), presente...

63. [Habitat ring | Memory Beta, non-canon Star Trek Wiki - Fandom](https://memory-beta.fandom.com/wiki/Habitat_ring) - The habitat ring was the inner of the two rings that made up the structure of Deep Space 9. It was c...

65. [[PDF] Star Trek Deep Space Nine Technical Manual](https://engineering.thetafleet.net/Journals/DS9/Franchise%20-%20Star%20Trek%20Deep%20Space%20Nine%20Technical%20Manual%20.pdf) - Not only did we compile blueprints and technical data for the space station and its systems, but we ...

66. [Star Trek Deep Space Nine Technical Manual (2024)](https://admissions.piedmont.edu/Documentum-files/star-trek-deep-space-nine-technical-manual.pdf)

68. [Station | Elite Dangerous Wiki - Fandom](https://elite-dangerous.fandom.com/wiki/Station) - Station Interiors. There are six station interior types for Coriolis, Ocellus, and Orbis stations: S...

69. [Star Trek:  Detail Look Inside Deep Space 9!](https://www.youtube.com/watch?v=WKsJQX-tqMM) - Enjoy this detailed 3D animation of Deep Space Nine (DS9)—one of the most iconic and strategically v...

70. [Mothership: Ship Creation Sheet - Failure Tolerated](https://www.failuretolerated.com/mothership-ship-creation-sheet) - Everything you need to know about designing ships on one 8.5x11. You can download the full-res pdf h...

71. [Full interior layout of an Elite Dangerous station social space in Lego](https://www.reddit.com/r/EliteDangerous/comments/10x227n/full_interior_layout_of_an_elite_dangerous/) - The layout posted is of Orbis, Ocellus, Coriolis, and Asteroid Base stations. Mega ships have their ...

72. [whats the layout of DS9](https://www.reddit.com/r/startrek/comments/2c6gwv/whats_the_layout_of_ds9/) - whats the layout of DS9

74. [Coriolis | Elite Dangerous Wiki - Fandom](https://elite-dangerous.fandom.com/wiki/Coriolis) - To build a Coriolis in an established system the base requirement is 3 Tier 2 construction points. T...

76. [Space station/ starship construction table](https://www.reddit.com/r/Solo_Roleplaying/comments/lu3kww/space_station_starship_construction_table/)

86. [World Anvil Worldbuilding tools & RPG Campaign Manager | World ...](https://www.worldanvil.com) - World Anvil is a set of worldbuilding tools that helps you create, organize and store your world set...

87. [The Ultimate World Building Organizer - World Anvil](https://www.worldanvil.com/features/search-explore) - Our quick search features, nested categories, tags and cross referencing give you everything you nee...

89. [How to organize worldbuilding with Categories - World Anvil Blog](https://blog.worldanvil.com/worldanvil/tutorials/how-to-organize-worldbuilding-with-categories-getting-started-with-world-anvil/) - Add new categories with the text box underneath the category list, and drag-and-drop them into the p...

91. [Maps - /tg/station 13 Wiki](https://wiki.tgstation13.org/Maps) - Tramstation is a unique station layout where departments are segmented into 3 main groups by their t...

93. [How do you order your locations in the categories?](https://www.reddit.com/r/WorldAnvil/comments/mc06dn/how_do_you_order_your_locations_in_the_categories/) - How do you order your locations in the categories?

94. [Maps - Space Station 13 Wiki](https://wiki.ss13.co/Maps) - This map is interactive! Click an area on this map to go to its page. For a guided tour of the stati...

95. [Tycho Station | The Expanse Wiki - Fandom](https://expanse.fandom.com/wiki/Tycho_Station) - The station's engineering and auxiliary engineering decks are located in the manufacturing dome. A f...

97. [Mapping - Space Station 13 Wiki](https://wiki.ss13.co/Mapping)

98. [Ceres, Tycho & Medina Stations That Matter | The Expanse Lore To Sleep To](https://www.youtube.com/watch?v=60qL-PL5hfQ) - The Expanse - Stations that Matter: Ceres, Tycho, and Medina in Practice explored. Discover how thes...

100. [Station design tips : r/SS13 - Reddit](https://www.reddit.com/r/SS13/comments/90cx6r/station_design_tips/) - Working on a new station map for a project and I'm looking for player input to put some new perspect...

112. [[PDF] ISS-International-Space-Station-03-Elements.pdf](https://nss.org/wp-content/uploads/2017/07/ISS-International-Space-Station-03-Elements.pdf) - The design evolved over more than a decade. The modularity and size of the U.S.,. Japanese, and Euro...

113. [NASA HANDBOOK](https://www.nasa.gov/wp-content/uploads/2015/03/human_integration_design_handbook_revision_1.pdf)

115. [GitHub - nhr/swn: SWN Sector Generator: a gaming utility for use with the Stars Without Number RPG by Sine Nomine Publishing](https://github.com/nhr/swn) - SWN Sector Generator: a gaming utility for use with the Stars Without Number RPG by Sine Nomine Publ...

116. [[PDF] Workstation Designs for a Cis-lunar Deep Space Habitat](http://spacearchitect.org/pubs/AIAA-2014-4196.pdf)

119. [[PDF] Human Factors in Space Station Architecture I - SpaceArchitect.org](http://spacearchitect.org/pubs/NASA-TM-86702.pdf)

120. [Gazetteer Template | The Welsh Piper](https://welshpiper.com/gazetteer-template/) - Gazetteer Format · Map – the highest-scale hex map of the setting, including fixed encounter locatio...

121. [Could anyone give me some advice about creating a sector? I might be thinking about it too hard.](https://www.reddit.com/r/SWN/comments/165ezr8/could_anyone_give_me_some_advice_about_creating_a/)

