# AEROS — Airline Operations Control Centre

## 1. Project overview

Build a complete, production-quality, full-stack web application called **AEROS — Airline Operations Control Centre (AOCC)**.

AEROS is an advanced airline operations management and disruption recovery simulation platform inspired by the professional software used inside commercial airline Integrated Operations Control Centres (IOCCs).

The application must allow users to monitor an airline's operational network, manage aircraft rotations, visualize scheduled flights, analyze real-world aviation weather, estimate runway preferences, identify operational disruptions, calculate operating costs, and automatically optimize aircraft assignments and flight schedules during disruptions.

This must be a functional engineering application, not a static UI demonstration.

Its primary purpose is to demonstrate advanced software engineering, operations research, aviation domain knowledge, backend architecture, API integration, and interactive data visualization in a single cohesive platform.

**Application name:** AEROS

**Full name:** AEROS — Airline Operations Control Centre

**Tagline:** Operational Intelligence. Total Situational Awareness.

**Secondary tagline:** Monitor. Anticipate. Optimize.

**Target users within the simulation:**
- Airline operations controllers
- Flight dispatchers
- Fleet planning teams
- Network operations managers
- Maintenance coordinators
- Aviation enthusiasts
- Operations research students

The initial implementation should focus on the Indian aviation network, with Mumbai as the primary operational hub.

AEROS must use real airport geography and real aviation weather whenever available, combined with a clearly labeled fictional airline fleet and simulated operational schedules.

The application is an educational and portfolio-grade simulation, not certified aviation dispatch software. It must never represent estimated runway preferences as confirmed ATC instructions or simulated aircraft positions as real flight tracking.

---

# 2. Core engineering principles

Follow these principles throughout development:

- Build real functionality before decorative features.
- Do not create static charts pretending to represent dynamic data.
- Do not hardcode optimization results.
- Do not fabricate live weather reports.
- Do not use random numbers to generate operational metrics on every refresh.
- Every dashboard metric must be derived from the underlying operational state.
- Every interactive control must perform its advertised function.
- Every navigation item must lead to a functional page.
- Every disruption must produce mathematically and operationally consistent consequences.
- Clearly differentiate live observations, reference data, simulated data, calculated estimates, and historical replay.
- Maintain consistency across all pages.
- Use deterministic simulation seeds so scenarios can be reproduced.
- Prioritize explainability in automated decisions.
- Never silently replace unavailable live data with simulated data.
- Avoid unnecessary paid services.
- Do not require an LLM or paid AI API for optimization.
- Do not describe a heuristic as artificial intelligence or machine learning unless it genuinely uses such methods.

The completed application must be suitable for presentation to software engineering recruiters and technical interviewers.

---

# 3. Technology stack

Use a modern, maintainable, strongly typed architecture.

## Frontend

- React
- Next.js with App Router
- TypeScript with strict mode
- Tailwind CSS
- shadcn/ui components where appropriate
- TanStack Query for server state and caching
- TanStack Table for advanced operational tables
- Zustand for global client-side simulation state
- Recharts or Apache ECharts for analytics
- MapLibre GL JS for maps
- Lucide icons
- date-fns for date and time utilities

Use supported, mutually compatible stable versions and commit the dependency lockfile.

## Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic for database migrations
- HTTPX for external API requests
- Google OR-Tools CP-SAT for mathematical optimization
- NumPy where necessary
- PostgreSQL as the primary production database
- Optional SQLite support for lightweight local development

## Infrastructure

- Docker
- Docker Compose
- GitHub Actions
- Vercel-compatible frontend deployment
- Railway-compatible Python backend deployment
- Environment-variable-based configuration
- Structured application logging
- REST API documentation using OpenAPI and Swagger

Keep infrastructure requirements minimal. Redis may be added for distributed caching or job execution if justified, but must not be mandatory for a simple local installation.

## Testing

- Pytest for backend testing
- Vitest for frontend unit tests
- Playwright for end-to-end testing
- Ruff for Python linting and formatting
- ESLint and Prettier for frontend quality

---

# 4. Application architecture

Use a monorepo with a clean separation of responsibilities.

Suggested directory structure:

    aeros/
    ├── frontend/
    │   ├── app/
    │   │   ├── dashboard/
    │   │   ├── network/
    │   │   ├── flights/
    │   │   ├── fleet/
    │   │   ├── rotations/
    │   │   ├── airports/
    │   │   ├── weather/
    │   │   ├── runways/
    │   │   ├── disruptions/
    │   │   ├── optimizer/
    │   │   ├── maintenance/
    │   │   ├── analytics/
    │   │   ├── scenarios/
    │   │   └── settings/
    │   ├── components/
    │   ├── hooks/
    │   ├── services/
    │   ├── stores/
    │   ├── types/
    │   └── tests/
    ├── backend/
    │   ├── app/
    │   │   ├── api/
    │   │   ├── models/
    │   │   ├── schemas/
    │   │   ├── services/
    │   │   ├── simulation/
    │   │   ├── optimization/
    │   │   ├── weather/
    │   │   ├── costing/
    │   │   └── database/
    │   ├── migrations/
    │   ├── tests/
    │   └── scripts/
    ├── data/
    │   ├── airports/
    │   ├── aircraft/
    │   └── scenarios/
    ├── docs/
    ├── docker-compose.yml
    ├── .env.example
    ├── README.md
    └── LICENSE

Separate business logic from HTTP handlers and visual components.

Implement distinct backend services for:

- Airport metadata
- Weather retrieval and caching
- METAR decoding
- TAF interpretation
- Flight scheduling
- Aircraft rotation management
- Simulation clock
- Disruption management
- Delay propagation
- Aircraft recovery optimization
- Runway preference estimation
- Cost estimation
- Analytics
- Scenario management
- Audit logging

All calculations must be independently testable.

---

# 5. Visual identity and design direction

The interface must look like professional mission-critical aviation operations software.

Take visual inspiration from:

- Commercial airline operations control systems
- FlightRadar24
- Lufthansa Systems Lido-style aviation interfaces
- Modern flight dispatch terminals
- Bloomberg Terminal
- Formula 1 engineering telemetry software
- Professional aviation weather visualization tools

Do not directly copy proprietary layouts, branding, logos, or copyrighted design assets.

## Design philosophy

The UI should feel precise, technical, premium, restrained, and information-dense.

It should resemble a tool that an airline operations controller would use on multiple monitors during a busy operational day.

Avoid:
- Generic SaaS dashboard aesthetics
- Excessively rounded cards
- Large marketing hero sections
- Decorative gradient backgrounds
- Random glowing effects
- Excessive glassmorphism
- Oversized headings
- Unnecessary animations
- Cartoon illustrations
- Excessive empty space
- Fake futuristic HUD elements

## Color palette

Use a dark navy and graphite design system.

- Primary background: #080D16
- Secondary background: #0D1420
- Panel background: #111B2A
- Elevated surface: #172235
- Borders: #253348
- Primary text: #E8EDF5
- Secondary text: #94A3B8
- Muted text: #64748B
- Primary accent: #38BDF8
- Secondary accent: #2563EB
- Success: #22C55E
- Warning: #F59E0B
- Critical: #EF4444
- Maintenance: #A78BFA

Use colors semantically and consistently.

## Typography

- Primary interface: Inter
- Numerical information: JetBrains Mono
- Flight numbers, timestamps, METAR reports, ICAO codes, coordinates, and aircraft identifiers should use monospaced typography.
- Use tabular numerals for operational metrics.
- Maintain compact typography suitable for dense data tables.

## Branding

Create an original minimal AEROS wordmark and SVG symbol.

The logo should evoke aircraft navigation, directional movement, and aviation precision.

Use the wordmark in the sidebar, loading screens, and exported reports.

## Layout

Desktop-first design, optimized for:

- 1920 × 1080
- 2560 × 1440
- 1440 × 900
- 1366 × 768

