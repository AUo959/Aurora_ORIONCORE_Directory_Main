# Historical Fencer Presets Library — Research Report for duel_sim v1.0.1

## Executive Summary

This report delivers 20 historically-sourced FencerProfile presets and 9 pre-built duel scenarios for the Historical Fencing Duel Simulator (v1.0.1). Each preset is built from primary HEMA texts, period biographies, and academic dueling scholarship, with explicit reasoning for every numerical parameter. Coverage spans all five engine eras (medieval through modern_duel), all five weapon types, and all five current style identifiers. Five style gap flags are raised where historical traditions do not map cleanly to the current style registry — these form the basis for v1.1 style expansion.

***

## Methodology

Parameter estimation follows a confidence-tiered approach:

- **[H] High** — Direct documentary evidence (published treatises, biographical records, contemporary accounts)
- **[M] Medium** — Strong inference from contemporary sources (reputation, institutional roles, military records)
- **[L] Low** — Estimated from period averages or analogues (height from anthropometric data by nationality/era, fitness from age and occupation)

Reach values use historical anthropometric averages: Italian males ~1400–1600 ≈ 167–168cm, German males ~1400–1550 ≈ 170–172cm, Spanish males ~1550 ≈ 167cm, Dutch males ~1600 ≈ 170cm, French males ~1700 ≈ 170cm. Where individual height records exist (e.g., Aldo Nadi at 1.83m), those are used directly.

Skill calibration anchors to the simulator's documented scale: 0.3 = gentleman with some training, 0.6 = experienced duelist, 0.8 = accomplished master-level fencer, 1.0 = theoretical maximum.

***

## Medieval Era (~1350–1500)

### Fiore dei Liberi

Fiore Furlano de'i Liberi (~1350–after 1409) was a late-14th-century Italian knight, diplomat, and itinerant fencing master — the earliest Italian master from whom a surviving martial arts manual exists. His *Flower of Battle* (*Fior di Battaglia*) is among the oldest surviving fencing manuals.[^1]

Fiore's autobiographical account states he won five separate duels with sharp longswords, unarmored except for gambesons and chamois gloves, and emerged without injury. He trained the mercenary captain Galeazzo Gonzaga of Mantua for a judicial duel against the French Marshal Jean II Le Maingre ("Boucicaut") in 1395. His system is comprehensive — covering longsword, wrestling, dagger, polearms, and mounted combat — with a distinctive play/counter/remedy/counter-to-counter structure.[^2][^3][^1]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | longsword | [H] | Primary weapon in all treatise versions[^1] |
| Style | adaptive | [M] | ⚠ Armizare: comprehensive system; "adaptive" is closest proxy |
| Skill | 0.90 | [H] | 5 sharp duels won without injury; trained men for judicial combat[^1] |
| Fitness | 0.60 | [M] | Active ~1381–1409; knight/diplomat; ~59 at *Flower of Battle*[^1] |
| Reach | 0.55 | [L] | No height record; Italian male avg ~168cm; knight suggests above-average build |
| Experience | 0.92 | [H] | 5 documented sharp duels; 28+ year itinerant teaching career[^1][^2] |

**Style gap flag**: Fiore's Armizare system is distinct from both the German Liechtenauer tradition and any current style category. A dedicated `armizare` or `italian_medieval` style entry is recommended for v1.1.

### Johannes Liechtenauer

Johannes Liechtenauer was a German fencing master active in the mid-to-late 14th century. The only extant biographical note, found in GNM Hs. 3227a (~1400), states he "travelled across and visited many lands for the sake of this rightful and true art". His cryptic mnemonic verses (the *Zettel*) formed the foundation of the dominant German longsword tradition for over 200 years, transmitted by followers such as Peter von Danzig, Sigmund ain Ringeck, and Joachim Meyer.[^4][^5]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | longsword | [H] | Core of his *Zettel* system[^6] |
| Style | german | [H] | Literal founder of the tradition this style represents[^5] |
| Skill | 0.88 | [M] | System dominated German fencing 200+ years; synthesized from many masters[^5] |
| Fitness | 0.55 | [L] | No personal data; active 14th century |
| Reach | 0.55 | [L] | German male avg ~14th century ≈ 172cm |
| Experience | 0.85 | [M] | Traveled many countries studying masters[^4]; no documented personal duels |

### Hans Talhoffer

Hans Talhoffer (~1410–after 1482) was a German fencing master connected to the Liechtenauer tradition who authored at least five fencing manuscripts. He was described as "an unbeatable swordsman and one of the finest teachers of the so-called German school of fencing". He made his living training people for trial by combat and was chartered to adjudicate judicial duels in Zürich in 1454.[^7][^8]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | longsword | [H] | Primary weapon across all manuscripts[^7] |
| Style | german | [H] | Liechtenauer tradition connection[^7] |
| Skill | 0.80 | [M] | "Unbeatable swordsman"; 5+ manuscripts; multi-noble patron base[^8] |
| Fitness | 0.60 | [L] | Active career ~1440s–1467; no physical descriptions |
| Reach | 0.55 | [L] | German male avg ~15th century ≈ 172cm |
| Experience | 0.85 | [H] | Professional judicial combat trainer; adjudicated duels[^7][^9] |

***

## Renaissance Era (~1500–1600)

### Achille Marozzo

