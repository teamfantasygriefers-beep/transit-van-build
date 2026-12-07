# Transit van build

A 2022 Ford Transit 148″ low-roof passenger van (RWD) with a full-length Colorado Camper Van pop top. It's being fitted out with 15-series 80/20 cabinets and a **Slide + flip** crosswise bed.

This repo holds:
- the interactive 3D model
- the research behind it
- reference photos of the van

## Website

`index.html` is the model as a standalone web page for GitHub Pages, built from `transit-bed.html` with the vendored three.js, the same way the Van-Loops repo is published. With Pages turned on (Settings → Pages → Deploy from a branch → `main`, `/ (root)`), it's served at https://teamfantasygriefers-beep.github.io/transit-van-build/.

After editing `transit-bed.html`, rebuild it and commit both files:

```
python3 tools/build_site.py
```

## Run the model locally

You need Python 3 and nothing else; three.js r128 is vendored in `vendor/`, so it works offline.

```
git clone https://github.com/teamfantasygriefers-beep/transit-van-build.git
cd transit-van-build
python serve.py
```

Then open **http://localhost:8000/**.

On Windows, `py serve.py` also works.

| Command | What it does |
|---|---|
| `python serve.py 8080` | Uses another port. |
| `python serve.py --lan` | Opens it to phones and tablets on the same Wi-Fi, at `http://<your-computer's-IP>:8000/`. |

`transit-bed.html` is the same file that's published as the claude.ai artifact (https://claude.ai/artifact/KmzVZS8br3muYinfBWHiJQ). The server wraps it in a page skeleton and points its two CDN script tags at the vendored copies. Edit the HTML and reload the browser; there's no build step.

## What's in the model
- **Driver side:**
  - a fold-down panel resting on a 1515 ledger
  - the 51″ tall cabinet (pantry; the ICECO BF65 fridge now defaults to a rear bay behind the slide-out)
  - the factory 2-seat bench ahead of it
- **Passenger / sliding-door side:**
  - a 48″ butcher block counter that slides out 15½″ on 3″ slides, with a flap that flips back over the gap
  - a fixed 24″ section holding the 11 gal water jug on a pull-out tray
  - an outdoor wash-up hookup on the fixed section's end, facing the sliding door
- **The Roam case camp kitchen:** it rides on the slide-out counter by day and moves to the floor by the sliding door when the bed is made.
- **Exterior:**
  - a painted exterior with a paint picker
  - an opening sliding door
  - the full-length vertical pop top
  - a see-through mode and a "Hide van" button
- **Construction detail:**
  - drawer slides on 1515 rails
  - wheel-well framing
  - Checks, Geometry and Cut list panels, which update as you change dimensions

## Folders
| Path | What |
|---|---|
| `transit-bed.html` | The model: a single page with inline CSS and JS. |
| `serve.py` | The local server. |
| `vendor/three-r128/` | three.js r128 and OrbitControls (MIT). |
| `docs/` | Research and design notes, mirrored from the claude.ai project "Van Build". |
| `docs/photos/` | The user's reference photos of the van and kitchen. |
| `T150.stl` | The user's SketchUp interior shell (mm), loaded by the model. |

### Model coordinates
- Units are inches.
- **z:** +z is toward the cab; −z is toward the rear doors.
- **x:** −x is the passenger (sliding-door) side; +x is the driver side.
- **y:** up from the load floor.

## Docs
| Doc | What |
|---|---|
| `docs/bed-platform-design.md` | The final bed design and van fit. |
| `docs/transit-interior-dimensions.md` | Ford spec figures vs the T150 shell. |
| `docs/8020-transit-build-research.md` | 80/20 in Transits, from the Ford Transit forum PDFs and Sprinter-Source. |
| `docs/8020-systems-integration.md` | Electrical bay, fridge, water, Roam case, heater and thermal breaks, done in 80/20. |
| `docs/electrical-plumbing-heat-research.md` | Forum research on electrical, plumbing and heat. |
| `docs/model-refinement-backlog.md` | What's done in the model and what's next. |
| `docs/sprinter-source-scrape-log.md` | Round-by-round Sprinter-Source reading log. |