Mobile must remain usable through collapsible navigation, stacked panels, horizontal table scrolling, and simplified map controls.

Use:

- Collapsible left navigation sidebar
- Persistent top operations status bar
- Central workspace
- Optional contextual right-side inspector
- Compact bottom system status bar
- Resizable panels on appropriate pages
- Sticky table headers
- Consistent panel spacing
- Accessible tooltips

---

# 6. Persistent operations status bar

Display the following across the application:

- AEROS branding
- Current operational date
- Real UTC time
- Real IST time
- Independent simulation time
- Simulation playback status
- Selected operational scenario
- Weather service connection status
- Last weather synchronization time
- Number of active disruptions
- Notification center
- Global search
- Settings

Clearly distinguish the real-world clock from the simulation clock.

Provide a simulation control panel with:

- Play
- Pause
- Reset
- 1× speed
- 5× speed
- 10× speed
- 30× speed
- 60× speed
- Advance by 15 minutes
- Jump to next operational event

The simulation must continue consistently while navigating between pages.

Do not create a new simulation clock for each page.

---

# 7. Navigation structure

Create the following sidebar groups.

## OPERATIONS

- Command Centre
- Network Map
- Flight Management
- Fleet Management
- Aircraft Rotations

## AVIATION INTELLIGENCE

- Airport Directory
- Weather Intelligence
- Runway Analysis

## DISRUPTION MANAGEMENT

- Disruption Centre
- Recovery Optimizer
- Maintenance Control
- Scenario Simulator

## PERFORMANCE

- Operations Analytics
- Cost Intelligence
- Operational Reports
- Audit Log

## SYSTEM

- Data Sources
- Settings
- Documentation

Provide keyboard navigation, active page highlighting, and tooltips when the sidebar is collapsed.

---

# 8. Command Centre dashboard

The main dashboard is the operational headquarters of AEROS.

It must immediately communicate the current health of the simulated airline network.

## KPI summary row

Display:

- Total scheduled flights
- Flights airborne
- On-time performance
- Delayed flights
- Cancelled flights
- Operational aircraft
- Aircraft unavailable
- Estimated disruption cost

All values must be calculated from the current simulation state.

Each KPI should include contextual information where applicable, such as:

- Change since previous simulation interval
- Comparison with baseline schedule
- Operational status indicator
- Click-through to relevant filtered records

## Central network map

Show an interactive map centered on India.

Display:

- Airport locations
- Hub airports
- Active simulated aircraft
- Scheduled routes
- Delayed routes
- Cancelled routes when enabled
- Airports with adverse weather
- Airports affected by disruptions

Clicking an airport opens its contextual airport inspector.

Clicking an aircraft opens its aircraft and flight inspector.

## Active disruptions panel

Display:

- Aircraft groundings
- Airport closures
- Weather-related simulated delays
- Maintenance overruns
- Aircraft assignment conflicts
- Schedule recovery requirements

Each disruption must show:

- Severity
- Timestamp
- Location
- Affected flights
- Estimated passenger impact
- Estimated financial impact
- Recovery status

## Flight movement board

Create a compact flight operations table with:

- Flight number
- Aircraft type
- Assigned aircraft
- Origin
- Destination
- Scheduled departure
- Estimated departure
- Scheduled arrival
- Estimated arrival
- Delay
- Status

Allow sorting, filtering, searching, pagination, and flight inspection.

## Operational performance chart

Display time-series data for:

- Departures
- Arrivals
- Delayed flights
- Cancelled flights
- Aircraft utilization

Chart values must come from simulation events, not static arrays.

---

# 9. Fictional airline and initial operational network

Create a fictional commercial airline called **AEROS Airways**.

Do not impersonate or imply affiliation with any real airline.

Use internal fictional identifiers for aircraft and flights to avoid presenting simulated records as genuine operations.

## Primary hub

Mumbai:
- IATA: BOM
- ICAO: VABB

## Secondary hubs

Delhi:
- DEL / VIDP

Bengaluru:
- BLR / VOBL

## Additional destinations

- Ahmedabad — AMD / VAAH
- Rajkot — HSR / VAHS
- Hyderabad — HYD / VOHS
- Chennai — MAA / VOMM
- Kolkata — CCU / VECC
- Goa — GOI / VOGO
- Kochi — COK / VOCI
- Pune — PNQ / VAPO
- Jaipur — JAI / VIJP
- Lucknow — LKO / VILK
- Nagpur — NAG / VANP
- Chandigarh — IXC / VICG
- Thiruvananthapuram — TRV / VOTV

Validate all airport codes against the imported airport dataset before using them.

The architecture should support additional international destinations in the future.

## Initial fleet

Create a configurable simulated fleet of 28 aircraft:

- 14 Airbus A320neo
- 6 Airbus A321neo
- 4 Boeing 737 MAX 8
- 2 Boeing 787-9
- 2 Airbus A350-900

Use fictional fleet identifiers such as:

- AER-320-001
- AER-321-001
- AER-737-001
- AER-789-001
- AER-359-001

Each aircraft must have:

- Unique identifier
- Aircraft type
- Aircraft family
- Seat capacity
- Current airport or active flight
- Operational status
- Availability time
- Assigned flight rotation
- Maintenance availability windows
- Accumulated simulated flight hours
- Accumulated simulated flight cycles
- Minimum turnaround time
- Configurable fuel consumption assumptions
- Configurable operating cost assumptions
- Route compatibility flags

All aircraft performance assumptions must be labeled as illustrative, not certified manufacturer performance figures.

Keep widebody aircraft assigned primarily to appropriate high-demand simulated routes. Avoid automatically treating different aircraft families as interchangeable.

## Schedule generation

Generate approximately 100–140 scheduled daily flight legs.

The schedule must be:

- Deterministic
- Operationally coherent
- Geographically plausible
- Free from baseline aircraft assignment conflicts
- Built from valid aircraft rotations
- Compatible with configured turnaround times
- Compatible with simulated aircraft availability windows

Reserve at least one available narrowbody aircraft at Mumbai for the flagship disruption scenario.

Aircraft must not magically appear at another airport.

Every aircraft's next flight must originate from its previous destination unless a valid repositioning flight exists.

---

# 10. Interactive network map

Use MapLibre GL JS.

Configure a properly licensed basemap and include all required attribution.

Do not assume the mapping library itself provides unlimited free map tiles.

Provide a fallback map using legally sourced local geographic data if the configured tile provider is unavailable.

## Map functionality

- Zoom and pan
- Reset camera
- Airport search
- Route selection
- Aircraft selection
- Airport clustering where appropriate
- Fullscreen mode
- Hub highlighting
- Map layer toggles
- Filter by aircraft type
- Filter by flight status
- Filter by airport
- Filter by route
- Filter by disruption severity

## Map layers

- Airport markers
- Scheduled routes
- Active simulated flights
- Delayed flights
- Airport weather categories
- Airport closure indicators
- Repositioning flights
- Selected aircraft rotation

## Route rendering

Use geographic interpolation or great-circle paths rather than visually incorrect straight screen-space lines.

Render routes as network visualization paths, not real navigation flight plans.

## Aircraft visualization

Use original top-down aircraft SVG icons.

Aircraft heading should be derived from the simulated direction of travel.

Animate aircraft positions according to:

- Origin coordinates
- Destination coordinates
- Estimated departure time
- Estimated arrival time
- Current simulation time

Interpolated aircraft positions must be visibly labeled as simulated.

Do not claim that interpolated altitude, speed, heading, or location comes from ADS-B telemetry.

Display estimates only when supported by the simulation model.

## Aircraft inspector

When an aircraft is selected, display:

- Aircraft identifier
- Aircraft type
- Assigned flight
- Departure airport
- Arrival airport
- Flight status
- Scheduled departure
- Estimated arrival
- Estimated flight progress
- Distance remaining along the simulated route
- Next assigned flight
- Current rotation
- Active disruptions