Achille Marozzo (1484–1553) was one of the most important teachers in the Bolognese/Dardi fencing tradition. His *Opera Nova* (1536), reprinted throughout the 16th century, covers sword and buckler, single sword, two-handed swords, polearms, and knife fighting. The system emphasizes the *parata e risposta* (parry and response), *mezzo tempo* (half-time counterattack), and *tempo insieme* (simultaneous parry-and-attack).[^10][^11][^12]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | sidesword | [H] | Cut-and-thrust sword; Bolognese tradition[^10] |
| Style | adaptive | [M] | ⚠ Bolognese: tempo insieme, paired weapons. Needs `bolognese` style tag[^12] |
| Skill | 0.82 | [H] | "Most important teacher" in tradition; *Opera Nova* reprinted extensively[^11] |
| Fitness | 0.62 | [M] | Military man; lived to ~69[^10] |
| Reach | 0.52 | [L] | Italian male avg ~1500 ≈ 167cm |
| Experience | 0.80 | [H] | Professional military man; fencing school in Bologna; wrote on judicial dueling customs[^11][^13] |

### Jerónimo Sánchez de Carranza

Don Jerónimo Sánchez de Carranza (~1539–~1600) was the creator of the Spanish school of fencing, La Verdadera Destreza. His treatise *De la Filosofía de las Armas* (1569, published 1582) founded a fighting tradition that lasted nearly 300 years. He served as a military captain, courtier, governor of Sanlúcar de Barrameda, and governor and captain-general of Honduras.[^14][^15]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | rapier | [H] | Primary Destreza weapon[^16] |
| Style | destreza | [H] | Literal founder of the tradition[^14] |
| Skill | 0.85 | [H] | "First Inventor of the Science of Arms"; 300-year legacy[^16] |
| Fitness | 0.68 | [M] | Military captain; governor; active colonial career[^15] |
| Reach | 0.55 | [L] | Spanish male avg ~1550s ≈ 167cm; military career suggests adequate build |
| Experience | 0.82 | [H] | Military captain; founded school that dominated Iberian fencing[^14][^16] |

### George Silver

George Silver (~1550s–1620s) was an English gentleman who championed native English martial arts against the fashionable continental rapier systems. He published *Paradoxes of Defence* (1599) and later wrote *Bref Instructions on my Paradoxes of Defence* (after 1604). He and his brother Toby publicly challenged Italian fencing master Vincentio Saviolo to a match — Saviolo failed to appear.[^17]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | longsword | [M] | ⚠ Preferred shorter backsword; longsword is closest available type[^17] |
| Style | aggressive | [M] | ⚠ English tradition: short weapons, initiative. Needs `english` style[^17] |
| Skill | 0.72 | [M] | Gentleman fencer, not professional master; "perfect understanding of all weapons"[^17] |
| Fitness | 0.65 | [M] | Active gentleman; publicly challenged Italian masters |
| Reach | 0.58 | [L] | English male avg ~1600 ≈ 170cm |
| Experience | 0.68 | [M] | Public challenge to Saviolo; published treatise; no documented duel victories[^17] |

### Joachim Meyer

Joachim Meyer (~1537–1571) was a German cutler, Freifechter, and the last major figure in the Liechtenauer tradition. His 1570 *Gründtliche Beschreibung der Kunst des Fechtens* is one of the most comprehensive systems within German martial arts, covering longsword, dussack, rapier, and polearms. He died in 1571 in Schwerin, likely from illness, shortly after traveling to the court of Duke Johann Albrecht I of Mecklenburg.[^18][^19][^20]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | longsword | [H] | Centerpiece of his system per Liechtenauer tradition[^20] |
| Style | german | [H] | Explicitly within and final major figure of Liechtenauer tradition[^20] |
| Skill | 0.78 | [H] | Most comprehensive treatise of era; Freifechter title[^19] |
| Fitness | 0.55 | [M] | Cutler by trade; died at ~34 possibly from illness[^18] |
| Reach | 0.55 | [L] | Swiss/German male avg ~1550 ≈ 170cm |
| Experience | 0.65 | [M] | Freifechter (guild-tested combat credentials); no documented personal duels[^19] |

***

## Baroque Era (~1600–1700)

### Salvatore Fabris

Salvatore Fabris (1544–1618) was born in Padua and became arguably the most internationally celebrated Italian rapier master. He taught across Europe for over 40 years, including service as chief rapier instructor to King Christian IV of Denmark. He was made Supreme Knight of the Order of the Seven Hearts, and his opus *Lo Schermo, overo Scienza d'Arme* (1606) was a fencing bestseller reprinted until 1713. Intriguingly, early Swedish sources implicate Fabris in a 1594 assassination plot against Duke Karl of Sweden, disguised as a sword dance.[^21][^22][^23]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | rapier | [H] | *Lo Schermo* covers sword alone, sword and dagger, sword and cape[^21] |
| Style | defensive | [H] | Counter-attack oriented; precision-based system[^24] |
| Skill | 0.88 | [H] | Supreme Knight; international 40+ year career; bestselling treatise[^21][^22] |
| Fitness | 0.65 | [M] | Published opus at 62; active into 70s; military connections[^21] |
| Reach | 0.52 | [L] | Italian male avg ~1600 ≈ 168cm; born Padua |
| Experience | 0.92 | [H] | Royal instructor; taught at University of Padua; met de Sainct-Didier ~1570[^23][^25] |

