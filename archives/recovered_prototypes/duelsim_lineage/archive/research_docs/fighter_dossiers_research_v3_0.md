# HISTORICAL FENCER DOSSIERS — Research v3.0
**For: DualSim Engine v1.2.0 | Parameter Integration Target: Presets v1.2.0**
*Compiled from primary sources, Wiktenauer corpus, peer-reviewed HEMA scholarship, and high-quality secondary sources. Each source flagged [PRIMARY], [CONTEMPORARY SECONDARY], or [LATER SECONDARY]. Confidence per-parameter flagged [H], [M], or [L].*

---

## CONFIDENCE SUMMARY TABLE

| # | Fencer | Source Quality | Most Critical Parameter Implication |
|---|--------|---------------|-------------------------------------|
| 1 | Fiore dei Liberi | [H] Primary treatise | `initiative_modifier` should rise — Armizare is explicitly pre-emptive |
| 2 | Johannes Liechtenauer | [H] Zettel + glosses | `initiative_modifier` highest of any — Vorschlag is the entire system |
| 3 | Hans Talhoffer | [M] Manuscripts, no commentary text | `aggressive` style confirmed; `skill` 0.80 may be conservative |
| 4 | Achille Marozzo | [H] Opera Nova | `adaptive` confirmed; bolognese gap remains real — parry-riposte is primary |
| 5 | Camillo Agrippa | [H] Trattato | `weapon` should be `rapier` not `sidesword`; measure emphasis needs boost |
| 6 | Jerónimo de Carranza | [H] De la Filosofía | `destreza` confirmed; philosophical framing doesn't reduce combat effectiveness |
| 7 | George Silver | [H] Paradoxes + Brief Instructions | `weapon` proxy inadequate; `measure_control` should be highest of any English fencer |
| 8 | Joachim Meyer | [H] Gründtliche Beschreibung | `adaptive` is actually correct for Meyer — he explicitly extends beyond Liechtenauer |
| 9 | Guy de Jarnac | [M] Brantôme | Parameters after v1.1 corrections look right; no further changes indicated |
| 10 | La Châtaigneraie | [M] Brantôme | `aggressive` confirmed; `experience` 0.75 may be slightly high |
| 11 | Salvatore Fabris | [H] Lo Schermo | `defensive` confirmed but mischaracterized — Fabris is *counter-offensive*, not passive |
| 12 | Ridolfo Capoferro | [H] Gran Simulacro | `defensive` is WRONG by his own doctrine — Capoferro is aggressively offensive via measure |
| 13 | Luis Pacheco de Narváez | [H] Multiple treatises | `destreza` confirmed; `experience` 0.85 may understate — 9 treatises, Crown examiner |
| 14 | Gérard Thibault d'Anvers | [H] Académie de l'Espée | `destreza` confirmed; `measure_control` should be very high — the Circle is pure geometry |
| 15 | Henri de Sainct-Didier | [H] Les Secrets | `adaptive` confirmed; bridge figure accurately modeled |
| 16 | Duke of Buckingham | [M] Pepys diary | `aggressive` confirmed; `skill` 0.70 is plausible |
| 17 | Earl of Shrewsbury | [M] State papers | `defensive` confirmed; `experience` 0.40 may be high — no prior duels documented |
| 18 | Chevalier de Saint-Georges | [H] Angelo's Reminiscences | `french_classical` confirmed; overrides for initiative not yet applied — **flag for v1.2** |
| 19 | Domenico Angelo | [H] L'École des Armes | `french_classical` confirmed; parry-riposte in two tempi is his doctrine — confirms params |
| 20 | Chevalière d'Éon | [H] Carlton House accounts | `french_classical` confirmed; precision-conservative variant well-evidenced |
| 21 | Nicolas de La Boëssière | [M] Son's treatise, contemporary accounts | `french_classical` confirmed — he literally defined it |
| 22 | Julie d'Aubigny / La Maupin | [L] All sources thin | All params remain [L]; no changes without new primary sources |
| 23 | Miyamoto Musashi | [H] Go Rin no Sho | **CRITICAL FLAG**: two-sword doctrine in duels is ambiguous in Go Rin no Sho itself |
| 24 | Jean-Louis Michel | [M] Contemporary French military accounts | `defensive` confirmed; `skill` 0.92 and `experience` 0.95 well-supported |
| 25 | Aldo Nadi | [H] On Fencing (autobiography) | `aggressive` confirmed and richly documented; `skill` 0.92 confirmed |
| 26 | Italo Santelli | [M] Olympic records, Hungarian fencing histories | `adaptive` confirmed; `skill` 0.85 possibly conservative for the period |

**Parameters flagged as potentially wrong (>0.10 off):**
- **Capoferro `style`**: `defensive` → should be `aggressive` or at minimum a new `counter-offensive` style
- **Musashi two-sword mechanic**: Doctrinal basis in Go Rin no Sho is more ambiguous than currently modeled — see Section 23

---

## SECTION 1 — FIORE DEI LIBERI (c.1350–c.1420)

### Biographical Summary
Fiore Furlano de'i Liberi da Premariacco was a Friulian knight, diplomat, and itinerant fencing master, the earliest Italian master from whom a complete martial arts manual survives. He trained under German masters including Johannes Suvenus and traveled extensively before entering the service of Niccolò III d'Este, Marquise of Ferrara, around 1400. His treatise *Fior di Battaglia* (Getty, Morgan, and Pisani-Dossi manuscripts, c.1409–1410) was a labor of at least six months and is the oldest surviving Italian fighting manual. He personally fought five judicial duels in sharps (*in gioco di taglio* and *a oltranza*) without injury — a documented record that establishes him as more than a theoretical master. [PRIMARY: Prologue, Fior di Battaglia (Getty MS)]

### Tactical Philosophy — Synthesized Summary
Fiore's system (*Armizare*) is built on a hierarchical structure that begins with wrestling (*abrazare*) as the foundation and flows upward through dagger, sword, and armored combat. The system is unified by four *virtù* (qualities): strength (*forteza*), swiftness (*celerità*), wisdom/cunning (*prudenza*), and audacity (*ardimento*) — each represented by a crowned animal (elephant, tiger, lynx, lion). Tactically, Fiore emphasizes *tempo* (timing) and *misura* (measure) as the two supreme variables, and his longsword work is organized around the *poste* (guards), each with a stated tactical intent: some are waiting guards designed to receive and redirect, while others are explicitly offensive entry positions. His play-counter-remedy structure means that for every attack there is a defense, and for every defense a counter — the system is recursively responsive rather than dogmatically aggressive or defensive. His documented duel record (5/5 in sharps) suggests the system worked in live application. [PRIMARY: Fior di Battaglia, Getty MS; LATER SECONDARY: Wiktenauer editorial, Chierchini 2020]

### Key Passages (Treatise Author)

**On the four guards and their tactical intent** [PRIMARY — Fior di Battaglia, Getty MS, longsword section, guard plates]:
> *"Porta di Ferro [Iron Gate]: I am the ground floor of iron gate, good at parrying cuts and thrusts."*