Include a button to open its full fleet record.

---

# 11. Flight management system

Build a complete flight management workspace.

Support:

- Search by flight number
- Filter by airport
- Filter by aircraft
- Filter by aircraft type
- Filter by status
- Filter by scheduled departure range
- Filter by delay duration
- Filter by operational date
- Sort all meaningful columns
- Export filtered results as CSV

## Flight statuses

- Scheduled
- Boarding
- Ready
- Departed
- Airborne
- Arrived
- Delayed
- Cancelled
- Awaiting aircraft
- Awaiting recovery
- Repositioning

Use a consistent state machine.

Prevent impossible state transitions.

A cancelled flight cannot spontaneously become airborne. An aircraft cannot begin boarding passengers at an airport where it is not physically available within the simulation.

## Flight detail page

Display:

- Flight identification
- Origin and destination
- Route map
- Aircraft assignment
- Passenger count
- Seat capacity
- Estimated load factor
- Scheduled departure and arrival
- Estimated departure and arrival
- Simulated actual departure and arrival
- Block time
- Turnaround requirement
- Weather at origin
- Weather at destination
- Delay reason
- Related disruptions
- Estimated operational cost
- Downstream rotation impact
- Complete operational event history

Provide controls to:

- Assign a compatible aircraft
- Adjust simulated departure time
- Create a delay event
- Cancel a flight
- Lock an assignment
- Inspect downstream impact

Manual changes must undergo validation and create audit records.

---

# 12. Fleet management system

Create an aircraft inventory interface.

## Fleet overview

Display:

- Total fleet size
- Aircraft in service
- Aircraft airborne
- Aircraft on ground
- Available reserve aircraft
- Aircraft under maintenance
- Aircraft unavailable
- Average utilization

## Aircraft table

Include:

- Aircraft identifier
- Type
- Current location
- Current flight
- Next flight
- Availability time
- Status
- Maintenance due information
- Daily utilization
- Active disruption count

## Aircraft detail page

Include:

- Aircraft profile
- Operational status
- Current location
- Assigned rotation
- Upcoming flights
- Previous completed flights
- Simulated maintenance history
- Utilization chart
- Cost assumptions
- Disruption history

Provide controls to:

- Ground aircraft
- Schedule maintenance
- Change simulated availability
- Designate as reserve
- Inspect assignment conflicts

Grounding an aircraft must trigger the disruption and delay propagation services.

---

# 13. Aircraft rotation timeline

This is one of the most important interfaces in the application.

Build a highly interactive Gantt-style aircraft scheduling timeline.

## Timeline structure

- Each horizontal row represents an individual aircraft.
- The horizontal axis represents operational time.
- Flight legs are represented as labeled blocks.
- Ground time and turnaround intervals are visible.
- Maintenance windows are visibly distinguished.
- The current simulation time appears as a moving vertical line.

Each flight block should display:

- Flight identifier
- Origin
- Destination
- Start time
- End time
- Delay status

## Color coding

- Blue: Scheduled
- Green: Completed
- Cyan: Airborne
- Amber: Delayed
- Red: Cancelled or critical conflict
- Purple: Maintenance
- Gray: Idle or reserve
- Dashed outline: Proposed recovery assignment

## Timeline interactions

- Horizontal zoom
- Horizontal scrolling
- Date selection
- Jump to current simulation time
- Filter aircraft type
- Filter aircraft status
- Expand or collapse aircraft families
- Select a flight block
- Inspect aircraft rotations
- Drag-and-drop reassignment where technically feasible

Dragging a flight must create a proposed change rather than immediately bypassing validation.

Reject invalid changes and explain why.

Show the reason for every conflict.

Examples:

- Aircraft is at the wrong airport.
- Minimum turnaround is not satisfied.
- Aircraft has an overlapping flight.
- Aircraft is unavailable due to maintenance.
- Seat capacity is insufficient.
- Aircraft type is incompatible with the route.
- Flight assignment is locked.

## Comparison mode

Provide side-by-side or overlay visualization of:

- Original baseline schedule
- Disrupted schedule without recovery
- Proposed optimized schedule

Allow users to identify exactly which aircraft assignments and departure times changed.

---

# 14. Real aviation weather integration

Integrate the official Aviation Weather Center data API.

Documentation:

https://aviationweather.gov/data/api/

The API provider's current OpenAPI specification must be verified during implementation.

Use its documented METAR and TAF endpoints rather than relying on outdated third-party examples.

The current documentation provides examples under the `/api/site` route family. Keep endpoint configuration adaptable to provider changes.

## Integration requirements

- Fetch weather from the backend, not directly from the browser.
- Use a descriptive User-Agent.
- Batch multiple airport requests.
- Respect provider rate limits.
- Cache METAR and TAF responses.
- Avoid unnecessary repeated requests.
- Set connection and response timeouts.
- Implement exponential backoff for temporary failures.
- Handle HTTP 204 as a legitimate absence of data.
- Handle HTTP 403, 429, and server errors appropriately.
- Do not attempt to bypass provider restrictions.
- Store the original observation timestamp.
- Store the retrieval timestamp separately.
- Record the source of every observation.
- Deduplicate repeated observations.

Use a configurable refresh interval, with a reasonable default of five minutes for METAR and a less frequent refresh for TAF.

A user-triggered refresh must respect the shared server cache and provider rate limits.

## Data status

Each report should indicate:

- Current observation
- Cached observation
- Stale observation
- Unavailable
- Scenario fixture

Never describe cached or synthetic weather as a new live observation.

---

# 15. METAR decoding engine

Build a detailed METAR analysis interface.

Example synthetic test METAR:

    METAR VABB 270100Z 27012G20KT 4000 HZ SCT020 BKN080 27/23 Q1008 NOSIG

Use synthetic reports for automated tests and deterministic demonstrations.

Decode and display:

- ICAO identifier
- Observation time
- Wind direction
- Wind speed
- Wind gusts
- Variable wind direction
- Visibility
- Prevailing weather phenomena
- Cloud coverage
- Cloud base heights
- Temperature
- Dew point
- Altimeter pressure
- Remarks
- Automated or corrected report markers
- Flight category where available

Support common report elements:

- METAR
- SPECI
- AUTO
- COR
- CAVOK
- VRB
- Calm wind
- Wind direction variability
- Gusts
- Multiple cloud layers
- Missing values
- Rain
- Thunderstorms
- Fog
- Mist
- Haze
- Smoke
- Reduced visibility
- QNH in hectopascals
- Altimeter settings in inches of mercury

Preserve the original raw METAR.

Where structured provider values are available, use them as a primary data source and reconcile them with parsed raw fields.

Show a human-readable interpretation beside the raw message.

## Flight category visualization

Display conventional weather categories:

- VFR
- MVFR
- IFR
- LIFR
- Unknown

Use category definitions consistently and document the applicable thresholds.

Do not treat these categories as airline-specific dispatch legality or approach minima.

## Visual weather panels

Include:

- Wind compass
- Wind gust indicator
- Visibility gauge
- Cloud layer diagram
- Temperature and dew point comparison
- Pressure trend where historical observations exist
- Observation freshness indicator
- Weather history chart

Missing values must remain unknown rather than being converted to zero.

---

# 16. TAF forecast intelligence

Retrieve and display actual available Terminal Aerodrome Forecasts.

Support:

- Forecast issue time
- Forecast validity period
- Prevailing forecast conditions
- FM groups
- TEMPO groups
- BECMG groups
- Probability groups where present

Create a forecast timeline.

Show anticipated changes in:

- Wind
- Visibility
- Weather phenomena
- Cloud conditions
- Flight category estimates

Differentiate prevailing conditions from temporary or probabilistic conditions.

Do not flatten a temporary forecast into a guaranteed event.

For simulated weather impact:

- Clearly label forecast-driven risk estimates.
- Allow configurable simulation rules.
- Do not automatically treat every IFR report as an airport closure.
- Do not present a weather delay estimate as a real airline operational decision.