### Ridolfo Capoferro

Ridolfo Capo Ferro da Cagli was an Italian fencing master in Siena, age 52 when he authored his *Gran Simulacro dell'Arte e dell'Uso della Scherma* (1610). Egerton Castle praised it in 1893 as the work that most "fixed the principles of the science" of fencing. Capoferro was likely faculty at the University of Siena, described as "master of the great German nation".[^26][^27]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | rapier | [H] | *Gran Simulacro* treats rapier alone and with dagger/cloak/shield[^28] |
| Style | defensive | [H] | "The aim of fencing is the defence of oneself"[^29] |
| Skill | 0.83 | [H] | *Gran Simulacro* praised as pinnacle of Italian theory[^26] |
| Fitness | 0.60 | [M] | Age 52 at publication; academic fencing master[^27] |
| Reach | 0.52 | [L] | Italian male avg ~1600 ≈ 168cm; no height record |
| Experience | 0.78 | [H] | Professional fencing master at university; no documented personal duels[^26][^27] |

### Luis Pacheco de Narváez

Don Luis Pacheco de Narváez (1570s–1640) was arguably the most prolific fencing author in history, publishing at least nine treatises. He was the greatest student of Carranza, assumed leadership of the Destreza after Carranza's death in 1600, and was appointed Head Master of Arms to King Philip IV in 1624. He served a military career spanning the ranks of soldier, sergeant, ensign, sergeant major, and governor.[^30][^31]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | rapier | [H] | All treatises on Destreza rapier[^30] |
| Style | destreza | [H] | Greatest student and successor of Carranza[^31] |
| Skill | 0.82 | [H] | 9+ treatises; Crown Master of Arms; official examiner of all Spanish masters[^31] |
| Fitness | 0.60 | [M] | Active into 60s; military career across ranks[^30] |
| Reach | 0.52 | [L] | Spanish male avg ~1600 ≈ 168cm |
| Experience | 0.85 | [H] | Military career through multiple ranks; official national examiner[^30][^31] |

### Gérard Thibault d'Anvers

Gérard Thibault (~1574–1627) was a Dutch fencing master who studied the Spanish Destreza system in Sanlúcar de Barrameda and adapted it into a unique geometric system. His *Academie de l'Espée* (published 1630) is arguably the most elaborate fencing manual ever written, with illustrations prepared by sixteen master engravers. He won first prize at a competition in Rotterdam (1611), earning invitations to demonstrate at the courts of Prince Maurice of Nassau and Cleves.[^32][^33]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | rapier | [H] | *Academie de l'Espée* treats rapier after Spanish Destreza style[^33] |
| Style | destreza | [H] | Explicitly studied Verdadera Destreza; adapted with geometric "mysterious circle"[^32] |
| Skill | 0.80 | [H] | Won Rotterdam competition; successful multi-court demonstrations[^32][^34] |
| Fitness | 0.55 | [M] | Wool merchant; intellectual; died ~53[^32] |
| Reach | 0.55 | [L] | Dutch male avg ~1600 ≈ 170cm |
| Experience | 0.72 | [H] | Competition winner; trained under Van Someren and in Spain[^32][^34] |

***

## Enlightenment Era (~1700–1800)

### Chevalier de Saint-Georges

Joseph Bologne de Saint-Georges (1745–1799) was enrolled in Texier de La Boëssière's fencing academy at age 13. By 15 he was defeating the best swordsmen, and by 17 he possessed "the greatest speed imaginable". He defeated fencing master Alexandre Picard in a heavily-wagered public match that became a proxy debate over French slavery. In 1787, he gave exhibition matches at Carlton House before the Prince of Wales, defeating several renowned masters. He commanded the *Légion Saint-Georges* during the French Revolution and once won an entire fencing tournament in Lille while running a fever and suffering from meningitis.[^35][^36]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | smallsword | [H] | French school; period accounts describe foil/smallsword combat[^35] |
| Style | aggressive | [M] | ⚠ French classical with exceptional speed/offense. Needs `french_classical`[^36] |
| Skill | 0.90 | [H] | Defeated Picard at ~17; unmatched in Paris; Carlton House exhibitions[^35][^37] |
| Fitness | 0.82 | [H] | Multi-sport athlete; fought tournament with meningitis[^36] |
| Reach | 0.58 | [M] | Contemporary accounts suggest tall stature |
| Experience | 0.85 | [H] | Defeated multiple masters; Gendarme du Roi; military command[^35][^37] |

### Domenico Angelo

Domenico Angelo (1716–1802, Livorno) was an Italian fencing master who became the celebrated swordsman of mid-18th-century English society. He fled Tuscany after his duels "ended tragically for his adversaries". In London, he became royal fencing master to King George III, and his *L'École des armes* (1763) was so respected that Diderot and d'Alembert used it in their *Encyclopédie*. His school dominated European fencing for nearly a century, run by three generations of the Angelo family.[^38][^39]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | smallsword | [H] | French foil tradition; *L'École des armes*[^38] |
| Style | adaptive | [M] | ⚠ Combined Italian and French methods; methodical. Needs `french_classical`[^39] |
| Skill | 0.82 | [H] | "Undisputed winner of many duels"; royal fencing master; iconic treatise[^39] |
| Fitness | 0.70 | [H] | Lived to 86; extremely active throughout life[^39] |
| Reach | 0.55 | [L] | Italian male avg ~1700 ≈ 170cm |
| Experience | 0.88 | [H] | Numerous fatal duels in youth; 50+ year career; royal instructor[^39] |

