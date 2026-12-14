---
status: draft
---

# Galaxy Classification

Galaxies in the Frontier Colonies universe are classified with the real-world
**Hubble classification** (the Hubble sequence), which groups galaxies by their
visible shape. Use it whenever a galaxy is described, from the Milky Way to the
destinations of intergalactic travel (see [technology level](technology_level.md)).

## About the Classification

- Edwin Hubble introduced the scheme in 1926 and refined it in his 1936 book
  *The Realm of the Nebulae*. It sorts galaxies by morphology (appearance in
  images), not by mass, age or composition, although these correlate with shape.
- The sequence is drawn as the **"tuning fork" diagram**: ellipticals form the
  handle, lenticulars sit at the junction, and the two prongs are normal spirals
  and barred spirals. Irregular galaxies sit outside the fork.

  ```mermaid
  %%{init: {'theme': 'dark'}}%%
  flowchart LR
      subgraph ellipticals [Ellipticals]
          direction LR
          E0 --- E1 --- E2 --- E3 --- E4 --- E5 --- E6 --- E7
      end
      subgraph spirals [Normal spirals]
          direction LR
          Sa --- Sb --- Sc
      end
      subgraph barred [Barred spirals]
          direction LR
          SBa --- SBb --- SBc
      end
      subgraph irregulars [Irregulars]
          Irr
      end
      E7 --- S0[S0 lenticular]
      S0 --- Sa
      S0 --- SBa
  ```