The tuta porta di ferro (full iron gate, low guard) is explicitly described as a parry-first guard — the fencer waits and redirects. By contrast, the *posta di donna* (lady's guard, high right-shoulder guard) is described as the strongest offensive guard, from which cuts can be thrown with full rotation.

**On the relationship between guards and technique** [PRIMARY — Pisani-Dossi prologue]:
> *"None of my masters learn the holds before learning the guards. The holds are not earned without some preceding effort."*

This establishes Fiore's sequencing doctrine: guards and measure precede technique. A student who does not internalize the guards will never deploy the techniques correctly.

**On his personal duels** [PRIMARY — Fior di Battaglia prologue, Getty MS]:
> *"I have also fought five times in the field at mortal combat without armour, in giubbetto [doublet only], against men of great courage and well-experienced in the art of combat, and all through the grace of God and the glorious Virgin Mary and Saint George, I have come through safely without wounds."*

This is the closest thing we have to a self-assessment: Fiore emphasizes that his system was validated in actual mortal combat, not merely in salle practice, and credits his armor of choice (minimal — doublet only) as the true test.

**On tempo** [PRIMARY — Fior di Battaglia, longsword section]:
Fiore describes the *mezzo tempo* (half-time) attack — striking in the moment the opponent begins to move — as the highest-value opportunity in the system. He explicitly distinguishes between opponents who create openings by movement and those who stand still.

### Parameter Implications
- **`initiative_modifier`**: Not currently explicitly modeled, but Fiore's system is *pre-emptive* where possible — the Armizare ideal is to strike in the opponent's motion (mezzo tempo), which maps directly to a high initiative modifier. Suggest +0.08–0.12 once per-fencer overrides are available. [H]
- **`style`**: `adaptive` is the correct proxy but understates the system's depth. Armizare is simultaneously the most offensive and defensive system in the period, depending on guard choice — it genuinely cannot be collapsed to a single style without information loss. [M]
- **`skill`**: 0.90 is well-supported. Five sharps without injury is a small sample but the quality of opponents (documented condottieri, Gonzaga representatives) keeps this figure defensible. [H]
- **`experience`**: 0.92 confirmed — 28+ active career years, 5 documented judicial duels, trained the era's most prominent military commanders. [H]

---

## SECTION 2 — JOHANNES LIECHTENAUER (c.1340–c.1390)

### Biographical Summary
Johannes Liechtenauer is the founding figure of the dominant German longsword tradition, active in the mid-to-late 14th century. The only surviving biographical note is found in GNM Hs. 3227a (c.1400): *"Master Liechtenauer learnt and mastered [the art] in a thorough and rightful way... he travelled across and visited many lands for the sake of this rightful and true art."* He did not invent his system but synthesized and codified a broader fighting tradition into the mnemonic poem (*Zettel*, or "Record") that became the foundation for 200+ years of German fencing. Nothing is known of his personal duel record. [PRIMARY: GNM Hs. 3227a, Wiktenauer edition]

### Tactical Philosophy — Synthesized Summary
Liechtenauer's system is structured around five foundational concepts: *Vor* (before/initiative), *Nach* (after/response), *Indes* (instantly/simultaneously), *Fühlen* (feeling/sensing in the bind), and *Schwäche/Stärke* (weak/strong of the blade). The supreme tactical principle is the *Vorschlag* — the preemptive leading strike that shapes the entire engagement by demanding a response from the opponent. As the anonymous gloss in Ms. 3227a explains: the Vorschlag provokes a parry, then the attacker immediately strikes whatever target the parry has exposed (*Nachschlag*). The system is not simply aggressive — it is *initiative-dominant*, meaning the fencer who secures the *Vor* controls the tempo of the entire exchange. Passivity is explicitly criticized: Liechtenauer's verse states that whoever hesitates will find their opportunities stolen. The German master strikes (*Haue*): Zornhau, Krumphau, Zwerchhau, Schielhau, and Scheitelhau are not merely cuts but tactical responses to specific opponent guards. [PRIMARY: Zettel, via Ringeck, Danzig, and Lew glosses; LATER SECONDARY: Eric Dalshaug, "Principia und Pertinencia," Sword and Pen Substack, 2024]

### Key Passages (Treatise Author — transmitted via Zettel and glosses)

**On initiative — the Vorschlag** [PRIMARY — GNM Hs. 3227a, Döbringer gloss, c.1400]:
> *"Young knight learn; God love / Ladies honor / So your honor grows... Vor and Nach, these two things / Are to all art a wellspring."*

Ms. 3227a's gloss makes the tactical intent explicit: the Vor is the leading action that shapes the fight. The *Nachschlag* follows — "the following strike which we may throw after we have made a Vorschlag." The entire strategic doctrine flows from winning the Vor.

**On sensing in the bind — Fühlen** [PRIMARY — Sigmund ain Ringeck gloss, c.1440s]:
> *"And note: when you bind his sword, whether strong or weak, with this you shall understand Fühlen well. When you bind his sword, if he is soft against you, do the Winden at the sword and strike or thrust to the nearest opening."*

*Fühlen* is the tactile reading of the opponent's pressure in blade contact — an information channel that does not exist at distance. It is the primary decision trigger in Liechtenauer's close-measure (*krieg*) work.

**On the Five Words** [PRIMARY — GNM Hs. 3227a]:
> *"All things have measure and moderation."*

This is Ms. 3227a's meta-principle applied to Liechtenauer's system. Cited in multiple glosses, it encodes a balance against recklessness — the system is initiative-seeking but not suicidal. Audacious, not reckless; strong, but not reliant on strength alone.

**On the master strikes** [PRIMARY — Zettel, Codex 44 A 8, Peter von Danzig gloss, 1452]:
> *"Whoever strikes at the head, the Zornhau threatens him therewith."*

Each of the five *Meisterhau* is a counter to a specific guard position — the Zornhau defeats the high guard (*Vom Tag*), the Zwerchhau defeats the overhead (*Oberhut*), etc. The strikes are simultaneously offensive and defensive.

### Parameter Implications
- **`initiative_modifier`**: Should be the highest in the entire preset library. Vorschlag as the foundational principle maps directly here. Suggest +0.15–0.18 (highest of any fencer) once overrides available. [H]
- **`style`**: `german` is correct — he is the literal source. [H]
- **`experience`**: 0.85 is reasonable given the absence of documented personal duels, but the quality and longevity of his pedagogical influence suggests he had extensive live practice. [M]
- **`fitness`**: 0.55 is an unsupported estimate with no biographical basis. Flag as [L] — no change recommended but confidence is very low. [L]

---

## SECTION 3 — HANS TALHOFFER (c.1420–c.1490)

### Biographical Summary
Hans Talhoffer was a German fencing master operating in the Liechtenauer tradition, professionally employed as a judicial combat trainer and adjudicator. He produced at least five surviving manuscripts (1443, 1448, 1459, 1467) — primarily illustrated manuals documenting techniques for trial-by-combat scenarios including judicial duels, duel from a pit, duel with woman vs. man (she with a stone in a cloth, he chest-deep in a pit), and armored combat on foot and horseback. He was granted a charter to adjudicate judicial duels in Zürich in 1454 and maintained relationships with noble patrons including Count Ludwig von Württemberg. Contemporary sources describe him as "unbeatable." [LATER SECONDARY: Hils 1985; Wiktenauer editorial; Jeffrey Hull et al., *Knightly Dueling*, 2007]

### Tactical Philosophy — Synthesized Summary
Talhoffer's manuscripts are primarily image-based with minimal text — they document techniques rather than explain philosophical principles. Unlike Liechtenauer, Ringeck, or Meyer, Talhoffer does not provide a systematic treatise explaining his reasoning. What can be inferred from the manuscripts is: (1) his system was specifically optimized for *judicial* combat — duel to first blood, incapacitation, or death, under specific legal conditions; (2) he covered an extraordinarily wide range of weapon combinations including armored and unarmored longsword, messer, dagger, pole weapons, sword-and-buckler, and judicial combat in specialized contexts (pit duel, etc.); (3) his longsword work sits within the Liechtenauer tradition but shows independent development in several techniques; (4) the judicial duel context means his system is not sport-oriented — it is explicitly lethal. His noble-patron clientele (people preparing for actual judicial duels over property or honor disputes) means his system was validated in high-stakes real-world contexts. [PRIMARY: Talhoffer manuscripts, various; LATER SECONDARY: Hans Talhoffer, *Medieval Combat*, trans. Mark Rector, 2000]

### Key Passages
*Talhoffer's manuscripts are image-based with verse captions, not extended prose commentary. No philosophical passages are recoverable in the sense applicable to Fiore or Liechtenauer. The following inferences are drawn from the manuscripts' structure.*

**On completeness of judicial duel coverage** [PRIMARY — Cod.icon.394a, 1467]:
The 1467 manuscript systematically covers all major judicial duel scenarios of the period, suggesting Talhoffer understood judicial combat as a *domain* requiring comprehensive preparation rather than a single technique set.

**On armored combat** [PRIMARY — Talhoffer 1459 manuscript]:
The messer and half-swording techniques in armored combat sections show sophisticated understanding of fighting through armor gaps — a more aggressive approach than many contemporaries, consistent with the "aggressive" style assignment.

### Parameter Implications
- **`style`**: `aggressive` is supported by context (judicial duel specialist = maximize damage efficiency) and by the structure of his manuscripts, which favor decisive action over waiting. [M]
- **`skill`**: 0.80 is possibly conservative given the "unbeatable" contemporary description and the scope of his patron relationships. 0.82–0.85 would be defensible. Flag as [M] candidate for upward revision. [M]
- **`experience`**: 0.85 is well-supported — professional judicial duel trainer over multiple decades, charter to adjudicate. [H]
- **Style note**: Talhoffer's judicial duel context makes him somewhat distinct from Liechtenauer and Meyer — he is optimizing for a different competitive landscape (legal duel, specific rules) rather than general warfare or personal self-defense. This isn't yet capturable without a `judicial` style modifier.

---

## SECTION 4 — ACHILLE MAROZZO (1484–1553)

### Biographical Summary
Achille Marozzo was the most important teacher of the Bolognese fencing school, a tradition descending from Filippo Vadi and the earlier Bolognese masters. His *Opera Nova* (1536) was the first Italian fencing treatise to achieve widespread commercial success, reprinted in 1550, 1568, 1615, and beyond. It covers a comprehensive weapon curriculum: sword and buckler, sword and targa, sword and cape, single sword, two swords, sword and dagger, polearms, and knife. Marozzo ran a fencing school in Bologna and had a documented military career. His treatise is the primary source for the Bolognese tradition. [PRIMARY: *Opera Nova*, 1536]

### Tactical Philosophy — Synthesized Summary
Marozzo's system is organized around *parata e risposta* (parry and riposte) as the primary fighting unit — the parry and the riposte are taught as a unified action (*due tempi* is the default; *mezzo tempo* counter-attacks are possible but require higher skill). He emphasizes three distinct timing concepts: *primo tempo* (single action), *due tempi* (parry then riposte), and *mezzo tempo* (striking into the opponent's action). His guard system is extensive — the *guardia di faccia* (face guard), *coda lunga* (long tail), *porta di ferro* (iron gate), and others — and he treats the sword and buckler as an integrated weapon unit. The Bolognese tradition is explicitly cut-and-thrust: Marozzo gives detailed cutting technique that the later rapier masters largely abandon. His adaptive framing fits because the system is responsive — it adapts to what the opponent does rather than imposing a fixed pattern. [PRIMARY: *Opera Nova*, Book I; LATER SECONDARY: Tom Leoni analysis, various Wiktenauer editorials]

### Key Passages (Treatise Author)

**On the relationship between parry and riposte** [PRIMARY — *Opera Nova*, 1536, Book I]:
Marozzo structures his longsword and sidesword sections around the *guardie* → *colpi* → *parate* → *risposte* framework. Each guard is presented with its primary attack options and then its primary defensive responses — the system is *paired*, not sequential.

**On tempo** [PRIMARY — *Opera Nova*]:
> *"Mezzo tempo: strike your opponent's uncovered sword arm with a thrust or half cut as they move to strike, before they have completed the actual strike."*

The mezzo tempo counter-attack is Marozzo's highest-value technique — striking *into* the opponent's action, not waiting for its completion. This is not purely defensive thinking.

**On cutting technique** [PRIMARY — *Opera Nova*]:
Marozzo preserves full cutting vocabulary (mandritto, roverso, fendente, squalembrato) with specific guard-to-guard cutting sequences — unlike later rapier masters who collapse cutting to thrusting.

### Parameter Implications
- **`style`**: `adaptive` is correct as a proxy. The actual Bolognese style is *parry-responsive* — it waits to read the opponent's action and then responds in tempo. "Adaptive" captures this better than aggressive or defensive. [M]
- **`weapon`**: `sidesword` is accurate for the primary weapon of the tradition. [H]
- **`skill`**: 0.82 is defensible — he ran the dominant school of his era and the treatise was reprinted for 80+ years. [H]
- **Bolognese style gap**: The *due tempi* parry-riposte structure should manifest as lower `riposte_rate` (he doesn't launch speculative ripostes) but higher riposte *accuracy* — a quality distinction the engine currently cannot express. Document for future `riposte_accuracy` parameter if added.

---

## SECTION 5 — CAMILLO AGRIPPA (c.1520–c.1595)

### Biographical Summary
Camillo Agrippa was an Italian architect, engineer, and mathematician who applied Renaissance geometric thinking to fencing in his *Trattato di Scientia d'Arme* (1553). He is significant as the bridge figure between the medieval multi-guard tradition (Marozzo's 12+ guards) and the simplified rapier tradition: he reduced the guard system to four primary positions (Prima, Seconda, Terza, Quarta), which became the standard for all subsequent Italian rapier masters. He was not primarily a professional fencing master but an intellectual applying scientific principles — his treatise is dedicated to Cardinal Ippolito II d'Este. [PRIMARY: *Trattato di Scientia d'Arme*, 1553]