---

# 17. Airport directory and airport intelligence

Use OurAirports data as the initial airport and runway reference source.

Documentation and downloads:

https://ourairports.com/data/

Import relevant fields from:

- airports.csv
- runways.csv

Store the source dataset version or retrieval date.

Validate records during import.

## Airport information page

Display:

- Airport name
- IATA code
- ICAO code
- City
- Country
- Latitude
- Longitude
- Elevation
- Timezone
- Available runway reference information
- Current METAR
- Current TAF where available
- Simulated departures
- Simulated arrivals
- Assigned aircraft on ground
- Active disruptions
- Estimated airport operational load

## Airport layout visualization

Generate a schematic runway diagram using available runway endpoint coordinates and headings.

Display:

- Runway identifiers
- Runway orientation
- Runway length
- Runway surface
- Wind direction arrow
- Estimated wind components

Do not invent taxiway layouts, terminal stands, instrument approach charts, or airport restrictions.

If geometry is incomplete, clearly mark the diagram as schematic.

Open reference data must not be presented as an authoritative aeronautical chart.

---

# 18. Runway preference estimation engine

Create a dedicated runway wind analysis page.

Its purpose is to estimate which runway directions are more favorable based on available wind observations and reference runway headings.

It must not claim to know which runway is actually in use.

## Inputs

- Airport ICAO code
- Runway-end identifiers
- True runway headings
- METAR wind direction
- Sustained wind speed
- Gust speed
- Runway availability in the simulation
- User-configured illustrative preference thresholds

Use compatible angular reference systems.

METAR wind directions are referenced to true north. Compare these with true runway bearings where available.

Do not derive an exact runway bearing simply by multiplying the runway identifier by ten.

## Calculations

Calculate angular difference:

    delta = wind_direction_true - runway_heading_true

Calculate headwind component:

    headwind = wind_speed × cos(delta)

Calculate signed crosswind component:

    crosswind = wind_speed × sin(delta)

Convert angles to radians before applying trigonometric functions.

A negative headwind component represents a tailwind.

Show:

- Headwind magnitude
- Tailwind magnitude
- Crosswind magnitude
- Crosswind direction
- Gust-based components where available

Handle:

- Calm wind
- Variable wind direction
- Missing wind data
- Gusts
- Reciprocal runway directions
- Closed runways
- Multiple runway configurations

## Runway ranking

Rank available runway ends using a transparent wind preference model.

Favor:

- Lower modeled tailwind
- Lower modeled crosswind
- Greater modeled headwind

All ranking weights must be configurable.

Do not provide fabricated confidence percentages.

Instead, use qualitative information sufficiency indicators based on observation freshness, wind variability, and runway data completeness.

The final output must read:

**Wind-based runway preference estimate**

Not:

**Active runway confirmed**

Display limitations prominently:

- ATC determines actual runway usage.
- Noise restrictions may affect configuration.
- Traffic flow can override wind preference.
- Runway closures and NOTAMs may not be available.
- Aircraft-specific performance limitations are not certified by this application.
- Airport-specific procedures are not fully modeled.

Include a clear explanation of how the ranking was calculated.

---

# 19. Disruption management centre

Build a complete irregular operations management system, commonly referred to as IROPS.

## Supported disruption types

- Aircraft becomes unavailable
- Unexpected maintenance requirement
- Maintenance overrun
- Simulated airport closure
- Simulated runway capacity reduction
- Severe weather delay
- Extended turnaround
- Late inbound aircraft
- Aircraft assignment conflict
- Reduced seat capacity
- Manual flight cancellation

Each disruption must include:

- Unique identifier
- Event type
- Start time
- Expected end time
- Creation time
- Affected airport
- Affected aircraft
- Severity
- Reason
- Associated flights
- Operational impact
- Financial impact estimate
- Recovery status

## Disruption lifecycle

- Detected
- Under assessment
- Recovery required
- Recovery proposed
- Recovery approved
- Recovery in progress
- Resolved
- Closed

When a disruption is created:

1. Validate its inputs.
2. Modify the relevant simulation constraints.
3. Identify immediately affected flights.
4. Identify downstream aircraft rotation impacts.
5. Calculate expected delay propagation.
6. Recalculate dashboard metrics.
7. Estimate operational cost impact.
8. Generate operational alerts.
9. Allow the user to request an optimized recovery plan.

All related views must update consistently.

---

# 20. Delay propagation engine

Implement a genuine delay propagation algorithm.

Do not generate downstream delays randomly.

Represent aircraft rotations as ordered sequences of flight legs and ground intervals.

For each subsequent flight, calculate its earliest feasible departure based on:

- Scheduled departure
- Previous flight's estimated arrival
- Required turnaround time
- Aircraft availability time
- Relevant simulated airport restrictions
- Explicit flight-level constraints

Example:

    earliest_departure = max(
        scheduled_departure,
        previous_arrival + minimum_turnaround,
        aircraft_available_from,
        disruption_release_time
    )

Then:

    departure_delay = max(
        0,
        earliest_departure - scheduled_departure
    )

    estimated_arrival =
        earliest_departure + modeled_block_time

The engine must allow schedule slack to absorb earlier delays.

Example scenario:

- Flight AER101 arrives 45 minutes late.
- Its aircraft requires 45 minutes of turnaround.
- The next departure has 20 minutes of available schedule slack.
- The downstream departure inherits 25 minutes of delay, assuming no other constraints.

Do not automatically propagate the entire original delay.

## Visual dependency graph

Build an interactive delay propagation graph.

Show:

- Originating disruption
- Directly affected flights
- Downstream flights
- Aircraft dependencies
- Original delay
- Inherited delay
- Recovered schedule slack
- Total affected flight legs

Selecting a node should open the corresponding flight details.

Clearly distinguish aircraft rotation delays from passenger connection delays. Passenger connection networks may be introduced as a separate extension and must not be assumed to exist.

---

# 21. Recovery optimization engine

This is the flagship technical feature of AEROS.

Implement a real constraint optimization engine using Google OR-Tools CP-SAT.

Documentation:

https://developers.google.com/optimization/cp/cp_solver

The engine must calculate feasible recovery plans when aircraft become unavailable or schedules become disrupted.

Do not implement this as a collection of predefined if-else responses.

Do not ask an LLM to invent optimized schedules.

The solver must operate on the actual simulation database state.

## Optimization inputs

- Current simulation time
- Planning horizon
- Baseline flight schedule
- Current disrupted schedule
- Available aircraft
- Aircraft current locations
- Aircraft availability windows
- Aircraft maintenance windows
- Aircraft type compatibility
- Seat capacity requirements
- Flight passenger demand
- Minimum turnaround times
- Flight duration estimates
- Airport restrictions in the simulation
- Locked assignments
- Configurable maximum departure delay
- Repositioning flight availability
- Cost assumptions
- Objective weights

## Decision variables

Define appropriate integer or Boolean decision variables for:

- Assignment of aircraft to flights
- Flight cancellation
- Revised departure time
- Revised arrival time
- Flight delay
- Aircraft assignment change
- Aircraft sequencing
- Repositioning decisions where supported

Use integer minutes relative to the planning horizon.

Represent cost coefficients as scaled integers when required by CP-SAT.

## Hard constraints

The solver must guarantee:

1. Every non-cancelled flight has exactly one assigned aircraft.
2. Cancelled flights do not consume aircraft resources.
3. Aircraft cannot operate overlapping flights.
4. Aircraft cannot depart from a location where they are not available.
5. Aircraft sequencing preserves airport continuity.
6. Minimum turnaround times are respected.
7. Aircraft maintenance and unavailability windows are respected.
8. Aircraft type compatibility is respected.
9. Seat capacity requirements are respected according to the chosen simulation policy.
10. Completed flights remain unchanged.
11. Airborne flights retain valid fixed assignments and modeled completion times.
12. Locked flights remain unchanged unless explicitly unlocked.
13. Flights do not depart before their scheduled departure.
14. Simulated airport closure windows are respected.
15. Revised departures remain inside the allowed planning limits.
16. Repositioning flights consume aircraft time and incur cost.

