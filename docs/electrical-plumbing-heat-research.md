# Electrical, plumbing and heat: forum research (2026-11-28)

Read from Sprinter-Source.com in the user's logged-in Chrome. The forum's search was locked because the account was still awaiting email confirmation, so threads were picked from the RV & Conversions Talk and Write-Ups lists sorted by views and replies (about 1,700 threads), plus the tag pages. These are Sprinter builds, but the electrical, plumbing and heat practice applies to the Transit. Long threads were read whole; the posts kept were the most-liked and most substantial.

**This build:** 2022 Transit 148 low-roof passenger van, RWD, CCV pop top, 15-series 80/20 cabinets, an 11 gal water jug under the passenger cabinet by the sliding door, and a Dometic NRX 80C fridge in the base of the tall cabinet.

## What it means for this build
**Electrical**
- **Battery:** LiFePO4, inside the heated cabin and not under the van. LFP must not be charged below 0 °C.
  - Strap the battery so nothing can rub. A chafed cell case shorting to the chassis caused one under-van fire.
  - Use a battery or BMS with low-temperature charge cutoff.
- **Main fuse:** an MRBF on each battery's + terminal, rated for lithium short-circuit current. Add Class T at an inverter if you run a large one (over about 100–200 Ah, or high inverter loads). Skip set-screw ANL holders.
- **Wire:**
  - Size for about 3% voltage drop (runs are short) and keep continuous current under 80% of each fuse's rating.
  - Crimp with a matched tool and terminals; don't solder lugs. Bad crimps are the top fire risk, and fuses don't catch them.
  - Mount gear straight onto the 80/20 slots, and keep wiring accessible in a snap-cover wireway rather than buried.
- **Alternator charging:** use a DC-DC charger with its current capped. An uncapped LFP bank can wear out a stock alternator (a 200 A Bosch on a T1N lasted 16 months). The forum doesn't give a safe current for the Transit's alternator, so check Ford's upfitter guidance for yours.
  - Wire solar in parallel at the battery, through its own MPPT controller.
  - Put the battery monitor's shunt on the negative, with every charge source and load on its load side.
- **Solar on a pop-top roof:** the CCV top covers much of the roof (my inference, not from the forum), so panel space and the cable entry need planning. Use a sealed gland (LinkSolar or Cable Clam) on VHB/sealant. Panel-to-controller wire doesn't need to be huge.
- **Battery choice:** in a long and heated 2025–26 thread, Will Prowse reports internal bus-bar arcing in Battle Born batteries (plastic in the clamp stack creeps). Design to about 60% of any battery's spec. Batteries in parallel need equal-length, equal-resistance cables.

**Fridge (NRX 80C)**
- Its variable-speed compressor runs long and slow by design.
- Orton's Dometic 80 L ran days on one 255 Ah AGM and 135 W of solar. A lower thermostat setting cut consumption a lot.
- Give the tall cabinet about 1½″ of closed-cell foam around the fridge and keep the coil's chimney path open; the model already has a grille.

**Water (the 11 gal jug)**
- **Keep it simple and unpressurized.** Either a submersible pump in the jug, or a small inline pump below the jug so it stays primed.
  - A sink-switch pump with a small bleed back to the jug can't overpressure or run dry.
  - A Shurflo diaphragm pump plus an accumulator gives steadier flow if you want a pressure system.
- **Fittings:**
  - PEX with PEX fittings and the right crimp or cinch rings. PEX-A expansion fittings were the most leak-free in vans.
  - Never PEX clamps on soft vinyl tube.
  - Don't thread brass male NPT into plastic female.
  - Fit a ball valve after the pump to drain or isolate.