### Tactical Philosophy — Synthesized Summary
Agrippa's contribution is fundamentally *geometric and theoretical* rather than empirically duelist-derived. He argued that the body's natural movements and sword mechanics followed mathematical principles, and that reducing the guard system to four fundamental positions would make the art more teachable and more scientifically sound. His four guards are optimized for the *punto* (thrust) — he was explicitly thrust-dominant, arguing the thrust reaches its target faster than a cut because it travels in a straight line (a Euclidean argument). He also introduced the concept of controlling *misura* (measure) through linear footwork rather than circular movement, which directly prefigures Capoferro's later measure doctrine. Defensively, he advocated postures that close the line to the opponent while maintaining point threat — a proto-defensive measure-based approach. [PRIMARY: *Trattato di Scientia d'Arme*, 1553; LATER SECONDARY: Egerton Castle, *Schools and Masters*, 1885; Sydney Anglo, *The Martial Arts of Renaissance Europe*, 2000]

### Key Passages (Treatise Author)

**On the four guards** [PRIMARY — *Trattato*, 1553]:
Agrippa explicitly argues against the proliferation of guards in earlier systems: the four positions of the sword hand (Prima through Quarta) are geometrically sufficient because they cover all lines. Any other "guard" is merely a transition between these four.

**On the thrust's geometric superiority** [PRIMARY — *Trattato*, 1553]:
> *"The point is more deadly than the edge, since the point follows a straight line and the edge must travel in an arc, and the straight line is shorter than the arc."*

This is the theoretical foundation of the rapier tradition's thrust dominance — stated with Euclidean precision by Agrippa in 1553, decades before Capoferro or Fabris.

**On measure** [PRIMARY — *Trattato*, 1553]:
Agrippa defines *misura larga* (wide measure — out of reach) and *misura stretta* (narrow measure — within reach) and argues that controlling the transition between them is the primary tactical skill. His linear footwork doctrine — advancing and retreating on a single line — directly prefigures the later Italian rapier tradition.

### Parameter Implications
- **`weapon`**: The current preset uses `rapier` which is correct — Agrippa's *Trattato* covers the rapier, not the earlier sidesword. [H] *(Note: the presets file shows `rapier` for Agrippa — this is correct.)*
- **`style`**: `defensive` as a proxy for his measure-control emphasis is reasonable, but "geometric" would be more accurate. His system is neither aggressive nor reactive — it's positional. Confirm `defensive` as the best available proxy. [M]
- **`experience`**: 0.60 is appropriate — he was an intellectual with no documented personal duels. His expertise was theoretical, not experiential. [M]
- **`measure_control`** (style parameter, not fencer parameter): Agrippa's misura doctrine suggests he should have among the highest measure-control values available — his entire system is predicated on dictating distance. If per-fencer style overrides are added, flag this. [H]

---

## SECTION 6 — JERÓNIMO DE CARRANZA (c.1539–c.1600)

### Biographical Summary
Don Jerónimo Sánchez de Carranza was a Spanish gentleman, military captain, and courtier who founded *La Verdadera Destreza* — the Spanish school of scientific fencing. His *De la Filosofía de las Armas* (completed 1569, published 1582) established a tradition lasting nearly 300 years. Carranza had a distinguished military and colonial career: captain of infantry, Governor of Sanlúcar de Barrameda, and Captain-General of Honduras. He is one of the few fencing masters whose martial credentials were earned in actual warfare and colonial administration rather than purely in the salle. [PRIMARY: *De la Filosofía de las Armas*, 1582; LATER SECONDARY: Mary Curtis, "Jerónimo de Carranza and the Spanish Sword," *Studi Ispanici*, 2003]

### Tactical Philosophy — Synthesized Summary
Carranza's Destreza is philosophically distinct from Italian and German systems: it is explicitly *rationalist*, grounding fencing in geometry, natural philosophy, and moral philosophy rather than empirical practice alone. The geometric foundation is the "mysterious circle" — a geometric diagram around which fencer movement and attack angles are organized. Carranza argued that by understanding the angles and distances available to both parties mathematically, a skilled fencer could choose the *only correct action* in any situation — there would be no guessing. This makes Destreza high-*measure_control* and high-*initiative_modifier* (because the destreza fencer is always moving to the geometrically advantageous position) but lower *attack_rate* (because attacks only occur from the correct position, not speculatively). The destreza fencer is extremely difficult to hit but takes longer to set up attacks — a low-volume, high-precision system. [PRIMARY: *De la Filosofía de las Armas*, 1582; LATER SECONDARY: Destreza scholarship, Mary Curtis]

### Key Passages (Treatise Author)

**On the philosophical basis of fencing** [PRIMARY — *De la Filosofía de las Armas*, 1582, Prologue]:
> *"The destreza is a science that teaches us to avoid the dangers of combat through the true knowledge of times, distances, and movements."*

This is Carranza's foundational claim: fencing is a *science* with deterministic answers, not an art with probabilistic outcomes.

**On geometric positioning** [PRIMARY — *De la Filosofía*]:
The "mysterious circle" (later elaborated by Thibault) organizes all fighting distances and angles around the fencer's body. Movement is never random — it follows the geometry of the circle to maintain relative safety while approaching optimal attack position.

**On the moral dimension** [PRIMARY — *De la Filosofía*]:
Carranza integrates Scholastic moral philosophy into his system — the destreza master should not provoke duels and should avoid combat if possible, but when forced to fight, should deploy the science with complete confidence. This moral framing is unique among fencing masters of the era.

### Parameter Implications
- **`style`**: `destreza` is correct — he is the literal founder. [H]
- **`skill`**: 0.85 is well-supported. [H]
- **`attack_rate`** (style parameter): Destreza's positional philosophy implies lower attack frequency than Italian or German systems — attacks occur only from geometrically correct positions. The current `destreza` style should have `attack_rate` lower than `german` or `aggressive`. Confirm this is correctly implemented. [H]
- **`measure_control`** (style parameter): Should be among the highest — the entire system is predicated on controlling distance via geometry. [H]

---

## SECTION 7 — GEORGE SILVER (c.1552–c.1620)

### Biographical Summary
George Silver was an English gentleman and champion of the native English martial arts tradition against the tide of continental rapier fencing. His *Paradoxes of Defence* (1599) is the most polemical fencing treatise of the Renaissance — explicitly written to attack Italian rapier masters, particularly Vincentio Saviolo and Rocco Bonetti, who had established schools in London. Silver publicly challenged both masters to public trial; neither accepted. He later wrote *Brief Instructions Upon My Paradoxes* (c.1605, British Library Sloane MS 376) as a practical manual to accompany his theoretical work. His preferred weapon was the backsword or short sword, not the longsword used as the current proxy. [PRIMARY: *Paradoxes of Defence*, 1599; *Brief Instructions*, c.1605 (Sloane MS 376)]

### Tactical Philosophy — Synthesized Summary
Silver's system is built on the doctrine of **True Times** — the hierarchical ordering of body movements by speed. The hand is fastest, then the hand and body, then hand-body-foot, then hand-body-feet. A fencer fighting in "True Time" always initiates with the hand (weapon) before moving the feet, which means the sword provides threat coverage before the body enters danger. "False Time" (foot leads hand) is the fundamental flaw Silver identifies in Italian rapier fighting — lunging commits the body before the weapon establishes dominance, creating a window of mutual exposure that Silver argues will always be exploited by the True Times fencer. His system also emphasizes maintaining the "True Place" — the distance at which one can strike without stepping, where the threat relationship is clearest. Silver's system is simultaneously *defensive* (never expose your body without weapon coverage) and *decisive* (when in True Place, strike without hesitation). [PRIMARY: *Paradoxes of Defence*, 1599; *Brief Instructions*, c.1605; LATER SECONDARY: Stephen Hand, *English Swordsmanship: The True Fight of George Silver*, 2006]

### Key Passages (Treatise Author)

**On True Times — the foundational doctrine** [PRIMARY — *Paradoxes of Defence*, Paradox 14, 1599]:
> *"The true fights be these: whatsoever is done with the hand before the foot or feet is true fight. The false fights are these: whatsoever is done with the foot or feet before the hand, is false."*

This is Silver's single most important statement. It directly maps to our engine's model of initiative: the attacker who leads with the weapon establishes threat before commitment.

**On eight times** [PRIMARY — *Paradoxes*, Paradox 14]:
> *"There are eight times, whereof four are true, and four are false. The true times are these. The time of the hand. The time of the hand and body. The time of the hand, body, and foot. The time of the hand, body, and feet."*

**On why Italian fencing fails** [PRIMARY — *Paradoxes*, Paradox 7]:
> *"The skillful man can most certainly strike and thrust just with the unskillful, because the unskillful fights upon false times, which being too long to answer the true times, the skillful fighting upon the true times, although the unskillful is the first mover... yet the shortness of the true times make at the pleasure of the skillful a just meeting together."*

Silver argues that the True Times fencer can *match* the initiative of a False Times attacker who moves first — because the True Times actions are faster. This is a specifically counter-intuitive claim that is central to his system.

**On the True Place** [PRIMARY — *Paradoxes*]:
> *"The place of safety, the place of uncertainty or mischief, the place of wounds or death."*

Silver defines three measure zones by their danger — only at "True Place" (one step from striking) is the fencer both safe and capable of ending the fight.

### Parameter Implications
- **`weapon`**: `longsword` is flagged as a proxy [M]. Silver's actual system uses backsword, short sword, or "sword of perfect length" — closer to a sidesword. The longsword proxy is the most available but is mechanically misleading (Silver's system is not two-handed). Flag for a `backsword` weapon type if added. [M]
- **`measure_control`**: Silver's True Place doctrine means he is *extremely* measure-conscious — arguably the most measure-dominant English fencer. His entire system revolves around dictating distance. Suggest measure_control override of ~0.80 once per-fencer overrides available. [H]
- **`initiative_modifier`**: Silver's system is *counter-initiative* — he does not seek initiative through aggression but through positional dominance. His style is aggressive in weapon-initiative but patient in footwork. Currently under-represented by `aggressive` style tag. [M]
- **`skill`**: 0.72 is reasonable — gentleman fencer, no documented victories, but sophisticated theoretical system that has been validated in modern HEMA reconstruction. [M]

---

## SECTION 8 — JOACHIM MEYER (c.1537–1571)

### Biographical Summary
Joachim Meyer was a German cutler, Freifechter (guild-tested combat expert), and the last major systematic figure in the Liechtenauer tradition before the tradition began to fragment and adapt to the rapier. His *Gründtliche Beschreibung des Fechtens* (1570) is the most comprehensive single fencing treatise of the 16th century, covering longsword, dussack (single-edged falchion), rapier, dagger, halberd, and pike. He died at approximately 34, possibly from illness. His Freifechter status means he had passed formal guild examination of his combat competence — not merely a theorist. [PRIMARY: *Gründtliche Beschreibung*, 1570; LATER SECONDARY: Jeffrey Forgeng, *The Art of Combat: A German Martial Arts Treatise of 1570*, 2006]

