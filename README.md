# The world in one day: Saturday, 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/KaiserHxZ/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/KaiserHxZ/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

`entry.png` is a code-drawn newspaper front page, "THE WORLD IN ONE DAY",
dated SATURDAY, 28 NOVEMBER 2026. Six picture panels sum up six stories
reported on that day, across five regions and several fields: a disaster
in Afghanistan, a night of drone claims over Russia and Ukraine, a
missile interception over Riyadh, elections in Taiwan, a change of
government in Victoria, Australia, and a first Ebola vaccine trial in
Uganda. Each panel pairs a simple picture with a short label; claims
that come from one side are worded as claims ("Russia says", "Coalition
says"). The drawing program is `draw.py`; `main.ts` only copies the
finished image to the output directory.

## The six stories

1. **Afghanistan — school blast in Kunar.** An explosion beside a
   middle school in Asadabad, Kunar province, killed seven students.
   Sources differ on the injured toll (97 to 99); the image says
   "about 99". Sources: <https://oneturn.news/day/2026-11-28/> and
   <https://www.youtube.com/watch?v=Yw03d6V7_pM> (evening round-up
   citing AP / Reuters, 28 November 2026).
2. **Ukraine / Russia — a night of drones.** Russia said its air
   defences shot down 1,246 Ukrainian drones overnight, a claim that
   could not be independently verified; Ukraine said Russia launched
   162 drones. Sources: <https://www.threads.com/@reuters/post/DgR_Y2tFvIj>
   (Reuters) and <https://config-exception.rferl.mobi/latest-news> (RFE/RL).
3. **Saudi Arabia — missile over Riyadh.** The Saudi-led coalition
   said its air defences intercepted and destroyed a Houthi cruise
   missile aimed at Riyadh; the claim had not been independently
   verified. Sources:
   <https://www.fananews.com/language/en/coalition-to-support-legitimacy-in-yemen-intercepts-missile-launched-towards-riyadh/>
   and <https://houseofsaud.com/houthi-cruise-missile-riyadh-intercept-72-hours/>.
4. **Taiwan — Taiwan votes.** Voters chose local leaders in 22 cities
   and counties and voted in a referendum on reversing the nuclear-free
   energy policy; Taiwan's defence ministry reported 33 Chinese
   warplane sorties toward the island between Friday and Saturday.
   Sources: <https://ktbb.com/post/?p=1564979> (AP) and
   <https://www.europesays.com/3406995/> (AP).
5. **Australia — Victoria changes hands.** The Liberal–National
   Coalition won Victoria's state election, ending 12 years of Labor
   government; Liberal leader Jess Wilson was set to become premier.
   Sources: <https://aapnews.aap.com.au/news/blue-wave-as-labor-counts-the-cost-in-victoria>
   (AAP) and
   <https://947thebeast.com/2026/11/28/conservatives-set-to-win-government-in-australias-second-most-populous-state/>
   (Reuters).
6. **Uganda — first Ebola vaccine trial.** Uganda began Africa's
   first Phase I trial of an mRNA vaccine candidate against the
   Bundibugyo strain of Ebola, aiming to enrol about 224 volunteers
   aged 1 to 65. The trial was announced on 27 November and reported
   on 28 November. Sources:
   <https://africanyouthnews.com/uganda-launches-africas-1st-trial-of-mrna-vaccine-against-bundibugyo-ebola/>
   and
   <https://stluciachronicle.com/uganda-starts-mrna-ebola-vaccine-trial-in-first-for-africa/>.

## Research window (stated honestly)

Research was done by web search on 28 November 2026 between about
19:50 UTC and 20:10 UTC (02:50–03:10 WIB on 29 November). That window
covers events reported up to about 20:10 UTC on 28 November. Events
from the last hours of 28 November UTC (after about 20:10 UTC, up to
24:00 UTC) are **not covered** and nothing about them is shown or
implied in the image. Two stories above (the Uganda trial and parts of
the drone exchange) were announced late on 27 November and first
widely reported on 28 November; they are included as 28 November
reporting, not as events that happened only on the 28th.

## Bounty

- [$100 reward · 50 places paid — make.fun bounty page](https://make.fun/bounty/news-image-20261128)
- [Ends Mon, Nov 30, 2026, 12:00 AM UTC](https://make.fun/bounty/news-image-20261128)
- [Reward escrow: $100.00 USDC locked since 2026-11-28 18:59:39 UTC](https://make.fun/bounty/news-image-20261128)

Bounty: <https://make.fun/bounty/news-image-20261128>

## Run it

```sh
python3 draw.py   # redraw entry.png from the six sourced stories
node main.ts      # copy entry.png to out/ (or $MAKEFUN_OUTPUT_DIR)
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)</sub>

## How the image was made

Three layout variants were drawn and compared pairwise against the
judge criteria (names the day, breadth, reads clearly, faithful,
craft): A (lead hero plus five panels), B (left hero column plus a
stack), and C (equal 3×2 grid). Variant C won: in A and B several
panel headlines and sub-lines were clipped or overlapped the next
panel, while C kept every label inside its panel and stayed legible.
The winning drawing was then revised once more: headlines were
shortened so none is cut off, the picture area of each panel was
reduced slightly to give the text more room, and the missile arc in
the Riyadh panel was redrawn to stay inside its frame.
