# FTJ archive: the state pushing corporates to buy from and invest in start-ups

First pass, 29 November 2026. Source: every published post on frenchtechjournal.com
(1,052 posts, 2014 to 29 November 2026, about 1.46 million words, members-only
bodies included), read through the Ghost Admin API with GET requests only.

The article text is **not** in this repo (most of it is paywalled). To rebuild it:

```
python fetch.py /path/outside/repo/posts.json   # needs GHOST_ADMIN_URL and GHOST_ADMIN_API_KEY
```

`search.py` scores posts on the theme; keyword scores are noisy (newsletter event
boilerplate repeats "Adopt AI", "France 2030", "large companies"), so the list below
was picked by reading the matching passages.

## The core stories

| Date | Story | Access | What it gives the report |
|---|---|---|---|
| 2023-06-20 | [Viva Tech-gasm](https://www.frenchtechjournal.com/viva-techgasm/) | paid | Launch of Je choisis la French Tech: only 6% of 410 large companies surveyed had bought from a start-up; goal to double public and private purchases by 2027; 45 institutions and 255 companies signed up; Bpifrance's DAPI network of purchasing directors; Tibi 2 (€7bn from 28 institutions) |
| 2023-09-20 | [Verkor Funding Blowout And Stock Option Stragglers](https://www.frenchtechjournal.com/french-tech-news-verkor-stock-options/) | public | Start-up sales split: 60% large corporates, 23% other start-ups, 17% public agencies; Tibi 2's first 11 eligible funds |
| 2024-01-16 | [Inside The Elaia-Lazard Plan](https://www.frenchtechjournal.com/elaia-lazard-growth-equity-giant/) | paid | How Tibi works: the state certifies funds so insurers and institutions invest; Tibi 2 had 60 approved funds |
| 2024-02-05 | [Spotlight: France Digitale's Maya Noël](https://www.frenchtechjournal.com/spotlight-interview-france-digitale-maya-noel/) | members | 300 signatories (108 international groups) pledged to double start-up orders; nearly 80% of start-up orders come from the public sector and large corporates; half the CAC 40 in France Digitale's corporate network |
| 2024-03-04 | [Spotlight: Techinnov's Aurélie Hard](https://www.frenchtechjournal.com/spotlight-interview-aurelie-hard-techinnov/) | members | Raise/Bain study: 6 in 10 start-ups struggle to reach corporate buyers, 75% say sales cycles are too long |
| 2024-03-22 | [Spotlight: EDF Pulse Ventures' Yann Coïc](https://www.frenchtechjournal.com/spotlight-interview-edf-pulse-ventures-yann-coic/) | paid | Corporate venture: almost €500m invested by EDF since 2017 |
| 2025-02-21 | [French Tech Wire: Two Insect Startups…](https://www.frenchtechjournal.com/french-tech-wire-ynsect-micronutris-innovafeed/) | public | Launch of Je choisis la French Tech Académie to help start-ups win public contracts; tighter JEI R&D threshold |
| 2025-04-24 | [How France And Europe Are Mobilizing Defense Tech Startups](https://www.frenchtechjournal.com/france-europe-mobilizing-defense-tech-startups/) | members | Innovation-contract threshold raised from €100k to €300k; start-ups stuck in proof-of-concept cycles |
| 2025-06-16 | [VivaTech 2025](https://www.frenchtechjournal.com/vivatech-2025-ai-robots-quantum-dreams-run-wild-paris/) | public | Over €1bn in start-up purchases announced by large corporates; Bayrou: 12,000 start-up/corporate connections; Mistral–CMA CGM €100m deal |
| 2025-06-27 | [Video interview: Julie Huguet, La French Tech Mission](https://www.frenchtechjournal.com/spotlight-video-interview-director-julie-huguet-on-la-french-tech-mission/) | public | The Mission's own account of why the programme exists |
| 2025-12-19 | [French Tech Wire: The Little Gaming Studio…](https://www.frenchtechjournal.com/french-tech-wire-the-little-gaming-studio-behind-french-techs-biggest-2025-story/) | public | Government turns to exits: wants large groups to buy start-ups, not just fund them; exits fell 14.5% in 2024 |
| 2026-02-13 | [France Has the Startups. Why Won't Its Large Corporates Buy From Them?](https://www.frenchtechjournal.com/france-startups-why-large-corporates-buy/) | members | **The anchor story.** Observatoire figures: 59% of large companies don't know relevant start-up offers; 700+ companies in the programme; pledges went from €685m to over €1bn; State Procurement Directorate committed to doubling public purchases by 2027; 91% of public deals with start-ups are under €100k |
| 2026-02-09 | [The AI Barometer Decoded: Delphine Remy-Boutang](https://www.frenchtechjournal.com/the-ai-barometer-decoded-delphine-remy-boutang-on-why-europe-must-scale-now/) | paid | "Public procurement stands at 9%. Private procurement is just 5%" |
| 2026-03-16 | [France's Deeptech Startups Raise €4.1B](https://www.frenchtechjournal.com/frances-deeptech-startups-raise-eu4-1b-as-sovereign-tech-rises-but-seed-funding-stalls/) | paid | "The CAC 40 companies have not yet changed their approach to this sector in a systemic way" |
| 2026-04-30 | [Bpifrance Innovation Chief: Why French Corporates Are Failing Startups](https://www.frenchtechjournal.com/bpifrance-innovation-chief-why-french-corporates-are-failing-startups-and-how-eur5bn-could-change-everything/) | members | Paul-François Fournier: start-ups' R&D spending nearly doubled 2013–2021 while large groups' stayed flat; the 100 largest companies spend €20–25bn on R&D, and steering €5bn of it to start-ups would be "a game changer" |
| 2026-06-21 | [Macron's VivaTech Victory Lap, and the Bill That Comes After](https://www.frenchtechjournal.com/macrons-vivatech-victory-lap-and-the-bill-that-comes-after/) | members | Tibi 3 (€13bn committed of €15bn target); entrepreneurs still say public procurement is weak and corporates too slow |
| 2026-07-10 | [French Corporates Can No Longer Afford to Treat Startups as Experiments](https://www.frenchtechjournal.com/french-corporates-can-no-longer-afford-to-treat-startups-as-experiments/) | public | "More than €2 billion in contracts" signed through Je choisis la French Tech; two-thirds of start-ups count large companies as customers; endless proof-of-concept cycles |

Supporting threads: research tax credit and JEI cuts in the 2025 and 2026 budgets
(2025-02-07, 2025-09-12, 2025-10-17); corporate venture funds (Orange Ventures 2021,
Capgemini/ISAI 2025); Cathay Innovation's CAC 40 LPs and Bpifrance's Tech in Fab (2021-04-01).

## The arc, in one paragraph

FTJ has followed three state levers. **Money:** Tibi 1 (2019), 2 (2023) and 3 (2026)
steer insurers' and institutions' money into late-stage funds. **Purchases:** Je choisis
la French Tech (June 2023) asks large companies and public buyers to double start-up
purchases by 2027; FTJ reported pledges rising from €685m to over €1bn (February 2026)
and "more than €2 billion in contracts" (July 2026). **Exits:** from late 2025 the
Mission also wants large groups to acquire start-ups. Across three years of coverage the
complaint from founders barely moves: corporates are slow, stuck in proofs of concept,
and public procurement is hard.

## Checks before using this in "Adopt AI by the Record"

1. **Programme totals.** The report's section 7 says the programme has reported "pledges,
   most recently €2 billion from 23 large groups, but no update on spending". FTJ's own
   July 2026 story calls it "more than €2 billion in contracts" signed with "public and
   private organizations". Pledges or contracts? From 23 groups or 700+ members? Find
   the primary source (Mission French Tech / economy ministry release) before publishing;
   FTJ should not contradict itself.
2. **Baselines.** FTJ cited three different baselines: 6% of large companies buying from
   start-ups (2023 survey), 9% public / 5% private procurement (Remy-Boutang, 2026), and
   the Observatoire's €1.75bn of public purchases in 2022 (used in the report). Make sure
   each is described with its own definition.
3. **The "91% under €100k" figure** fits the procurement data in section 7 and could be
   tested against the DECP join (share of start-up contracts below €100k).

## Follow-up, 29 November 2026

### The €2 billion figure

- **June 2025 milestone (confirmed, secondary source).** Maddyness, 13 June 2025: "le milliard
  d'euros mobilisés par dix grands groupes français (ADP, AXA, BPCE, CMA CGM, Capgemini, EDF,
  FDJ United, Orange, SNCF et Sopra Steria) à destination des startups et scaleups tricolores de
  2024 à 2026" — money *mobilised* (committed) by ten groups for 2024–2026, not purchases made.
  Same article: the goal is to go from €6bn of public and private orders in 2022 to €12bn;
  600 companies (100 large groups) and 90 institutional partners signed up; 12,000 introductions.
  https://www.maddyness.com/2025/06/13/je-choisis-la-french-tech-le-cap-du-milliard-deuros-mobilises-par-10-grands-groupes-franchi-en-grande-pompe-a-vivatech/
- **June 2026 milestone (primary source located, not yet read).** Mission French Tech press
  release of 17 June 2026, "Je choisis la French Tech franchit le cap des 2 milliards d'euros et
  s'étend à toute l'Europe":
  https://lafrenchtech.gouv.fr/app/uploads/2026/06/805_-_CP_-_Je_choisis_la_French_Tech_franchit_le_cap_des_2_milliards_deuros_et_setend_a_toute_lEurope.pdf
  A search-engine summary of it says 23 large groups "s'engagent collectivement à dépasser
  2 milliards d'euros d'achats" (commit collectively to exceed €2bn of purchases) and that nine
  groups joined (Safran, Eutelsat, Atos, Bouygues Construction, Groupe Rocher, Fnac Darty,
  Crédit Agricole S.A., Groupama…). **Quote the PDF itself before publishing.**
- **Conclusion so far:** both milestones are commitments by a small set of large groups, not
  realised spending. The report's wording ("pledges, most recently €2 billion from 23 large
  groups, but no update on spending") fits; FTJ's July 2026 line "more than €2 billion in
  contracts have now been signed" does not.

### The "91% of public deals under €100,000" claim

Primary source: Médiateur des entreprises, *Observatoire des relations entre start-ups et grands
comptes*, 2nd edition (Bercy, February 2026), https://www.economie.gouv.fr/node/3239043 — not yet
read, so its data source and counting rule are unknown.

Test against DECP (file of 29 November 2026, current versions, notified 2019 to date, one row per
contract, amounts flagged as anomalous or missing excluded):

| Contracts | Number | Under €100k | Under €40k | Median amount |
|---|---:|---:|---:|---:|
| All published contracts | 1,772,614 | 47.3% | 20.7% | €108,398 |
| Held by Navigator start-ups | 12,044 | 37.7% | 15.3% | €162,170 |
| Held by venture-backed start-ups | 6,844 | 38.1% | 15.9% | €162,344 |
| Venture-backed, excluding framework agreements | 3,349 | 49.8% | 22.2% | €100,000 |

By year, start-up contracts under €100k: 2019 49%, 2022 39%, 2023 33%, 2025 36%.

DECP cannot reproduce 91%. That is expected rather than a contradiction: buyers only have to
publish contracts from €40,000 excluding tax (so most small purchases are missing), and framework
agreements are published at their ceiling. A 91% share almost certainly counts every purchase,
for example from invoice or spending data. **Consequence for the report:** the "double by 2027"
block in section 7 counts DECP contracts, so it sees the larger contracts only and misses most
start-up deals by number. Say so in that block's caveat.

### €2bn: primary source read (2 December 2026)

Mission French Tech, "'Je choisis French Tech' has surpassed the 2 billion mark and is expanding
across Europe", news item published 18 June 2026 (English version of the 17 June French release;
PDF supplied by Chris). Exact wording: "Major groups exceed €2 billion in commitments" and
"Together with the 14 already on board, there are now 23 major French companies collectively
committed to exceeding €2 billion in purchases from French start-ups and scale-ups." The nine new
groups: Safran, Eutelsat, Atos, Bouygues Construction, Groupe Rocher, Fnac Darty, Crédit Agricole
S.A., Groupama and Stellantis. No period is given and no realised purchases are reported. Also
announced: a "Je choisis la French Tech" ambassador in each ministry, and "Choose European Tech" with
buyers in Belgium, Germany, Bulgaria, Spain, Portugal, the Czech Republic, Romania and Serbia.

Verdict: the report's section 7 wording is accurate. FTJ's 10 July 2026 story ("more than €2 billion
in contracts have now been signed between startups and public and private organizations") overstates
it: these are purchase commitments by 23 large companies, with no public bodies and no signed
contracts reported. Consider a correction.

### The Médiateur's report: read (2 December 2026)

*Rapport de l'Observatoire des relations entre start-ups et grands comptes 2025*, Médiateur des
entreprises (PDF supplied by Chris, 80 pages).

- **Method (p. 14).** "En l'absence de données officielles", a list of start-up SIRENs from Bpifrance,
  Mission French Tech, France Digitale, Numeum, France DeepTech, France FinTech… (about 20,000
  start-ups, p. 70) was matched against the supplier files of public and private buyers who
  volunteered. Public data came from the Observatoire économique de la commande publique (OECP);
  private data from 39 large groups. The start-up list was filtered more strictly than in the first
  edition, so private figures are comparable only as a trend.
- **Public purchases (p. 16).** €1,745,855,736 in 2022 → €2,328,799,190 in 2023 (+33.4%), 1% → 1.43%
  of public purchases; €1,477,100,489 in 2021. OECP supplied 2023 data only, so there is no 2024
  public total. Ministries (DAE): €332.6m (2023) → €498.2m (2024), 1.38% → 2.01%, 1,300 start-ups
  under contract in 2024. UGAP: €179m → €241m. RESAH: €388,462 → €432,813.
- **Private purchases (p. 17).** 39 large groups: €2.33bn (2023) → €2.41bn (2024), +3.6%,
  1.92% → 1.99% of their purchases.
- **The 91% (p. 6 and p. 25).** The summary says "91 % des contrats passés par le public sont d'un
  montant inférieur à 100 000 €". The source is the survey of public buyers, question "Dans quelle
  tranche se situe le montant de vos contrats attribués à des start-ups ?": 56% €0–5,000, 9%
  €5,001–10,000, 6% €10,001–25,000, 3% €25,001–50,000, 17% €50,001–100,000 (total 91%), then 3%, 1%
  and 5% above €100,000. So it is a share of **survey respondents** (public bodies), not a count of
  contracts; the number of respondents is not given. Private groups answered the opposite: 75% buy
  more than €300,000 a year from start-ups.

Changes made to the page on 2 December 2026: the section 7 baseline now cites €1.75bn (2022) and
€2.33bn (2023, 1.43%); the caveat describes the 91% as a survey result (and the 56% under €5,000);
the source note cites both observatory editions; the checklist no longer lists the 91%.
FTJ's 13 February 2026 story repeats the report's summary wording ("Contracts under €100,000 …
accounted for a remarkable 91% of all public deals with startups"); it is a survey share, worth a
clarification.

### DECP declaration thresholds (confirmed 2 December 2026)

Ministry of the Economy, legal affairs directorate (DAJ), "Maintien des seuils de déclaration des
données essentielles des marchés publics", 26 March 2026
(https://www.economie.gouv.fr/daj/maintien-des-seuils-de-declaration-des-donnees-essentielles-des-marches-publics):
"Les seuils de 25 000 euros HT (régime simplifié) et de 40 000 euros HT (régime normal) de déclaration
des données essentielles des marchés publics sur data.gouv.fr sont maintenus." The raised threshold for
exemption from advertising and competition does not change these. The page's caveat was corrected from
"only have to publish contracts worth €40,000 or more" to the two thresholds; checklist item removed.