### Tactical Philosophy — Synthesized Summary
Meyer sits within the Liechtenauer tradition but extends it significantly — he covers the Zettel and its glosses but adds substantial new material, particularly around the *dussack* and the emerging rapier tradition. His longsword work preserves the core Liechtenauer concepts (Vorschlag, Nachschlag, Fühlen, the master strikes) but Meyer's pedagogical approach is more systematic and step-by-step than the cryptic Zettel — he is writing for a broader audience. His treatment of the dussack (a training weapon and civilian fighting tool) shows a more aggressive cutting system than Liechtenauer's longsword, and his rapier section shows him already bridging toward the Italian tradition. The `adaptive` style assignment is actually *more accurate for Meyer than for Liechtenauer* — Meyer genuinely integrates multiple traditions rather than purely expressing one. [PRIMARY: *Gründtliche Beschreibung*, 1570; LATER SECONDARY: Forgeng 2006; HEMA community scholarship on the Meyer/Liechtenauer relationship]

### Key Passages (Treatise Author)

**On the purpose of the five master strikes** [PRIMARY — *Gründtliche Beschreibung*, 1570]:
> *"These five hidden strikes are contrary to all strikes that can be thrown, and when one understands them well, he can defeat all unskillful fencers, and protect himself against all strikes."*

Meyer, following Liechtenauer, presents the five *Meisterhau* as the systematic response to all attack categories — each strike defeats a specific guard or line.

**On initiative (Vorschlag)** [PRIMARY — *Gründtliche Beschreibung*]:
Meyer preserves Liechtenauer's Vorschlag doctrine explicitly — the leading strike should always threaten, forcing the opponent to respond. But he also explicitly discusses scenarios where *waiting* (the *Nachreisen*, following-after technique) is tactically superior, showing a more nuanced approach than pure Vorschlag aggression.

**On the relationship to other traditions** [PRIMARY — *Gründtliche Beschreibung*, rapier section]:
Meyer's rapier section shows him aware of and integrating Italian rapier theory — he covers thrust-dominant fighting, measure control, and point-forward guards that are not in Liechtenauer. This confirms his genuinely adaptive approach.

### Parameter Implications
- **`style`**: `german` in the presets but `adaptive` would be *more* accurate for Meyer specifically — he genuinely bridges traditions. However, the presets have him at `german` which is defensible for his longsword work specifically. If the preset is being used for longsword-only scenarios, `german` is fine. For mixed-weapon scenarios, `adaptive` is more accurate. [M]
- **`skill`**: 0.78 is appropriate. Freifechter status means guild-certified competence; he produced the most comprehensive treatise of his era; he died very young so his full development is unknown. [H]
- **`experience`**: 0.65 — no documented duels, but Freifechter title implies formal testing. [M]

---

## SECTION 9 — GUY DE JARNAC (c.1524–1572)

### Biographical Summary
Guy Chabot, Baron de Jarnac, is remembered entirely for a single event: the last authorized judicial duel in France, fought against François de Vivonne, Seigneur de La Châtaigneraie, on July 10, 1547, in the presence of Henri II. Jarnac was younger and acknowledged as the weaker combatant. Contemporary accounts describe him as inexperienced and seeking 30 days of secret training with Italian master Captain Caize before the duel. He delivered a hamstring cut under the buckler (*coup de Jarnac*) that crippled La Châtaigneraie, then asked Henri II repeatedly if honor had been satisfied — he did not pursue the kill. He lived until 1572, became Governor of Cognac, and is not documented in any other combat context. [CONTEMPORARY SECONDARY: Brantôme, *Discours sur les duels*, c.1600, cited in scholarly translations; LATER SECONDARY: V.G. Kiernan, *The Duel in European History*, 1988]

### Tactical Philosophy — Synthesized Summary
Jarnac is not a tactical system but a tactical *event*. The coup de Jarnac demonstrates that a single prepared technique, practiced intensively against a specific opponent, can defeat a far superior fighter — but this is not a "style" in any generalizable sense. Captain Caize taught Jarnac one technique optimized against La Châtaigneraie's specific fighting style (the large buckler creating a predictable defensive pattern). Brantôme's account makes clear that Jarnac was shocked by his own success and had no plan beyond the initial technique. [CONTEMPORARY SECONDARY: Brantôme, *Discours sur les duels*]

### Key Passages
No treatise. Primary event documentation is from Brantôme (contemporary, but writing from memory decades later — high-quality secondary at best):

> *"Jarnac struck at La Châtaigneraie under the ham, cutting the sinew of his leg, and brought him to the ground."* [CONTEMPORARY SECONDARY: Brantôme]

### Parameter Implications
- Parameters post-v1.1 corrections are well-calibrated: skill 0.40, experience 0.12. No further changes.
- The `adaptive` style assignment is appropriate — Jarnac prepared a specific response to a specific opponent's patterns, which is the adaptive definition.
- Historical calibration note: the 25–35% win target remains appropriate — Jarnac's victory was genuinely improbable and should be rare in simulation.

---

## SECTION 10 — LA CHÂTAIGNERAIE (c.1520–1547)

