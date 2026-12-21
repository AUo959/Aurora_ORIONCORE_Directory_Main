#!/usr/bin/env python3
"""
Historical Fencer Presets Library
===================================
Version: 1.1.0 (packaged as historical_presets.py)
Source: Research reports v1.0 and v2.0 compiled from primary HEMA texts,
        period biographies, and academic dueling scholarship (Perplexity, Feb 2026).

Provides 26 historically-sourced FencerProfile presets and 10 pre-built duel
scenarios covering all five engine eras, all five weapon types, and all six
current style identifiers (including french_classical added in engine v1.0.3).

Changelog:
    v1.1.0 — Research v2.0 integration:
        1. french_classical style reclassifications: Saint-Georges (aggressive→),
           Angelo (adaptive→), d'Éon (defensive→), La Boëssière (new, french_classical).
        2. Calibration corrections: Jarnac skill 0.55→0.40, experience 0.30→0.12;
           d'Éon skill 0.78→0.82; Carlton House termination satisfaction→first_blood.
        3. Six new presets: La Boëssière, Sainct-Didier, La Maupin, Musashi,
           Buckingham, Shrewsbury.
        4. New scenario: buckingham_vs_shrewsbury_1668 (decisive-favorite calibration anchor).
        5. Carlton House scenario updated with corrected parameters.
        6. STYLE_GAPS updated: french_classical promoted from gap to implemented.

Parameter confidence tiers (recorded in comments):
    [H] High   — Direct documentary evidence
    [M] Medium — Strong inference from contemporary sources
    [L] Low    — Estimated from period averages or analogues

Skill scale anchor (per duel_sim.py):
    0.3  = gentleman with some training
    0.6  = experienced duelist
    0.8  = accomplished master-level fencer
    1.0  = theoretical maximum

Style gap flags (see STYLE_GAPS dict and v1.1 recommendations at bottom):
    armizare, bolognese, english, geometric, french_classical

Usage:
    from historical_presets import FENCERS, SCENARIOS
    from duel_sim import DuelSimulator

    sim = DuelSimulator(seed=42)
    cfg = SCENARIOS["jarnac_vs_chataigneraie"]
    mc = sim.run_monte_carlo(cfg.fencer_a, cfg.fencer_b, cfg.conditions, n=5000)
    sim.print_report(mc)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional

# Import engine types — this module lives alongside duel_sim.py
from duel_sim import (
    DuelConditions,
    DuelSimulator,
    EraType,
    FencerProfile,
    StyleType,
    TerminationRule,
    WeaponType,
    make_conditions,
    make_fencer,
)


# ============================================================================
# FENCER PRESETS
# ============================================================================

FENCERS: Dict[str, FencerProfile] = {

    # ------------------------------------------------------------------ #
    # MEDIEVAL ERA (~1350–1500)                                           #
    # ------------------------------------------------------------------ #

    "fiore_dei_liberi": make_fencer(
        # Fiore Furlano de'i Liberi (~1350–after 1409)
        # Italian knight, diplomat, and itinerant fencing master.
        # Author of Fior di Battaglia — earliest surviving Italian manual.
        # Documented 5 sharp duels won without injury; trained men for
        # judicial combat, including Galeazzo Gonzaga vs Boucicaut (1395).
        # Style gap: Armizare is distinct from all current style categories.
        # Using "adaptive" as closest proxy. See STYLE_GAPS["armizare"].
        name="Fiore dei Liberi",
        weapon="longsword",       # [H] Primary weapon across all treatise versions
        style="adaptive",         # [M] ⚠ armizare gap — proxy only
        skill=0.90,               # [H] 5 sharp duels, uninjured; 28+ year career
        fitness=0.60,             # [M] Active ~1381–1409; knight/diplomat; ~59 at publication
        reach=0.55,               # [L] Italian avg ~168cm; knight build
        experience=0.92,          # [H] 5 documented sharp duels; itinerant master
    ),

    "johannes_liechtenauer": make_fencer(
        # Johannes Liechtenauer — German fencing master, mid-to-late 14th c.
        # Founder of the dominant German longsword tradition. Only biographical
        # note (GNM Hs. 3227a): "travelled across many lands for this true art."
        # His Zettel formed the foundation followed by masters for 200+ years.
        name="Johannes Liechtenauer",
        weapon="longsword",       # [H] Core of his Zettel system
        style="german",           # [H] Literal founder of the tradition
        skill=0.88,               # [M] System dominated German fencing 200+ years
        fitness=0.55,             # [L] No personal data; active 14th century
        reach=0.55,               # [L] German avg ~14th c ≈ 172cm
        experience=0.85,          # [M] Traveled many countries; no documented personal duels
    ),

    "hans_talhoffer": make_fencer(
        # Hans Talhoffer (~1410–after 1482)
        # German fencing master, Liechtenauer tradition.
        # "Unbeatable swordsman and one of the finest teachers of the German school."
        # Authored 5+ manuscripts; made living training people for trial by combat;
        # chartered to adjudicate judicial duels in Zürich (1454).
        name="Hans Talhoffer",
        weapon="longsword",       # [H] Primary weapon across all manuscripts
        style="german",           # [H] Liechtenauer tradition connection
        skill=0.80,               # [M] "Unbeatable"; 5+ manuscripts; noble patrons
        fitness=0.60,             # [L] Active career ~1440s–1467
        reach=0.55,               # [L] German avg ~15th c ≈ 172cm
        experience=0.85,          # [H] Professional judicial combat trainer; adjudicated duels
    ),

    # ------------------------------------------------------------------ #
    # RENAISSANCE ERA (~1500–1600)                                        #
    # ------------------------------------------------------------------ #

    "achille_marozzo": make_fencer(
        # Achille Marozzo (1484–1553)
        # Most important teacher in the Bolognese/Dardi fencing tradition.
        # Opera Nova (1536) covers sword+buckler, single sword, polearms, knife.
        # Emphasizes parata e risposta, mezzo tempo, tempo insieme.
        # Style gap: Bolognese tempo insieme and paired weapons need dedicated tag.
        # Using "adaptive" as proxy. See STYLE_GAPS["bolognese"].
        name="Achille Marozzo",
        weapon="sidesword",       # [H] Cut-and-thrust; Bolognese tradition
        style="adaptive",         # [M] ⚠ bolognese gap — proxy only
        skill=0.82,               # [H] "Most important teacher"; Opera Nova reprinted extensively
        fitness=0.62,             # [M] Military man; lived to ~69
        reach=0.52,               # [L] Italian avg ~1500 ≈ 167cm
        experience=0.80,          # [H] Military career; fencing school in Bologna
    ),

    "camillo_agrippa": make_fencer(
        # Camillo Agrippa (~1510s–1595)
        # Italian architect, engineer, and proto-scientific fencer.
        # Trattato di Scientia d'Arme (1553) — applied geometry to fencing,
        # simplified guards from traditional many to 4 primary positions.
        # Influential bridge figure between medieval and rapier traditions.
        # Style gap: proto-destreza geometric school. See STYLE_GAPS["geometric"].
        name="Camillo Agrippa",
        weapon="rapier",          # [H] Rapier context; proto-Italian school
        style="defensive",        # [M] ⚠ geometric gap — proxy only; measure-oriented
        skill=0.78,               # [H] Foundational geometric fencing text; intellectual legacy
        fitness=0.55,             # [M] Architect/engineer; intellectual rather than military
        reach=0.52,               # [L] Italian avg ~1550 ≈ 167cm
        experience=0.60,          # [M] Published fencing master; no documented personal duels
    ),

    "jeronimo_carranza": make_fencer(
        # Don Jerónimo Sánchez de Carranza (~1539–~1600)
        # Creator of La Verdadera Destreza — the Spanish school of fencing.
        # De la Filosofía de las Armas (1569, pub. 1582) founded a tradition
        # lasting nearly 300 years. Military captain, courtier, governor of
        # Sanlúcar de Barrameda, and governor/captain-general of Honduras.
        name="Jerónimo de Carranza",
        weapon="rapier",          # [H] Primary Destreza weapon
        style="destreza",         # [H] Literal founder of the tradition
        skill=0.85,               # [H] "First Inventor of the Science of Arms"; 300-year legacy
        fitness=0.68,             # [M] Military captain; governor; active colonial career
        reach=0.55,               # [L] Spanish avg ~1550s ≈ 167cm; military build
        experience=0.82,          # [H] Military captain; founded dominant Iberian school
    ),

    "george_silver": make_fencer(
        # George Silver (~1550s–1620s)
        # English gentleman, champion of native English martial arts against
        # continental rapier systems. Paradoxes of Defence (1599).
        # Publicly challenged Italian master Vincentio Saviolo — Saviolo declined.
        # Style gap: English short-weapon tradition. See STYLE_GAPS["english"].
        # Weapon gap: preferred backsword; longsword is closest available type.
        name="George Silver",
        weapon="longsword",       # [M] ⚠ Preferred backsword; longsword closest proxy
        style="aggressive",       # [M] ⚠ english gap — initiative-dominant proxy
        skill=0.72,               # [M] Gentleman fencer, not professional; "perfect understanding"
        fitness=0.65,             # [M] Active gentleman; publicly challenged Italian masters
        reach=0.58,               # [L] English avg ~1600 ≈ 170cm
        experience=0.68,          # [M] Public challenge to Saviolo; published treatise; no documented victories
    ),

    "joachim_meyer": make_fencer(
        # Joachim Meyer (~1537–1571)
        # German cutler, Freifechter, last major figure in Liechtenauer tradition.
        # Gründtliche Beschreibung (1570) — most comprehensive German system:
        # longsword, dussack, rapier, polearms. Died age ~34, possibly illness.
        name="Joachim Meyer",
        weapon="longsword",       # [H] Centerpiece of Liechtenauer tradition
        style="german",           # [H] Explicitly within and final major Liechtenauer figure
        skill=0.78,               # [H] Most comprehensive treatise of era; Freifechter title
        fitness=0.55,             # [M] Cutler by trade; died young possibly from illness
        reach=0.55,               # [L] Swiss/German avg ~1550 ≈ 170cm
        experience=0.65,          # [M] Freifechter (guild-tested combat credentials); no documented duels
    ),

    # --- Jarnac vs La Châtaigneraie participants (scenario use) ---

    "guy_de_jarnac": make_fencer(
        # Guy Chabot, Baron de Jarnac (~1524–1572)
        # Younger and less experienced combatant in the last authorized judicial
        # duel in France (1547). Described as "inexperienced."
        # Secretly trained 30 days with Italian master Captain Caize — but this
        # delivered ONE specific technique (coup de Jarnac: hamstring cut under
        # the buckler), not general skill elevation. La Châtaigneraie had prepared
        # a victory feast for the same day. Jarnac repeatedly asked Henri II if
        # honour had been satisfied — suggesting he didn't expect a long fight.
        # v1.1.0: skill 0.55→0.40, experience 0.30→0.12 (Research v2.0, Brantôme).
        # Previous 36.7% win rate was too high vs 25–35% target.
        name="Guy de Jarnac",
        weapon="sidesword",       # [H] Judicial duel, sidesword era
        style="adaptive",         # [M] One prepared surprise technique; adaptive best proxy
        skill=0.40,               # [L] Explicitly "inexperienced"; one prepared technique,
                                  #     not general competence (Brantôme, coup de Jarnac account)
        fitness=0.60,             # [L] Young nobleman; no athletic record
        reach=0.48,               # [L] French avg ~1547; described as younger/lighter
        experience=0.12,          # [H] Explicitly first known combat; noble household training only
    ),

    "la_chataigneraie": make_fencer(
        # François de Vivonne, Seigneur de La Châtaigneraie (~1520–1547)
        # "One of the finest blades of his time"; Henri II's personal favorite.
        # Strong favorite entering the duel. Died by deliberately tearing off
        # bandages after being wounded rather than accept dishonor.
        name="La Châtaigneraie",
        weapon="sidesword",       # [H] Judicial duel, sidesword era
        style="aggressive",       # [M] Henri II's favorite; period accounts suggest bold style
        skill=0.72,               # [H] "One of the finest blades of his time"
        fitness=0.68,             # [M] Royal favorite; active courtier/military man
        reach=0.55,               # [L] French male avg ~1547
        experience=0.75,          # [H] King's personal champion; multiple documented bouts
    ),

    # ------------------------------------------------------------------ #
    # BAROQUE ERA (~1600–1700)                                            #
    # ------------------------------------------------------------------ #

    "salvatore_fabris": make_fencer(
        # Salvatore Fabris (1544–1618) — Padua
        # Arguably the most internationally celebrated Italian rapier master.
        # Taught across Europe 40+ years; chief rapier instructor to Christian IV
        # of Denmark. Supreme Knight of the Order of the Seven Hearts.
        # Lo Schermo, overo Scienza d'Arme (1606) reprinted until 1713.
        # Early Swedish sources implicate him in a 1594 assassination plot
        # disguised as a sword dance — which, honestly, is extraordinary.
        name="Salvatore Fabris",
        weapon="rapier",          # [H] Lo Schermo covers sword alone, sword+dagger, sword+cape
        style="defensive",        # [H] Counter-attack oriented; precision-based system
        skill=0.88,               # [H] Supreme Knight; 40+ year career; bestselling treatise
        fitness=0.65,             # [M] Published at 62; active into 70s; military connections
        reach=0.52,               # [L] Italian avg ~1600 ≈ 168cm
        experience=0.92,          # [H] Royal instructor; University of Padua; met de Sainct-Didier
    ),

    "ridolfo_capoferro": make_fencer(
        # Ridolfo Capo Ferro da Cagli — Italian fencing master, Siena
        # Age 52 at Gran Simulacro dell'Arte e dell'Uso della Scherma (1610).
        # Egerton Castle (1893): work that most "fixed the principles of the
        # science" of fencing. Likely faculty at University of Siena.
        # Described as "master of the great German nation."
        name="Ridolfo Capoferro",
        weapon="rapier",          # [H] Gran Simulacro treats rapier alone and with dagger/cloak/shield
        style="defensive",        # [H] "The aim of fencing is the defence of oneself"
        skill=0.83,               # [H] Gran Simulacro praised as pinnacle of Italian theory
        fitness=0.60,             # [M] Age 52 at publication; academic fencing master
        reach=0.52,               # [L] Italian avg ~1600 ≈ 168cm
        experience=0.78,          # [H] Professional fencing master at university; no documented personal duels
    ),

    "pacheco_de_narvaez": make_fencer(
        # Don Luis Pacheco de Narváez (1570s–1640)
        # Most prolific fencing author in history — 9+ treatises.
        # Greatest student of Carranza; assumed Destreza leadership after
        # Carranza's death (1600). Head Master of Arms to King Philip IV (1624).
        # Official examiner of all Spanish fencing masters.
        name="Luis Pacheco de Narváez",
        weapon="rapier",          # [H] All treatises on Destreza rapier
        style="destreza",         # [H] Greatest student and direct successor of Carranza
        skill=0.82,               # [H] 9+ treatises; Crown Master; national examiner
        fitness=0.60,             # [M] Active into 60s; military career across multiple ranks
        reach=0.52,               # [L] Spanish avg ~1600 ≈ 168cm
        experience=0.85,          # [H] Military through multiple ranks; national examiner
    ),

    "thibault_danvers": make_fencer(
        # Gérard Thibault d'Anvers (~1574–1627) — Dutch, studied Destreza
        # Studied Verdadera Destreza in Sanlúcar de Barrameda; adapted into
        # unique geometric system. Academie de l'Espée (1630) — arguably the
        # most elaborate fencing manual ever written; 16 master engravers.
        # Won first prize at Rotterdam competition (1611); demonstrated at
        # courts of Prince Maurice of Nassau and Cleves.
        name="Gérard Thibault d'Anvers",
        weapon="rapier",          # [H] Academie treats rapier after Spanish Destreza style
        style="destreza",         # [H] Explicitly studied Verdadera Destreza; geometric "mysterious circle"
        skill=0.80,               # [H] Won Rotterdam competition; multi-court demonstrations
        fitness=0.55,             # [M] Wool merchant; intellectual; died ~53
        reach=0.55,               # [L] Dutch avg ~1600 ≈ 170cm
        experience=0.72,          # [H] Competition winner; trained under Van Someren and in Spain
    ),

    # ------------------------------------------------------------------ #
    # ENLIGHTENMENT ERA (~1700–1800)                                      #
    # ------------------------------------------------------------------ #

    "saint_georges": make_fencer(
        # Joseph Bologne de Saint-Georges (1745–1799)
        # Enrolled in La Boëssière's academy at 13; defeating best swordsmen
        # by 15. Defeated master Alexandre Picard in heavily-wagered public
        # match. Carlton House exhibitions before Prince of Wales (1787).
        # Commanded the Légion Saint-Georges in the French Revolution.
        # Won a fencing tournament in Lille while running a fever AND
        # suffering from meningitis.
        # v1.1.0: Reclassified from aggressive → french_classical.
        # Per-fencer overrides per Research v2.0: initiative +0.12, attack_rate +0.15
        # reflect Angelo's account of "violent noises during attacks" — athletic,
        # fast, initiative-dominant variant of the French classical tradition.
        # NOTE: These overrides are not yet mechanically applied in FencerProfile —
        # they are documented here and will activate when StyleProfile.overrides
        # support is added in v1.1. Current behavior uses base french_classical params.
        name="Chevalier de Saint-Georges",
        weapon="smallsword",      # [H] French school; period accounts describe foil/smallsword
        style="french_classical", # [H] La Boëssière academy — aggressive variant of the school
        skill=0.90,               # [H] Defeated Picard at ~17; unmatched in Paris; Carlton House
        fitness=0.82,             # [H] Multi-sport athlete; fought tournament with meningitis
        reach=0.58,               # [M] Contemporary accounts suggest tall stature
        experience=0.85,          # [H] Defeated multiple masters; Gendarme du Roi; military command
    ),

    "domenico_angelo": make_fencer(
        # Domenico Angelo (1716–1802, Livorno)
        # Italian fencing master; celebrated swordsman of mid-18th-century
        # England. "Fled Tuscany after his duels ended tragically for adversaries."
        # Royal fencing master to King George III. L'École des armes (1763)
        # used by Diderot and d'Alembert in their Encyclopédie. School ran
        # three generations of Angelo family.
        # v1.1.0: Reclassified from adaptive → french_classical.
        # Angelo IS the textbook — his L'école des Armes literally codifies the
        # tradition. No per-fencer overrides needed; base params apply directly.
        name="Domenico Angelo",
        weapon="smallsword",      # [H] French foil tradition; L'École des armes
        style="french_classical", # [H] He codified the French classical school
        skill=0.82,               # [H] "Undisputed winner of many duels"; royal fencing master
        fitness=0.70,             # [H] Lived to 86; extremely active throughout
        reach=0.55,               # [L] Italian avg ~1700 ≈ 170cm
        experience=0.88,          # [H] Numerous fatal duels in youth; 50+ year career; royal instructor
    ),

    "chevaliere_deon": make_fencer(
        # Chevalière d'Éon (1728–1810)
        # French diplomat, spy, dragoon officer, and brilliant fencer.
        # Trained under Teillagory (same master as Angelo). Served as spy for
        # Louis XV; lived publicly as a woman from 1777. After Revolution ended
        # pension, fencing exhibitions became primary income. Famous 1787 match
        # against Saint-Georges at Carlton House: d'Éon scored 7 touches,
        # Saint-Georges 0 (Angelo's account).
        # v1.1.0: Reclassified from defensive → french_classical.
        # Skill raised 0.78→0.82 (Research v2.0): Carlton House 7-0 result was
        # not an upset — d'Éon was a lifelong professional-level fencer trained
        # by Teillagory, fought in Seven Years' War as dragoon captain, continued
        # competitive fencing until wounded at age 68 in Southampton.
        # Per-fencer override: attack_rate -0.10, defense_penalty -0.05 additional
        # bonus — precision-conservative variant documented by Carlton House result.
        name="Chevalière d'Éon",
        weapon="smallsword",      # [H] French school; exhibition career with foil/smallsword
        style="french_classical", # [H] Trained by Teillagory; La Boëssière lineage
        skill=0.82,               # [H] 7-0 result vs Saint-Georges; lifelong professional fencer
        fitness=0.55,             # [M] Exhibitions into later years; wounded Southampton 1796 at 68
        reach=0.50,               # [M] Described as androgynous; likely average height
        experience=0.72,          # [H] Military service as dragoon; spy; decades of exhibitions
    ),

    # ------------------------------------------------------------------ #
    # MODERN DUEL ERA (~1800–1900)                                        #
    # ------------------------------------------------------------------ #

    "jean_louis_michel": make_fencer(
        # Jean-Louis Michel (1785–1865) — born Saint-Domingue (Haiti)
        # Sometimes hailed as the foremost fencer of the 19th century.
        # In 1814 near Madrid: defeated 13 Italian fencing masters in a
        # single day during a regimental mass duel. 30+ duels without defeat.
        # Knighted by Legion of Honour; Medal of Saint Helena from Napoleon.
        # Style: conservation of movement — retreated until opponents tired,
        # then attacked with devastating precision.
        name="Jean-Louis Michel",
        weapon="saber",           # [H] Primarily known for dueling saber
        style="defensive",        # [H] Conservation of movement; retreated until opponents tired
        skill=0.92,               # [H] 13 Italian masters in one day; 30+ undefeated duels
        fitness=0.78,             # [H] Napoleonic military service; Peninsular War; lived to 80
        reach=0.50,               # [M] Described as shorter than opponents; used footwork advantage
        experience=0.95,          # [H] 30+ duels; Napoleon's army; Legion of Honour
    ),

    "aldo_nadi": make_fencer(
        # Aldo Nadi (1899–1965, Livorno)
        # Gold medals: team foil, épée, sabre — 1920 Olympics.
        # Individual sabre silver. 1.83m, 69kg — documented measurements.
        # "Virtually unbeatable in all three weapons for best part of two decades."
        # 1924 Milan duel with journalist Adolfo Cotronei: went for killing
        # thrust to belly; blade tip bent (possibly on belt buckle); only scratch.
        name="Aldo Nadi",
        weapon="saber",           # [H] Olympic gold team sabre; individual silver
        style="aggressive",       # [H] Offensive-dominant; attempted killing thrust in 1924 duel
        skill=0.92,               # [H] 3 Olympic golds; dominant across all three weapons
        fitness=0.80,             # [H] Olympic athlete; documented 1.83m, 69kg
        reach=0.72,               # [H] 1.83m — documented height; tall for era
        experience=0.82,          # [H] Multiple real duels including Cotronei 1924; Olympic champion
    ),

    "italo_santelli": make_fencer(
        # Italo Santelli (1866–1945)
        # "Father of modern sabre fencing."
        # Olympic silver, sabre, 1900 Games. Spent decades coaching in Budapest;
        # revolutionized technique with quicker defense style that became
        # the "modern method" — combining Italian and Hungarian elements.
        name="Italo Santelli",
        weapon="saber",           # [H] Olympic sabre competitor and coach
        style="adaptive",         # [H] Created "modern style" combining Italian and Hungarian elements
        skill=0.85,               # [H] Olympic silver; revolutionized sabre technique
        fitness=0.68,             # [M] Active teacher into old age; died at 78
        reach=0.55,               # [L] Italian avg ~1900 ≈ 170cm
        experience=0.80,          # [H] Olympic competitor; decades of coaching in Budapest
    ),

    # ------------------------------------------------------------------ #
    # v1.1.0 ADDITIONS — Research v2.0                                   #
    # ------------------------------------------------------------------ #

    "la_boessiere": make_fencer(
        # NICOLAS TEXIER DE LA BOËSSIÈRE (1723–1807)
        # Born Marans, France. Received as fencing master 1759.
        # Founded Paris academy 1759, rue de la Draperie, later rue Saint-Honoré.
        # Invented wire-mesh fencing mask ~1780 (with Saint-Georges' assistance).
        # Trained Saint-Georges from age 13, plus Angelo, his son Antoine,
        # Gomard père, Cavin de Saint-Laurent, La Madeleine, Pomar.
        # "Chosen representative of the French masters' academy."
        # Doctrine: positional discipline, no advance/retreat, parry-riposte primary.
        # He literally defined what french_classical models. No proxy needed.
        name="Nicolas de La Boëssière",
        weapon="smallsword",      # [H] French master, smallsword era, Paris academy
        style="french_classical", # [H] He defined the tradition
        skill=0.82,               # [H] Trained the greatest fencer of the era; academy champion
        fitness=0.55,             # [M] Active into his 80s; primary peak ~40s–50s
        reach=0.50,               # [L] No height record; French male avg ~1720 ≈ 167cm
        experience=0.85,          # [H] Professional master 1759–1807; 48 continuous years
    ),

    "sainct_didier": make_fencer(
        # HENRI DE SAINCT-DIDIER (c.1530–1584)
        # Provençal gentleman; military service in NW Italy.
        # "Les secrets du premier livre sur l'espée seule" (1573) — oldest surviving
        # French fencing treatise, dedicated to Charles IX. Influenced by Italian
        # masters during military service but asserted French identity.
        # "Lived his whole life learning to fight with the single sword and reached
        # a point of perfection." — treatise preface.
        # STYLE GAP: Pre-classical French fencing — bridges Italian influence and
        # emerging French identity before La Boëssière codified the tradition.
        # Proxy: "adaptive". A "proto_french" style stub would be more accurate.
        name="Henri de Sainct-Didier",
        weapon="sidesword",       # [M] 1573 treatise on "single sword" — transitional
        style="adaptive",         # [M] ⚠ proto_french gap — balanced pre-classical approach
        skill=0.72,               # [M] "Reached a point of perfection"; published master
        fitness=0.55,             # [L] Military background; est. ~43 at publication
        reach=0.52,               # [L] No height record; Provençal avg ~1570 ≈ 165cm
        experience=0.70,          # [M] Military service in Italy; lifelong study; no documented duels
    ),

    "la_maupin": make_fencer(
        # JULIE D'AUBIGNY / LA MAUPIN (c.1670–1707)
        # French opera singer and documented duelist.
        # Trained from childhood by father (secretary to Comte d'Armagnac, Grand
        # Squire of France) who engaged fencing masters including de Liancourt.
        # Later trained with Sérannes (fencing master) in Paris.
        #
        # DOCUMENTATION WARNING — ALL parameters are [L] confidence:
        # AskHistorians: "The bulk of what can be found about Julie d'Aubigny
        # is basically fiction." Only confirmed primary source: 1700 police report.
        # Duel accounts (d'Albert, three noblemen at a ball) come from 18th–19th c.
        # secondary retellings with significant embellishment likely.
        # Skill range 0.55–0.78 encompasses plausible historical interpretations.
        name="Julie d'Aubigny (La Maupin)",
        weapon="rapier",          # [M] Father trained her with rapier; c.1685 Paris context
        style="aggressive",       # [M] Documented behavioral pattern: initiative-seizing
        skill=0.68,               # [L] ⚠ Unreliable sources — range 0.55–0.78 plausible
        fitness=0.72,             # [L] Athletic, physically active; young during peak (~20s)
        reach=0.48,               # [L] No height record; French female avg ~1690 ≈ 155cm
        experience=0.55,          # [L] Multiple reported duels + exhibitions; count uncertain
    ),

    "musashi": make_fencer(
        # MIYAMOTO MUSASHI (c.1584–1645)
        # Japanese swordsman, rōnin, philosopher. Author of Go Rin no Sho (1645).
        # Founder of Niten Ichi-ryū (two-sword school).
        # DOCUMENTED: 60+ duels, undefeated. First at age 13 (Arima Kihei).
        # At ~29: killed Sasaki Kojirō at Ganryūjima (1612) with wooden sword.
        # HEIGHT: ~184cm vs Japanese male avg ~153cm — 31cm advantage; well-documented.
        #
        # WEAPON GAP: katana → longsword is closest proxy. Katana is curved,
        # single-edged, optimized for draw cuts and decisive single blows.
        # Longsword is mechanically nearest (two-handed, cut-capable, similar weight).
        # Flag for future "katana" weapon type expansion.
        #
        # STYLE GAP: "german" is closest mechanical proxy — initiative-dominant,
        # Vorschlag parallels Musashi's sen-no-sen philosophy. Proposed future style:
        # "niten_ichi_ryu" (initiative_modifier: 0.20, attack_rate: 0.80,
        # riposte_rate: 0.30, stamina_efficiency: 0.90, measure_control: 0.55)
        name="Miyamoto Musashi",
        weapon="longsword",       # [L] Katana proxy — closest available; GAP flagged
        style="german",           # [L] Initiative-dominant proxy; GAP: needs kenjutsu style
        skill=0.95,               # [H] 60+ duels, zero defeats; consistently attested
        fitness=0.85,             # [M] Physically enormous for era; rigorous conditioning
        reach=0.82,               # [H] 184cm documented vs 153cm avg; 31cm advantage
        experience=0.95,          # [H] 60+ duels from age 13; military service; lifetime combat
    ),

    "buckingham_1668": make_fencer(
        # GEORGE VILLIERS, 2ND DUKE OF BUCKINGHAM (1628–1687)
        # English nobleman, known swordsman. Age 39. Barn Elms, 16 Jan 1668.
        # Documented: Pepys diary entry 17 Jan 1668; state papers (royal pardons).
        # Conducting affair with Lady Shrewsbury — the aggressor.
        # Pepys: "went at each other like wild beasts." Killed second Jenkins;
        # wounded Talbot. Shrewsbury died ~2 months from wound.
        name="Duke of Buckingham",
        weapon="rapier",          # [M] 1668 transitional rapier/smallsword context
        style="aggressive",       # [M] Known hothead; Pepys account confirms aggressive behavior
        skill=0.70,               # [M] Known swordsman; nobleman's training; not a master
        fitness=0.68,             # [M] Age 39; active military/political life
        reach=0.55,               # [L] No height record; English avg ~1660 ≈ 170cm
        experience=0.60,          # [M] Civil War military service; prior duel documented
    ),

    "shrewsbury_1668": make_fencer(
        # FRANCIS TALBOT, 11TH EARL OF SHREWSBURY (1623–1668)
        # English nobleman, Royalist Civil War officer. Age 45. The challenged party.
        # Died ~2 months from wound "through right breast through the shoulder."
        # State papers confirm wound description and death — strong calibration anchor.
        # No particular fencing reputation. Reluctant combatant.
        name="Earl of Shrewsbury",
        weapon="rapier",          # [M] Same transitional context as Buckingham
        style="defensive",        # [M] Reluctant challenged party; defensive posture expected
        skill=0.52,               # [L] Nobleman's training; no documented fencing reputation
        fitness=0.55,             # [L] Age 45; no documented physical conditioning
        reach=0.52,               # [L] No height record; English avg ~1660 ≈ 170cm
        experience=0.40,          # [L] Civil War service; no documented prior duels
    ),
}

@dataclass
class DuelScenario:
    """A pre-built historically-informed duel configuration."""
    name: str
    description: str
    historical_note: str
    fencer_a: FencerProfile
    fencer_b: FencerProfile
    conditions: DuelConditions
    calibration_note: str = ""


SCENARIOS: Dict[str, DuelScenario] = {

    "jarnac_vs_chataigneraie": DuelScenario(
        name="Jarnac vs La Châtaigneraie",
        description="The last officially authorized judicial duel in France. "
                    "Saint-Germain-en-Laye, July 10, 1547, before King Henri II.",
        historical_note=(
            "Jarnac was described as 'inexperienced' but had 30 days of secret "
            "intensive preparation with an Italian master. La Châtaigneraie was "
            "'one of the finest blades of his time' and Henri II's personal "
            "favorite. Jarnac executed a feint to the head, then the famous "
            "coup de Jarnac: blade under the buckler, cut behind both knees. "
            "La Châtaigneraie tore off his bandages and bled to death rather "
            "than accept dishonor."
        ),
        fencer_a=FENCERS["guy_de_jarnac"],
        fencer_b=FENCERS["la_chataigneraie"],
        conditions=make_conditions(
            "renaissance",
            termination="incapacitation",
            lighting=1.0,         # Outdoor, daytime, before the king
            terrain=0.95,         # Prepared ground
            seconds_present=True,
        ),
        calibration_note=(
            "Historical underdog wins. Target distribution: Jarnac wins "
            "25–35% of runs. If significantly outside this range, the "
            "experience-vs-skill weighting in the engine may need adjustment."
        ),
    ),

    "carlton_house_exhibition": DuelScenario(
        name="Carlton House Exhibition: Saint-Georges vs d'Éon",
        description="Famous exhibition match, Carlton House before the Prince "
                    "of Wales, London, 9 April 1787.",
        historical_note=(
            "This was a scored exhibition bout (assaut), not a formal affair "
            "of honour. Henry Angelo organized it; touches were counted. "
            "Angelo's Reminiscences record d'Éon 'hit him seven times without "
            "being touched.' Contemporary newspapers used the fencing term "
            "assaut (bout), not duel. The 7-0 result was not an upset — d'Éon "
            "was a lifelong professional-level fencer who had trained under "
            "Teillagory and continued competing until wounded at age 68."
        ),
        fencer_a=FENCERS["saint_georges"],
        fencer_b=FENCERS["chevaliere_deon"],
        conditions=make_conditions(
            "enlightenment",
            termination="first_blood",    # CORRECTED from satisfaction. Exhibition
                                          # with counted touches; scored bout, not
                                          # honour-resolution duel. Research v2.0.
            lighting=1.0,                 # Indoor, well-lit Carlton House
            terrain=1.0,                  # Flat, prepared floor
            seconds_present=True,         # Henry Angelo present; Prince of Wales observing
        ),
        calibration_note=(
            "d'Éon expected win rate: 55–65% of decided outcomes. "
            "Historical result: d'Éon 7 touches, Saint-Georges 0 (Angelo's account). "
            "v1.1.0 corrections: termination→first_blood; d'Éon skill 0.78→0.82; "
            "both reclassified french_classical. Previous 40.3% Saint-Georges rate "
            "was driven by satisfaction termination (24.5% draws) + style mismatch."
        ),
    ),

    "nadi_vs_cotronei": DuelScenario(
        name="Nadi vs Cotronei (Milan, 1924)",
        description="One of the best-documented sword duels of the modern era. "
                    "Olympic champion vs journalist, Milan, 1924.",
        historical_note=(
            "Photographs of the engagement survive. Nadi's typically plate-perfect "
            "technique was 'drastically changed when confronted by a sharp spada'. "
            "He went for a killing thrust to the belly — but the blade tip had bent "
            "(possibly on Cotronei's belt buckle), resulting in only a scratch. "
            "The first-blood termination means single-exchange variance can produce "
            "upsets — historically consistent with the actual result."
        ),
        fencer_a=FENCERS["aldo_nadi"],
        fencer_b=make_fencer(
            # Adolfo Cotronei — journalist, not a fencing master.
            # No detailed skill record; estimated as competent amateur.
            "Adolfo Cotronei",
            weapon="saber",
            style="adaptive",
            skill=0.45,           # [L] Journalist; not a known fencing master
            fitness=0.55,         # [L] No athletic record
            reach=0.50,           # [L] Period average
            experience=0.30,      # [L] No documented dueling record
        ),
        conditions=make_conditions(
            "modern_duel",
            termination="first_blood",
            lighting=1.0,
            terrain=1.0,
            seconds_present=True,
        ),
        calibration_note=(
            "Nadi's high skill (0.92) with aggressive style should produce "
            "dominant win rates (~85%+), but first-blood termination means "
            "single-exchange variance can produce upsets. The belt-buckle "
            "incident is precisely this kind of low-probability outcome."
        ),
    ),

    "fabris_vs_capoferro": DuelScenario(
        name="Italian Rapier Masters: Fabris vs Capoferro",
        description="Hypothetical encounter between the two most celebrated "
                    "Italian rapier masters of the early Baroque period.",
        historical_note=(
            "Fabris (Lo Schermo, 1606) and Capoferro (Gran Simulacro, 1610) "
            "were near-contemporaries. Both defensive-style Italian masters "
            "with rapier. Fabris was the more internationally active and had "
            "higher documented experience; Capoferro's theoretical system is "
            "considered the more refined. This is the simulacrum's version of "
            "the great historical 'what if'."
        ),
        fencer_a=FENCERS["salvatore_fabris"],
        fencer_b=FENCERS["ridolfo_capoferro"],
        conditions=make_conditions(
            "baroque",
            termination="incapacitation",
            lighting=0.85,
            terrain=0.95,
            seconds_present=True,
        ),
        calibration_note=(
            "Fabris's edge in skill (0.88 vs 0.83) and experience (0.92 vs 0.78) "
            "should produce a moderate advantage, ~58–65% win rate. Two defensive "
            "masters will produce long duels — watch mean exchange count."
        ),
    ),

    "liechtenauer_school_vs_destreza": DuelScenario(
        name="German School vs Destreza: Talhoffer vs Carranza",
        description="Cross-tradition hypothetical. German longsword school vs "
                    "the founder of the Spanish Destreza system.",
        historical_note=(
            "A deliberately impossible matchup — Talhoffer was 15th century, "
            "Carranza 16th — but it isolates the core tactical tension between "
            "German binding/close-measure dominance and Destreza geometric "
            "distance control. The bidirectional measure control system in v1.0.2 "
            "makes this the most direct test of that mechanic."
        ),
        fencer_a=FENCERS["hans_talhoffer"],
        fencer_b=FENCERS["jeronimo_carranza"],
        conditions=make_conditions(
            "renaissance",        # Neutral era
            termination="incapacitation",
            lighting=1.0,
            terrain=1.0,
            seconds_present=False,
        ),
        calibration_note=(
            "No historical calibration target — pure mechanic test. Watch "
            "close_quarters_bonus activation rate for Talhoffer and whether "
            "Carranza's measure_control successfully keeps distance."
        ),
    ),

    "meyer_vs_silver": DuelScenario(
        name="Meyer vs Silver: German School vs English Tradition",
        description="Last major German Liechtenauer master vs the great English "
                    "critic of continental rapier fencing. A clash of doctrines.",
        historical_note=(
            "George Silver spent his career arguing the English/native tradition "
            "was superior to continental rapier systems. Joachim Meyer was the "
            "most comprehensive voice of that continental tradition's German branch. "
            "Silver's weapon proxy (longsword for backsword) understates his real "
            "tradition — treat results with that caveat in mind."
        ),
        fencer_a=FENCERS["joachim_meyer"],
        fencer_b=FENCERS["george_silver"],
        conditions=make_conditions(
            "renaissance",
            termination="first_blood",
            lighting=1.0,
            terrain=0.90,         # English terrain — somewhat uneven
            seconds_present=True,
        ),
        calibration_note=(
            "Meyer's skill edge (0.78 vs 0.72) is modest. Silver's aggressive "
            "style with higher fitness may produce competitive results in short "
            "duels. Expect Meyer ~55–62% at first blood."
        ),
    ),

    "jean_louis_vs_nadi": DuelScenario(
        name="Greatest Saber Masters: Jean-Louis vs Nadi",
        description="Cross-era hypothetical between arguably the two greatest "
                    "saber duelists in documented history.",
        historical_note=(
            "Jean-Louis Michel defeated 13 Italian masters in one day (1814) "
            "and 30+ duels undefeated. Aldo Nadi won Olympic gold across three "
            "weapons and regarded himself the greatest fencer of all time. "
            "Jean-Louis's defensive conservation style vs Nadi's aggressive "
            "Olympic precision is the clearest style-vs-style test in the library."
        ),
        fencer_a=FENCERS["jean_louis_michel"],
        fencer_b=FENCERS["aldo_nadi"],
        conditions=make_conditions(
            "modern_duel",
            termination="incapacitation",
            lighting=1.0,
            terrain=1.0,
            seconds_present=True,
        ),
        calibration_note=(
            "Matched skill (0.92 each). Jean-Louis has higher experience (0.95 vs 0.82); "
            "Nadi has higher reach (0.72 vs 0.50) and fitness (0.80 vs 0.78). "
            "Should be extremely close — watch stamina curves for the defensive "
            "patience strategy playing out over exchange distribution."
        ),
    ),

    "fiore_vs_liechtenauer": DuelScenario(
        name="Founding Masters: Fiore vs Liechtenauer",
        description="The two founding fathers of European longsword traditions, "
                    "Italian and German, in hypothetical encounter.",
        historical_note=(
            "Both figures are near-contemporaries (~1350–1400) and represent "
            "the two dominant medieval longsword lineages. Fiore's Armizare "
            "and Liechtenauer's German school have overlapping but distinct "
            "tactical frameworks. Fiore's documented 5 sharp duels won gives "
            "him a slight experiential edge; Liechtenauer's tradition lasted "
            "longer but his personal record is inferential."
        ),
        fencer_a=FENCERS["fiore_dei_liberi"],
        fencer_b=FENCERS["johannes_liechtenauer"],
        conditions=make_conditions(
            "medieval",
            termination="incapacitation",
            lighting=1.0,
            terrain=0.90,
            seconds_present=False,
        ),
        calibration_note=(
            "Both using adaptive/german proxies for armizare/german. Fiore's "
            "slight skill edge (0.90 vs 0.88) and higher experience (0.92 vs 0.85) "
            "should produce a modest advantage. Expect ~55–62% for Fiore."
        ),
    ),

    "destreza_masters": DuelScenario(
        name="Destreza Masters: Carranza vs Pacheco",
        description="Founder vs greatest student — the two pillars of the "
                    "Verdadera Destreza tradition.",
        historical_note=(
            "Pacheco was explicitly trained by and succeeded Carranza as leader "
            "of the Destreza after Carranza's death. Pacheco published 9+ treatises "
            "to Carranza's one, and was appointed national Head Master of Arms. "
            "This matchup tests whether depth of experience (Pacheco, more active) "
            "overcomes founding-level skill (Carranza, 0.85 vs 0.82)."
        ),
        fencer_a=FENCERS["jeronimo_carranza"],
        fencer_b=FENCERS["pacheco_de_narvaez"],
        conditions=make_conditions(
            "baroque",
            termination="first_blood",
            lighting=0.85,
            terrain=1.0,
            seconds_present=True,
        ),
        calibration_note=(
            "Matched style (both destreza). Carranza's slightly higher skill "
            "(0.85 vs 0.82) vs Pacheco's higher experience (0.85 vs 0.82) and "
            "fitness (0.60 each). Should be very close — ~52–58% either way."
        ),
    ),

    "buckingham_vs_shrewsbury_1668": DuelScenario(
        name="Buckingham vs Shrewsbury (Barn Elms, 1668)",
        description="Decisive-favorite calibration anchor. The clear aggressor "
                    "vs a reluctant, outmatched challenged party. London, 16 Jan 1668.",
        historical_note=(
            "George Villiers, 2nd Duke of Buckingham (age 39) vs Francis Talbot, "
            "11th Earl of Shrewsbury (age 45), at Barn Elms. Buckingham was "
            "conducting an affair with Lady Shrewsbury and had issued the challenge. "
            "Documented by Pepys diary (17 Jan 1668): parties 'went at each other "
            "like wild beasts.' Buckingham ran Shrewsbury through; Shrewsbury died "
            "~2 months later. Buckingham also killed Shrewsbury's second Jenkins "
            "and wounded Talbot. State papers document royal pardons subsequently "
            "granted. Primary sources are among the strongest in this library."
        ),
        fencer_a=FENCERS["buckingham_1668"],
        fencer_b=FENCERS["shrewsbury_1668"],
        conditions=make_conditions(
            "baroque",
            termination="incapacitation",  # Fought to decisive result; Shrewsbury mortally wounded
            lighting=0.75,                 # January morning, dawn/early light at Barn Elms
            terrain=0.85,                  # "A close near Barne-Elmes" — enclosed field, uneven ground
            seconds_present=True,          # Both had seconds who also fought
        ),
        calibration_note=(
            "Buckingham expected win rate: 65–75%. Clear favorite: younger (39 vs 45), "
            "known swordsman, the aggressor. Shrewsbury mortally wounded per Pepys and "
            "state papers. This is the decisive-favorite anchor for the preset library — "
            "the Jarnac scenario tests underdog upset probability; this tests whether "
            "clear skill+age+initiative differentials produce historically consistent "
            "dominant outcomes."
        ),
    ),
}


# ============================================================================
# STYLE GAP FLAGS — for v1.1 style registry expansion
# ============================================================================

STYLE_GAPS: Dict[str, dict] = {
    # NOTE: french_classical has been IMPLEMENTED in engine v1.0.3 and is no longer a gap.
    # It is retained here as a reference entry documenting the implementation decision.
    "french_classical": {
        "affected_fencers": ["saint_georges", "domenico_angelo", "chevaliere_deon", "la_boessiere"],
        "priority": "IMPLEMENTED — engine v1.0.3",
        "distinguishing_characteristics": (
            "Formal parry/riposte structure. La Boëssière lineage (~1680–1800). "
            "Highest riposte_rate (0.75) and strongest defense_penalty (-0.12) in registry. "
            "Positional discipline: fencers dictate distance through blade dominance. "
            "Foundation of modern sport fencing."
        ),
        "current_proxy": "N/A — implemented as StyleType.FRENCH_CLASSICAL",
    },
    "armizare": {
        "affected_fencers": ["fiore_dei_liberi"],
        "priority": "medium",
        "distinguishing_characteristics": (
            "Play/counter/remedy/counter-to-counter structure; comprehensive weapon "
            "coverage (longsword, wrestling, dagger, polearms, mounted); grappling "
            "integration at all ranges. Distinct from both German and later Italian schools."
        ),
        "current_proxy": "adaptive",
        "suggested_parameters": {
            "initiative_modifier": 0.10,
            "attack_rate": 0.65,
            "defense_penalty": -0.05,
            "riposte_rate": 0.65,
            "stamina_efficiency": 1.00,
            "measure_control": 0.55,
            "close_quarters_bonus": 0.15,
        },
    },
    "bolognese": {
        "affected_fencers": ["achille_marozzo"],
        "priority": "medium",
        "distinguishing_characteristics": (
            "Tempo insieme (simultaneous parry-and-attack); paired weapons (sword+buckler) "
            "as default; circular footwork. Mezzo tempo and tempo libero concepts. "
            "Cut-and-thrust balance — distinct from pure thrust Italian schools."
        ),
        "current_proxy": "adaptive",
        "suggested_parameters": {
            "initiative_modifier": 0.08,
            "attack_rate": 0.68,
            "defense_penalty": -0.08,      # Tempo insieme: defense and attack simultaneously
            "riposte_rate": 0.72,
            "stamina_efficiency": 1.05,
            "measure_control": 0.60,
            "close_quarters_bonus": 0.10,
        },
    },
    "english": {
        "affected_fencers": ["george_silver"],
        "priority": "low",
        "distinguishing_characteristics": (
            "Short-weapon priority; defense through weapon characteristics rather than "
            "footwork; anti-rapier philosophy (temporal advantage of shorter weapons). "
            "George Silver's 'true times' doctrine — optimizing attack timing over reach."
        ),
        "current_proxy": "aggressive",
        "suggested_parameters": {
            "initiative_modifier": 0.18,
            "attack_rate": 0.72,
            "defense_penalty": 0.00,       # Weapon-based defense, not stance-based
            "riposte_rate": 0.60,
            "stamina_efficiency": 0.98,
            "measure_control": 0.50,
            "close_quarters_bonus": 0.12,  # Short weapons favor close range
        },
    },
    "geometric": {
        "affected_fencers": ["camillo_agrippa"],
        "priority": "low",
        "distinguishing_characteristics": (
            "Proto-destreza; geometry applied to combat; simplified guards (4 positions); "
            "linear footwork; mathematical precision. Bridge figure between medieval "
            "and full Italian rapier schools. Less measure-control focused than Destreza."
        ),
        "current_proxy": "defensive",
        "suggested_parameters": {
            "initiative_modifier": 0.05,
            "attack_rate": 0.58,
            "defense_penalty": -0.03,
            "riposte_rate": 0.58,
            "stamina_efficiency": 1.05,
            "measure_control": 0.65,
            "close_quarters_bonus": 0.04,
        },
    },
    "french_classical": {
        # IMPLEMENTED in engine v1.0.3 — retained for audit trail.
        "affected_fencers": ["saint_georges", "domenico_angelo", "chevaliere_deon", "la_boessiere"],
        "priority": "IMPLEMENTED",
        "distinguishing_characteristics": (
            "Formal parry/riposte structure. La Boëssière lineage (~1680–1800). "
            "Highest riposte_rate (0.75) and strongest defense_penalty (-0.12) in registry. "
            "Positional discipline: dictate distance through blade dominance. "
            "Foundation of modern sport fencing. See StyleType.FRENCH_CLASSICAL."
        ),
        "current_proxy": "N/A — fully implemented",
    },
    "proto_french": {
        "affected_fencers": ["sainct_didier"],
        "priority": "low",
        "distinguishing_characteristics": (
            "Pre-classical French fencing (~1550–1680). Bridges Italian influence "
            "and emerging French identity before La Boëssière codified the tradition. "
            "Sainct-Didier's 1573 treatise shows balanced cut-and-thrust with Italian "
            "influences — neither Bolognese nor classical French."
        ),
        "current_proxy": "adaptive",
        "suggested_parameters": {
            "initiative_modifier": 0.05,
            "attack_rate": 0.62,
            "defense_penalty": -0.05,
            "riposte_rate": 0.60,
            "stamina_efficiency": 1.05,
            "measure_control": 0.62,
            "close_quarters_bonus": 0.06,
        },
    },
    "kenjutsu": {
        "affected_fencers": ["musashi"],
        "priority": "high — cross-tradition expansion",
        "distinguishing_characteristics": (
            "Japanese sword tradition — fundamentally different from European framework. "
            "Katana: curved, single-edged, draw-cut optimized. Sen-no-sen philosophy "
            "maps loosely to Vorschlag but with greater psychological warfare emphasis. "
            "Requires new weapon type (katana) and new style type for honest modeling. "
            "Current 'german' proxy captures initiative-dominance but misses everything else."
        ),
        "current_proxy": "german (imperfect — cross-tradition gap)",
        "suggested_parameters": {
            "initiative_modifier": 0.20,
            "attack_rate": 0.80,
            "defense_penalty": 0.10,
            "riposte_rate": 0.30,
            "stamina_efficiency": 0.90,
            "measure_control": 0.55,
            "close_quarters_bonus": 0.12,
        },
    },
}


# ============================================================================
# CONVENIENCE RUNNER — quick scenario execution from command line
# ============================================================================

def run_scenario(
    scenario_key: str,
    n: int = 2000,
    seed: int = 1642,
    verbose: bool = True,
    export_path: str = "",
) -> None:
    """Run a named scenario and print the report."""
    if scenario_key not in SCENARIOS:
        available = ", ".join(SCENARIOS.keys())
        raise ValueError(f"Unknown scenario '{scenario_key}'. Available: {available}")

    scenario = SCENARIOS[scenario_key]
    sim = DuelSimulator(seed=seed)

    print(f"\n{'=' * 62}")
    print(f"  {scenario.name}")
    print(f"  {scenario.description}")
    print(f"{'=' * 62}")
    print(f"\n  Historical context: {scenario.historical_note}\n")

    mc = sim.run_monte_carlo(
        scenario.fencer_a, scenario.fencer_b, scenario.conditions, n=n
    )
    sim.print_report(mc, verbose=verbose)

    if scenario.calibration_note:
        print(f"  CALIBRATION NOTE: {scenario.calibration_note}\n")

    if export_path:
        sim.export(mc, export_path)


# ============================================================================
# CLI
# ============================================================================

if __name__ == "__main__":
    import sys

    # Default: run the two primary calibration scenarios
    print("\n" + "=" * 62)
    print("  Historical Fencer Presets — Calibration Run")
    print("=" * 62)
    print(f"  Loaded {len(FENCERS)} fencer presets, {len(SCENARIOS)} scenarios")
    print(f"  Style gaps flagged: {sum(1 for v in STYLE_GAPS.values() if v.get('priority') != 'IMPLEMENTED')} pending "
          f"({sum(1 for v in STYLE_GAPS.values() if v.get('priority') == 'IMPLEMENTED')} implemented)")

    # Calibration 1: Jarnac — historical underdog test (target: 25–35% for Jarnac)
    run_scenario("jarnac_vs_chataigneraie", n=5000, verbose=False)

    # Calibration 2: Carlton House — d'Éon should win (target: 55–65% for d'Éon)
    run_scenario("carlton_house_exhibition", n=5000, verbose=False)

    # Calibration 3: Saber masters — patience vs aggression (should be close)
    run_scenario("jean_louis_vs_nadi", n=5000, verbose=False)

    # Calibration 4: Buckingham vs Shrewsbury — decisive favorite anchor (target: 65–75% Buckingham)
    run_scenario("buckingham_vs_shrewsbury_1668", n=5000, verbose=False)
