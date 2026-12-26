<p align="center"><img src="frontend/logo.svg" width="72" alt="AEROS logo"></p>

# AEROS — Airline Operations Control Centre

**Operational Intelligence. Total Situational Awareness.**

A working local-first prototype of an airline operations and disruption recovery simulator. AEROS Airways, aircraft, schedules, passenger counts, and positions are fictional. Weather retrieval is separate from simulated state. **Not certified aviation software. Not for real dispatch, flight planning, runway selection, or maintenance release.**

## Quick start (Windows)

Install Python 3.13 from https://www.python.org/downloads/ if needed. Extract the archive, open the `aeros` folder, and double-click `START-AEROS.bat`. When Uvicorn starts, open **http://127.0.0.1:8000** in your browser. The first setup requires internet access to install dependencies. Keep the terminal open; Ctrl+C stops the server.

Manual PowerShell commands:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Linux/macOS (Python 3.13):

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Docker alternative: `docker compose up --build`. API documentation: http://127.0.0.1:8000/docs. State persists in SQLite in `data/` or the Docker volume. No keys are needed.

## Demonstrate the flagship scenario

1. Open Command Centre (08:00 simulated IST, default seed 42).
2. Click **SIMULATE AIRCRAFT GROUNDING**, confirm, then inspect Aircraft Rotations.
3. Open Recovery Optimizer, choose a strategy, and run recovery while paused.
4. Compare projected baseline, disrupted, and recovered metrics; inspect changed sectors.
5. Apply the independently validated plan, then inspect the Audit Log and Fleet Management.
6. Reset to reproduce the scenario. To change the outcome, also ground the compatible reserve `AER-320-014` before running recovery, or change grounding duration or maximum delay.

Measured default scenario using SciPy HiGHS MILP (not a hardcoded result):

| Metric | Baseline | Disrupted | Recovery |
|---|---:|---:|---:|
| Scheduled sectors | 108 | 108 | 108 |
| Projected delayed sectors | 0 | 4 | 0 |
| Projected delay minutes | 0 | 1,290 | 0 |
| Passenger-weighted delay minutes | 0 | 174,975 | 0 |
| Cancelled sectors | 0 | 0 | 0 |
| Aircraft reassignments | 0 | 0 | 4 |
| Modeled total cost | ₹62,376,666 | ₹63,776,466 | ₹62,376,666 |

The selected plan uses the reserve A320neo's feasible rotation. Aircraft swap penalties enter the solver objective, not the financial estimate. Solver status OPTIMAL applies only to the enumerated restricted candidate set, not to all possible airline recovery schedules.

## Architecture

```mermaid
flowchart LR
  UI[Browser: ES modules / SVG / CSS] -->|REST + polling| API[FastAPI]
  API --> DB[(SQLite session snapshots)]
  API --> SIM[Deterministic rotation model]
  SIM --> PROP[Delay propagation]
  API -->|bounded worker pool| SOLVER[Rotation enumeration + CP-SAT or MILP]
  SOLVER --> VALID[Independent schedule validator]
  VALID --> API
  API --> WEATHER[Shared TTL cache]
  WEATHER --> AWC[NOAA Aviation Weather Center]
```

Implemented stack: Python, FastAPI, Pydantic, SQLite, SciPy HiGHS MILP, browser JavaScript and CSS. The frontend is served by the backend; no npm build is required. Optional OR-Tools support uses the same binary set-partition model. `pip install -r requirements-ortools.txt` enables it; that path was not executed in the build environment. By default the verified SciPy solver is used. Both are genuine mathematical optimizers; no LLM or canned recovery response is involved.

### Recovery formulation

For each affected aircraft and reserve, enumerate feasible subsets of movable flight legs in chronological scheduled order. Every path starts at the aircraft's last fixed destination (or initial hub), observes type, capacity, availability, closures, max delay, and turnaround. Each candidate assigns earliest feasible times. Select exactly one path per participating aircraft and exactly one path or cancellation per movable flight. Minimize weighted delay, cancellation, assignment change and optional operating cost. Unaffected rotations stay fixed. A separate validator walks every aircraft's chronological assignment and verifies location, turnaround, type, capacity, immutable departed flights, and modeled availability. Plan application rejects stale revisions.

```mermaid
flowchart TD
  A[Grounding or closure] --> B[Recalculate earliest feasible departures]
  B --> C[Identify future impacted rotations]
  C --> D[Enumerate feasible candidate paths]
  D --> E[Binary optimization]
  E --> F[Independent validation]
  F --> G[Review proposal]
  G --> H[Check state revision and apply]
```

## Features