- **Filter at the tap, not on the fill.** A 5″ carbon block (for example a Pentek CBC-5) under the sink. Carbon on the fill strips the chlorine that keeps stored water clean.
- **Disinfect:** about 0.5 ppm chlorine per fill (just under 1 mL of 8.25% bleach per 31 gal).
- **Gray water:** a small jug or tank inside, with a Hepvo waterless trap instead of a P-trap.
- **Freezing:** keep everything inside the heated space. PEX survives freezing, but fittings, valves and faucets fail, so drain them and blow out the low spots.

**Heat and insulation**
- **Diesel heater:** seal the base gasket to the floor and keep the exhaust and combustion intake outside. An unsealed or stilt-mounted heater lets in exhaust and unburnt diesel. Most posters find a 2 kW heater enough for a van this size, though one needed 5 kW with a big roof hatch open.
- **Insulation:** flexible Thinsulate or closed-cell foam fits the curved walls without trapping moisture behind rigid board.
- **Thermal breaks:** Orton's one regret was not isolating the 80/20 from the steel (the frame gets cold on winter nights). Wood or FR4 at each mount fixes that cheaply.
- **Maxxair fan:** add a ¾″ plywood picture-frame inside the opening and aluminum strips under the bolt heads, and use through-bolts with elastic stop nuts.


