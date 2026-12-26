# Albania KKTU 2026 development approvals — interactive map

A full-screen, self-contained map of Albania’s **National Territorial and Water
Council (KKTU)** decisions for **2026**: the **67 approved** projects (each with
its official decision and, where one exists, its site plan) plus **354 pending
requests** still on the council’s agendas, awaiting a decision. Everything is
embedded in a single HTML file.

Source: the Territorial Development Agency, **azht.gov.al** (2026 KKTU agendas
and decisions).

**New to the KKTU?** See [docs/about-kktu.md](docs/about-kktu.md) for what the
council is, what it approves, and how it differs from AZHT.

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

Use the **Both / Approved / Pending** switch to choose what to show. Approvals
are grouped by meeting date, filterable by category (housing,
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

## Pending requests (not yet approved)

The **Pending** layer holds 354 items taken from the KKTU meeting **agendas**
that have no matching published approval. They are shown as muted, hollow pins to
set them apart from the solid 3-D approval pins.

- Source: the agenda ("Rend-Dite") PDF for each meeting; every pending card links
  to it.
- The two **October 2026** meetings (12 and 14 Oct) have agendas but no published
  decisions at all — those are cleanly "awaiting decision". Earlier-meeting items
  with no matched approval are included too, but some of those were likely
  approved (worded differently in the decision) or withdrawn, so treat the
  "pending" label for pre-October items as *no published decision found*, not a
  confirmed rejection.
- Agenda items give only a title, developer and municipality — **no coordinates
  and no site plans**. Pending pins therefore sit at **town / municipality level**
  only, and carry the official Albanian request wording rather than a hand
  translation.
- Status is **as of the data snapshot**; some October requests may have been
  decided since. Re-run the pipeline to refresh.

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
# 1. approvals dataset + embedded images ->  data/app.json, data/imgs.json
python3 src/data.py
# 2. pending requests from the agendas    ->  data/pend.json
python3 src/pend.py
# 3. card header crops                    ->  src/images/card_headers/
python3 src/hero.py
# 4. final single-file maps               ->  maps/
python3 src/mk2.py   # glass version (approvals + pending)
python3 src/mk.py    # plain version (approvals only)
```

`data/app.json` holds the 67 approvals (titles, coordinates, facts, document
references) — the core of the research. `data/pend.json` holds the 354
pending agenda requests. `data/imgs.json` is the base64 bundle of document images
that the build embeds; it is regenerated from the webp files in
`src/images/decisions_and_plans/` (204 pages) by step 1.

Note: the build scripts use the absolute working path from the session they were
written in (the `W = …/scratchpad/` line at the top). Point it at this repo
before rerunning.

## Design

The glass version’s look was inspired by the trip-planner **neattrip.app**; all
the pin and category icons are hand-drawn SVG in `src/page2.html`.
