#!/usr/bin/env python3
"""
Historical Fencer Presets Library
===================================
Version: 1.0.0
Source: Research report compiled from primary HEMA texts, period biographies,
        and academic dueling scholarship (Perplexity, Feb 2026).

Provides 20 historically-sourced FencerProfile presets and 9 pre-built duel
scenarios covering all five engine eras, all five weapon types, and all five
current style identifiers.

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
        # duel in France (1547). Described as "inexperienced" but secretly trained
        # 30 days with Italian master before the fight.
        # Executed the famous coup de Jarnac: feint to head, cut behind knee.
        name="Guy de Jarnac",
        weapon="sidesword",       # [H] Judicial duel, sidesword era
        style="adaptive",         # [M] Secret Italian training; tactical surprise approach
        skill=0.55,               # [M] Low baseline; transformed by 30-day intensive preparation
        fitness=0.60,             # [L] Young nobleman; no athletic record
        reach=0.48,               # [L] French avg ~1547; described as younger/lighter
        experience=0.30,          # [H] Described explicitly as "inexperienced"; first major duel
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
        # suffering from meningitis. That part bears repeating.
        # Style gap: French classical tradition. See STYLE_GAPS["french_classical"].
        name="Chevalier de Saint-Georges",
        weapon="smallsword",      # [H] French school; period accounts describe foil/smallsword
        style="aggressive",       # [M] ⚠ french_classical gap — exceptional speed/offense proxy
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
        # Style gap: combined Italian and French methods. See STYLE_GAPS["french_classical"].
        name="Domenico Angelo",
        weapon="smallsword",      # [H] French foil tradition; L'École des armes
        style="adaptive",         # [M] ⚠ french_classical gap — combined Italian/French methods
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
        # against Saint-Georges at Carlton House before the Prince of Wales.
        # Style gap: French classical. See STYLE_GAPS["french_classical"].
        name="Chevalière d'Éon",
        weapon="smallsword",      # [H] French school; exhibition career with foil/smallsword
        style="defensive",        # [M] ⚠ french_classical gap — exhibition precision/longevity proxy
        skill=0.78,               # [H] "One of the most brilliant fencers of the age"
        fitness=0.55,             # [M] Exhibitions into later years; wounded 1796 at age 68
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
}


# ============================================================================
# SCENARIO PRESETS
# ============================================================================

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
                    "of Wales, London, 1787.",
        historical_note=(
            "Two of the 18th century's most remarkable fencers. Saint-Georges "
            "was the renowned Black French fencer and musician; d'Éon was a "
            "celebrated spy and fencer living as a woman. Staged as a test of "
            "skill; d'Éon earned money through such exhibitions. Historical "
            "consensus: Saint-Georges was the superior fencer."
        ),
        fencer_a=FENCERS["saint_georges"],
        fencer_b=FENCERS["chevaliere_deon"],
        conditions=make_conditions(
            "enlightenment",
            termination="satisfaction",   # Exhibition — seconds would call it
            lighting=0.90,               # Indoor, Carlton House — well-lit but not full daylight
            terrain=1.0,                 # Prepared floor
            seconds_present=True,
        ),
        calibration_note=(
            "Saint-Georges's higher skill and fitness (0.90/0.82 vs 0.78/0.55) "
            "should produce a consistent edge, matching historical consensus. "
            "Expect ~65–75% win rate for Saint-Georges."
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
}


# ============================================================================
# STYLE GAP FLAGS — for v1.1 style registry expansion
# ============================================================================

STYLE_GAPS: Dict[str, dict] = {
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
            "close_quarters_bonus": 0.15,  # Grappling integration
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
        "affected_fencers": ["saint_georges", "domenico_angelo", "chevaliere_deon"],
        "priority": "high",  # Three figures affected; fills clear enlightenment-era gap
        "distinguishing_characteristics": (
            "Formal parry/riposte structure from the French academic tradition. "
            "Emphasis on elegance, measure control, and clean technique over brute "
            "aggression. Evolved from Italian rapier through La Boëssière school. "
            "Foundation of modern sport fencing — precise, efficient, technically demanding. "
            "Currently three distinct individuals are spread across three different proxy "
            "styles despite all practicing variants of the same tradition."
        ),
        "current_proxy": "aggressive / adaptive / defensive (varies by figure)",
        "suggested_parameters": {
            "initiative_modifier": 0.08,
            "attack_rate": 0.60,
            "defense_penalty": -0.08,      # Academic defense emphasis
            "riposte_rate": 0.75,          # Formal riposte is central doctrine
            "stamina_efficiency": 1.12,    # Efficient classical movement
            "measure_control": 0.70,
            "close_quarters_bonus": 0.02,  # Prefers optimal fencing distance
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
    print(f"  Style gaps flagged: {len(STYLE_GAPS)} ({', '.join(STYLE_GAPS.keys())})")

    # Calibration scenario 1: Jarnac — the historical underdog test
    run_scenario("jarnac_vs_chataigneraie", n=5000, verbose=False)

    # Calibration scenario 2: Carlton House — the matched-masters exhibition
    run_scenario("carlton_house_exhibition", n=5000, verbose=False)

    # Calibration scenario 3: Greatest saber masters — the stamina patience test
    run_scenario("jean_louis_vs_nadi", n=5000, verbose=False)