A simple non-overlapping interval constraint is insufficient because it does not guarantee that aircraft are geographically present at the required airports.

Implement explicit aircraft sequencing using valid predecessor-successor relationships, a time-expanded network, or an equivalent constraint formulation that guarantees spatial continuity.

## Soft constraints and objectives

Minimize a configurable weighted combination of:

- Cancelled flights
- Passenger-weighted delay minutes
- Aircraft assignment changes
- Repositioning costs
- Incremental operating costs
- Unnecessary schedule modifications

A suggested objective is:

    minimize(
        cancellation_penalty
        + passenger_delay_penalty
        + aircraft_swap_penalty
        + repositioning_cost
        + incremental_operating_cost
    )

Define every objective coefficient in a configuration file and expose relevant values through the optimizer interface.

Avoid double-counting delay or cancellation costs.

Clearly distinguish the mathematical objective score from the estimated financial cost.

## Optimization modes

Provide four selectable recovery strategies.

### Balanced recovery

Balance cancellations, delays, operating costs, and schedule changes.

### Minimize cancellations

Assign a very high priority to retaining scheduled flights.

### Minimize passenger delays

Prioritize reducing passenger-weighted delay minutes.

### Minimize operating cost

Prioritize estimated financial efficiency while satisfying all hard constraints.

Where appropriate, use staged or lexicographic optimization instead of extreme arbitrary weights.

## Solver execution

Optimization must run outside the main HTTP request event loop.

Provide:

- Optimization job ID
- Queued status
- Running status
- Completed status
- Failed status
- Cancelled status
- Solver elapsed time
- Solver time limit
- Solver status
- Objective value
- Best bound where available
- Optimality gap where meaningful
- Human-readable constraint summary

Use configurable solver limits, with a reasonable default such as 20 seconds for the initial network.

Display solver outcomes accurately:

- OPTIMAL
- FEASIBLE
- INFEASIBLE
- UNKNOWN
- MODEL_INVALID

A feasible solution must not be described as mathematically optimal unless the solver has proved optimality.

If a valid solution cannot be found, show the failure honestly.

An optional deterministic recovery heuristic may be provided as a fallback, but it must be explicitly identified as a heuristic and independently validated.

## Recovery plan validation

Before applying a recovery plan, run an independent schedule validator.

Check every hard constraint again.

Never apply an invalid solution.

Reject stale plans if the simulation state has materially changed since optimization began.

Use scenario versioning or a state revision number.

---

# 22. Flagship Mumbai aircraft grounding scenario

Create a built-in demonstration scenario named:

**Mumbai Hub — Unexpected Aircraft Grounding**

This should be the primary demonstration available immediately after launching the application.

## Initial state

The fictional airline is operating a normal daily schedule.

An Airbus A320neo identified as AER-320-004 is at Mumbai and has multiple assigned flight legs remaining in its rotation.

Other aircraft are operating their scheduled rotations.

At least one compatible reserve aircraft is available at Mumbai.

## Disruption

At a predefined simulation time, AER-320-004 becomes unavailable for six hours due to a simulated technical issue.

The user can trigger the disruption manually through a prominent button:

**SIMULATE AIRCRAFT GROUNDING**

## Expected sequence

1. Aircraft status changes to unavailable.
2. Its upcoming flights are identified.
3. Immediate aircraft assignment conflicts appear.
4. The rotation timeline highlights affected flights.
5. Delay propagation is calculated.
6. Dashboard operational health changes.
7. Disruption alerts appear.
8. Estimated passenger and cost impact is calculated.
9. The user selects a recovery strategy.
10. The optimization engine computes a recovery proposal.
11. Compatible aircraft are reassigned where feasible.
12. Revised departure times are calculated.
13. Unavoidable cancellations are identified.
14. The revised schedule is independently validated.
15. The user reviews the proposed plan.
16. The user approves or rejects the plan.
17. The approved plan updates the operational simulation.
18. Before-and-after metrics are displayed.

The scenario must demonstrate that recovery results change when the user modifies available aircraft, grounding duration, maximum allowed delays, or objective priorities.

## Optimization results panel

Display three comparison columns:

- Original baseline
- Disrupted without recovery
- Optimized recovery

Include:

- Flights operated
- Flights cancelled
- Flights delayed
- Total delay minutes
- Passenger-weighted delay minutes
- Passengers on cancelled flights
- Aircraft reassignments
- Repositioning flights
- Estimated incremental operating cost
- Aircraft utilization

Generate all comparison values from the underlying schedules.

Include:

- Absolute improvement
- Percentage improvement where mathematically valid
- List of remaining operational problems
- Reasons for each major schedule change

The built-in test scenario must have a known feasible recovery solution, but the solver must discover it rather than retrieve a hardcoded result.

---

# 23. Recovery decision explanations

Make optimization results understandable to non-technical users.

Each proposed aircraft reassignment should include:

- Original assigned aircraft
- Replacement aircraft
- Flight affected
- Original departure time
- Revised departure time
- Reason for reassignment
- Aircraft availability verification
- Airport continuity verification
- Turnaround verification
- Estimated cost impact
- Related downstream benefits

Example explanation:

    AER-320-011 was selected for AER214 because
    it is available at Mumbai, belongs to a
    compatible aircraft family, meets the
    modeled seat requirement, and has sufficient
    time to complete the flight without creating
    a downstream assignment conflict.

Generate explanations from actual solver inputs, assignments, and validation results.

Do not invent reasoning that the solver did not evaluate.

Where alternatives were explicitly evaluated, display their trade-offs.

Allow users to inspect:

- Reassigned flights
- Delayed flights
- Cancelled flights
- Unchanged flights
- Remaining constraints
- Candidate recovery alternatives

---

# 24. Fuel and operating cost estimation

Create a configurable aircraft and flight economics engine.

The model is for comparative simulation and must not be used for actual flight fuel planning or dispatch.

## Flight cost inputs

- Aircraft type
- Estimated block time
- Taxi time assumption
- Modeled airborne fuel consumption rate
- Modeled taxi fuel consumption rate
- Configurable fuel price
- Hourly aircraft operating cost
- Hourly maintenance cost
- Crew cost assumption
- Airport and handling cost assumptions
- Passenger delay cost assumption
- Cancellation cost assumption

## Distance calculation

Use the Haversine formula or a suitable geodesic calculation to estimate great-circle distance.

Clearly distinguish:

- Great-circle distance
- Modeled route distance
- Modeled block time

Apply an optional configurable routing factor.

Do not represent great-circle distance as an actual filed flight plan.

## Fuel estimation

Use an explicitly simplified model:

    estimated_fuel_kg =
        airborne_hours × airborne_burn_rate_kg_per_hour
        + taxi_hours × taxi_burn_rate_kg_per_hour

    estimated_fuel_cost =
        estimated_fuel_kg × fuel_price_per_kg

All coefficients must be configurable and identified as model assumptions.

Do not calculate or imply certified regulatory fuel reserves, dispatch fuel requirements, or aircraft performance limitations.

## Operating cost breakdown

Display:

- Estimated fuel cost
- Modeled aircraft time cost
- Maintenance cost
- Crew cost
- Airport charges
- Handling cost
- Passenger disruption cost
- Repositioning cost

Avoid double-counting components included in an hourly operating cost assumption.

Default currency: INR.

Allow users to configure cost inputs.

If multiple currencies are supported, use a clearly sourced exchange rate or explicitly entered conversion rate.

## Cost comparison

Compare:

- Baseline schedule cost
- Disrupted schedule cost
- Recovered schedule cost

Distinguish total operating cost from incremental disruption cost.

