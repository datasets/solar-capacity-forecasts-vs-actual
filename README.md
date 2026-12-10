Solar photovoltaic capacity expanded far beyond the IEA’s 2010 policy scenarios. This frozen snapshot pairs the original scenario values with later reported capacity, preserving the distinctions needed to read the comparison fairly.

## What stands out

IRENA reports about 2,380 GW of world solar PV capacity in 2025. The IEA’s 2010 New Policies Scenario put the same year at about 200 GW. The ratio of published totals is about twelve to one; it is not an estimate of forecasting error on a fully harmonised AC/DC basis.

China accounted for about half of reported world PV capacity in 2025, compared with about a quarter in 2016.

## Data

- `actual-capacity.csv`: annual capacity for World, China and the rest of the world, 2016–2025. The rest is calculated as World minus China. MW are the source units; GW divide by 1,000.
- `scenarios.csv`: the New Policies, Current Policies and 450 scenarios from World Energy Outlook 2010. The 2008 New Policies row is historical, not a projection. Only published years are included; intervening years are not interpolated.

## Method and limitations

The IEA table is “Electrical capacity (GW)”, solar PV row, printed pages 620–621. These are conditional policy scenarios. New Policies cautiously implemented announced commitments; Current Policies included policies adopted by mid-2010; the 450 Scenario assumed stronger climate policy. They are not probabilistic bounds or unconditional forecasts.

IRENA defines its measure as “maximum net generating capacity”, generally installed and connected at calendar-year-end. The “Solar photovoltaic” table excludes concentrated solar power. Values may be revised and draw on official, unofficial and estimated inputs; the China row carries IRENA’s `u` flag for unofficial sources. Hong Kong, Macao and Chinese Taipei are separate source entities and are included in “Rest of world”.

The published tables do not establish a uniform, reconciled AC/DC capacity convention across the two sources. Modern panel-side DC capacity can exceed inverter-side AC capacity. No conversion has been invented. The series are suitable for comparing the broad scale of the published pathways and outcomes, not for estimating a precise forecast error, exact crossover date or like-for-like growth rate between sources. Within-source China and World calculations use the same IRENA edition.

Rebuild with `python3 build.py`. The archived source rows, transcription, original URLs, page references and source-file hashes are recorded under `archive/`. The complete IEA report is not redistributed.

This is a frozen snapshot retrieved on 10 December 2026. It is not scheduled to refresh.

## Source and licence

[IEA, World Energy Outlook 2010](https://iea.blob.core.windows.net/assets/1b090169-1c58-4f5d-9451-ee838f6f00e5/weo2010.pdf), © OECD/IEA 2010. Only twelve numerical observations and their identifying metadata are transcribed; the report, charts and expressive text are not relicensed or distributed.

[IRENA, Renewable capacity statistics 2026](https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2026/Mar/IRENA_DAT_RE_Capacity_Statistics_2026.pdf), © IRENA 2026. Its copyright page permits attributed reuse, sharing, copying and storage with the copyright notice. This is IRENA’s stated permission, not a claim that the report is CC BY.

The original compilation, transformations and documentation are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This licence does not replace the source notices above or grant rights in third-party material. The factual transcription and its attribution are the scope of this package.