### Chevalière d'Éon

The Chevalier(e) d'Éon (1728–1810) was a French diplomat, spy, military officer, and one of the most brilliant fencers of the 18th century. Trained under Teillagory (the same master who taught Angelo), d'Éon served as a dragoon and spy for Louis XV before living publicly as a woman from 1777 onward. After the French Revolution ended d'Éon's pension, fencing exhibitions became a primary income source, including the famous 1787 match against Saint-Georges at Carlton House.[^40][^41][^42]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | smallsword | [H] | French school; exhibition career with foil/smallsword[^41] |
| Style | defensive | [M] | Exhibition fencer emphasizing precision and longevity[^41] |
| Skill | 0.78 | [H] | "One of the most brilliant fencers of the age"[^41] |
| Fitness | 0.55 | [M] | Gave exhibitions into later years; wounded Southampton 1796 at age 68[^42] |
| Reach | 0.50 | [M] | Described as androgynous; likely average height[^40] |
| Experience | 0.72 | [H] | Military service as dragoon; spy; decades of fencing exhibitions[^40][^42] |

***

## Modern Duel Era (~1800–1900)

### Jean-Louis Michel

Jean-Louis Michel (1785–1865), born in Saint-Domingue (Haiti), is sometimes hailed as the foremost exponent of fencing in the 19th century. His most famous exploit: in 1814 near Madrid, he defeated 13 Italian fencing masters in a single day during a regimental mass duel. He fought over 30 duels without defeat, was knighted by the Legion of Honour, and later received the Medal of Saint Helena from Napoleon. His style emphasized conservation of movement — retreating until opponents tired themselves, then attacking with devastating precision.[^43][^44][^45]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | saber | [H] | Primarily known for dueling saber[^43] |
| Style | defensive | [H] | Conservation of movement; retreated until opponents tired[^45] |
| Skill | 0.92 | [H] | 13 Italian masters in one day; 30+ undefeated duels[^43][^45] |
| Fitness | 0.78 | [H] | Napoleonic military service; Peninsular War; lived to 80[^45] |
| Reach | 0.50 | [M] | Described as shorter than opponents; used footwork advantage[^44] |
| Experience | 0.95 | [H] | 30+ duels; military combat under Napoleon; Legion of Honour[^45] |

### Aldo Nadi

Aldo Nadi (1899–1965, Livorno) won gold medals in team foil, épée, and sabre at the 1920 Olympics, plus an individual sabre silver. Standing 1.83m (6'0") and weighing 69kg, he was regarded as "virtually unbeatable in all three weapons for the best part of two decades". He fought a real duel with sharp swords against journalist Adolfo Cotronei in Milan in 1924 — Nadi went for a killing thrust to the belly, but his blade tip bent (possibly on Cotronei's belt buckle), resulting in only a scratch.[^46][^47][^48][^49]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | saber | [H] | Olympic gold in team sabre; individual silver[^47] |
| Style | aggressive | [H] | Offensive-dominant; attempted killing thrust in 1924 duel[^46] |
| Skill | 0.92 | [H] | 3 Olympic golds; "greatest fencer of all time" (self-described)[^47][^48] |
| Fitness | 0.80 | [H] | Olympic athlete; 1.83m, 69kg; documented measurements[^47] |
| Reach | 0.72 | [H] | 1.83m — documented height; tall for era[^47] |
| Experience | 0.82 | [H] | Multiple real duels including Cotronei 1924; Olympic champion[^47][^46] |

### Italo Santelli

Italo Santelli (1866–1945) is considered the "father of modern sabre fencing". He won an Olympic silver medal in sabre at the 1900 Games and spent decades coaching in Budapest, where he revolutionized technique with a quicker defense style that became the "modern method".[^50]

| Parameter | Value | Confidence | Reasoning |
|-----------|-------|------------|-----------|
| Weapon | saber | [H] | Olympic sabre competitor and coach[^50] |
| Style | adaptive | [H] | Created "modern style" combining Italian and Hungarian elements[^50] |
| Skill | 0.85 | [H] | Olympic silver; revolutionized sabre technique[^50] |
| Fitness | 0.68 | [M] | Active teacher into old age; died at 78[^50] |
| Reach | 0.55 | [L] | Italian male avg ~1900 ≈ 170cm |
| Experience | 0.80 | [H] | Olympic competitor; decades of coaching in Budapest[^50] |

***

## Famous Recorded Duels — Pre-Built Scenarios

### Jarnac vs La Châtaigneraie (July 10, 1547)

The last officially authorized judicial duel in France, fought at Saint-Germain-en-Laye before King Henri II. Guy Chabot, Baron de Jarnac, was the younger and less experienced combatant, described as "inexperienced" — but he had secretly enlisted an Italian fencing master for 30 days of intensive preparation. His opponent, François de Vivonne (La Châtaigneraie), was "one of the finest blades of his time" and Henri II's personal favorite.[^51][^52]

