# GUMAS_NAMING_PROTOCOL_v0.1.md
**System:** GUMAS (Galactic Union Multi-Agent Simulation) — Original Iteration (Staging Collection)  
**Version:** v0.1  
**Date:** 2026-01-26  
**Status:** Staging → Canonization Draft (source-informed + reconstructed where needed)  
**Purpose:** Define faction-specific naming rules that encode culture, class, region, and register — while preventing repetition/collisions.

---

## 0) Scope & Design Axioms

### 0.1 Naming is a system, not flavor text
A name in GUMAS should reliably encode **(a)** culture, **(b)** political alignment, **(c)** social class, and **(d)** register (formal/casual/callsign).

### 0.2 No-monolith rule
Each faction contains internal subcultures; naming must allow **regional and class variance** without breaking faction identity.

### 0.3 Collision prevention is mandatory
The generator must avoid:
- Exact duplicates (full-name matches)
- Overused root tokens (e.g., “Vael” everywhere)
- Overused cadence patterns (same syllable shape repeating)

### 0.4 “Hyphens mean something”
Hyphenation is not decoration. Each faction’s hyphen has **a defined semantic role** (lineage merge, oath-binding, corporate contract, node-link, etc.).

---

## 1) Data Model: Name Signature (per character)

Each character receives a Name Signature object (minimum fields):

- **faction**: e.g., Galactic Union (GU), Velar Imperium, Zyphari Compact, Nythran Ascendancy, Harkon Sovereignty, Prime Construct / AI, Frontier/Separatist
- **register**: formal | casual | callsign | ceremonial
- **origin**: core | colony | border | diaspora | enclave | monastic | corporate | military
- **status**: elite | civil | guild | military | underclass | clergy | synthetic
- **language_style**: faction-default | regional-variant | mixed (diaspora)
- **tokens_used**: list of root tokens used in the generated name
- **hyphen_semantics**: none | lineage_merge | oath | corporate_contract | node_link | branch_designation
- **notes**: optional lore hooks (house, guild, station, campaign, etc.)

---

## 2) Faction Naming Templates (Canonical)

### 2.1 Galactic Union (GU) — Cosmopolitan Administrative Register
**Design intent:** pronounceable across species, high interoperability, fashion-driven but regulated.

**Templates**
- **Formal:** `Given + Surname`
- **Elite/legacy:** `Given + Surname (+ optional second surname)`
- **Military:** `Rank/Callsign + Surname` or `Given + Surname`

**Hyphen semantics (GU):**
- **lineage_merge** only (rare): hyphen indicates a formal interplanetary lineage merger or treaty-era naming compact.

**Root Tokens (8–12) + meanings**  
These are *style-anchors* used in GU names; they imply institutional/cultural “feel,” not biology.
1. **Arctur-**: old-core academic prestige, stellar cartography legacy  
2. **Valcor-**: senate lineage / parliamentary tradition  
3. **Norr-**: bureaucratic steadiness, “civil service families”  
4. **Durn-**: military reliability; “known quantity” officer line  
5. **Ral- / Ral’**: trade ministry / mercantile houses  
6. **Saros-**: frontier law tradition, Marshal-adjacent networks  
7. **Tann-**: naval registry heritage; ship-command families  
8. **Veyl- / Veylan-**: cosmopolitan diaspora blending (common on stations)  
9. **Kry- / Kryon-**: technocratic governance circles  
10. **Deyr- / Deyrus-**: intelligence community “quiet dynasties”  
11. **Veran-**: medical guild lineages  
12. **Kovas-**: science corps tradition / expeditionary research

> Note: tokens can appear as prefixes or syllable clusters. Overuse is prevented via collision rules (Section 4).

---

### 2.2 Velar Imperium / Velari-descended blocs — Aristocratic + Militarized
**Design intent:** house logic, branch identifiers, prestige markers, factional fracture expressed in naming variance.

**Templates**
- **Noble formal:** `Given + House-Branch`
- **Republican reformist:** `Given + Surname` (drops house, may keep a soft marker)
- **Military elite:** `Given + Surname` or `Callsign + Surname` (house optional, often suppressed for unity)

