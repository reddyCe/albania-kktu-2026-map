# Albania KKTU 2026 development approvals — interactive map

A full-screen, self-contained map of every development project that Albania’s
**National Territorial and Water Council (KKTU)** approved and published in
**2026**. Each approval carries its official decision and, where one exists, its
site plan — all embedded in a single HTML file.

Source: the Territorial Development Agency, **azht.gov.al** (2026 KKTU agendas
and decisions).

## View it

Open **`maps/KKTU_approvals_map_2026_glass.html`** in Chrome, Edge or Safari.

- The file is self-contained (data and document images are embedded).
- It opens straight onto a free base map — **no account or token needed**.
- A **✦ Use Mapbox** button adds satellite, dusk and 3D buildings if you paste
  your own free public token from <https://account.mapbox.com/access-tokens/>.
  A token is tied to the account that made it, so use your own, not another
  site’s.

`maps/KKTU_approvals_map_2026.html` is the earlier, plainer version of the same
map. `maps/KKTU_map_glass_preview.png` is a still of the glass version.

## What’s on the map

67 approvals, grouped by meeting date, filterable by category (housing,
tourism, public, energy, industry). Each has a card with the developer, permit
type, decision number and date, key figures (floors, height, floor area, plot,
capacity), the attached documents, and links to the original PDFs on
azht.gov.al. A “play” button flies through them in turn.

## How accurate the pins are

Each pin shows how its location was found:

| Precision   | Count | Basis                                         |
|-------------|-------|-----------------------------------------------|
| Exact       | 13    | Coordinates printed on the approved plan      |
| Street      | 26    | A named street, corner or landmark            |
| Town / area | 28    | Only the municipality or village is known     |

Coordinates printed on the plans are in the Albanian national grid (**KRGJSH**,
transverse Mercator, central meridian 20°E) and were converted to WGS84 for the
map.

## Data notes

- **67, not 68.** azht.gov.al files one decision under *24 April 2026, No. 29*
  that is in fact dated *20 November 2024* (the “Nova Solar” transmission line
  in Fier). It is excluded from the map, so 2026 holds 67 approvals — 28
  approved outright and 39 approved with conditions.
- **Parcel-level placement was not possible.** The national geoportal (ASIG)
  blocked the build environment’s IP address, so pins were not snapped to
  cadastral parcels. Each card shows the parcel and cadastral-zone numbers for
  manual lookup.
- Covers only decisions that had been **published** at build time.

## Rebuild

The maps are generated from the source in `src/` and the data in `data/`:

```bash
# 1. dataset + embedded document images  ->  data/app.json, data/imgs.json
python3 src/data.py
# 2. card header crops                   ->  src/images/card_headers/
python3 src/hero.py
# 3. final single-file maps              ->  maps/
python3 src/mk2.py   # glass version
python3 src/mk.py    # plain version
```

`data/app.json` holds the 67 approvals (titles, coordinates, facts, document
references) — the core of the research. `data/imgs.json` is the base64 bundle of
document images that the build embeds; it is regenerated from the webp files in
`src/images/decisions_and_plans/` (204 pages) by step 1.

Note: the build scripts use the absolute working path from the session they were
written in (the `W = …/scratchpad/` line at the top). Point it at this repo
before rerunning.

## Design

The glass version’s look was inspired by the trip-planner **neattrip.app**; all
the pin and category icons are hand-drawn SVG in `src/page2.html`.