Use consistent cost assumptions across compared scenarios.

---

# 25. Maintenance control

Implement simplified simulated maintenance management.

Features:

- Aircraft maintenance schedule
- Planned maintenance windows
- Unexpected maintenance events
- Simulated aircraft groundings
- Estimated maintenance completion time
- Return-to-service simulation status
- Maintenance conflict detection
- Flight assignments affected by maintenance
- Aircraft utilization history

All maintenance events must affect aircraft availability in the scheduling engine.

Include the ability to extend maintenance duration and observe its downstream effects.

Do not imply the application provides aircraft airworthiness certification, actual maintenance procedures, or regulatory maintenance release.

---

# 26. Scenario simulation environment

Create an interactive scenario builder.

Users must be able to configure:

- Scenario name
- Operational date
- Simulation start time
- Fleet size
- Number of reserve aircraft
- Airport network
- Flight schedule density
- Aircraft grounding event
- Aircraft unavailability duration
- Airport closure duration
- Simulated weather delay
- Turnaround extension
- Passenger demand assumptions
- Maximum recovery delay
- Cost assumptions
- Optimization objective

Allow multiple disruptions to coexist.

## Preset scenarios

Create at least five working presets:

### Scenario 1: Normal operations

A standard operational day without major disruptions.

### Scenario 2: Mumbai aircraft grounding

Unexpected aircraft unavailability at the primary hub.

### Scenario 3: Delhi low-visibility disruption

A deterministic simulated weather impact scenario with configurable airport capacity reduction.

### Scenario 4: Mumbai monsoon disruption

Multiple simulated flight delays affecting downstream aircraft rotations.

### Scenario 5: Network-wide irregular operations

Multiple aircraft and airport disruptions occurring simultaneously.

Scenario fixtures must remain clearly separated from live weather observations.

## Scenario features

- Create
- Duplicate
- Rename
- Save
- Load
- Reset
- Delete
- Export as JSON
- Import validated JSON
- Compare scenarios
- Replay simulation events

Persist scenarios and associated recovery results in the database.

---

# 27. Operations analytics

Create a comprehensive analytics workspace.

## Operational metrics

- On-time performance
- Average departure delay
- Average arrival delay
- Completion factor
- Cancellation rate
- Aircraft utilization
- Average turnaround time
- Passenger-weighted delays
- Passengers affected by disruptions
- Delay by airport
- Delay by aircraft type
- Delay by disruption category
- Estimated cost per flight
- Estimated cost per passenger
- Recovery effectiveness

Define each metric precisely.

For example:

    completion_factor =
        operated_flights / eligible_scheduled_flights

    departure_on_time_performance =
        eligible_departed_flights_with_delay_under_15_minutes
        / eligible_departed_flights

Explicitly define treatment of cancelled, not-yet-departed, and incomplete flights.

Do not mix completed-flight metrics with projected end-of-day metrics.

## Visualizations

Include:

- Time-series delay charts
- Airport performance heatmap
- Aircraft utilization chart
- Delay cause breakdown
- Scheduled vs actual departures
- Cancellation trends
- Cost breakdown
- Network performance by time of day
- Baseline vs disrupted vs recovered performance

Every chart should support relevant filters and meaningful tooltips.

Handle empty datasets and zero denominators correctly.

---

# 28. Alerts and notifications

Build a working notification system.

Alert types:

- Aircraft becomes unavailable
- Aircraft assignment conflict
- Flight delay exceeds configured threshold
- Flight cancelled
- Airport weather deteriorates
- Weather observation becomes stale
- Maintenance overrun
- Optimization completed
- Optimization failed
- Recovery plan applied
- Scenario imported
- Invalid manual schedule change

Severity levels:

- Information
- Warning
- Critical

Support:

- Read and unread states
- Mark as read
- Acknowledge alert
- Filter by severity
- Filter by category
- Jump to associated operational record

Avoid generating duplicate alerts for unchanged conditions.

---

# 29. Operational audit log

Maintain a persistent event and change history.

Record:

- Simulation creation
- Disruption creation
- Aircraft grounding
- Flight delay
- Flight cancellation
- Manual aircraft reassignment
- Optimization execution
- Recovery proposal creation
- Recovery plan approval
- Recovery plan rejection
- Maintenance event
- Configuration change
- Scenario reset

Each audit entry should include:

- Event ID
- Real timestamp
- Simulation timestamp
- Scenario ID
- Actor
- Event category
- Affected resource
- Previous value
- Updated value
- Reason
- Correlation ID where applicable

Allow searching and filtering.

Support CSV and JSON export.

The audit log must reflect actual operations performed by the application.

---

# 30. Database design

Create a normalized relational database with appropriate foreign keys, constraints, indexes, and migrations.

## Primary entities

### Airports

- id
- iata_code
- icao_code
- name
- city
- country
- latitude
- longitude
- elevation_ft
- timezone
- source
- source_updated_at

### Runways

- id
- airport_id
- length_ft
- width_ft
- surface
- closed
- low_end_identifier
- high_end_identifier
- low_end_heading_true
- high_end_heading_true
- low_end_coordinates
- high_end_coordinates

### Aircraft types

- id
- type_code
- manufacturer
- model
- aircraft_family
- default_seat_capacity
- minimum_turnaround_minutes
- estimated_airborne_burn_rate
- estimated_taxi_burn_rate
- cost_model_id

### Aircraft

- id
- fleet_identifier
- aircraft_type_id
- seat_capacity
- simulated_status
- maintenance_profile

### Scenarios

- id
- name
- description
- random_seed
- simulation_time
- simulation_speed
- state_revision
- configuration
- created_at
- updated_at

### Scenario aircraft state

- scenario_id
- aircraft_id
- current_airport_id
- current_flight_id
- status
- available_from
- accumulated_hours
- accumulated_cycles

### Flight instances

- id
- scenario_id
- flight_number
- operational_date
- origin_airport_id
- destination_airport_id
- baseline_aircraft_id
- current_aircraft_id
- scheduled_departure
- scheduled_arrival
- estimated_departure
- estimated_arrival
- actual_departure_simulated
- actual_arrival_simulated
- modeled_block_minutes
- passenger_count
- status
- assignment_locked

### Weather observations

- id
- airport_id
- raw_metar
- observation_time
- retrieved_at
- structured_fields
- source
- data_quality_status

### Weather forecasts

- id
- airport_id
- raw_taf
- issued_at
- valid_from
- valid_until
- retrieved_at
- structured_forecast
- source

### Disruptions

- id
- scenario_id
- disruption_type
- aircraft_id
- airport_id
- start_time
- end_time
- severity
- reason
- status

### Maintenance events

- id
- scenario_id
- aircraft_id
- event_type
- starts_at
- ends_at
- status

### Optimization runs

- id
- scenario_id
- input_state_revision
- solver_status
- execution_status
- objective_mode
- objective_value
- best_bound
- execution_time
- input_snapshot
- result_summary
- created_at

### Recovery assignments

- id
- optimization_run_id
- flight_instance_id
- original_aircraft_id
- proposed_aircraft_id
- original_departure
- proposed_departure
- cancellation_proposed
- explanation

### Additional entities

- Aircraft availability windows
- Cost model configurations
- Operational alerts
- Audit events
- Simulation events
- Scenario snapshots

Store all timestamps in UTC.

Convert timestamps to local airport time or IST at the presentation layer.

Preserve baseline schedules independently of proposed and applied recovery schedules.

Ensure different scenarios cannot accidentally mutate one another.

---

# 31. Backend API

Implement a versioned REST API.

Suggested endpoints:

## System

- GET /api/v1/health
- GET /api/v1/system/status
- GET /api/v1/data-sources

## Dashboard

- GET /api/v1/dashboard/summary
- GET /api/v1/dashboard/activity
- GET /api/v1/dashboard/disruptions

## Airports and weather