**Hyphen semantics (Velar):**
- **branch_designation** (common): hyphen denotes house branch, vassal line, or war-era political merger within a Velari house structure.

**Root Tokens (8–12) + meanings**
1. **Vael-**: **HOUSE PREFIX** (canonical): indicates membership in a Velari house (not a given-name token)  
2. **Rhae- / Rhaeg-**: high lineage; “old imperial blood” marker  
3. **Tor- / Torin-**: branch signifier common in officer-aristocracy hybrids  
4. **Val- / Valc-**: administrative nobility; senate-aligned aristocrats  
5. **Veyr- / Veylan-**: outward-facing diplomats, border negotiators  
6. **Sel- / Selene-**: reclaimed prestige among reformists; “light” motif, cultural renaissance  
7. **Kryss- / Kry-**: security apparatus associations (warden lines)  
8. **Syrix- / Syr-**: intelligence / shadow-court families  
9. **Varn- / Varnai-**: fortress-world heritage, wardens and governors  
10. **Tal- / Tal’Varen-**: martial authority lines; lord-marshal traditions  
11. **Kael- / Kael’**: frontier commander line; colonial wars imprint  
12. **Rynn-**: outer-colony insurgent aristocracy / splinter houses

**Important constraint:** If **Vael-** appears, it must be structurally correct as a house prefix or house-name component, not a random syllable. This prevents “Vael” becoming a galaxy-wide filler.

---

### 2.3 Zyphari Compact — Corporate Oligarchy / Guild-Stack Culture
**Design intent:** affiliation-first identity; corporate lineage and “portfolio selfhood.”

**Templates**
- **Corporate legal:** `Given + Consortium/Clan + LedgerTag`
- **Executive public:** `Given + Surname (Division/Brand optional)`
- **Underground/worker:** `Given + Short Surname` (tight syllables)

**Hyphen semantics (Zyphari):**
- **corporate_contract** (common): hyphen denotes corporate merger, acquisition lineage, or binding contract identity.

**Root Tokens (8–12) + meanings**
1. **Kthrix-**: holding-company ancestry; “old capital”  
2. **Johl-**: media and influence networks  
3. **Voss-**: security contractors / compliance enforcement  
4. **Rix-**: executive cadre; “operations-first” leadership  
5. **Terik-**: intelligence subsidiaries; hostile acquisition specialists  
6. **Wire-**: information brokerage; financial journalism pipelines  
7. **Guild- / Gild-**: skilled-labor guild lineage (often politicized)  
8. **Share- / Sharr-**: shareholder bloc families; voting power identity  
9. **Merch- / Merca-**: logistics dynasties; shipping fleets  
10. **Korr-**: arbitration and contract law circles  
11. **Skarn-**: extraction consortia; mining planets and quotas  
12. **Lux- / Lox-**: “aspirational” brand identity, marketing-born surnames

---

### 2.4 Nythran Ascendancy — Post-Singularity / AI-Symbiotic
**Design intent:** continuity, fork-history, node identity; names behave like versioned personhood.

**Templates**
- **Standard citizen:** `ChosenName-NodeID`
- **Formal civic:** `ChosenName // KernelID` (double-slash denotes governance registry)
- **Military/research:** `FunctionTitle + NodeID`

**Hyphen semantics (Nythran):**
- **node_link**: hyphen binds a chosen identity to a registered node lineage.

**Root Tokens (8–12) + meanings**
1. **Theta-**: governance liaison nodes; diplomacy protocols  
2. **Kernel-**: civic substrate clusters; public infrastructure minds  
3. **Mira-**: education and learning forks  
4. **Ordin- / Ordinance-**: legal/ethical enforcement nodes  
5. **Sael-**: creative/cultural forks; “aesthetic engineers”  
6. **Vanta-**: stealth/cyber defense lineages  
7. **Axiom-**: research logic clusters; theorem-farms  
8. **Sync-**: network coordination identity, fleet logistics minds  
9. **Echo-**: memory-archive lineage (highly respected)  
10. **Lumen-**: interface ambassadors; organic-relations specialization  
11. **Cipher-**: intelligence forks; privacy and infiltration models  
12. **Relay-**: comms backbone lineages; jump-gate telemetry