## Fusing and wiring
- **"How to size fuses at battery bank"** (#123414, 7 pages):
  - **adamweld:** check the interrupt rating of the main fuses. Lithium can deliver thousands of amps into a short. MRBF is rated 10,000 A interrupt; MEGA is lower (he says 2,000 A); ANL is lower again (6,000 A). Use one MRBF per 100 Ah battery.
  - **marklg:** recommends Class T by the inverter and an MRBF on each battery's + terminal. Put fuses at the ends that can supply current, not all together in a Lynx. ANL fuses are often no-name copies, and set-screw ANL holders "come loose eventually."
  - **Midwestdrifter:**
    - A BMS can take from a few ms to over 2 s to disconnect on a short, long enough to get connections red hot or cause an arc flash. ANL arcs longer than Class T.
    - ANL is probably fine as the main fuse on a 100–200 Ah 12 V bank; anything larger needs Class T. ANL is fine on branch circuits.
    - Watch for counterfeit fuses and untinned lugs.
  - **blutow:** poor crimps and connections are the most common failure and fire point, and they don't trip fuses (they make heat, not overcurrent).
- **"Wiring/Electrical tips from a pro"** (#51232):
  - Learn from marine practice (Marine How To, ABYC; NFPA standards are free to read online).
  - **Roamers:** keep continuous current under 80% of the fuse rating. Size wire for 1–3% voltage drop, and count every connection's resistance. Voltage drop matters more on lead-acid than on LFP.
  - **scurvydog** (a decade of marine electrical work): design for 3% drop, since runs in a van are short. Blue Sea's Circuit Wizard app sizes wire.
  - **Midwestdrifter and manwithgun** (UL panel builder): crimp, don't solder. Solder wicks, work-hardens and fatigues, and soldered lugs have come loose from overheating. Matched crimp tool and terminals give repeatable results.
  - **Nic7320:** keep 120 V away from wet areas and salt.
- **"Passing wires through roof"** (#50335):
  - Options: AM Solar combiner box, Instapark dual gland box, Blue Sea Cable Clam, an outdoor PVC junction box, or a LinkSolar double-entry gland on 3M 5952 VHB.
  - **Inertiaman:** you don't need huge wire between the panel and the controller (high voltage, low current). Big wire pays off on alternator charging, where every 0.1 V matters.
- **Orton DIY electrical** (#15689, #22415, #17907, Sprinter and then Transit):
  - Rubber-jacketed SO cord, mostly run outside the walls where it can be reached, in a Panduit snap-cover wireway (FS1.5×1.5LG6) fixed with flat elevator bolts so they don't puncture the insulation.
  - IOTA/IDP40 distribution panel near the center of the floor to keep runs short.
  - A house system completely separate from the van's: the house battery is never tied to the alternator. A small vehicle-powered pure-sine inverter feeds the Magnum inverter/charger instead.
  - Mounts electrical parts straight onto the 80/20 slots.
  - **Transit setup** (#114041): a 255 Ah AGM, 300 W solar on a 15 A Morningstar MPPT (slightly undersized), a 1000 W Magnum inverter/charger set to 40 A, and a 1000 W Samlex vehicle inverter as backup. Solar alone usually gets back to 100% each day.

## Batteries
- **"Lithium Battery Care"** (#126222):
  - **chrisbaker811** (energy-storage engineer, 2.5 GWh built):
    - Use LFP (LiFePO4) in vans.
    - Good LFP is now about 5,000–7,200 cycles.
    - LFP state of charge is hard to measure because its voltage curve is flat, so small BMS gauges are often inaccurate.
    - Charge about 3.55–3.6 V per cell with a target of 3.5 V: constant current, then constant voltage.
    - Storage temperature limits are wider than the limits under load.
  - **Midwestdrifter:** his LFP bank has given double the cycles of lead and still has about 95% of its capacity; lead rarely gives 500 real cycles in a van.
  - **RVBarry:** resistive (electric) heating is impractical off-grid in freezing weather.
- **"Building a LiFePO4 system"** (#80351):
  - calbiker built a DIY 4S pack with an ESP32 BMS.
  - Many drop-in batteries have high internal resistance (30 mΩ means 300 W of heat at 100 A); DIY cells are about 0.2–0.3 mΩ.
  - A microwave pulls about 160 A at 12 V.
  - **Midwestdrifter:** above about 3.45 V per cell there's little life gain; charging stops around 3.40 V per cell.
- **"Dangerous Battleborn 12V Battery: Major Safety Issue"** (#144740, 86 pages, 2025–26):
  - Will Prowse found Battle Born's internal bus bar arcing at its connection. An aluminum M6 through-bolt clamps a copper bus bar against a plastic spacer; the plastic creeps, clamping force drops, resistance rises, and it gets hot (one poster says over 500 °F at 80 A continuous). Humidity oxidizes the dissimilar metals.
  - **Midwestdrifter:** treat published specs as absolute limits and design for 60% of them. Paralleled batteries with uneven connection resistance share current unevenly (30 A vs 60 A), which can cascade into overcurrent.
- **"LiFePO4 – catastrophic failure"** (#106906): a 1,180 Ah pack mounted under the van vented and caught fire.
  - **Root cause:** cell housings chafed against their enclosure while driving until the insulation wore through and shorted to the chassis.
  - **Also contributing:** poor balancing, cells charged and discharged at −3 °C (LFP shouldn't be charged below 0 °C), a thermistor badly placed and extended, and BMS overcurrent set so high it gave no protection.
  - **Midwestdrifter:**
    - Most failures are a dead BMS, a physical short, or a fire in nearby equipment (charger, loose connection).
    - Use flexible bus bars rather than several rigid ones on cells whose tops aren't level.
    - The electrolyte contains a fluoride salt, so don't breathe the vapor and wash it off surfaces.
  - **Lessons:** secure cells against chafe, add insulation and heat for cold, put the thermistor on the cells, set BMS limits to match the real loads, and keep a fire extinguisher.
- **"FAQ: Batteries"** (#14341):
  - T1N alternator runs 14.2 V briefly, then 13.6–13.8 V.
  - Lead-acid charge stages: bulk, absorb at 14.4 V, float at 13.4 V or less.

## Charging
- **"Can a lithium pack be charged by alternator alone?"** (#72546), InterBlog's warning: a T1N with a Sterling battery-to-battery charger wore out its 200 A Bosch alternator's clutch pulley in 16 months of occasional use. LFP accepts high current for long periods, which is hard on an alternator. Limit the current (a DC-DC charger set low), or fit a second alternator or one with an external regulator.
- **"Lithium charging from alternator"** (#42047): match the relay or charger current to the battery's continuous charge rating (for example, 50 A per battery).
- **"Dual charging: solar and alternator"** (#114041, autostaretx):
  - Wire the solar controller to the battery in parallel with the alternator charging; don't route alternator power through the solar controller.
  - Connect the panels' negative to the load side of the battery monitor shunt.
- **"Do I really need solar"** (#68503): depends on use. Daily drivers can live on alternator charging. autostaretx's minimal kit: a 100 W panel, 30 A PWM controller, 10 AWG cable, LinkSolar gland and roof bars, about $325.

## Fridge
- **"12V Refrigerator Questions"** (#5723, 2009):
  - Compressor fridges (Danfoss/Secop variable speed) are the efficient choice; absorption (propane/electric) fridges are inefficient on 12 V and need to be level.
  - A variable-speed compressor runs long and slow by design.
  - Test consumption with the fridge reasonably full; an empty fridge uses more.
- **Orton DIY Refrigerator** (#19444):
  - Dometic CR-1080 (80 L, Danfoss BD35F) on a 255 Ah AGM with 135 W solar: state of charge stayed at 91–97% over days.
  - Turning the dial from 7 to 5 cut consumption a lot.
  - 1½″ closed-cell foam on 4 sides, plus Reflectix, plus a floor vent behind the coil.
  - The center-latch door was hard to reverse.

## Cold
- **Heating pads on tanks, pipes and LFP** (#101892):
  - Self-regulating heat cord (Valterra) under insulation, with a temperature sensor.
  - Or enclose the tanks and plumbing in foam boxes, heated by a glycol loop from a hydronic heater.
  - **avanti:** PEX and braided nylon hose survive freezing well; joints, fittings, valves and faucets fail (ice forces hoses off crimps). PVC is brittle.


## Plumbing (Sprinter-Source threads)
- **Orton DIY Water System** (#20314):
  - Plumbing sits in the sliding-door step area, below floor level in case of leaks.
  - Layout: tank → tee (hose-bib drain) → ball valve → pump → tee (drain bib) → copper manifold to sink and shower. ½″ throughout, six valves.
  - Shurflo Whisper King 2093 (2 GPM, 30 psi, quiet). Short black heater hose instead of the silencer kit.
  - Later (#96408, #48806) he switched to an **unpressurized system**: a small quiet centrifugal pump below the tank so it stays primed, started by a switch at the sink, with a tee returning a bleed flow to the tank so it can't overheat.
  - A clear section of tube up to the faucet shows the tank level. The tank fills through a radiator fill valve and is never pressurized. He'd use PVC instead of bronze fittings next time.
- **Fresh water system details** (#96408):
  - bcman likes submersible centrifugal pumps (Rule iL280/iL500): nearly silent, can't overpressure, and pick up from the lowest point.
  - kcshoots vents the fresh tank inside the van by the fill, behind a fine screen, so he hears it gurgle when full. The gray tank vents into the wheel well.
- **Simple water system diagram** (#79459):
  - ½″ PEX with crimp tool and pinch clamps (sharkbites get expensive). Barbed fittings and flexible hose at the pump.
  - Don't put brass male NPT into plastic female.
  - Hepvo valves are "fantastic"; two-stage filtration; an Ambassador marine shower valve.
  - A Shurflo 4008 with an accumulator cycles less and gives steady flow.
  - Ball valves to isolate the heater and drain lines; design so it gravity-drains for winterizing.
- **Clamps** (#121297, Storyteller vans):
  - PEX clamps on soft vinyl tubing leak; vinyl OD varies, so the clamp doesn't fit.
  - Use PEX tube with PEX fittings, or fittings made for soft tubing.
  - PEX-A expansion fittings stay sealed in "a rolling earthquake"; PEX-B crimps have leaked in RVs.
  - Pre-made faucet hoses work in tight spots.
- **PEX swivel elbow leaking** (#130474): add thread sealant at the cone-to-pipe interface and seat it fully by hand. RV parts are often poor quality; name-brand SharkBite was leak-free.
- **Bottled-water tap** (#101794): a 12 V jug pump with a dedicated drinking tap. A rechargeable jug-top pump with a lengthened dip tube was fitted beside a sink in a friend's Transit.
- **Water tank sizing** (#5523):
  - d_bertko drycamps year-round with 1–4 seven-gallon Walmart cubes inside, so there's nothing to winterize.
  - John Guest push-fit connectors from the jug to the pump.
  - Most water gets drunk rather than going down the drain, so gray capacity can be smaller.
- **Breather/vent** (#46463):
  - Graphite Dave uses a pneumatic-valve exhaust muffler (porous filter) as the fresh-tank vent, run up the slider frame above the fill.
  - Sanitize vent tubes too; mold grows in them.
  - Sailboat practice: a clear ½″ vinyl standpipe with an open gooseneck about 18″ above the tank.
  - **Warning (hein, #48806):** an under-vented tank can burst when hose-filled.
- **Sanitizing** (#7754, #67623):
  - Municipal water's residual chlorine keeps stored water safe for a long time. Don't use splashless bleach.
  - Mike DZ adds about 0.5 ppm (under 1 mL of 8.25% bleach per 31 gal).
  - ENMeyer (water treatment): don't carbon-filter on the fill, because it removes the chlorine and filters grow bacteria. A light chlorine dose each fill keeps the tank clean.
- **Filtration** (#109282, full-timers):
  - A General Ecology Nature Pure inline filter on the fill hose for unknown sources, plus a 5″ Pentek 5-micron carbon block under the sink. "Best water taste we get."
  - NSF 42 covers taste, NSF 53 health (lead, cysts), NSF 401 emerging compounds.
  - Midwestdrifter suggests separate drinking and wash water.
  - Alum powder settles silty water before filtering.
- **Gray water:**
  - Wrinkledpants: a 2–3 gal tank inside with a valve to vent or drain through the floor; most showers happen outside.
  - 220629: tanks rarely freeze-crack; small pipes freeze first; diluted RV antifreeze is enough.
  - Orton's stainless 10 gal under-van tank: the inlets enter low so the hoses act as traps, and an overflow hose doubles as the vent.
- **Freezing** (#125614, #101892):
  - Drain everything and blow out the lines, or put pink antifreeze in every valve, trap and low spot.
  - PEX and braided nylon survive freezing; fittings and valves don't.
  - Use self-regulating heat cord with insulation, or a hydronic glycol loop.
- **Hot water simply** (#54191): a portable propane tankless heater (EcoTemp EL7 or Joocla) used outside, instead of an integrated system.

## Heating, insulation and ventilation
- **Diesel heaters** (#82542, #70701):
  - The base gasket must seal to the floor, or exhaust and unburnt diesel get in.
  - Cheap exhaust pipe isn't gas-tight, so keep all of it outside.
  - Always fit an intake pipe; a flameout can blow white unburnt-diesel smoke out of the inlet.
  - An Espar D2 ran about 8,000 hours with a yearly gasket and screen rebuild.
  - A 2 kW heater keeps most vans warm with the fan cracked (some needed 5 kW with a big open hatch); a D2 holds 68 °F at −5 °F.
- **Insulation** (#74260, #42591):
  - Thinsulate SM600L for walls and ceiling (about 50 ft for a 144 high roof), with minicell foam under the floor.
  - Rigid foam on curved walls can trap moisture behind it.
  - Reflectix only works with an air gap.
  - tDot camped hundreds of nights below 0 °F with a D2 and spray foam.
- **Maxxair fan** (#15278, Orton):
  - ¾″ plywood picture-frame backing, ⅛″ × 1″ aluminum load strips under the bolts, and through-bolts with elastic stop nuts instead of the supplied sheet-metal screws.
  - A template drilled 1/8″ then 3/8″ at the corners, knockout punches, and a jigsaw.
  - The gearbox is pot metal and was redesigned after failures.