- 28 aircraft and 108 baseline legs; seeded coherent rotations and one Mumbai reserve.
- 17 working navigation views, including network, fleet, flight board, timeline, recovery, analytics, and cost comparison.
- Authoritative server-side simulated minute clock, play/pause, speeds, next flight event and advancement. Time is minute offsets from operational midnight IST; dates are not modeled as calendar timestamps.
- Browser route map using simplified Natural Earth geography and great-circle aircraft interpolation; zoom and flight/airport inspectors.
- Grounding and airport-closure controls, deterministic delay propagation, bounded worker jobs, apply/reject and persistent audit actions.
- Five simplified deterministic presets; JSON snapshot export and CSV flight/audit exports.
- Weather retrieval: official batch METAR/TAF JSON request, shared cache, raw data, partial METAR decoding; provider errors are visible and never replaced by fake observations.
- Manual true-bearing wind component calculator; no ATC or active-runway claim.

## Data sources

- NOAA AWC: https://aviationweather.gov/data/api/ — default `/api/site` route family from current documentation. Configure `AWC_ROUTE=/api/data` if needed. Actual external request verification was blocked by the build environment's DNS/network restriction. The application exposes provider errors; do not assume live weather works until verified on your machine.
- Natural Earth: https://www.naturalearthdata.com/ — public-domain low-resolution country outlines from a bundled Natural Earth dataset. Schematic, not navigation-quality or a political boundary authority.
- Airport codes and approximate coordinates: manually curated starter records, not a downloaded/validated OurAirports dataset. OurAirports (https://ourairports.com/data/) is the intended source for production reference import.
- Fleet performance, cost inputs, passenger counts: illustrative simulation assumptions, not certified manufacturer/airline figures.

## Tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
node --input-type=module --check < frontend/app.js
```

20 backend/API tests passed in the Phase 1 audit environment. Tests cover baseline feasibility, recovery, no-reserve sensitivity, turnaround and location conflicts, frozen flight preservation, slack absorption, closures, METAR fields, wind calculations, session isolation stale plan rejection, all five presets, static asset delivery, invalid inputs, and weather-provider failure/no-data handling. For the browser test, start the server in a separate terminal, install Chromium with `python -m playwright install chromium`, then run `python tests/browser_smoke.py`. The browser test was authored but blocked in this environment by Chromium navigation policy; no screenshots or browser-pass claims are supplied. The JavaScript syntax check and clean-database initialization passed. Backend HTTP health endpoint was verified locally. CI configuration is included but hasn't run on GitHub.

## Configuration

`AEROS_DB` overrides the SQLite file path (parent directory is created automatically), `AWC_ROUTE` chooses a documented endpoint family, and `COOKIE_SECURE=1` enables secure cookies under HTTPS. Scenario settings include max recovery delay and illustrative fuel price. Single server process only: use one Uvicorn worker. No production secrets are committed.

## Scope and limitations (read before public deployment)

This is the first vertical slice, **not the full 45-section specification** in `docs/specification.md`. The specification is retained as a roadmap. The implementation intentionally uses a same-origin static web client instead of Next.js/React/MapLibre and a SQLite JSON state store instead of normalized PostgreSQL/SQLAlchemy/Alembic. It is intended for local evaluation, not public multi-tenant operation. Public deployment needs rate limits, lifecycle/retention controls, durable optimization jobs, more robust concurrency handling, production DB and security review. No public deployment has been verified.

Other significant gaps: no authenticated accounts, full calendar-based event sourcing, runway geometry import/ranking, complete ICAO METAR/TAF parser, real weather-driven delay automation, complete maintenance lifecycle, configurable fleet size, scenario import or multi-scenario library, manual flight reassignment UI, full audit event history or notification system, repositioning, aircraft swaps outside affected rotations/reserve, future locked assignments on recovery aircraft, or arbitrary flight order search. Jobs are bounded to 14 movable legs and 45,000 paths; unsupported inputs fail explicitly. Closures do not divert already airborne flights. Timeline is a single-day view. Reports are limited to CSV and snapshots. No certified aircraft performance, crew legality, real flight tracking or airport capacity model.

The default SciPy MILP code was verified; optional OR-Tools code and external weather requests were not. The complete frontend has not been visually verified. Do not present this prototype as production-ready or fully spec-compliant.

## License and attribution

Original project code: MIT (see LICENSE). Natural Earth geography is public domain. Third-party package licenses remain applicable. Original AEROS branding is fictional and not affiliated with any real airline.

### Phase 1 audit

Clean database creation, core recovery, state isolation, stale-plan rejection, five scenario presets, malformed input handling and mocked weather failure/empty responses were checked locally. The browser HTTP smoke test remains blocked by the sandbox's navigation policy, and real weather retrieval remains unverified. The optional OR-Tools path is not tested. Do not treat this local-only prototype as public-deployment-ready.