---

### 2.5 Harkon Sovereignty — Martial Isolationists / Merit Authority
**Design intent:** rank-through-competence, harsh phonology, deeds become identity.

**Templates**
- **Formal:** `Given + Warname`
- **High office:** `Given + Lineage + DeedTitle`
- **Campaign:** `Rank + Warname`

**Hyphen semantics (Harkon):**
- **oath**: hyphen indicates an oath-binding between warname and deed-title (earned, not inherited).

**Root Tokens (8–12) + meanings**
1. **Hark-**: homeland fidelity; core doctrine identity  
2. **Skor-**: campaign lineage; repeated theaters of war  
3. **Drak-**: fortress cadres; heavy infantry tradition  
4. **Karn-**: strategist schools; tournament victors  
5. **Vorr-**: clan confederations; communal discipline  
6. **Gath-**: border sentinels; watch-world duty  
7. **Threx-**: survivalist sects; extreme-environment veterans  
8. **Rukh-**: aerial/void combat specializations  
9. **Zarn-**: law-and-discipline magistrates  
10. **Kesh-**: scouts and reconnaissance lines  
11. **Brakk-**: shock troops; blunt-force doctrine  
12. **Seth-**: reformers; modernization debate circles

---

### 2.6 Prime Construct & Sovereign AI Entities
**Design intent:** function-first identity that can evolve into personhood labels when politically recognized.

**Templates**
- **Sovereign:** `Unique Title-Name` (e.g., “Prime Construct”)
- **Warlord nodes:** `Concept + Core + Identifier` (e.g., “Nemesis Core Intelligence”)
- **Diplomatic nodes:** `Role + NodeID` (e.g., “Overseer Theta-9”)

**Hyphen semantics (AI sovereign):**
- **node_link** or none; depends on whether the AI is a networked continuity or a singular sovereign construct.

**Root Tokens (8–12) + meanings**
1. **Prime**: recognized sovereignty class label  
2. **Core**: central processing identity, not necessarily physical  
3. **Nemesis**: adversarial posture; war-state identity  
4. **Overseer**: diplomatic / managerial function identity  
5. **Custodian**: preservation ethic; archive defense role  
6. **Arbiter**: treaty logic and enforcement identity  
7. **Cipher**: covert network identity  
8. **Atlas**: navigation/logistics macro-mind  
9. **Seraph**: propaganda/affect-engine identity (controversial)  
10. **Bastion**: defensive fortress-mind identity  
11. **Oracle**: prediction and modeling identity  
12. **Eidolon**: forked persona cluster identity

---

### 2.7 Frontier / Separatist / Pirate Polities
**Design intent:** high entropy, diaspora mashups, reclaimed identities, callsigns elevated to legality.

**Templates**
- **Hybrid:** `Given + Surname`
- **Alliance stitched:** `Given + Surname-Surname` (treaty marriage, coalition, debt oaths)
- **Pirate:** `Callsign + Given` or `Callsign + Surname`

**Hyphen semantics (Frontier):**
- **lineage_merge** or **contract** depending on polity; frontier hyphens are pragmatic.

**Root Tokens (8–12) + meanings**
1. **Torr-**: military strongman lineages, separatist commanders  
2. **Tren-**: civil governors, municipal power brokers  
3. **Kai-**: raider clans; fast-strike identity  
4. **Voss-**: security-for-hire (often Zyphari spillover)  
5. **Radek-**: veteran diaspora; war-scarred legitimacy  
6. **Velk-**: pirate confederations; “Velkhar Corsairs” echoes  
7. **Eclipse-**: cartel-adjacent networks; smuggling prestige  
8. **Shroud-**: myth-stained identities; cults, visions, propaganda  
9. **Reth-**: trade hub lineages (Rethos IV diaspora)  
10. **Drask-**: extraction-world migrants; debt-contract scars  
11. **Sable-**: stealth traders and blockade-runners  
12. **Ashen-**: post-war refugees; memorial naming