- Hubble called the galaxies on the left "early types" and those on the right
  "late types". He did **not** mean that galaxies evolve along the sequence (and
  they don't); the terms are still used purely as labels.
- Gérard de Vaucouleurs extended the system in 1959, adding intermediate classes
  (Sd, Sm, Im, SAB for weakly barred spirals) and notations for rings. Modern
  catalogues usually use this extended form, e.g. the Milky Way is **SBbc**,
  between SBb and SBc. Extended notations used below:
  - **SA / SAB / SB**: unbarred / weakly barred / strongly barred.
  - **(r) / (s) / (rs)**: inner ring / arms starting from the centre or bar
    (s-shaped) / mixed.
  - **pec**: peculiar, disturbed shape.
- Classification depends on viewing angle: the same galaxy can look like a
  round disc face-on and a thin line edge-on.

### Overview

| Class | Name | Shape | Stars and gas | Star formation | Example |
| --- | --- | --- | --- | --- | --- |
| [E0–E7](#elliptical-galaxies-e) | Elliptical | Smooth, featureless ellipsoid; no disc or arms | Old, red stars; very little cold gas or dust | Very low | M87 |
| [S0 / SB0](#lenticular-galaxies-s0-and-sb0) | Lenticular | Central bulge and disc, but no spiral arms | Mostly old stars; little gas | Low | Spindle Galaxy (NGC 5866) |
| [Sa](#spiral-galaxies-sa) | Spiral | Large bulge, tightly wound smooth arms | Mixed; modest gas | Moderate | Sombrero Galaxy (M104) |
| [Sb](#spiral-galaxies-sb) | Spiral | Medium bulge, moderately wound arms | Mixed; more gas | Moderate to high | Andromeda Galaxy (M31) |
| [Sc](#spiral-galaxies-sc) | Spiral | Small bulge, loose, clumpy arms | Young, blue stars common; gas-rich | High | Pinwheel Galaxy (M101) |
| [SBa](#barred-spiral-galaxies-sba) | Barred spiral | Bar through a large bulge; tight arms from the bar ends | Mixed; modest gas | Moderate | NGC 4314 |
| [SBb](#barred-spiral-galaxies-sbb) | Barred spiral | Clear bar, medium bulge, moderately wound arms | Mixed; more gas | Moderate to high | Milky Way (SBbc) |
| [SBc](#barred-spiral-galaxies-sbc) | Barred spiral | Bar with a small bulge, loose, open arms | Gas-rich, young stars | High | NGC 1073 |
| [Irr](#irregular-galaxies-irr) | Irregular | No regular shape, bulge or arms | Gas-rich, many young stars | Often high, in bursts | Large Magellanic Cloud |

## Elliptical Galaxies (E)

![Concept art of a smooth elliptical galaxy](images/galaxies/elliptical.png)

Smooth, round to elongated galaxies with no disc and no spiral arms. They are
the largest and the smallest galaxies known.

- **Subclasses**: E0 to E7, by how flattened the galaxy looks. The number is
  10 × (1 − b/a), where a and b are the long and short axes of its image:

  | Subclass | Appearance |
  | --- | --- |
  | E0 | Circular |
  | E1–E3 | Slightly oval |
  | E4–E6 | Clearly elongated |
  | E7 | Most flattened (cigar-shaped); flatter shapes would become unstable or be lenticulars |

  The class describes the galaxy as seen from Earth, not its true 3D shape.
- **Stars**: old, red, metal-rich stars moving in random orbits instead of the
  orderly rotation of a disc. Few or no young stars.
- **Gas and dust**: very little cold gas, so almost no new stars form. Many
  contain large halos of hot, X-ray-emitting gas.
- **Size**: from dwarf ellipticals with millions of stars to giant ellipticals
  with over 10 trillion stars and diameters of hundreds of thousands to over a
  million light years.
- **Environment**: most common in the dense cores of galaxy clusters. The
  biggest (cD galaxies) sit at cluster centres and grew by swallowing other
  galaxies. Many host supermassive black holes, some powering active galactic
  nuclei and jets.
- **Origin**: thought to form mainly through mergers of spiral galaxies, which
  scramble the discs and use up or blow away the gas.
- **Setting notes**: old, stable and full of long-lived dwarf stars, but poor in
  new star formation, star-forming nebulae and young, metal-rich systems.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| M87 (Virgo A) | E0–E1 | Giant elliptical at the heart of the Virgo Cluster; its black hole was the first ever imaged (2019), and it launches a 5,000-light-year jet. |
| M89 | E0 | Nearly perfectly round elliptical in Virgo. |
| M105 | E1 | Elliptical in the Leo I group. |
| M49 | E2 | Brightest galaxy in the Virgo Cluster. |
| M32 | cE2 | Compact satellite of the Andromeda Galaxy. |
| M59 | E5 | Elongated elliptical in Virgo. |
| M110 | E5 pec | Dwarf elliptical satellite of Andromeda. |
| IC 1101 | cD | One of the largest galaxies known, at the centre of the cluster Abell 2029. |

## Lenticular Galaxies (S0 and SB0)

![Concept art of an edge-on lenticular galaxy](images/galaxies/lenticular.png)

Transitional galaxies between ellipticals and spirals: they have a central bulge
and a flat disc like a spiral, but no spiral arms. Seen edge-on they look like a
lens, hence the name.

- **Subclasses**: S0 (no bar) and SB0 (barred). De Vaucouleurs also adds S0/a,
  between lenticulars and Sa spirals.
- **Stars**: mostly old stars; the disc is smooth and featureless.
- **Gas and dust**: little gas, so little star formation, though some show dust
  lanes in the disc.
- **Origin**: thought to be faded spirals that lost or used up their gas, often
  stripped as they fell into galaxy clusters, or the result of mergers.
- **Environment**: common in galaxy groups and clusters.
- **Classification difficulty**: face-on lenticulars are easily mistaken for
  ellipticals, and edge-on ones for edge-on spirals.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Spindle Galaxy (NGC 5866) | S0 | Seen almost edge-on, with a striking dust lane along its disc. |
| NGC 3115 | S0 | Edge-on lenticular with a billion-solar-mass black hole. |
| NGC 2787 | SB0 | Barred lenticular with concentric dust rings around its core. |
| Fornax A (NGC 1316) | SAB0 pec | Giant lenticular and bright radio source, reshaped by past mergers. |

## Spiral Galaxies (Sa)

![Concept art of an Sa spiral galaxy](images/galaxies/spiral-sa.png)

The earliest spirals on the normal (unbarred) prong of the fork.

- **Structure**: a large, bright central bulge and spiral arms wound very
  tightly around it. The arms are smooth, with few clumps of star formation.
- **Stars and gas**: a high share of old stars in the bulge; a modest amount of
  gas and dust in the disc.
- **Star formation**: moderate, concentrated in the arms.
- **Between classes**: Sab sits between Sa and Sb; S0/a sits between lenticulars
  and Sa.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Sombrero Galaxy (M104) | SA(s)a | Huge bulge and a prominent edge-on dust lane, like a wide-brimmed hat. |
| M65 | SAB(rs)a | Member of the Leo Triplet. |
| NGC 7217 | (R)SA(r)ab | Spiral with several distinct rings of stars. |
| Bode's Galaxy (M81) | SA(s)ab | Bright, nearby spiral in Ursa Major; interacting with M82. |
| Black Eye Galaxy (M64) | (R)SA(rs)ab | Has a dark band of dust in front of its bright nucleus; its outer gas rotates in the opposite direction to the inner disc. |

## Spiral Galaxies (Sb)

![Concept art of an Sb spiral galaxy](images/galaxies/spiral-sb.png)

Intermediate spirals with balanced bulges and arms.

- **Structure**: a medium-sized bulge and moderately wound, well-defined arms.
- **Stars and gas**: a mix of old bulge stars and younger disc stars; more gas
  and dust than Sa galaxies.
- **Star formation**: moderate to high; bright star-forming regions (HII
  regions) trace the arms.
- **Between classes**: Sbc sits between Sb and Sc.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Andromeda Galaxy (M31) | SA(s)b | Nearest large galaxy (about 2.5 million light years); on course to collide with the Milky Way in about 4–5 billion years. |
| NGC 2841 | SA(r)b | Spiral with many short, fragmented ("flocculent") arms. |
| Sunflower Galaxy (M63) | SA(rs)bc | Flocculent spiral with patchy arms. |
| Whirlpool Galaxy (M51a) | SA(s)bc | Classic "grand design" spiral, interacting with its companion NGC 5195. |

## Spiral Galaxies (Sc)

![Concept art of an Sc spiral galaxy](images/galaxies/spiral-sc.png)

The latest spirals in Hubble's original sequence.

- **Structure**: a small bulge and loose, open arms that are clumpy with star
  clusters and nebulae.
- **Stars and gas**: gas-rich discs with many young, blue stars.
- **Star formation**: high.
- **Later classes**: de Vaucouleurs added **Sd** (tiny bulge, fragmented arms)
  and **Sm** (Magellanic spirals, with barely any spiral structure), leading
  into the irregulars.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Phantom Galaxy (M74) | SA(s)c | Nearly perfect face-on grand design spiral. |
| Pinwheel Galaxy (M101) | SAB(rs)cd | Large, lopsided face-on spiral. |
| Triangulum Galaxy (M33) | SA(s)cd | Third-largest member of the Local Group; very gas-rich. |
| NGC 300 | SA(s)d | Nearby Sd spiral in Sculptor. |

## Barred Spiral Galaxies (SBa)

![Concept art of an SBa barred spiral galaxy](images/galaxies/barred-sba.png)

Barred spirals have a straight **bar** of stars crossing the centre, with the
spiral arms starting from the ends of the bar. Bars channel gas towards the
centre, feeding star formation and central black holes. About two thirds of
spiral galaxies have bars (including weak ones). SBa is the earliest barred
class.

- **Structure**: a large bulge crossed by a bar, with tightly wound arms.
- **Stars and gas**: mostly old stars; modest gas.
- **Star formation**: moderate, often concentrated in a ring around the centre.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| NGC 4314 | SB(rs)a | Has a bright ring of young star clusters around its nucleus. |
| NGC 1291 | (R)SB(s)0/a | Borderline lenticular-barred spiral with a large outer ring of young stars. |
| NGC 4921 | SB(rs)ab | "Anemic" spiral in the Coma Cluster, largely stripped of its gas. |

## Barred Spiral Galaxies (SBb)

![Concept art of an SBb barred spiral galaxy](images/galaxies/barred-sbb.png)

Intermediate barred spirals. Our own galaxy belongs here.

- **Structure**: a clear bar, a medium-sized bulge and moderately wound arms.
- **Stars and gas**: mixed old and young stars; plenty of gas and dust.
- **Star formation**: moderate to high.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Milky Way | SBbc | Home galaxy of humanity: about 100,000 light years across, 100–400 billion stars, with the supermassive black hole Sagittarius A* at its centre. The Sun is about 26,000 light years from the centre. |
| M95 | SB(r)b | Bar surrounded by a ring of star formation. |
| M91 | SB(rs)b | Barred spiral in the Virgo Cluster. |
| NGC 1300 | SB(rs)bc | Textbook barred spiral with a very prominent bar. |
| NGC 1365 | SB(s)b | Great Barred Spiral Galaxy in the Fornax Cluster; one of the largest known. |

## Barred Spiral Galaxies (SBc)

![Concept art of an SBc barred spiral galaxy](images/galaxies/barred-sbc.png)

The latest barred spirals in Hubble's original sequence.

- **Structure**: a bar with a small bulge, and loose, open arms.
- **Stars and gas**: gas-rich, with many young stars and star-forming regions.
- **Star formation**: high.
- **Later classes**: SBd and SBm continue the sequence towards the barred
  irregulars.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| NGC 1073 | SB(rs)c | Barred spiral with loose, open arms. |
| M109 | SB(rs)bc | Barred spiral in Ursa Major. |
| Southern Pinwheel Galaxy (M83) | SAB(s)c | Weakly barred spiral with a very high supernova rate. |
| NGC 7479 | SB(s)c | Asymmetric barred spiral, possibly shaped by a recent merger. |

## Irregular Galaxies (Irr)

![Concept art of an irregular galaxy](images/galaxies/irregular.png)

Galaxies with no regular shape: no clear bulge, disc or spiral arms.

- **Subclasses** (Hubble/Sandage):
  - **Irr I**: some hints of structure, often bars or fragments of arms;
    de Vaucouleurs calls these **Im** (Magellanic irregulars).
  - **Irr II** (also **I0**): chaotic, disturbed galaxies, often shaped by
    collisions or tidal forces.
- **Size**: usually small, a few hundred million to a few billion stars; many
  are dwarf galaxies orbiting larger ones.
- **Stars and gas**: very gas-rich, with many young stars; often metal-poor.
- **Star formation**: often high and happening in bursts ("starbursts"),
  frequently triggered by interactions with neighbours.
- **Origin**: some are distorted by gravitational interactions or mergers;
  others never formed an organized structure.

### Examples

| Galaxy | Class | Notes |
| --- | --- | --- |
| Large Magellanic Cloud | SB(s)m | Largest satellite of the Milky Way (about 160,000 light years away); home of the Tarantula Nebula. |
| Small Magellanic Cloud | SB(s)m pec | Smaller satellite of the Milky Way, linked to the LMC by a bridge of gas. |
| NGC 6822 (Barnard's Galaxy) | IB(s)m | Nearby barred irregular in the Local Group. |
| IC 1613 | IB(s)m | Faint dwarf irregular in the Local Group. |
| Cigar Galaxy (M82) | I0 | Edge-on starburst galaxy, triggered by interaction with M81. |
| NGC 1427A | IB(s)m pec | Irregular being distorted as it falls through the Fornax Cluster. |

## Other Galaxy Types

Some galaxies don't fit cleanly into the Hubble sequence and are described with
extra labels:

| Type | Description | Example | Concept art |
| --- | --- | --- | --- |
| Dwarf elliptical (dE) | Small, faint ellipticals with low surface brightness. | M110 | ![Dwarf elliptical galaxy](images/galaxies/dwarf-elliptical.png) |
| Dwarf spheroidal (dSph) | Very faint, gas-poor dwarfs with few stars, dominated by dark matter. | Sagittarius Dwarf Spheroidal Galaxy | ![Dwarf spheroidal galaxy](images/galaxies/dwarf-spheroidal.png) |
| Ring galaxy | A ring of stars around a mostly empty centre, often caused by one galaxy plunging through another. | Cartwheel Galaxy, Hoag's Object | ![Ring galaxy](images/galaxies/ring-galaxy.png) |
| Polar-ring galaxy | A ring of gas and stars orbiting over the poles of a lenticular or elliptical. | NGC 4650A | ![Polar-ring galaxy](images/galaxies/polar-ring-galaxy.png) |
| Interacting / merging galaxies | Galaxies being distorted or combined by gravity, often with tidal tails and starbursts. | Antennae Galaxies (NGC 4038/4039), Mice Galaxies | ![Interacting galaxies](images/galaxies/interacting-galaxies.png) |
| Peculiar (pec) | Any galaxy whose shape is strongly disturbed. | Centaurus A (NGC 5128) | ![Peculiar galaxy](images/galaxies/peculiar-galaxy.png) |
| cD galaxy | Supergiant ellipticals with vast diffuse halos at the centre of clusters. | IC 1101 | ![cD galaxy](images/galaxies/cd-galaxy.png) |
| Ultra-diffuse galaxy | As large as the Milky Way but with about 1% of its stars. | Dragonfly 44 | ![Ultra-diffuse galaxy](images/galaxies/ultra-diffuse-galaxy.png) |