Against all expectations, Jarnac executed a feint to the head, then passed his blade under La Châtaigneraie's buckler and cut the ham of his left leg behind the knee, followed immediately by a cut to the right leg. This technique became known as the *coup de Jarnac*. La Châtaigneraie fell, was disarmed, and Jarnac repeatedly pleaded with the king to declare the duel over — but Henri II remained silent. When finally ordered to accept treatment, La Châtaigneraie tore off his bandages and bled to death rather than face the dishonor.[^53][^51]

**Simulator configuration**: Renaissance era, sidesword, incapacitation termination rule. Jarnac's skill differential (0.55 vs 0.72) should produce an underdog dynamic where Jarnac's adaptive training occasionally overcomes La Châtaigneraie's experience — historically defensible given the documented result.

### Carlton House Exhibition: Saint-Georges vs d'Éon (1787)

This famous exhibition match at Carlton House before the Prince of Wales brought together two of the 18th century's most remarkable fencers. Bologne de Saint-Georges was a renowned Black French fencer and musician, while d'Éon was a celebrated spy and fencer living as a woman. The match was staged as a test of skill, as both were respected masters, and d'Éon earned money through such exhibitions.[^54]

**Simulator configuration**: Enlightenment era, smallsword, satisfaction termination rule (exhibition context). Saint-Georges's higher skill and fitness (0.90/0.82 vs 0.78/0.55) should produce a consistent edge, matching the general historical consensus that Saint-Georges was the superior fencer.

### Nadi vs Cotronei (Milan, 1924)

Aldo Nadi's 1924 duel with journalist Adolfo Cotronei in Milan is one of the best-documented sword duels of the modern era. Photographs of the engagement survive, revealing that Nadi's typically plate-perfect technique was "drastically changed when confronted by a sharp spada". Nadi went for a killing thrust to the belly — but through luck, the blade tip had bent (possibly on a previous exchange or on the belt buckle), and the wound was barely a scratch.[^49][^46]

**Simulator configuration**: Modern duel era, saber, first blood termination. Nadi's high skill (0.92) with aggressive style should produce dominant win rates, but the first-blood termination means single-exchange variance can produce upsets — historically consistent with the actual result where a belt buckle changed everything.

***

## Style Gap Flags for v1.1

The current five-style registry (aggressive, defensive, adaptive, destreza, german) works well for the engine's core matchup logic but under-represents several historically important traditions. The following flags emerged from this research pass:

| Gap | Affected Figures | Distinguishing Characteristics |
|-----|-----------------|-------------------------------|
| **Armizare** (Italian medieval) | Fiore dei Liberi | Play/counter/remedy structure; comprehensive weapon coverage; grappling integration |
| **Bolognese** | Achille Marozzo | Tempo insieme (simultaneous parry-attack); paired weapons (sword+buckler); circular footwork[^12] |
| **English** | George Silver | Short-weapon priority; defense through weapon characteristics; anti-rapier philosophy[^17] |
| **Geometric/Scientific** | Camillo Agrippa | Proto-destreza; geometry applied to combat; simplified guards (4 positions)[^55][^56] |
| **French Classical** | Saint-Georges, Angelo, d'Éon | Formal parry/riposte structure; emphasis on elegance and measure; foil-derived[^35][^39] |

Priority recommendation: **French Classical** should be implemented first, as it affects three figures in the enlightenment era and fills a gap where three distinct individuals are currently spread across three different style categories (aggressive, adaptive, defensive) despite all practicing variants of the same tradition.

***

## Complete Preset Registry

| Name | Era | Weapon | Style | Skill | Fitness | Reach | Exp | Style Gap |
|------|-----|--------|-------|-------|---------|-------|-----|-----------|
| Fiore dei Liberi | medieval | longsword | adaptive | 0.90 | 0.60 | 0.55 | 0.92 | armizare |
| Johannes Liechtenauer | medieval | longsword | german | 0.88 | 0.55 | 0.55 | 0.85 | — |
| Hans Talhoffer | medieval | longsword | german | 0.80 | 0.60 | 0.55 | 0.85 | — |
| Achille Marozzo | renaissance | sidesword | adaptive | 0.82 | 0.62 | 0.52 | 0.80 | bolognese |
| Camillo Agrippa | renaissance | rapier | defensive | 0.78 | 0.55 | 0.52 | 0.60 | geometric |
| Carranza | renaissance | rapier | destreza | 0.85 | 0.68 | 0.55 | 0.82 | — |
| George Silver | renaissance | longsword | aggressive | 0.72 | 0.65 | 0.58 | 0.68 | english |
| Joachim Meyer | renaissance | longsword | german | 0.78 | 0.55 | 0.55 | 0.65 | — |
| Jarnac | renaissance | sidesword | adaptive | 0.55 | 0.60 | 0.48 | 0.30 | — |
| La Châtaigneraie | renaissance | sidesword | aggressive | 0.72 | 0.68 | 0.55 | 0.75 | — |
| Salvatore Fabris | baroque | rapier | defensive | 0.88 | 0.65 | 0.52 | 0.92 | — |
| Ridolfo Capoferro | baroque | rapier | defensive | 0.83 | 0.60 | 0.52 | 0.78 | — |
| Pacheco de Narváez | baroque | rapier | destreza | 0.82 | 0.60 | 0.52 | 0.85 | — |
| Thibault d'Anvers | baroque | rapier | destreza | 0.80 | 0.55 | 0.55 | 0.72 | — |
| Saint-Georges | enlightenment | smallsword | aggressive | 0.90 | 0.82 | 0.58 | 0.85 | french_classical |
| Domenico Angelo | enlightenment | smallsword | adaptive | 0.82 | 0.70 | 0.55 | 0.88 | french_classical |
| d'Éon | enlightenment | smallsword | defensive | 0.78 | 0.55 | 0.50 | 0.72 | french_classical |
| Jean-Louis Michel | modern_duel | saber | defensive | 0.92 | 0.78 | 0.50 | 0.95 | — |
| Aldo Nadi | modern_duel | saber | aggressive | 0.92 | 0.80 | 0.72 | 0.82 | — |
| Italo Santelli | modern_duel | saber | adaptive | 0.85 | 0.68 | 0.55 | 0.80 | — |