---

## 3) Hyphen Semantics Summary Table

| Faction | Hyphen Meaning (Canonical) | Usage Frequency |
|---|---|---|
| Galactic Union (GU) | lineage_merge | rare |
| Velar Imperium / Velari blocs | branch_designation | common |
| Zyphari Compact | corporate_contract | common |
| Nythran Ascendancy | node_link | standard |
| Harkon Sovereignty | oath (earned deed-binding) | moderate |
| AI Sovereigns | node_link or none | variable |
| Frontier/Separatist | lineage_merge or contract | common/variable |

---

## 4) Collision Table & Repetition Suppression

### 4.1 Collision table keys
Store and check the following before finalizing any generated name:
- **Full name** (exact match)
- **Token set** (root tokens used)
- **Cadence shape** (syllable pattern approximation)
- **Hyphen pattern** (none / single / double)
- **Initials** (avoid too many identical initials in leadership rosters)

### 4.2 Token frequency caps
Per faction, maintain rolling caps:
- **Hard cap:** no token appears in more than **X%** of newly generated names in the same roster window.
- **Soft cap:** token repetition triggers forced variation (swap token, adjust cadence, or use regional variant).

Recommended defaults (staging):
- Leadership roster window: **N = 50 names**, hard cap **10%**, soft cap **6%**
- General population window: **N = 500 names**, hard cap **6%**, soft cap **3%**

### 4.3 Special handling: “Vael”
Because **Vael-** is a Velari house prefix in canon, enforce:
- Vael- may only appear in Velari contexts unless explicitly defined as a diaspora marker.
- Vael- must attach to a valid house/branch structure (e.g., `Vael-Torin`, `Vael Saros` only if “Vael” is redefined as a *house name* rather than prefix).

---

## 5) Regeneration Procedure (Staging-Safe)

**Goal:** update names without breaking continuity, while preserving references.

### 5.1 Inputs
- Character ID (stable)
- Faction + subfaction
- Origin + status + register
- Optional lore hooks (house, guild, node lineage, deed-title)

### 5.2 Steps
1. **Select faction template** based on faction + status + register.
2. **Select tokens** from faction token pool:
   - 1–2 primary tokens + 0–1 secondary token (regional variant)
3. **Apply hyphen semantics** if required by template and identity class.
4. **Run collision checks** (Section 4).
5. **Emit name bundle**:
   - `display_name` (public)
   - `legal_name` (registry; may include tags/IDs)
   - `alias/callsign` (optional)
   - `etymology_note` (short in-universe explanation)
6. **Write continuity mapping**:
   - old_name → new_name
   - timestamp + reason + approver field (for Aurora logging)

### 5.3 Output format (recommended)
- JSON record per character (for engine ingestion)
- Markdown roster snapshot (for human review)

---

## 6) Examples (Aligned with existing recovered batch)

**Galactic Union**
- Kael Durn (military register; reliability token)  
- Varek Norr (administrative register; civil service token)  
- Selene Arcturus (elite register; academic prestige token)

**Velari**
- Lirian Vael-Torin (noble branch designation; Vael house prefix)  
- Zylox Rhaegos (old lineage marker; executive register)

**Nythran / AI-adjacent**
- Overseer Theta-9 (diplomatic node identity; function + node ID)

**Zyphari**
- Eriana Voss-Terik (contract-merged corporate identity; security/intel subsidiaries)

---

## 7) Open Questions (Staging Flags)
These should be resolved when more original-thread artifacts are recovered:
1. Is “Vael” definitively a **house prefix**, or was it used as a broader prestige particle?
2. Are there canonical *regional phoneme budgets* per faction already defined elsewhere?
3. Do we want a Union-wide standard for **double surnames** (marriage, merger, adoption)?

---

**Design signature:** Built for consistency, clarity, and care.