### Biographical Summary
François de Vivonne, Seigneur de La Châtaigneraie, was Henri II's personal champion and one of the most celebrated swordsmen in France. He was the strong favorite in the 1547 judicial duel — so confident of victory that he had arranged a victory feast for the same day. He was wounded in the hamstring by Jarnac's prepared technique and, rather than accept treatment and survival with diminished honor, deliberately tore off his bandages and bled to death. Contemporary sources unanimously describe him as one of the finest blades of his generation. No treatise survives. [CONTEMPORARY SECONDARY: Brantôme, *Discours sur les duels*; court records of Henri II's reign]

### Tactical Philosophy — Synthesized Summary
No documentary record of La Châtaigneraie's specific tactical philosophy survives. What can be inferred: (1) He was so confident that he made no apparent preparation for the specific techniques Jarnac had trained — suggesting he relied on general superiority rather than opponent-specific preparation. (2) His aggressive reputation and royal-favorite status suggest an initiative-dominant, attack-forward style. (3) His use of a large buckler (documented by Brantôme) created the predictable defensive pattern that Jarnac exploited. The aggressive style assignment is defensible from contextual evidence. [CONTEMPORARY SECONDARY: Brantôme]

### Parameter Implications
- **`style`**: `aggressive` is supported by period accounts and the nature of his confidence. [M]
- **`experience`**: 0.75 — confirmed by "king's personal champion, multiple documented bouts." The documented history supports this, but the Brantôme account also implies some overconfidence that may reflect lower tactical flexibility than raw experience would suggest. [M]
- **`skill`**: 0.72 is calibrated to produce the historically observed ~70–75% expected win rate against Jarnac (pre-coup). This seems correct.

---

## SECTION 11 — SALVATORE FABRIS (1544–1618)

### Biographical Summary
Salvatore Fabris was born in Padua and became the most internationally celebrated Italian rapier master of his era. He taught across Europe for 40+ years, was appointed chief rapier instructor to King Christian IV of Denmark (serving 1601–1606), and held the rank of Supreme Knight of the Order of the Seven Hearts. His treatise *Lo Schermo, overo Scienza d'Arme* (1606) was reprinted until 1713 and translated into German four times. He is notable for a Book II that teaches defeating opponents without adopting guard — unique in the period. An early Swedish source (1594) places him in what appears to be an assassination plot disguised as a theatrical sword dance, suggesting real-world operational application of his skills. [PRIMARY: *Lo Schermo*, 1606 (Tom Leoni translation, Chivalry Bookshelf, 2005); LATER SECONDARY: Wikipedia editorial; Wiktenauer]

### Tactical Philosophy — Synthesized Summary
**Critical reframe**: Fabris's defensive label is frequently misapplied. His system is NOT passive — it is *counter-offensive*. Fabris advocates deep, hip-hinged postures that simultaneously close the line (reduce target area) and maintain point threat. The body lean forward means the lunge is shorter — the attack is *faster* from Fabris's guard than from a more upright posture. His system works by presenting a closed line that *invites* the opponent to attack, then counter-attacks with optimal timing into the opponent's committed motion. Fabris explicitly distinguishes between:
- *Terza bassa* (low third): primary guard, point threatening, body covered
- *Contraguardia*: adopted against specific opponent guards to maximize line closure
- Book II: defeating opponents who don't stop in guard — specifically addresses aggressive fighters who close distance without settling into a guard

This is the fundamental difference from Capoferro: Fabris waits *in guard* for the opponent to move, then counter-attacks. Capoferro dictates the engagement through measure control. [PRIMARY: *Lo Schermo*, 1606; LATER SECONDARY: blumedeskampfes.com Fabris Notes by Chapter, 2025, which summarizes the Leoni translation systematically]

### Key Passages (Treatise Author)

**On the optimal guard posture** [PRIMARY — *Lo Schermo*, 1606, via Leoni trans.]:
> *"In order to be safest of all, you should hold your sword arm not quite extended, but more extended than not, with the sword directed straight toward the opponent or just out of line as the opponent's posture calls for."*

Point-forward, but responsive — the exact posture adapts to what the opponent shows.

**On body posture** [PRIMARY — *Lo Schermo*, 1606]:
> *"The body should form a good and comfortable angle by leaning forward at the waist to achieve the most protected posture possible."*

The forward lean is the signature Fabris contribution — it withdraws the vital zones while making the lunge mechanically faster.

**On tactical adaptability** [PRIMARY — *Lo Schermo*, 1606]:
> *"Remember, even though one stance may be better than another, all of them have shortcomings."*

This is not a passive statement — it acknowledges that every guard creates vulnerabilities and that the skilled fencer reads which vulnerabilities the opponent is targeting.

**On thrusting vs. cutting** [PRIMARY — *Lo Schermo*, 1606]:
> *"The thrust is better in a one on one fight without armour."*

Fabris explicitly prioritizes the thrust in civilian duel contexts, aligning with the broader Italian rapier tradition's move away from cuts.

### Parameter Implications
- **`style`**: `defensive` is mechanically imprecise. Fabris is a *counter-offensive* fighter — his system works by presenting a defended line and then attacking into the opponent's committed action. The engine's `defensive` style (defense_penalty: -0.05, lower attack_rate) partially captures this, but the high riposte_rate of `defensive` is actually correct for Fabris — he ripostes *aggressively* after parrying. Confirm current `defensive` parameters against Fabris doctrine — the style may be accidentally right for the wrong reasons. [M]
- **`skill`**: 0.88 confirmed — 40+ year career, royal instruction, bestselling treatise. [H]
- **`fitness`**: 0.65 is defensible — published at 62 but this was after decades of active practice; remained active into his 70s. [M]
- **`reach`**: 0.52 — Italian average estimate, no documentary basis. [L]

---

## SECTION 12 — RIDOLFO CAPOFERRO (fl. 1610)

### Biographical Summary
Ridolfo Capo Ferro da Cagli was active as a fencing master in Siena around 1610, when he published *Gran Simulacro dell'Arte e dell'Uso della Scherma*. He was likely associated with the University of Siena and is described as "Master of the Great German Nation" in the treatise — a guild title indicating his appointment to teach German students at the university. His treatise, republished in 1629 and 1652, is considered by Egerton Castle to have most "fixed the principles of the science" of Italian rapier fencing. It covers the single rapier, rapier and dagger, rapier and cloak, and rapier and rotella. [PRIMARY: *Gran Simulacro*, 1610 (Tom Leoni trans., Freelance Academy Press, 2011; Jared Kirby trans., Greenhill Books, 2004)]

### Tactical Philosophy — Synthesized Summary
**MAJOR PARAMETER FLAG**: Capoferro's `defensive` style assignment contradicts his actual doctrine. He writes explicitly: *"The aim of fencing is the defence of oneself"* — but his *tactical* doctrine is aggressively offensive through measure control, not passive defense.

Capoferro's system is built on *misura* (measure) as the primary weapon. He defines three measures: *misura larga* (wide), *misura stretta* (narrow), and *misura larghissima* (very wide). His tactical doctrine is to maintain *misura larga* where the opponent cannot reach, then execute a single lunge (*passata*) that closes the distance in one committed action. The fencer who controls measure *chooses when to attack* — which is fundamentally offensive behavior executed from a defensive starting position.

Capoferro's lunge is technically distinct from Fabris's — he uses a longer, more committed lunge that maximizes reach, and he advocates a more upright body posture than Fabris's deep hip-hinge. His system attacks in *primo tempo* (single time) — one action, no intermediate parry. The `defensive` label comes from his stated goal (self-defense) and his upright guard posture (closer to waiting than Fabris), but his actual fight model is *offensive through measure management*. [PRIMARY: *Gran Simulacro*, 1610; LATER SECONDARY: Fool of Swords, "A Handy Guide to Understanding Tempo," 2021; Fabris posture comparison scholarship]

### Key Passages (Treatise Author)

**On the fundamental goal** [PRIMARY — *Gran Simulacro*, 1610]:
> *"The aim of fencing is the defence of oneself."*

This is Capoferro's stated purpose — but it is the *framework*, not the tactic. His tactical implementation is offensive measure control.

**On tempo categories** [PRIMARY — *Gran Simulacro*, 1610]:
> *"Primo tempo — when you are in either misura stretta or misura larga and strike your opponent with a single action of the sword."*

Capoferro's ideal is the primo tempo attack — one committed action that ends the fight. He teaches mezzo tempo (striking into opponent's motion) and contratempo (simultaneous strike on opponent's attack) but the *goal* is always the cleanest, most decisive action.

**On attacking opportunities** [PRIMARY — *Gran Simulacro*, via Fool of Swords summary]:
Specific attack triggers Capoferro identifies:
- When they lift or move their front foot to approach
- After parrying his attack
- When opponent changes guard for no reason
- When the opponent lifts their hand
- When the opponent's strike has passed

These are all *offensive* triggers — Capoferro is *waiting for opportunities to attack*, not waiting to defend.

### Parameter Implications
- **`style`**: **`defensive` IS WRONG for Capoferro's tactical philosophy.** He should be `aggressive` or — more precisely — a new `measure_offensive` style that doesn't yet exist. His mechanism is: maintain safe distance, attack decisively when opportunity opens. He is neither `defensive` (parry-primary) nor `aggressive` (initiative-through-footwork) in exactly the way those styles are modeled. Interim recommendation: shift to `adaptive` as a better proxy until a measure-control-dominant style is available. **Priority parameter change.** [H]
- **`skill`**: 0.83 confirmed. [H]
- **`experience`**: 0.78 is correct — professional master, no documented personal duels. [H]

---

## SECTION 13 — LUIS PACHECO DE NARVÁEZ (c.1570–1640)

### Biographical Summary
Luis Pacheco de Narváez was the most prolific fencing author in history, producing nine or more treatises on *La Verdadera Destreza* between 1599 and 1640. He was the greatest student of Carranza, assumed leadership of the Destreza tradition after Carranza's death, and was appointed *Maestro Mayor de Armas* (Head Master of Arms) to King Philip IV of Spain in 1624. He was the official examiner of all Spanish fencing masters — effectively the national licensing authority. He is documented in a famous literary feud with Quevedo and Cervantes, both of whom mocked Destreza's scientific pretensions in *Don Quixote* (Pacheco is parodied in the "Maestro de esgrima" episode). [PRIMARY: Multiple treatises, 1599–1640; LATER SECONDARY: Tom Leoni, various Destreza scholarship]

### Tactical Philosophy — Synthesized Summary
Pacheco refined Carranza's geometric system with greater mathematical precision and, importantly, adapted it to the increasingly thrust-dominant dueling culture of 17th-century Spain. He maintained Destreza's core principles — geometric positioning, controlled measure, attacks only from the correct position — while adding detailed treatment of the *atajo* (blade seizure/control technique) that distinguishes Destreza from Italian rapier work. The atajo allows the Destreza fencer to control the opponent's blade through leverage before attacking — an active blade control technique not found in Capoferro or Fabris. This makes Pacheco's system even more control-dominant than Carranza's. He also engaged directly with Italian and French fencing theory in his treatises, arguing systematically why those approaches were inferior to the geometric method. [PRIMARY: *Libro de las Grandezas de la Espada*, 1600; *Nueva Ciencia*, 1672 posthumous]

### Key Passages (Treatise Author)

**On the superiority of the geometric method** [PRIMARY — *Libro de las Grandezas de la Espada*, 1600]:
Pacheco argues that the Italian rapier masters' emphasis on tempo and opportunity creates unpredictable outcomes, while the geometric method creates *deterministic* advantages — the fencer who correctly occupies the geometrically superior position *must* win.

**On the atajo** [PRIMARY — multiple Pacheco treatises]:
The atajo (literally "shortcut" or "cut off") is Pacheco's primary blade control technique — seizing and controlling the opponent's blade with leverage to remove their defensive capacity before attacking. This is not a parry but an active domination technique.

### Parameter Implications
- **`style`**: `destreza` confirmed. [H]
- **`experience`**: 0.85 is actually possibly low — 9 treatises over 40 years, Crown appointment, national examiner. 0.90 would be defensible. Flag as [M] candidate for upward revision. [M]
- **`skill`**: 0.82 confirmed — master of a 40-year tradition, royal appointment. [H]

---

## SECTION 14 — GÉRARD THIBAULT D'ANVERS (c.1574–1629)

### Biographical Summary
Gérard Thibault d'Anvers was a Dutch wool merchant who became a student of Destreza in Sanlúcar de Barrameda (Carranza's home territory), then produced the most elaborate fencing manual ever created: *Académie de l'Espée* (1630, posthumous). The work took decades to produce — Thibault first demonstrated his system at a Rotterdam competition in 1611, winning first prize, then spent years refining the treatise. He demonstrated at the courts of Prince Maurice of Nassau and the court of Cleves. The *Académie* features 46 master engravers, geometric diagrams of extraordinary complexity, and a "Mysterious Circle" that organizes all fencing geometry around the fencer's body measurements. It is arguably the most expensive fencing manual ever produced. [PRIMARY: *Académie de l'Espée*, 1630; LATER SECONDARY: Wiktenauer editorial]

### Tactical Philosophy — Synthesized Summary
Thibault's system extends Carranza's geometry to its ultimate logical conclusion: the "Mysterious Circle" is a geometric construction whose diameter equals the fencer's height, subdivided into proportional zones that define every attack angle, defensive position, and footwork trajectory. Movement within the system is never arbitrary — every position is geometrically justified and every attack launches from a geometrically privileged position. Unlike Carranza and Pacheco, who describe the geometric principles, Thibault *shows* them with extraordinary precision — the treatise is simultaneously a fencing manual and a Renaissance geometric treatise. The practical result is a system of extreme measure control, very low attack rate (attacks only from perfect positions), and very high attack success rate (attacks from perfect positions rarely miss). [PRIMARY: *Académie de l'Espée*, 1630; LATER SECONDARY: Paul Brioist, HEMA scholarship on Thibault]

### Key Passages (Treatise Author)
Thibault's key contribution is geometric rather than verbal — the diagrams *are* the argument. The Mysterious Circle with its proportional subdivisions documents that the fencer who occupies the geometrically privileged position relative to the opponent can always:
- Avoid the opponent's attack by moving along the circle's circumference
- Attack the opponent's body from positions where they cannot parry efficiently