- GET /api/v1/airports
- GET /api/v1/airports/{icao}
- GET /api/v1/airports/{icao}/runways
- GET /api/v1/weather/metar
- GET /api/v1/weather/taf
- GET /api/v1/weather/{icao}/history
- POST /api/v1/weather/refresh
- GET /api/v1/runways/{icao}/analysis

## Flights

- GET /api/v1/flights
- GET /api/v1/flights/{id}
- PATCH /api/v1/flights/{id}
- POST /api/v1/flights/{id}/delay
- POST /api/v1/flights/{id}/cancel
- POST /api/v1/flights/{id}/reassign
- GET /api/v1/flights/{id}/dependencies

## Fleet

- GET /api/v1/fleet
- GET /api/v1/fleet/{id}
- GET /api/v1/fleet/{id}/rotation
- POST /api/v1/fleet/{id}/ground
- POST /api/v1/fleet/{id}/maintenance

## Disruptions

- GET /api/v1/disruptions
- POST /api/v1/disruptions
- GET /api/v1/disruptions/{id}
- GET /api/v1/disruptions/{id}/impact
- POST /api/v1/disruptions/{id}/resolve

## Optimization

- POST /api/v1/optimization/run
- GET /api/v1/optimization/{id}
- GET /api/v1/optimization/{id}/results
- POST /api/v1/optimization/{id}/cancel
- POST /api/v1/optimization/{id}/validate
- POST /api/v1/optimization/{id}/apply
- POST /api/v1/optimization/{id}/reject

## Simulation

- GET /api/v1/simulation/state
- POST /api/v1/simulation/play
- POST /api/v1/simulation/pause
- POST /api/v1/simulation/speed
- POST /api/v1/simulation/advance
- POST /api/v1/simulation/reset

## Scenarios

- GET /api/v1/scenarios
- POST /api/v1/scenarios
- GET /api/v1/scenarios/{id}
- PATCH /api/v1/scenarios/{id}
- DELETE /api/v1/scenarios/{id}
- POST /api/v1/scenarios/{id}/duplicate
- GET /api/v1/scenarios/{id}/export
- POST /api/v1/scenarios/import

## Analytics

- GET /api/v1/analytics/operations
- GET /api/v1/analytics/delays
- GET /api/v1/analytics/utilization
- GET /api/v1/analytics/costs
- GET /api/v1/analytics/comparison

All scenario-dependent endpoints must explicitly resolve the active scenario.

Use:

- Typed request schemas
- Typed response schemas
- Input validation
- Consistent error responses
- Pagination
- Filtering
- Sorting
- Transactional updates
- Appropriate HTTP status codes
- Automatic API documentation

---

# 32. Simulation engine

Create a centralized, event-driven simulation engine.

The simulation must maintain a single authoritative operational clock per scenario.

## Event types

- Flight boarding begins
- Flight departs
- Flight arrives
- Aircraft turnaround begins
- Aircraft becomes available
- Maintenance begins
- Maintenance ends
- Aircraft grounding begins
- Aircraft grounding ends
- Airport restriction begins
- Airport restriction ends
- Recovery plan applied

Process events in deterministic chronological order.

For equal timestamps, use a consistent event priority policy.

Do not rely on separate client-side timers to determine whether flights have arrived.

The simulation must be reproducible from:

- Initial state
- Scenario configuration
- Random seed
- Ordered simulation events

Use controlled database transactions or equivalent concurrency protection to avoid processing the same event twice.

Provide efficient event advancement so high simulation speeds do not require processing every simulated second individually.

---

# 33. Real-time application updates

Provide near-real-time updates between the backend and frontend.

Use Server-Sent Events or WebSockets where appropriate.

A polling fallback is acceptable.

Update:

- Simulation clock
- Aircraft positions
- Flight statuses
- Dashboard KPIs
- Disruption alerts
- Optimization job status
- Aircraft availability
- Rotation timeline

Handle:

- Connection loss
- Reconnection
- State resynchronization
- Duplicate events
- Out-of-order updates

After reconnecting, fetch the authoritative scenario state rather than assuming all intermediate events were received.

Avoid refreshing the entire page for individual operational events.

---

# 34. Data provenance and transparency

Create a dedicated Data Sources page.

Classify information into five categories.

## LIVE OBSERVATION

Weather observations obtained from a real aviation weather provider.

## REFERENCE DATA

Airport coordinates, codes, runway geometry, and other static source information.

## SIMULATED

Aircraft inventory, airline schedules, passenger counts, maintenance events, aircraft positions, and operational disruptions.

## CALCULATED

Delay propagation, estimated wind components, optimization outputs, and estimated operating costs.

## HISTORICAL REPLAY

Recorded weather observations or stored simulation events used for past-time demonstrations.

For each data source, display:

- Provider
- Source URL
- Data category
- Last successful update
- Cache status
- Dataset version where applicable
- Known limitations
- Applicable attribution or licensing

Include a visible environment indicator:

**SIMULATED AIRLINE OPERATIONS**

Live weather can coexist with simulated airline operations, but their data categories must never be confused.

---

# 35. Settings

Implement functional settings for:

- Display timezone
- Time format
- Default map center
- Default operational hub
- Weather refresh interval
- Weather staleness threshold
- Simulation playback speed
- Maximum optimization runtime
- Recovery planning horizon
- Maximum allowed departure delay
- Cancellation penalty
- Passenger delay penalty
- Aircraft assignment change penalty
- Fuel price
- Cost model assumptions
- Runway preference ranking weights
- Notification thresholds
- Reduced-motion preference

Settings affecting a scenario must be stored with the scenario.

Global display preferences may use local browser persistence.

Provide a reset-to-defaults function.

---

# 36. Accessibility and interaction quality

Ensure:

- Meaningful keyboard navigation
- Visible focus indicators
- Proper accessible labels
- Sufficient text contrast
- Status indicators that do not rely on color alone
- Keyboard-accessible dialogs
- Readable data tables
- Reduced-motion support
- Predictable tooltips
- Empty states
- Error states
- Skeleton loading states
- Retry options

Avoid visual effects that reduce operational readability.

Provide meaningful confirmation dialogs before destructive or large-impact simulation operations.

---

# 37. Security and reliability

Implement appropriate security for a publicly accessible portfolio application.

Requirements:

- Validate all backend inputs.
- Restrict external API URLs to approved providers.
- Do not expose secrets in frontend bundles.
- Store secrets in environment variables.
- Configure CORS explicitly.
- Add appropriate rate limiting.
- Limit scenario import size.
- Validate imported scenario JSON.
- Limit optimizer workload and planning horizon.
- Prevent unbounded concurrent optimization jobs.
- Use parameterized database operations.
- Escape user-generated text.
- Avoid logging secrets.
- Use safe error responses.
- Use transactions for applying recovery plans.
- Isolate scenarios by authenticated user or anonymous session.

If authentication is not implemented in the initial demonstration, provide a session-isolated sandbox that prevents different public visitors from modifying the same persistent scenario.

Do not introduce a fake login screen.

The public demo should not require a recruiter to register before exploring the flagship scenario.

---

# 38. Performance requirements

Target smooth operation for:

- Approximately 30 aircraft
- Approximately 150 daily flight legs
- At least 15 airports
- Multiple simultaneous disruptions

Optimize:

- Map marker rendering
- Timeline rendering
- Large operational tables
- Query caching
- Database indexes
- Weather request deduplication
- Simulation event processing
- Optimization model construction
- Analytics aggregation

Use virtualization when appropriate.

Avoid continuously rerendering unrelated components.

Run heavy calculations in backend services.

Measure and document actual performance rather than claiming unverified benchmark results.

---

# 39. Testing requirements

Implement meaningful automated tests.

## METAR tests

- Standard observation
- Variable wind
- Calm wind
- Gusts
- Multiple cloud layers
- CAVOK
- Missing visibility
- Missing wind
- Corrected report
- Pressure conversion
- Malformed report