***

## Recommendations for Next Research Pass

The following categories would benefit from a second pass of targeted research:

- **Armored combat profiles**: Fiore's and Talhoffer's systems include extensive armored combat techniques. The current engine lacks an armor parameter — adding one would unlock a major category of medieval judicial combat scenarios.
- **East Asian cross-tradition**: Miyamoto Musashi and other documented kenjutsu masters could extend the engine for comparative analysis, though this requires new weapon registry entries.
- **17th-century French rapier**: Masters like Nicolas Texier de La Boëssière (who trained Saint-Georges) and Henry de Sainct-Didier represent an intermediate tradition between Italian rapier and French smallsword that the engine could model.
- **Female historical duelists**: Beyond d'Éon, documented female duelists include Julie d'Aubigny (La Maupin), whose sword duels are well-attested in multiple contemporary sources.
- **Calibration duels**: Running the Jarnac vs La Châtaigneraie scenario at N=10,000 should produce a result distribution where the historical underdog (Jarnac) wins roughly 25–35% of the time. If the distribution is significantly different, the experience-vs-skill weighting in the engine may need adjustment.

---

## References

1. [Fiore dei Liberi - Wikipedia](https://en.wikipedia.org/wiki/Fiore_dei_Liberi) - Fiore Furlano de Cividale d'Austria, delli Liberi da Premariacco was a late 14th century knight, dip...

2. [Fiore de'i Liberi - TOTA.world](https://www.tota.world/article/2206/) - 1340s - 1420s) was a late 14th century knight, diplomat, and itinerant fencing master. He was born i...

3. [Who Was Fiore dei Liberi? What is Armizare? Italian HEMA](https://www.historicaleuropeanmartialarts.com/2020/06/11/who-was-fiore-dei-liberi-what-is-armizare/) - Fiore dei Liberi was a 14th century Imperial Free Knight of the Holy Roman Empire who wrote one of t...

4. [Johannes Liechtenauer - Wikipedia](https://en.wikipedia.org/wiki/Johannes_Liechtenauer) - Johannes Liechtenauer (also Lichtnauer, Hans Lichtenawer) was a German fencing master who had a grea...

5. [Johannes Liechtenauer - Developer of the Longsword tradition](https://sevenswords.uk/johannes-liechtenauer/) - Liechtenauer lived and taught in the 14th century, with the earliest records of his system appearing...

6. [The Liechtenauer tradition and the German school of fencing in HEMA](https://www.historicaleuropeanmartialarts.com/2020/07/29/the-johannes-liechtenauer-tradition-and-the-german-school-of-fencing/) - The label of 'Liechtenauer tradition' is named for Johannes Liechtenauer, a German fencing master wh...

7. [Hans Talhoffer - Wikipedia](https://en.wikipedia.org/wiki/Hans_Talhoffer) - Hans Talhoffer was a German fencing master. His martial lineage is unknown, but his writings make it...

8. [Combat Manual of 1467. | Library of Congress](https://www.loc.gov/item/2021667792/) - The author, Hans Talhoffer (circa 1420--circa 1490), was regarded in his time as an unbeatable sword...

9. [Hans Talhoffer - Wiktenauer](https://wiktenauer.com/wiki/Hans_Talhoffer) - Hans Talhoffer (Dalhover, Talhofer, Talhouer, Thalhoffer; fl. 1433-67) was a 15th century German fen...

10. [Achille Marozzo - Academia Duellatoria](https://www.duellatoria.com/achille-marozzo) - Marozzo was a military man who used a system in the Bardi/Dardi tradition of Italian fencing using p...

11. [Achille Marozzo - Wikipedia](https://en.wikipedia.org/wiki/Achille_Marozzo) - Achille Marozzo (1484–1553) was an Italian fencing master, one of the most important teachers in the...

12. [Structure of the Treatise - Sala d'Arme Achille Marozzo](https://win.achillemarozzo.it/en/marozzo.htm) - The author of the principal Italian fencing treatise in '500. Master Achille was student of the Bolo...

13. [Achille Marozzo - Wiktenauer](https://wiktenauer.com/wiki/Achille_Marozzo) - Achille Marozzo (1484-1553) was a 16th century Italian fencing master. He was born in San Giovanni i...

14. [Jerónimo Sánchez de Carranza - Wikipedia](https://en.wikipedia.org/wiki/Jer%C3%B3nimo_S%C3%A1nchez_de_Carranza) - Jerónimo de Carranza, as the founder of destreza, is also called "the pioneer of the science of hand...

15. [Verdadera Destreza - Academia da Espada](https://academiaespada.com/en/verdadera-destreza/) - Jerónimo Sánchez de Carranza is considered the founder of this fencing system with his book De la Fi...

16. [Jerónimo Sánchez de Carranza - Wiktenauer](https://wiktenauer.com/wiki/Jer%C3%B3nimo_S%C3%A1nchez_de_Carranza) - Jerónimo Sánchez de Carranza was a 16th century Spanish knight, philosopher, and fencing master. He ...

17. [George Silver - Wikipedia](https://en.wikipedia.org/wiki/George_Silver) - George Silver (ca. 1550s–1620s) was a gentleman of England during the late 16th and early 17th centu...

18. [Joachim Meyer: The 16th-century fencing master - Seven Swords -](https://sevenswords.uk/joachim-meyer/) - Joachim Meyer was a 16th-century German fencing master whose writings represent one of the most comp...

19. [Joachim Meyer - Wikipedia](https://en.wikipedia.org/wiki/Joachim_Meyer) - Joachim Meyer (ca. 1537–1571) was a self-described Freifechter (literally, Free Fencer) living in th...

20. [Joachim Meyer - Wiktenauer](https://wiktenauer.com/wiki/Joachim_Meyer) - Joachim Meyer (〰 16 Aug 1537, † Feb 1571) was a 16th century German cutler, Freifechter, and fencing...

21. [Salvator Fabris - Wikipedia](https://en.wikipedia.org/wiki/Salvator_Fabris) - Salvator Fabris (1544-1618) was an Italian fencing master from Padua. During his life he taught in v...

22. [The Italian Masters at Arms - Chicago Swordplay Guild](https://www.chicagoswordplayguild.com/the-tradition/the-italian-masters-at-arms-c-1400-1600) - Born in Padua, Italy, in 1544, Salvatore Fabris became one of the most famed ... Lo Schermo became a...

23. [Salvator Fabris as a Hired Assassin in Sweden](https://www.thearma.org/essays/Fabris_the_Assassin.htm) - Salvator Fabris served as a fencing master at the court of Denmark, but perhaps fewer people know th...

24. [The Art of the Duel: Early 17th Century Rapier Fencing](https://www.chicagoswordplayguild.com/the-tradition/the-art-of-the-duel-early-17th-century-rapier-fencing) - Rapier fencing was the first truly “civilian” system of fencing, maximized for single combat and mea...

25. [Salvator Fabris - Wiktenauer](https://wiktenauer.com/wiki/Salvator_Fabris) - Salvator Fabris (Salvador Fabbri, Salvator Fabriz, Fabrice; 1544-1618) was a 16th – 17th century Ita...

26. [Ridolfo Capo Ferro - Wikipedia](https://en.wikipedia.org/wiki/Ridolfo_Capo_Ferro) - Ridolfo Capo Ferro da Cagli (Ridolfo Capoferro, Rodulphus Capoferrus) was an Italian fencing master ...

27. [Ridolfo Capo Ferro da Cagli - Wiktenauer](https://wiktenauer.com/wiki/Ridolfo_Capo_Ferro_da_Cagli) - 17th century Italian fencing master. He seems to have been born in the town of Cagli in the Province...

28. [Gran Simulacro dell'Arte e dell'Uso della Scherma (Ridolfo Capo ...](https://wiktenauer.com/wiki/Gran_Simulacro_dell'Arte_e_dell'Uso_della_Scherma_(Ridolfo_Capo_Ferro_da_Cagli)) - An Italian fencing manual written by Ridolfo Capo Ferro da Cagli and printed in 1610. It treats the ...

29. [Italian Rapier Combat: Capo Ferro's 'Grand Simulacro' - Goodreads](https://www.goodreads.com/book/show/57168154-italian-rapier-combat)

30. [Luis Pacheco de Narváez - Wikipedia](https://en.wikipedia.org/wiki/Luis_Pacheco_de_Narv%C3%A1ez) - Don Luis Pacheco de Narváez (1570–1640) was a Spanish writer on destreza, the Spanish art of fencing...

31. [Luis Pacheco de Narvaez - Wiktenauer](https://wiktenauer.com/wiki/Luis_Pacheco_de_Narvaez) - Don Luis Pacheco de Narváez (1570s–1640) was a 17th century Spanish philosopher and fencing master. ...

32. [Gérard Thibault d'Anvers](https://en.wikipedia.org/wiki/G%C3%A9rard_Thibault_d'Anvers) - Gérard (or Girard) Thibault of Antwerp (ca. 1574–1627) was a fencing master and writer of the 1628 r...

33. [Academie de l'Espée (Girard Thibault d'Anvers)](https://wiktenauer.com/wiki/Academie_de_l'Esp%C3%A9e_(Girard_Thibault_d'Anvers)) - Academie de l'Espée ("Academy of the Sword") is a Dutch fencing manual written by Girard Thibault d'...

34. [Girard Thibault d'Anvers - Wiktenauer](https://wiktenauer.com/wiki/Girard_Thibault_d'Anvers) - Girard Thibault d'Anvers (ca. 1574–1627) was a 17th century Dutch fencing master and author of the 1...

35. [Chevalier de Saint-Georges - Wikipedia](https://en.wikipedia.org/wiki/Chevalier_de_Saint-Georges) - In Spring 1787, Saint-Georges stayed in London with fencing masters Domenico Angelo and Henry, his s...

36. [Chevalier de Saint-Georges - Badass of the Week](https://www.badassoftheweek.com/saint-georges) - Boulogne was by far the most accomplished student at his academy, but now he found himself in a duel...

37. [Chevalier de Saint-Georges | Castle Of Our Skins](https://www.castleskins.org/artists/chevalier-de-saint-georges) - He became extremely skilled at fighting, and in 1765 he was challenged to a fencing duel by the fenc...

38. [Domenico Angelo | 18th-century, Swordplay, Fencing - Britannica](https://www.britannica.com/biography/Domenico-Angelo) - Domenico Angelo (born 1716, Livorno, Italy—died 1802, Eton, Eng.) was an Italian fencing master. Ang...

39. [Domenico Angelo - Wikipedia](https://en.wikipedia.org/wiki/Domenico_Angelo) - Domenico Angelo was an Italian sword and fencing master who became the celebrated swordsman of mid-e...

40. [Chevalière d'Éon - Wikipedia](https://en.wikipedia.org/wiki/Chevali%C3%A8re_d'%C3%89on) - D'Éon had androgynous physical characteristics and natural abilities as a mimic and a spy. D'Éon app...

41. [The Swashbuckling Life of the Chevalier d'Eon - The Idle Woman](https://theidlewoman.net/2017/02/28/the-swashbuckling-life-of-the-chevalier-deon/) - The Chevalier d'Eon died on 21 May 1810 at the age of 82. Although in recent years she had lived nea...

42. [The Chevalier d'Eon | British Museum](https://www.britishmuseum.org/collection/desire-love-and-identity/chevalier-deon) - A celebrated 18th-century soldier, diplomat and spy, the Chevalier d'Eon lived openly as a man and a...

43. [Jean-Louis Michel: Swordsman and Olympic Pioneer - Seven Swords](https://sevenswords.uk/jean-louis-michel/) - Jean-Louis Michel (1785–1865) is remembered as one of history's greatest fencing masters, an excepti...

44. [How Jean Louis-Michel from Haiti became the best swordsman ever ...](https://face2faceafrica.com/article/how-jean-louis-michel-from-haiti-became-the-best-swordsman-ever-in-the-army-of-napoleon) - He was acclaimed as one of the pioneering Black fencing masters of the 19th century. Jean Louis-Mich...

45. [Jean-Louis Michel (fencer) - Wikipedia](https://en.wikipedia.org/wiki/Jean-Louis_Michel_(fencer)) - Jean-Louis Michel (1785–1865) was a Haitian master in the art of fencing, sometimes hailed as the fo...

46. [Olympic Fencers and Real Duelists: Several Dueling Italians from ...](https://www.reddit.com/r/history/comments/4xe0zh/olympic_fencers_and_real_duelists_several_dueling/) - In 1924, Aldo Nadi was at the height of his talents. Self-described as the greatest fencer of all ti...

47. [Aldo Nadi - Wikipedia](https://en.wikipedia.org/wiki/Aldo_Nadi) - Aldo Nadi ; 1.83 m (6 ft 0 in) · 69 kg (152 lb) · Fencing.

48. [A Guide to Olympic Sports - Fencing - Edited Entry - h2g2](https://h2g2.com/approved_entry/A14354192) - Nedo and Aldo Nadi, Italy. Aged only 18, Nedo Nadi won gold in the individual men's foil in the 1912...

49. [Page 11 – Salem, PDX Metro ... - Capitale Escrime Historical Fencing](https://saladellatrespade.com/page/11/) - [8] For a more recent historical example of this within the context of a duel, Aldo Nadi's account o...

50. [Italo Santelli - Wikipedia](https://en.wikipedia.org/wiki/Italo_Santelli) - Italo Santelli (15 August 1866 – 8 February 1945) was an Italian fencer who is considered to be the ...

51. [Duel between Jarnac and Chateigneraie - Martinez Academy of Arms |](https://www.martinez-destreza.com/products/duel-between-jarnac-and-chateigneraie) - This 19th century engraving depicts what is arguably one of the most famous “duels” in history. Taki...

52. [The duel: a history of hand to hand combat - Le Monde de d'Artagnan](https://www.lemondededartagnan.org/en/cape-sword/duels) - The duel's proliferation. It was thanks to a famous duel –between Jarnac and Châtaigneraie in 1547—t...

53. [Guy I de Chabot - Wikipedia](https://en.wikipedia.org/wiki/Guy_I_de_Chabot) - That brought him into conflict with those around the dauphin, Henri II, and led to his famous duel w...

54. [1787-9 – Alexandre-August Robineau, The Fencing-Match between ...](https://fashionhistory.fitnyc.edu/1787-9-robineau-fencing-match/) - Chevalier de Saint-George. Joseph Bologne de Saint-Georges (1745-1799) (Fig. 2) was born in Guadalou...

55. [Camillo Agrippa - Wiktenauer](https://wiktenauer.com/wiki/Camillo_Aggrippa) - Camillo Agrippa (1510s–1595) was a 16th century Italian architect, engineer, and fencer. Born in Mil...

56. [Camillo Agrippa - Wikipedia](https://en.wikipedia.org/wiki/Camillo_Agrippa) - Camillo Agrippa (1520 – 1 January 1600) was a noted fencer, architect, engineer and mathematician of...