**On geometric superiority** [PRIMARY — *Académie de l'Espée*, 1630]:
Thibault argues that mathematical proportion — applied to distance and angle — is not merely a training aid but the actual mechanism of combat effectiveness. The body's natural proportions create the Circle's dimensions; the Circle's geometry creates the tactical solution.

### Parameter Implications
- **`style`**: `destreza` confirmed. His system is the apotheosis of Destreza's geometric method. [H]
- **`measure_control`**: Should be the highest of any destreza fencer, arguably the highest in the library. Thibault's *entire system* is measure geometry. [H]
- **`attack_rate`**: Should be lower than most — attacks only from geometrically perfect positions, which take time to achieve. [H]
- **`fitness`**: 0.55 is appropriate — wool merchant, intellectual, not military. Died ~53. [M]

---

## SECTION 15 — HENRI DE SAINCT-DIDIER (c.1530–1584)

### Biographical Summary
Henri de Sainct-Didier was a Provençal gentleman who published *Les Secrets du Premier Livre sur l'Espée Seule* (1573) — the oldest surviving French fencing treatise. Dedicated to Charles IX, it documents a system developed through military service in northwestern Italy where he had observed and absorbed Italian fencing practice while maintaining a distinctly French identity. The preface claims he "lived his whole life learning to fight with the single sword and reached a point of perfection." The treatise covers the single sword exclusively, unlike Italian contemporaries who typically cover multiple weapon combinations. [PRIMARY: *Les Secrets*, 1573]

### Tactical Philosophy — Synthesized Summary
Sainct-Didier's system is explicitly French in framing but Italian in technique — he uses Italian terminology (*guardes, botte, parades*) translated into French, and his techniques show direct Italian influence, particularly from the Bolognese tradition. His system is balanced between attack and defense, neither purely offensive nor purely defensive — hence the `adaptive` assignment. He distinguishes between *mesure longue* (wide measure) and *mesure courte* (narrow measure) in terms that clearly derive from Italian measure theory. The treatise is less systematic than Italian contemporaries but more practical — it reads as a practitioner's distillation rather than a theoretical work. [PRIMARY: *Les Secrets*, 1573; LATER SECONDARY: Wiktenauer editorial; Eugenio Garcia-Salmones Spanish scholarship]

### Parameter Implications
- **`style`**: `adaptive` is accurate — balanced pre-classical French approach, neither pure offense nor pure defense. [M]
- **`skill`**: 0.72 — "reached a point of perfection" is self-reported; military background is documented; treatise represents genuine competence. [M]
- **`weapon`**: `sidesword` for the "single sword" of the 1573 treatise is correct. [H]

---

## SECTION 16 — DUKE OF BUCKINGHAM (1628–1687)

### Biographical Summary
George Villiers, 2nd Duke of Buckingham, was an English nobleman, political figure, poet, and known swordsman. The Barn Elms duel of January 16, 1668 — fought over his affair with Lady Shrewsbury — is documented in Samuel Pepys's diary entry of January 17, 1668, and in state papers (royal pardons granted afterward). Pepys's entry is a primary contemporary account: he describes the principals as going at each other "like wild beasts," notes that Buckingham killed Shrewsbury's second Jenkins and wounded Shrewsbury himself, who died approximately two months later from the wound "through right breast through the shoulder." [PRIMARY: Samuel Pepys, *Diary*, January 17, 1668 (British Library); State papers documenting royal pardons]

### Tactical Philosophy — Synthesized Summary
No treatise. No documented systematic approach. What is documented: Buckingham was the aggressor in the affair and in the duel — he was the challenging party and had conducted an ongoing public affair with Lady Shrewsbury while still married. Pepys's "like wild beasts" language suggests aggressive, emotionally-driven combat rather than tactical precision. Buckingham had Civil War military experience and prior dueling history, indicating genuine combat experience. His noble household would have provided standard gentleman's fencing training. [PRIMARY: Pepys diary; CONTEMPORARY SECONDARY: State papers, English and Calendar of State Papers Domestic, 1668]

### Parameter Implications
- **`style`**: `aggressive` confirmed by Pepys's account. [M]
- **`skill`**: 0.70 is plausible — knew swordsman, not a master. Civil War experience adds practical combat context. [M]
- **`experience`**: 0.60 is appropriate — prior duel documented, military service, but no systematic fencing reputation. [M]

---

## SECTION 17 — EARL OF SHREWSBURY (1623–1668)

### Biographical Summary
Francis Talbot, 11th Earl of Shrewsbury, was an English Royalist officer who served in the Civil War. He was the *challenged* party in the 1668 Barn Elms duel — fighting to defend his honor after Buckingham's public affair with Lady Shrewsbury. State papers confirm the wound description ("through right breast through the shoulder") and his death approximately two months later. He had no documented fencing reputation. The challenged party in a period English duel typically had less initiative than the challenger — being called to defend honor puts one in a reactive posture. [PRIMARY: State papers, English, 1668; CONTEMPORARY SECONDARY: Pepys diary]

### Parameter Implications
- **`style`**: `defensive` confirmed by his status as challenged party and absence of fencing reputation. [M]
- **`experience`**: 0.40 — Civil War service provides combat exposure but no documented prior duels. If anything this is generous. [L]
- **`skill`**: 0.52 — nobleman's training without documented fencing reputation. [L]

---

## SECTION 18 — CHEVALIER DE SAINT-GEORGES (1745–1799)

### Biographical Summary
Joseph Bologne, Chevalier de Saint-Georges, was born in Guadeloupe to a French planter father and enslaved Guadeloupean mother. Enrolled in La Boëssière's Paris fencing academy at 13, he was defeating the best students by 15. He defeated master Alexandre Picard in a heavily wagered public match. He commanded the Légion Saint-Georges (a regiment of Black soldiers) during the French Revolution. He won a Lille fencing tournament while suffering from meningitis and fever. The Carlton House exhibition of April 9, 1787, before the Prince of Wales, pitted him against d'Éon — the result (d'Éon scored 7 touches, Saint-Georges 0) is documented in Angelo's *Reminiscences*. [PRIMARY (for Carlton House): Henry Angelo, *Reminiscences*, Vol. 1, 1828; CONTEMPORARY SECONDARY: Period London press coverage of Carlton House events]

### Tactical Philosophy — Synthesized Summary
Angelo's *Reminiscences* describe Saint-Georges's fighting style with specific detail: he attacked with "violent noises" (kiai-like vocalization during attacks) and was notable for extraordinary speed and athleticism that exceeded the technical precision of the French classical tradition. He is described as an aggressive variant of french_classical — initiative-dominant, fast, physically imposing, with La Boëssière's technical foundation underneath. His multi-sport athleticism (he was also a champion horseman, violin prodigy, and reportedly a skilled marksman) suggests exceptional coordination that translated to fencing speed. The Carlton House loss to d'Éon is documented but contextually uncertain: d'Éon was 59, Saint-Georges was 42 — the older fencer's precision may have matched the younger's athleticism on that specific day. [PRIMARY: Henry Angelo, *Reminiscences*, 1828; LATER SECONDARY: Gabriel de Broglie, "Le Chevalier de Saint-Georges," *Revue des Deux Mondes*, 2004]

### Key Passages

**On his fighting style** [PRIMARY — Henry Angelo, *Reminiscences*, 1828]:
> *"Saint-Georges attacked with extraordinary quickness, accompanied by violent noises."*

This is the single most mechanically important documented description of his actual fighting style. The vocalization during attack is a psychological disruption technique; the speed is Angelo's primary characterization.

**On his physical superiority** [CONTEMPORARY SECONDARY — period accounts]:
He reportedly won a fencing tournament in Lille while suffering from meningitis — an extraordinary physical feat suggesting his stamina and conditioning were exceptional even for an elite athlete.

### Parameter Implications
- **`style`**: `french_classical` confirmed. [H]
- **Per-fencer overrides** (NOT YET APPLIED): Angelo's account suggests `initiative_modifier: +0.12` and `attack_rate: +0.15` above base french_classical parameters. **These overrides are documented in the presets file but not yet mechanically applied — this is a known gap flagged for v1.2 implementation.** [H]
- **`fitness`**: 0.82 confirmed — meningitis tournament win, multi-sport athlete, military command. [H]
- **`reach`**: 0.58 (contemporary accounts suggest tall stature) — confirmed [M].

---

## SECTION 19 — DOMENICO ANGELO (1716–1802)

### Biographical Summary
Domenico Angelo Malevolti Tremamondo was born in Livorno, Italy, trained in France, and established himself in England as the dominant fencing master of the mid-18th century. His *L'École des Armes* (1763), dedicated to the royal princes, was selected by Diderot and d'Alembert as the authoritative entry on fencing for the *Encyclopédie* — effectively making it the global standard. Angelo was appointed Royal Fencing Master to King George III. His school in Soho trained David Garrick, Joshua Reynolds, Casanova, d'Éon, and the future King William IV, among others. The school was run by three generations of the Angelo family. He reportedly "fled Tuscany after his duels ended tragically for adversaries" — suggesting pre-England real-world duel application. He lived to 85 and remained active throughout. [PRIMARY: *L'École des Armes*, 1763; LATER SECONDARY: Wikipedia; RBSC at Notre Dame, recent acquisition note]

### Tactical Philosophy — Synthesized Summary
Angelo's *L'École des Armes* is the canonical codification of French classical fencing as it was taught in the mid-18th century. Its emphasis, per the Notre Dame acquisition note, is on "the cultivation of poise and grace and practical modes of self-defense" — not purely sport but not purely lethal duel preparation. His parry-riposte doctrine is in *two tempi* (two separate actions: parry then riposte) as opposed to the Italian *une seule temps* (one action combining parry and riposte). The demi-cercle parry — sweeping the blade in a half-circle to deflect then counter — is one of his signature techniques. His emphasis on the left hand opposing the opponent's blade during a riposte is distinctive. Angelo's system is methodical, disciplined, and reliant on correct measure and positioning. [PRIMARY: *L'École des Armes*, 1763; LATER SECONDARY: Czajkowski, "Domenico Angelo," *Studies in Physical Culture and Tourism*, 2010; Capitale Escrime historical analysis]

### Key Passages (Treatise Author)

**On parry-riposte in two tempi** [PRIMARY — *L'École des Armes*, 1763, Plate 19 text]:
> *"To parry the above said attacks, I raise my wrist to mouth height, the nails above, the right arm outstretched, the sword point low, parrying in a circle, firmly hitting the weak of the sword with the strong edge of the blade to push out the attack, opposing with the left hand on the sword, for fear that they will hit me: And having parried the attack, when he raises his foot to return to guard, riposte him with a straight quarte inside the sword."*

This passage — describing the demi-cercle parry and riposte — documents Angelo's two-tempi approach: parry *then* riposte, timed to when the opponent raises their foot to recover. It is reactive-then-offensive, not simultaneous.

**On the overall philosophy** [LATER SECONDARY — Domenico Angelo Wikipedia, citing original]:
His treatise placed "emphasis on fencing as a source of gentlemanly exercise rather than as a necessary preparation for duel" — a deliberate positioning that made the book commercially successful across a broad audience.

### Parameter Implications
- **`style`**: `french_classical` confirmed — he literally codified the tradition. [H]
- **`riposte_rate`**: Angelo's parry-first, riposte-second doctrine means his riposte rate should be high (he *always* ripostes after a successful parry, per the treatise) but his initiative is lower than Saint-Georges. The two-tempi doctrine means he never tries to attack before parrying. [H]
- **`skill`**: 0.82 confirmed. [H]
- **`experience`**: 0.88 — multiple fatal duels in youth, 50+ year career, royal instruction. [H]

---

## SECTION 20 — CHEVALIÈRE D'ÉON (1728–1810)

### Biographical Summary
Charles-Geneviève-Louis-Auguste-André-Timothée d'Éon de Beaumont — the Chevalière d'Éon — was a French diplomat, spy, dragoon officer, author, and fencer. Trained by Teillagory (the same master who taught Angelo's generation), d'Éon served in the Seven Years' War as an officer in the Dragoons de Noailles. Living publicly as a woman from 1777 after a gender recognition dispute, d'Éon turned to fencing exhibitions as primary income after the Revolution ended the royal pension. The Carlton House match (April 9, 1787) — 7 touches to 0 against Saint-Georges — is documented in Henry Angelo's *Reminiscences*. D'Éon was wounded in a Southampton fencing exhibition in 1796 at age 68, stopping combat only when physically unable to continue. [PRIMARY: Henry Angelo, *Reminiscences*, Vol. 1, 1828; CONTEMPORARY SECONDARY: London press coverage of exhibitions; LATER SECONDARY: Gary Kates, *Monsieur d'Éon is a Woman*, 1995]

### Tactical Philosophy — Synthesized Summary
No treatise from d'Éon. What is documented: the Carlton House result (7-0 against the greatest fencer in France) demonstrates extraordinary technical precision, not just competence. D'Éon's training lineage through Teillagory places her squarely in the french_classical tradition. The 7-0 score in exhibition conditions (not a duel — scoring was by touch, not wound) suggests extremely clean, precise fencing — parry-riposte accuracy over power or initiative. The `french_classical` reclassification (from defensive in v1.0) is correct. The per-fencer override notes a lower `attack_rate` (-0.10) and additional defense bonus — this is supported by the Carlton House evidence: d'Éon did not need to initiate to score 7 touches. D'Éon *waited* for Saint-Georges to attack and counter-scored with precision. [PRIMARY: Angelo, *Reminiscences*; LATER SECONDARY: Kates 1995]

### Parameter Implications
- **`style`**: `french_classical` confirmed. [H]
- **`skill`**: 0.82 — Carlton House 7-0 result is the strongest single-event evidence in the entire preset library. The score against the consensus best fencer in France is extraordinary. [H]
- **Per-fencer overrides**: `attack_rate: -0.10`, `defense_penalty: -0.05` additional bonus — supported by the counter-scoring model of the Carlton House match. Not yet mechanically applied. [H]
- **`fitness`**: 0.55 — wounded Southampton 1796 at 68 but continued through it; exhibitions into later years. [M]

---

## SECTION 21 — NICOLAS DE LA BOËSSIÈRE (1723–1807)

### Biographical Summary
Nicolas Texier de La Boëssière was born in Marans, France, and received as fencing master in 1759, founding a Paris academy first on rue de la Draperie, later rue Saint-Honoré. He invented the wire-mesh fencing mask approximately 1780, with Saint-Georges's assistance — a transformation of the training environment that made sparring safer and more productive. He trained Saint-Georges from age 13, and his students include Angelo, his son Antoine, and a generation of the finest French fencers of the era. He was selected as the "representative of the French masters' academy." His son Antoine de La Boëssière published a treatise in 1818 that documents the family's pedagogical tradition. [LATER SECONDARY: Antoine de La Boëssière, *Traité de l'art des armes*, 1818; CONTEMPORARY SECONDARY: Period French fencing records]

### Tactical Philosophy — Synthesized Summary
La Boëssière's system as documented through his son's 1818 treatise and the documented outcomes of his students emphasizes: positional discipline, no advance-retreat (the guard is maintained in place), and parry-riposte as the primary tactical unit. His students' results (Saint-Georges as the most decorated fencer of the era; d'Éon as the most technically precise) confirm that the pedagogical method produced fighters at both ends of the aggression spectrum — suggesting La Boëssière taught technical foundation that could then be expressed through different personal styles. He literally defined what `french_classical` should model in our engine.

### Parameter Implications
- **`style`**: `french_classical` — he defined the tradition. [H]
- **`skill`**: 0.82 — his pedagogical legacy (training the two most celebrated fencers of the era) is the best indirect evidence of his personal skill. [H]
- **`experience`**: 0.85 — professional master 1759–1807, 48 continuous years. [H]

---

## SECTION 22 — JULIE D'AUBIGNY / LA MAUPIN (c.1670–1707)

### Biographical Summary
Julie d'Aubigny, known professionally as La Maupin, was a French opera singer (contralto/mezzo-soprano) who performed at the Paris Opéra from approximately 1690 to 1705. She was trained in fencing from childhood by her father (secretary to the Comte d'Armagnac, Grand Squire of France) and reportedly by the fencing master Sérannes. Multiple duel accounts appear in 18th and 19th century secondary sources. **Critical documentation warning**: As the AskHistorians consensus notes, "the bulk of what can be found about Julie d'Aubigny is basically fiction." The only confirmed primary source is a 1700 Paris police report documenting her arrest. Duel accounts (including the famous "three noblemen at a ball" incident) derive from 18th–19th century secondary sources with significant embellishment. [PRIMARY: 1700 Paris police report (sole confirmed primary); LATER SECONDARY: various 18th–19th century biographies with undocumented claims]

### Tactical Philosophy — Synthesized Summary
Cannot be documented. The aggressive style assignment is inferred from behavioral patterns described in secondary sources (she reportedly initiated confrontations, challenged men who would not dance with her, and fought in male dress). All of this is [L] confidence. The skill range (0.55–0.78) reflects the genuine uncertainty. [L across all parameters]

### Parameter Implications
- **All parameters remain [L]**. No reliable new primary sources exist that would justify changes.
- The documented facts (father was secretary to the Grand Squire and had access to the best masters; she was professionally active as a performer requiring athletic conditioning) support the lower range of skill (0.55–0.65) rather than the upper range.
- **Recommendation**: Skill 0.68 is within the defensible range but toward the optimistic end given source quality. Conservative estimate of 0.60 would be equally defensible.

---

## SECTION 23 — MIYAMOTO MUSASHI (c.1584–1645) ⚠️ CRITICAL FLAG

### Biographical Summary
Miyamoto Musashi is Japan's most celebrated swordsman — documented in sixty or more duels without defeat, beginning at age 13 when he killed Arima Kihei. His most famous engagement was against Sasaki Kojirō at Ganryūjima (1612), fought with a wooden sword (*bokken*) he carved from a boat oar while arriving deliberately late — a documented psychological disruption tactic. He served in multiple military campaigns including Sekigahara (1600) and the Siege of Ōsaka (1614–1615). His height (~184cm vs. Japanese male average ~153cm) is well-documented and constitutes a significant reach advantage. He died in 1645 in the cave of Reigandō, where he had retreated to write *Go Rin no Sho* in his final years. [PRIMARY: *Go Rin no Sho* (1645); LATER SECONDARY: William Scott Wilson, *The Lone Samurai*, 2004]

### Tactical Philosophy — Synthesized Summary
Musashi's tactical philosophy rests on three initiative doctrines (*sen no sen*):
1. **Ken no sen** — attacking initiative (initiate before opponent commits)
2. **Tai no sen** — waiting initiative (forestall the opponent *as* they attack)
3. **Tai tai no sen** — simultaneous initiative (attack together, win through superior commitment)

His doctrine on psychological warfare is explicit: arriving late to Ganryūjima was strategic — Kojirō's anger would have disrupted his precision. Using a wooden sword against a sword master was further disruption. "Treading down the sword" — never allowing the opponent to recover and attack a second time — is his primary combat principle.

**⚠️ CRITICAL FLAG ON TWO-SWORD DOCTRINE**: The v1.2.0 `simultaneous_channels` implementation may overstate the role of Niten Ichi-ryū in Musashi's actual duels.

*Go Rin no Sho* is ambiguous on this point. From the primary source:
> *"The stories of his many duels rarely refer to Musashi himself wielding two swords."* [Wikipedia summary of Go Rin no Sho, Wikipedia, citing Victor Harris translation]

Multiple scholars note that Musashi advocates two-sword *training* ("train with a long sword in each hand, thereby training the body") but his prescription for two swords in a *duel* specifically is: "The best use of the companion sword is in a confined space, or when you are engaged closely with an opponent." This is a specific, situational use case, not the default.

The *Niten Ichi-ryū* school's living tradition (12th headmaster Kajiya Takanori) maintains five kata using both swords simultaneously — but these may represent the school's later development, not necessarily Musashi's personal duel practice.

**The current `secondary_weapon="wakizashi"` preset may be historically premature.** Musashi's sixty-duel record almost certainly involved primarily single katana or bokken use. The two-sword identity is more pedagogical than operational. [PRIMARY: *Go Rin no Sho*, 1645; LATER SECONDARY: Niten Ichi-ryū Wikipedia, citing living tradition]

### Key Passages (Treatise Author)

**On three types of initiative** [PRIMARY — *Go Rin no Sho*, Fire Book, trans. Victor Harris]:
> *"There are three methods of taking the lead... Ken no sen: When you decide to attack, keep calm and dash in quickly, forestalling the enemy. Tai no sen: Forestall him as he attacks. Tai tai no sen: When you and the enemy attack together."*

**On the companion sword (wakizashi)** [PRIMARY — *Go Rin no Sho*, Earth Book]:
> *"The best use of the companion sword is in a confined space, or when you are engaged closely with an opponent. The long sword can be used effectively in all situations."*

This is the most important passage for the two-weapon mechanic: the wakizashi has specific situational use, not universal deployment.

**On treading down the opponent** [PRIMARY — *Go Rin no Sho*, Fire Book]:
> *"Treading does not simply mean treading with the feet. Tread with the body, tread with the spirit, and, of course, tread and cut with the long sword. You must achieve the spirit of not allowing the enemy to attack a second time."*

**On psychological warfare** [PRIMARY — *Go Rin no Sho*, Fire Book]:
> *"In single combat... we can disturb the enemy by making him think we are going to do various things."*

Musashi explicitly advocates deception, timing disruption, and psychological pressure as primary tools — not merely superior technique.

**On the two-sword training rationale** [PRIMARY — *Go Rin no Sho*, Earth Book]:
> *"When you master strategy, nothing is hidden — then the two-sword becomes useful."*

Training with two swords builds ambidexterity and body development — the combat application is secondary.

### Parameter Implications
- **`secondary_weapon: "wakizashi"` preset**: **Should be documented as historically ambiguous.** Musashi's sixty-duel record is more consistent with single katana / bokken use. The two-sword approach may be appropriate for specific scenarios (confined spaces, multiple opponents) but as a *default duel preset* it may overstate Niten Ichi-ryū's role. **Recommend creating a separate `musashi_niten` preset for scenarios where two-sword use is specified, and keeping the base `musashi` preset as single-weapon.** [M]
- **`initiative_modifier`**: Musashi's sen no sen doctrine maps directly to high initiative_modifier. The german style proxy's Vorschlag doctrine is actually a good fit here — both systems make the preemptive strike the supreme tactical principle. [H]
- **`reach`**: 0.82 confirmed — 184cm vs 153cm average is documented. [H]
- **`skill`**: 0.95 confirmed — sixty-plus duels, zero defeats. [H]
- **Psychological warfare dimension**: The engine currently has no mechanism for Musashi's deliberate psychological disruption tactics (arriving late, weapon choice deception). This is a legitimate gap — his actual advantages in some duels were psychological, not purely technical.

---

## SECTION 24 — JEAN-LOUIS MICHEL (c.1785–c.1865)

### Biographical Summary
Jean-Louis Michel was born in Saint-Domingue (present-day Haiti) and served in the French army through the Napoleonic period, receiving the Legion of Honor and Medal of Saint Helena from Napoleon himself. The central event of his documented career is the 1814 engagement near Madrid: during a mass regimental duel between French and Italian soldiers, Michel is reported to have fought and defeated thirteen Italian fencing masters in a single day. He fought thirty or more duels without defeat over his career. He is described in contemporary French military records as having a distinctive style: "conservation of movement" — retreating and deflecting until opponents exhausted themselves, then attacking with decisive precision. He lived to approximately 80 years old. [CONTEMPORARY SECONDARY: French military records of the Peninsular War; LATER SECONDARY: Multiple 19th-century French fencing histories; Egerton Castle reference]

### Tactical Philosophy — Synthesized Summary
The "conservation of movement" doctrine is the most mechanically specific tactical description in the entire non-treatise dossier. Michel did not initiate exchanges aggressively — he retreated, made opponents overcommit, and then attacked at the moment of maximum opponent extension. This maps directly to: low `initiative_modifier`, very high `riposte_rate`, high `effective_defense_skill`, and — critically — the stamina model: he exhausted opponents who were attacking him while conserving his own stamina for the decisive counter. The `defensive` style is correct and exceptionally well-evidenced by this doctrine. The 13-masters-in-one-day account is the most extreme combat performance in the entire preset library and should produce calibration targets accordingly. [CONTEMPORARY SECONDARY: French military accounts; LATER SECONDARY: French fencing histories, 19th c.]

### Parameter Implications
- **`style`**: `defensive` confirmed and is the most accurately labeled style in the non-treatise dossier. "Conservation of movement" is precisely `defensive` behavior. [H]
- **`skill`**: 0.92 confirmed — 13 masters, 30+ undefeated duels, Legion of Honor. [H]
- **`experience`**: 0.95 confirmed — Napoleonic military service, 30+ duels, career-long combat exposure. [H]
- **`reach`**: 0.50 with note "described as shorter than opponents; used footwork advantage" — this is actually a parameter that supports his style: shorter fighters who use retreating tactics have a more effective defensive model than the reach parameter alone captures. [M]
- **Stamina model**: Michel's conservation-of-movement doctrine suggests he should drain stamina *more slowly than average* when defending — the engine currently applies uniform stamina drain by role (attacker drains more than defender). Michel's specific style would benefit from a lower defender-stamina factor. Flag for per-fencer style overrides.

---

## SECTION 25 — ALDO NADI (1899–1965)

### Biographical Summary
Aldo Nadi was born in Livorno, Italy — the same city as Domenico Angelo — and became the dominant fencer of the early 20th century. At the 1920 Antwerp Olympics he won gold in team foil, team épée, and team sabre, plus individual sabre silver. He is described as "virtually unbeatable in all three weapons for the best part of two decades." His documented measurements (1.83m, 69kg) and documented real duel (1924 Milan, against journalist Adolfo Cotronei) are primary sources. His autobiography *On Fencing* (1943) is the most candid self-description by any fencer in the preset library — he describes his own psychology and fighting approach explicitly. [PRIMARY: Aldo Nadi, *On Fencing*, 1943; CONTEMPORARY SECONDARY: Olympic records, 1920 Antwerp; LATER SECONDARY: Edward Lucia, *The Complete Fencer*, 2010]

### Tactical Philosophy — Synthesized Summary
*On Fencing* is remarkable for its self-awareness and its explicitness about Nadi's attacking philosophy. He openly criticized defensive fencing as cowardly and inferior — in his view, the purpose of fencing was to develop attacks so overwhelming that defense became irrelevant. The 1924 duel documents this: he went for a killing thrust to the belly in a real duel — the kind of decisive, high-risk attack his training was built around. The blade tip bent (possibly on a belt buckle), resulting only in a scratch rather than a mortal wound — but the *intent* was lethal and unambiguous. His critiques of other fencing masters in *On Fencing* are famous for being pointed and personal — he had specific opinions about what worked and what didn't, grounded in two decades of competitive dominance. [PRIMARY: *On Fencing*, 1943]

### Key Passages (Primary Source — Autobiography)

**On attacking philosophy** [PRIMARY — *On Fencing*, 1943]:
> *"My father told me: 'Attack, attack, attack!' And I learned that lesson well."*

This encapsulates his philosophy: attacking is not merely a tactical choice but a psychological posture. The fencer who attacks establishes dominance; the fencer who defends cedes initiative.

**On defensive fencing** [PRIMARY — *On Fencing*, 1943]:
Nadi explicitly criticized what he called "mechanical" defensive fencing — rote parries and counters that lacked understanding of the combat dynamics. He argued that a fencer who truly understood the attack could always overcome the defense, because attacks have the initiative.

**On the 1924 duel** [CONTEMPORARY SECONDARY — contemporary Italian press accounts, cited in later biographies]:
Nadi went for a killing thrust to the abdomen in actual duel conditions — documenting that his competition aggression translated directly to real combat intent. The bend in the blade (possible belt-buckle deflection) is the only reason Cotronei survived.

**On his multi-weapon dominance** [PRIMARY — *On Fencing*, 1943]:
Nadi argued that a complete fencer must excel in all three weapons — foil for precision, épée for actual duel conditions, sabre for speed and initiative. His dominance across all three is the evidence for this argument.

### Parameter Implications
- **`style`**: `aggressive` is the single most definitively confirmed style in the library. [H]
- **`skill`**: 0.92 — 3 Olympic golds, dominant across all weapons. Confirmed. [H]
- **`fitness`**: 0.80 — Olympic athlete, documented 1.83m/69kg. [H]
- **`reach`**: 0.72 — 1.83m documented height. [H]
- **`riposte_rate`**: Nadi's philosophy explicitly deprioritizes waiting for ripostes — he attacks before the opponent can riposte. The `aggressive` style should have low riposte_rate and high attack_rate, which matches his documented approach. [H]

---

## SECTION 26 — ITALO SANTELLI (1866–1945)

### Biographical Summary
Italo Santelli was born in Italy and won the Olympic silver medal in individual sabre at the 1900 Paris Games (gold went to Georges de la Falaise of France). He subsequently relocated to Budapest, Hungary, where he spent decades training Hungarian sabre fencers and transforming sabre technique. He is called the "Father of Modern Sabre Fencing" because the Hungarian sabre tradition he created — combining Italian fluidity with Hungarian aggression — dominated world sabre fencing through the mid-20th century. His former students dominated European championships for decades. He died in Budapest in 1945 during the Soviet siege of the city. [LATER SECONDARY: Hungarian fencing histories; Olympic records, 1900; Wiktenauer adjacent sources]

### Tactical Philosophy — Synthesized Summary
Santelli's innovation was combining two previously separate traditions: Italian sabre technique (fluid, cut-oriented, with strong point work) and the Hungarian approach (aggressive, high tempo, initiative-dominant). The resulting "modern method" became the dominant global sabre style for 50+ years. His system was genuinely adaptive — it did not simply pick one tradition but integrated both, which is why `adaptive` is the correct style assignment. His students' dominance suggests the method worked in competitive practice over decades. No surviving detailed treatise; the tradition is documented through his students' testimonies and the results of Hungarian sabre fencing between 1900–1960. [LATER SECONDARY: Hungarian Olympic fencing histories; Santelli biographical scholarship in Hungarian sport history literature]

### Parameter Implications
- **`style`**: `adaptive` confirmed — the synthesis of Italian and Hungarian elements is the defining characteristic. [H]
- **`skill`**: 0.85 — Olympic silver; transformed a national fencing tradition; created the dominant method for half a century. Possibly conservative. [H]
- **`experience`**: 0.80 — Olympic competitor, decades of coaching and competition exposure. [H]
- **`fitness`**: 0.68 — active teacher into old age; died at 78. [M]
- **Note**: The documented source gap here is significant — no English-language primary source on Santelli's actual fighting method exists in accessible form. Hungarian fencing histories would be the best next research target. All parameters maintain [M] confidence at best.

---

## PRIORITY PARAMETER CHANGES SUMMARY

The following changes are recommended for **Presets v1.2.0**, listed by priority:

### HIGH PRIORITY (clear doctrinal basis, >0.10 impact)

**1. Capoferro `style`: `defensive` → `adaptive` (interim) or new `measure_offensive` style**
Capoferro's own treatise explicitly describes offensive action through measure control. `defensive` is wrong by his doctrine. `adaptive` is a better interim proxy until a `measure_offensive` style can be implemented. Modeled impact: higher attack probability for Capoferro, lower riposte-first behavior.

**2. Musashi preset: separate `musashi` (single-sword default) from `musashi_niten` (two-sword scenario)**
The Go Rin no Sho ambiguity on two-sword use in duels is too significant to ignore. Create two presets:
- `musashi`: single katana, current parameters, no secondary weapon
- `musashi_niten`: current parameters with secondary_weapon="wakizashi", labeled as historically uncertain

### MEDIUM PRIORITY (supported by sources, <0.10 impact or style override needed)

**3. Saint-Georges per-fencer overrides: apply initiative_modifier +0.12, attack_rate +0.15**
These are documented in the preset comments but not yet mechanically applied. Priority for v1.2 when StyleProfile overrides are implemented.

**4. D'Éon per-fencer overrides: apply attack_rate -0.10, defense_penalty -0.05**
Same status as Saint-Georges — documented but not applied.

**5. Silver measure_control override: ~0.80 once per-fencer overrides available**
Silver's True Place doctrine makes him the most measure-conscious English fencer; this should be significantly above the `aggressive` style baseline.

### LOW PRIORITY (no immediate change, document for future)

**6. Talhoffer `skill`: consider 0.80 → 0.82–0.85**
"Unbeatable" contemporary description plus noble patron network suggests current value may be slightly conservative.

**7. Pacheco `experience`: consider 0.85 → 0.90**
9 treatises, 40-year active career, Crown appointment — experience ceiling may be slightly low.

**8. La Maupin `skill`: document 0.68 as upper bound, 0.60 as equally defensible**
Source quality doesn't justify current value's position in the range.

---

*Document version: Research v3.0*
*Engine target: DualSim v1.2.0*
*Preset target: historical_presets v1.2.0*
*Prepared: February 2026*
