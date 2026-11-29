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