## Runway analysis tests

- Direct headwind
- Direct tailwind
- Direct crosswind
- Reciprocal runway ends
- Angle wraparound at 360 degrees
- True heading compatibility
- Calm wind
- Variable wind
- Missing runway geometry

## Scheduling tests

- Valid baseline rotation
- Overlapping assignments
- Incorrect aircraft location
- Insufficient turnaround
- Maintenance conflict
- Capacity violation
- Locked assignment
- Completed flight preservation

## Delay propagation tests

- Single delayed flight
- Multiple downstream legs
- Full absorption through schedule slack
- Partial absorption
- Grounded aircraft
- No negative delays
- Midnight crossing

## Optimization tests

- Compatible reserve aircraft available
- No reserve aircraft available
- Multiple aircraft unavailable
- Geographically incompatible aircraft
- Airport closure
- Maintenance windows
- Infeasible locked schedule
- Solver time-limit handling
- Invalid recovery plan rejection
- Stale recovery plan rejection
- Deterministic test fixture

## End-to-end tests

A Playwright test must:

1. Open the application.
2. Load the Mumbai grounding scenario.
3. Inspect the baseline dashboard.
4. Trigger an aircraft grounding.
5. Verify that affected flights appear.
6. Open the rotation timeline.
7. Run the optimization engine.
8. Wait for a valid optimization result.
9. Inspect the before-and-after comparison.
10. Apply the proposed recovery plan.
11. Verify that the updated schedule appears across pages.
12. Verify that an audit record exists.
13. Reset the scenario.

Also test that weather provider failures do not break the simulator.

---

# 40. GitHub repository and documentation

The repository must be professionally structured and suitable for recruiters.

Create a comprehensive README.md containing:

- AEROS logo
- Project title and description
- Technology stack
- Feature overview
- Application screenshots
- Live demo link, if actually deployed
- Architecture diagram
- Data flow diagram
- Optimization problem explanation
- Scheduling constraint explanation
- Database entity relationship diagram
- Installation instructions
- Environment variable documentation
- Docker setup
- API documentation instructions
- Scenario demonstration instructions
- Testing instructions
- Known limitations
- Data source attribution
- Future roadmap
- License

Create Mermaid diagrams for:

- System architecture
- Weather data pipeline
- Disruption processing flow
- Optimization workflow
- Database relationships

Provide genuine screenshots of the functioning application.

Do not create fake screenshots that misrepresent its actual functionality.

Include a technical case study explaining the Mumbai aircraft grounding scenario.

The case study should explain:

- The underlying scheduling problem
- Initial aircraft rotations
- Disruption effects
- Hard and soft constraints
- Solver implementation
- Recovery outcome
- Trade-offs
- Known modeling limitations

Only include measured results.

---

# 41. Deployment

Prepare the application for:

- Local development
- Docker Compose deployment
- Frontend hosting on Vercel
- Backend hosting on Railway or another Python-compatible server
- PostgreSQL deployment

Provide a complete .env.example.

Suggested environment variables:

    DATABASE_URL=
    FRONTEND_ORIGIN=
    NEXT_PUBLIC_API_URL=
    AWC_BASE_URL=
    WEATHER_CACHE_TTL_SECONDS=
    WEATHER_STALE_AFTER_MINUTES=
    MAP_STYLE_URL=
    OPTIMIZER_TIME_LIMIT_SECONDS=
    SIMULATION_SEED=
    SESSION_SECRET=

Do not commit actual credentials.

Document which values are required and which have safe development defaults.

Do not claim deployment has succeeded unless the deployed application has been verified.

Ensure database migrations and demo scenario initialization are reproducible.

---

# 42. Development execution order

Do not attempt to implement the entire application as an unstructured collection of files.

Develop in the following order.

## Phase 1 — Foundation

- Repository setup
- Database schema
- Backend API foundation
- Frontend shell
- Design system
- Airport data import
- Deterministic fleet generation

## Phase 2 — Operational model

- Schedule generation
- Aircraft rotations
- Simulation clock
- Flight state transitions
- Dashboard metrics
- Fleet management
- Flight management

## Phase 3 — Aviation intelligence

- Interactive network map
- Live METAR integration
- TAF integration
- Weather decoding
- Airport information
- Runway wind calculations

## Phase 4 — Disruption simulation

- Disruption event model
- Aircraft grounding
- Maintenance availability
- Delay propagation
- Rotation conflicts
- Mumbai grounding scenario

## Phase 5 — Mathematical optimization

- CP-SAT model
- Aircraft sequence constraints
- Airport continuity constraints
- Recovery objectives
- Independent validator
- Optimization jobs
- Recovery proposal UI
- Before-and-after comparison

## Phase 6 — Advanced analytics

- Fuel and cost estimates
- Operational analytics
- Scenario comparison
- Audit log
- Alerts
- Reports

## Phase 7 — Quality assurance

- Unit tests
- Integration tests
- End-to-end tests
- Performance profiling
- Accessibility review
- Deployment configuration
- GitHub documentation

After each phase, verify the application runs successfully before adding the next feature.

If the available implementation budget is limited, prioritize a complete working vertical slice of the Mumbai grounding scenario over partially implemented secondary pages.

---

# 43. Final acceptance criteria

The application is considered complete only when:

- The frontend and backend run successfully.
- Real airport reference data is available.
- The application retrieves genuine weather observations where available.
- Raw METARs are preserved and decoded correctly.
- Runway wind components are calculated rather than fabricated.
- Simulated aircraft positions respond to the simulation clock.
- Aircraft schedules are internally consistent.
- Every baseline flight has a valid aircraft assignment.
- Aircraft groundings affect future operations.
- Downstream delays are calculated from actual dependencies.
- The optimizer operates on real scenario inputs.
- Recovery plans respect aircraft location continuity.
- Optimization results change when scenario inputs change.
- No aircraft is double-booked.
- Maintenance windows are respected.
- Invalid recovery plans cannot be applied.
- Before-and-after metrics are calculated from the relevant schedules.
- Scenario state persists.
- All implemented navigation items work.
- Major operational actions are recorded in the audit log.
- External API failures are handled gracefully.
- Core demonstration works without requiring paid APIs.
- Automated tests pass.
- Setup instructions are complete.
- The interface looks polished at common desktop resolutions.
- The README accurately represents implemented functionality.

---

# 44. Explicitly excluded from the initial implementation

Do not sacrifice the core product to implement unrealistic scope.

The initial release does not require:

- Certified flight planning
- Real commercial airline fleet access
- Real-time ADS-B tracking
- Real ATC runway assignments
- Regulatory dispatch authorization
- Certified fuel planning
- Actual aircraft performance calculations
- Full airline crew rostering
- Flight duty time legality calculations
- Passenger booking integrations
- Real maintenance certification
- Real airport slot allocation
- Comprehensive NOTAM interpretation
- Real-world airline operational control

These may be documented as future research or integration areas.

The initial product must remain an honest, sophisticated simulation platform.

---

# 45. Final instructions to the development agent

Act as a senior full-stack software engineer, operations research engineer, aviation software architect, and professional UI/UX designer.

Build the actual application and its supporting infrastructure.

Do not merely return a development plan, conceptual explanation, pseudocode, or visual mockup.

Do not fill the repository with placeholder functions, nonfunctional buttons, fabricated API responses, or incomplete optimization logic.

Make reasonable technical decisions independently while documenting important assumptions.

If a feature cannot be completed, mark it explicitly as unimplemented rather than pretending it works.

Prioritize the functionality of the scheduling engine, delay propagation system, and aircraft recovery optimizer.

The finished product should feel like a credible internal airline operations platform with a real mathematical engine underneath it.

AEROS should demonstrate that its developer understands not only frontend development but also backend systems, data engineering, constraint satisfaction, simulation architecture, operational trade-offs, and aviation fundamentals.

**Build AEROS as a serious software engineering product, not a student dashboard.**