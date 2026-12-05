# Sprinter-Source scrape log

Scheduled rounds continue reading Sprinter-Source.com (sprinter-source.com) for this build: a 2022 Transit 148 low-roof passenger van with 15-series 80/20 cabinets and a full-length vertical-lift CCV pop top. Each round adds new threads, skipping IDs already cited in the project docs. Earlier reads are in `claude/8020-transit-build-research.md` and `claude/electrical-plumbing-heat-research.md`.

## Across all rounds (refreshed round 142, 2026-12-05)
**Read so far: 2,529 new threads** across make-up scrapes 1–7 and rounds 9–142. **The Conversions forum's listing ends at page 653, so the board has now been read to the end;** only two uncited threads there (a Roadtrek window and a cargo box) were skipped as not relevant. (on top of the earlier deep reads in the research docs). Rounds 2–8 couldn't scrape because Chrome was offline overnight.

**What keeps coming up, and what it means for this build:**
- **Propane:** keep the 20 lb cylinder out of the living space, outside while cooking, and when driving either outside or in a locker sealed from the cabin with a bottom vent to outside (marklg, NFPA 1192). Use LP and CO detectors. A 5 lb cylinder in a gasketed locker is a common inside-cooking compromise. Under-chassis tanks with a fill box are the permanent fix.
  - **Where to carry it:** three real options. A hitch box keeps the swappable 20 lb cylinder and the cheap refills. A gasketed, vented plumber's locker inside holds a 20–40 lb cylinder (d_bertko). An under-mount tank behind the rear axle needs a US ASME tank (Manchester), mounting tucked high with a fill door, and an RV shop inspection.
- **Heater:**
  - **What to buy:** the van is gasoline, so a gasoline Espar or Webasto (Airtronic B2L/B4) fed from the Transit's tank avoids a second fuel tank. A diesel heater needs its tank outside or in a sealed locker.
  - **How to mount it:** seal the base gasket to flat floor steel, keep the exhaust joint below the floor and away from the slider, and fit a CO alarm.
  - **Size and exhaust:** 2 kW is enough for a 148″ low roof with the top down; an oversized heater idles and fouls. Get the altitude kit for the mountains. Mount it where it can be serviced (not a seat base), and use insulated ducting with two bends for quiet. Exit the exhaust on the driver side with ⅛″ drain holes at the low spots.
- **Water hookup:**
  - **Pump:** a 3 gpm pressure-switch pump, bypass type (Shurflo Revolution) since there's no accumulator, with a strainer ahead of it.
  - **Lines and fittings:** PEX-A or quality pressure tubing (no vinyl with band clamps), and brass quick-connects (Dixon DGH).
  - **Jug and warm water:** pulling the jug out to fill it avoids fill plumbing. Warm rinse water should come from outside (a propane heater outside, or the sous-vide trick).
- **Electrical:**
  - **System:** 12 V with LFP that has an internal BMS and low-temperature charge cutoff, and a 30–50 A DC-DC charger beside the house battery.
  - **Wiring:** tinned cable with hex crimps.
  - **Battery mounting:** a battery cradle through-bolted to the floor with a threaded hold-down, plus an extinguisher. Water is what cools a battery in thermal runaway.
  - **Electrical bay:**
    - **Battery fuse:** a class T or MRBF fuse right at the battery.
    - **Branch fuses:** each one about 1.25× its load and never above what its wire can carry.
    - **Grounds:** every negative through the shunt, and each dimmer's ground run back to the bus.
    - **Solar:** a double-pole breaker between the panels and the MPPT.
    - **Access:** a removable bolt-on face panel.
    - **Wire:** stranded only, with SEOOW for any 120 V.
  - **Cold and routing:** keep the LFP inside, with a heater or wrap so it can charge below 5 °C. One floor crossing is fine if it's a continuous run in a channel with no splices. Solar wiring goes through the CCV cap with a compression gland and a service loop for the lift.
- **Pop top in winter (#93383, a CCV 4-season top on a 144 low roof):** a 2 kW heater couldn't keep the upstairs warm at freezing. (The user's wife and son sleep upstairs, so lowering the top isn't an option for them; their 8 kW-rated outside heater has the reserve, plus liners and a CO alarm upstairs.) Others lower the top to sleep below about 40 °F, and Thinsulate the rear doors. Bear-country campgrounds in Montana and Wyoming often allow hard-sided campers only.
- **Ventilation under a full-length pop top:** the user's CCV top has the fan wiring pre-run, so a MaxxFan-class fan goes in the cap (user, 2026-11-29; model v63). It still needs a low inlet at the other end. Earlier advice, before that was known: with no steel roof for a fan, use a screened, gated floor vent in the slider step (about as large as the open window area), open pop-top windows, and a removable window fan. Ask CCV about a fan in the cap.
- **80/20 practice:**
  - **Parts:** one system for extrusion and fasteners, elastic stop nuts, and 2053-style spring-pin latches for stowed panels.
  - **Cutting:** clamp the work and use a 100-tooth non-ferrous blade with wax.
  - **Anchors and latches:** anchor the fixed section by the slider to the nearby tie-downs and seat threads. Southco M1 latches go directly in the slot.
- **Insulation:** Thinsulate everywhere, no Reflectix without an air gap, and plywood, EZ Cool or neoprene breaks between the 80/20 and the steel. Orton's floor stack is the template.
- **Floor and mounting:** use exterior-glue ply, sealed at every edge and slot, over ½–¾″ foam. Tie the tall cabinet's top to the wall ribs with 5/16″ rivnuts and angle, using wedge washers on the lean. Wall L-track goes on rivnuts; skip floor L-track under the permanent cabinets.
- **Water pump:** a bypass Shurflo on soft isolators, mounted to the floor frame, plus a small accumulator, which ends chatter at low flow. Use ½″ PEX-A with brass fittings. Sanitize the jug and wand regularly.
- **Latches:** plastic Southco M1 slam latches (M1-64 for ¾″ fronts), with full-extension slides rather than soft-close ones.
- **Seating:** keep only the factory forward-facing bench for passengers; side-facing seats are dangerous in a crash. The tall cabinet behind the bench works as a bulkhead.
- **Propane hose:** no hard copper in the van. Use a supported UL 21 hose to the quick-disconnect, leak-tested, and refill or exchange at a station rather than decanting.
- **Heater, more:** take combustion air from the frame rail and exit the exhaust behind a mud flap; aim the outlet low and toward the bed. A propane heater would empty the 20 lb cylinder in about 2 days of cold weather. No catalytic or Buddy heaters inside.
- **Heater install (round 13):**
  - The gas Transit's tank does have an aux port (Ford's kit CK4Z-9B210-A supplies the 90° fitting), but Faroutride found its 4 mm bore too small for the Espar and fitted Espar's standpipe instead (corrected in round 14; this came from a Sprinter thread).
  - Mount the dosing pump near the tank, use Espar's altitude kit, and fit the exhaust muffler.
  - Run 10 AWG for the glow-plug start (8–9 A), and keep the outlet duct (about 170 °F) away from foam.
  - Electric heat isn't realistic even with the 314 Ah battery.
- **Battery, more:** two 100 Ah self-heating LFP batteries rather than one 200 Ah, so a BMS failure doesn't kill the fridge.
- **The user's electrical plan (320 Ah, 2,000 W, 200 W solar):**
  - Wire the inverter straight to the battery through a class T fuse and switch, with short 2/0 tinned cable you crimp yourself.
  - The battery's continuous rating and BMS set the real inverter limit.
  - Make one negative bond to the chassis.
  - Solar alone is slow for 320 Ah, so add a 30–40 A DC-DC charger with an enable switch.
  - A battery inside the cabin rarely needs heating.
- **The user's heater (round 14):** a portable Hcalory Toolbox 2S Plus diesel heater, set outside when parked, ducted in at the bottom of the passenger-side D-pillar and up inside the pillar, behind the inner sheet metal, to an outlet at the top. That avoids every inside-install issue; what's left is keeping its exhaust away from its intake and the van, capping the port, and getting the warm air down to bed height.
- **Heater install (round 14, for a future fixed heater):** a gasoline Espar B4 runs clean to about 12,000 ft with no fumes at the slider (blutow). Keep the intake and exhaust short; a fuel smell means a combustion-air fault, not too short an exhaust. Mount it on the fuel tank's side if you can, a few inches off the wall for glow-pin service, on its plate over a 5″ floor hole with 2″ of air around the 300 °F+ exhaust. Hang the dosing pump on rubber or P-clamps, never zip ties.
- **Thermal breaks and anchoring (round 14):** hard breaks (FR4, G10 or dense ply) under bolted feet, not soft foam, which lets bolts lose preload. Seat-mount bolts are M12 class 10.9; replace them with 10.9, about 1″ longer per inch of floor added.
- **80/20 slides and beds (round 14):** keep slide bolt heads low-profile so they clear the moving member; leave about ¼″ of side play in long slides so the body can flex. 80/20 cabinets need no structural backs.
- **Pop top, round 15:** CCV offers a Maxxair fan in the cap (#55218), which answers the ventilation question: ask CCV whether yours has one or can take one. Point the solar plug or gland on the cap down or sideways; an upward-facing one corroded near the ocean and stopped all charging (#53631).
- **Mounting, round 15:** passenger-van builders anchor cabinets at the factory seat brackets plus wall PlusNuts, so the van can go back to seating (#46004). Carriage bolts in the 80/20 slot with elastic stop nuts tie rails to the wall (#7757). Let one end of long members float in slotted holes. Paint every hole you drill before fitting hardware.
- **Round 16:** under-floor foam needs wood or hard blocks at the edges and under every through-bolt, or it crushes (#121972). Run the roof fan on low exhaust all night in the cold (#125249); pulling its fuse resets a MaxxFan stuck on a green light (#111755). Screw the solar gland down as well as sealing it, since stiff cables lever it up (#97796). NFPA 1192, as marklg reads it, wants two propane locker vents (top and bottom, 0.5 sq in each per 7 lb) and doesn't list a rear wall or bumper as an outside mount (#119642).
- **Round 17:** set panels ⅛″ back from the 80/20's face on clips, not in the slot, to stop rattles (#53977). An inlet for the cap fan can be a gated floor vent or the body's rear-corner pressure vents with their flaps removed (#14979). Plastic fan flanges can crack after years; Eternabond fixes it (#23817). Check that the wall stiffeners are glued before insulating (#17877).
- **Round 18:** for the son's car seat, the only forum answer is the factory forward-facing bench (#22790), which matches the model's legroom check; no one recommends a side- or rear-facing child seat. A Y-valve on a heater's intake lets you mix fresh and recirculated air for drying wet gear in the cold (#52317). Never hold a heavy panel on with VHB alone; bolted feet or a frame with Dicor over the edges is what lasts (#121159). A second fuse block near a cluster of loads cuts wiring (#122616). Thinsulate goes in before wiring, with ½″ clearance and grommets where wires pass metal (#91524).
- **Round 19:** a CCV installer's side-by-side with Sportsmobile (#77350) gives the CCV upper bed on a low-roof *Sprinter* as 54 × 80″, 66″ from the floor to the bed boards; the Transit's will differ, so measure yours (the model still uses a 53 × 76″ placeholder). Parents on the forum have long put small children in upper bunks or cab hammocks, always with a barrier on the open side (#16698). A 12 V heated mattress pad on its lowest setting kept Graphite Dave warm at 39 °F and used less battery than heating the van, because the fridge ran less (#20383). Individually switched warm-white reading lights at each bed (#11782). The MaxxFan Deluxe lid can rattle at speed; felt pads under the lid, or driving with it open, fix it (#63994).
- **Round 20:** on an 80/20 bed frame, use gusseted (4-hole) corner brackets where people climb in, because plain L-brackets loosen there over time (#110902). Leaving an inverter on overnight with no load cost Graphite Dave 7% of a 255 Ah battery; switch it off when not in use (#37613). Bare metal on the rear doors and window frames leaks heat; curtains and window covers make a big difference (#13642). Insulation everywhere beats extra-thick insulation in a few places, and shiny barriers do little without an air gap (#120415). Passenger-van owners with small kids like all the glass and found it fine to 15–20 °F with covers (#74815).
- **Round 21:** for shore power, a small standalone LiFePO4 charger is enough (a 10 A AC charger puts back about 100 Ah an hour at 12 V, per SSTraveler); old RV converters won't fully charge lithium (#137893, #108386). Strap a fridge down at four corners with turnbuckles to eyebolts through the frame (#56574). Through-bolts get fender washers or backing plates under the floor, and stainless resists road salt (#69459, #97754). Factory dome lights are switched on the ground side, so add-on lights wired to them need that in mind (#57842).
- **Round 22:** a Transit owner with child seats put a Transit double seat in his conversion with the belt retractors on the aisle side so the buckles are easy to reach (#116292); keep your son on the factory bench and check the buckle side is reachable with the car seat in. Reflectix with a sealed air gap behind it traps moisture; don't build one (#63579). Fixed slider glass is preferable to a venting window, since slamming the slider pounds vent mechanisms (#85441).
- **Round 23:** Renogy-type LiFePO4 batteries with prismatic cells are best mounted upright; never upside down, and check the maker before mounting one on its side (#117411), which matters for the Reserve Mini in the electrical bay. Keep cabin lights off the factory (starting-battery) circuit (#121010). A passenger van with lots of glass and no covers wants a bigger heater; with good covers a 2 kW keeps a 144 warm to about 0 °F (#143498). Two smallish kids can sleep on a removable platform over the cab seats (#77971).
- **Round 24:** for a child seat, use a factory-engineered seat and belt as one unit (a Transit 31″ or 36″ double on ½″ bolts through the floor rails with ¼″ backing plates under the floor, per gltrimble), not a belt retrofitted into a homemade bench; FMVSS asks 3,000 lbf per lap-belt anchor (#140013). The Orion XS 50 is about 98.5% efficient and barely warms, but give it some airflow (#140183). A MaxxFan must be fully open or fully closed while driving, or its gearbox breaks (#99453).
- **Round 25:** a hot spot at a fuse or lug under load is almost always oxidation or a poor crimp; one owner's "low battery" beeps came from a corroded fuse face (#124007). Use the battery monitor's temperature relay or a thermostat-driven Victron BatteryProtect to stop charging below freezing if a battery has no built-in cutoff (#61672); your self-heating Renogy has its own. A rigid panel on a fiberglass top can make the roof drum at highway speed; foam pads between panel and roof fix it (#113381), worth knowing for the CCV cap.
- **Round 26:** condensation drips from the cab headliner and dome light on cold nights with two people breathing and a heater running; insulate above the headliner, seal its edges, and keep air moving (#91875). Lights that flicker when a heater starts point to a shared, undersized wire, not the lights (#107104). Pick lights by task and put switches where you'll be lying or standing (#63619). A Transit 31″ double from a parts seller is about $220–250 and leaves more aisle than the 36″ (#91452).
- **Round 27:** living in a van in a damp climate needs real air exchange (roughly 10 air changes a day per Midwestdrifter) plus heat; let the heater heat and the fan exchange air rather than relying on one for both (#116429). The inverter's case still needs a ground to the chassis even off-grid, and a Renogy inverter/charger may not do the neutral-ground bond the way Victron does (#133619). A fridge on a cigarette-lighter socket can throw low-voltage faults under compressor start; wire it straight to the fuse block (#97108).
- **Round 28:** a LiFePO4 bank charging at about 13.6 V is normal; it only reaches 14.4 V near full, so judge charging by amps (#88798). Join two water tanks low with a ½″ balance line and vent each to a high point (#117266). The strongest tie points in a passenger van are the factory seat anchors; through-bolts into box members need an access hole, not a crushed box (#53089). Minicell foam under the floor ply damps road noise (#126741).
- **Round 29:** a long DC-DC input cable can drop enough voltage that the charger thinks the engine is off; size it for drop and use the Engine Run signal (#119856). Wire-size charts mean the round trip (#73243). Snug a pump's mounting nuts only until the rubber starts to squash (#29115); hein rates the larger Jabsco accumulator above the small Shurflo (#86260). If a cable is warm under load, it's too small (#148531).
- **Round 30:** the Victron Orion XS's terminals take 4 AWG at most, so the model's DC-DC note now says 4 AWG fine-strand with ferrules (or 2 AWG joined to short 4 AWG tails near the charger) (#136753). Use flexible hose, not PEX, right at the water pump (#87978). An insulated curtain only works if it seals all round (#111935). Foam tiles or a foam-backed liner fix a cold floor without tearing it up (#116058).
- **Round 31:** an inverter turns roughly 10% of its load into heat, so a closed inverter bay needs a fan under heavy loads (#107472). Fuses belong upstream at the bus bar (#104598). Check which battery each 12 V socket runs from on a dual-battery van (#73117). Keep outside lights low and warm for dark-sky neighbors (#117324).
- **Round 32:** use a potable-rated flexible hose at the pump; cheap clear vinyl makes water taste of plastic (#90823). Size a breaker about 25% over the load: 70–80 A at CCP2 for the Orion XS (#97553). Minicell under ¾″ ply makes a silent floor where slat lattices creak (#82499). Check every load's polarity before connecting a LiFePO4 battery (#86427).
- **Round 33:** a cable with a battery at each end needs a fuse at both ends (#141880). Zinc-rich cold galvanizing on drilled hole edges stops rust where paint won't hold (#125915). A self-heating battery's heater bypasses the shunt, so winter state of charge reads high (#107452). Magnetic outside screens on the front door windows pair with a slider screen for bug-free cross-flow (#126606).
- **Round 34:** ferrules may not fit the Orion's terminals; ring-cut and twist fine-strand cable instead (#127102). Bonded aluminum pads (Click Bond epoxy) hold a solar panel on a fiberglass top without holes (#115844). The van's metal is the only vapor barrier; never add another (#62107). A rear-door vent pulls in dust and fumes while driving (#47508).
- **Round 35:** an open slider can roll shut on a 5° slope at a touch, a crush risk with a toddler; strap or stop it (#6815). Battery amp-hours set run time, but its continuous current sets what inverter it can run, and a cold inverter switched on can trip a BMS (#114001). One fuse sized to the wire protects a run; a second adds nothing (#98728). A $20 12 V seat-heater pad works as a bed warmer at about 100 W (#97620).
- **Round 36:** power a heater from the house battery on 10 AWG, never the starting battery (#127098). A fixed 12 V supply never charges a starting battery; it needs 12.7 V or more (#115906). Cheap MC4 pins pull back and arc; leave slack and use factory crimps (#124032). Expect water on the floor; open channels let it drain (#106335).
- **Round 37:** use pure copper wire, not copper-clad aluminum, and ring or Anderson terminals rather than spades on a fridge circuit (#107780). On the Transit the body holes already suit PlusNuts; use a drill stop (#108997). Avoid holes in the body skin for outside lights (#114697). Set a shunt's charged voltage just under absorption, or solar fakes "full" (#110971).
- **Round 38:** cheap surface-mount breakers nuisance-trip run hot near their rating; use a fuse or a continuous-duty breaker for continuous loads (#116110). Take the inverter's fuse and cable size from its own manual (#66283). Roof bows only hold the skin; never hang a hammock from them (#90741). Never rely on VHB alone for solar panels (#86202).
- **Round 39:** an upper bunk needs at least room to roll over, and about a metre lets you sit up (#123638). Put a DC-DC charger near the house battery so the long run is on the input (#128927). On a curved fiberglass top, use short corner brackets that each sit on a flat spot (#91537). Don't remove factory under-floor struts (#33136).
- **Round 40:** big inverter loads on a low battery while a heater starts can trip a BMS (#127425). Set the solar controller to the battery maker's values; a generic 15.5 V limit trips cell protection (#121577). A lithium jump pack beats jumping from the house bank (#91262). Rubber under a heater's pump and a better intake filter quiet it (#127320).
- **Round 41:** exhaust at the ceiling on low all night cuts headliner condensation (#129053). Electric floor heat warms feet, not the van (#107295). A pump that won't shut off usually means a leak or a pressure-switch setting (#123814). A microswitch alarm can warn if a vent or top is up when you start driving (#138262).
- **Round 42:** inverter outlets go on GFCI with supported splices; 120 V can kill where 12 V pops a fuse (#69077). Bond only the green wire to the body on shore power (#101639). A fuse block's feed must be sized for the total load (#37115). Bed lifts and retractable beds cost far more design effort and sweep space than they look (#142077, #126664).
- **Unread leads:** Write-Ups (forum 119) are finished. Forum 5 by views is read through page 653 (the last page). The next round goes to forum 5 from page 533 (list 4 pages at a time; 8 timed out), then tag pages.

## Round 2 (2026-11-29, 3:26 AM PT): no threads read
- **Why:** the user's computer was offline, so Claude in Chrome couldn't be reached. Without the logged-in browser, Sprinter-Source sends thread pages and thread archives back to the forum index (guests can't read threads), and forum list pages show only a "latest" sidebar.
- **Found for the next round instead:** a web search restricted to the site turned up these unread threads (none are cited yet). Read them first when Chrome is back:

| Topic | Thread |
|---|---|
| Pop tops | #41872 "Raise the Roof"; #6509 "Poptop-Sportsmobile only?"; #2069 "Andys Pop-top" |
| Water and outdoor hookups | #27480 "Fresh Water fill from pump"; #42714 "Shower module"; #59383 "Quick Connect Hose Adapter?" |
| 80/20 | #75391 "80/20 drawer latches"; #43282 "Escape Pod adventure van" build |
| Ventilation | #42208 "Maxxair fan location opinions (144)"; #77914 "Fan placement and ventilation" |
| Heaters | #125621 "Botched Chinese Diesel Heater Install"; #64853 "Diesel Heater Under Passenger Seat Floor"; #11250 "Espar D2 heater installation question" |
| Passenger-van anchoring | #8481 "Stronger way to install bench seats"; #39367 "A convertible Sprinter" |
| Insulation | #108466 "Insulating Wall/Ribs"; #56307 "Insulation and moisture mitigation"; #51875 "Reflectix and Thinsulate SM600L" |

- **CCV pop top (outside the forum):** a 2015 Transit listing on The Van Camper describes a Colorado Camper Van 8 ft pop-up with an electric lift (switch or remote), four-season insulated canvas, zip-out linings, screened or clear window panels and removable panels that make a second berth. The model's v37 top follows that look.

## Round 3 (2026-11-29, 4:11 AM PT): no threads read
The user's computer was still offline, so Claude in Chrome couldn't be reached, and guests can't read Sprinter-Source threads. The round 2 reading list above is still the first thing to read when Chrome is back.

## Round 4 (2026-11-29, 4:56 AM PT): no threads read
Chrome was still unreachable (the user's computer is offline), so no Sprinter-Source threads could be opened. The round 2 reading list is still first in line.

## Round 5 (2026-11-29, 5:41 AM PT): no threads read
Chrome was still unreachable, so no threads could be opened. The round 2 reading list is still first in line.

## Round 6 (2026-11-29, 6:26 AM PT): no threads read
Chrome was still unreachable, so no threads could be opened. The round 2 reading list is still first in line.

## Round 7 (2026-11-29, 7:11 AM PT): no threads read
Chrome was still unreachable, so no threads could be opened. The round 2 reading list is still first in line.

## Round 8 (2026-11-29, 7:56 AM PT): no threads read
Chrome was still unreachable, so no threads could be opened. The round 2 reading list is still first in line.

## Make-up scrape 1 (2026-11-29, 8:25 AM PT): the round 2 reading list, 18 threads
The user reopened Chrome at 8:20 AM. These are the 18 threads queued in round 2, read in their logged-in Chrome (first page, plus the last page and page 2 of longer threads, ranking replies by reactions and topic keywords).

### Pop tops
- **#41872 "Raise the Roof"** (2015): a T1N owner asks about swapping a low roof for a high one.
  - **OrioN:** the cross rafters between the pillars only hold up the roof skin. The perimeter frame carries the structure, which is what makes roof cut-outs possible.
  - **220629:** pop-top installs he saw had serious issues.
  - **Onefin:** Fiberine makes fiberglass van tops.
  - **For this build:** the CCV top relies on the roof's perimeter frame. Inspect how CCV reinforced the opening edges before hanging anything from the roof ribs.
- **#6509 "Poptop – Sportsmobile only?"** (2009–13):
  - **SYCO GT quotes Sportsmobile's method:** the front rib over the cab and the rear rib stay; the sides and rear of the cut-out are framed with 14 ga steel bolted to the roof. That frame supports the optional bed and is the base for the top.
  - **Diamondsea:** the Sprinter is a unibody, so the roof structure helps keep the body stiff.
  - **WanderOften:** 80+ nights a year in a Sportsmobile pop-top Sprinter with no stiffness issues. Upper bunks are tight for two.
  - **For this build:** ask CCV what framing they used around your full-length opening (steel perimeter or not). Avoid adding loads to the top's frame from the 80/20 cabinets unless CCV approves.
- **#2069 "Andy's Pop-top"** (2007–12): Doktor A's DIY Sprinter top.
  - He used a lengthened Vanagon fiberglass top with an added front bulkhead and an extensively modified lift mechanism.
  - He added inner and outer superstructures to reinforce the roof and the new opening, plus an inner rear superstructure as a solid mount for the rear scissor hinges.
  - Solar went on a stacked slide-out array in the short roof section behind the top.
  - **jackbombay:** gas-strut kits come in 3 strengths, chosen by roof load.
  - **For this build:** if you ever add solar on a full-length top, the struts or lift must be sized for the extra weight.

### Water and outdoor hookups
- **#27480 "Fresh water fill from pump"** (2013):
  - **geoff74:** a **Shurflo 4008** (55 psi, 7.5 A) pumping from a container through a garden-hose quick connect filled a 40 gal tank at about RV-tap speed, against a fill valve with about 25 psi back pressure.
  - **chromisdesigns:** check the pump's curve against the lift height and back pressure.
  - **For this build:** a 4008-class pressure-switch pump has plenty of pressure for a quick-connect spray port and wand from the 11 gal jug. 7.5 A means a 10–15 A fused circuit.
- **#42714 "Shower module"** (2015–19): zeidwh built a removable shower in **1010 80/20** that hangs on L-track, inside or outside.
  - It has an Eccotemp L5 instant water heater, a Flojet pump and filter, and a 10 ga 12 V plug cord with an inline fuse, fed from 5 gal jerry cans.
  - The cage is open for ventilation, with the pump below the heater.
  - radair603 copied it on a stand.
  - **For this build:** the same idea fits the wash-up hookup. A small 80/20 frame holding a pump and an optional propane tankless heater can clip to the fixed section's end and be carried outside. Run propane heaters outside only.
- **#59383 "Quick connect hose adapter?"** (2017):
  - **Recommended:** Dixon DGH7 brass quick-connects (200 psi, no leaks), Eley brass connectors, and Gilmore quick connects.
  - **Tips:** a Y with shut-off valves at the source. Clean crusty brass disconnects now and then.
  - **For this build:** brass garden-hose quick-connects (Dixon DGH-class) on the hookup and the wand hose. Snap the hose ends together when coiled so they don't drip.

### 80/20 and drawers
- **#75391 "80/20 drawer latches"** (2019–24):
  - **GeorgeRa:** 13 Southco latches, none vibrated open. Southco **M1 flush-pull latches** catch directly in the 15-series slot, and come in several grip depths to suit ½″ HDPE or ply fronts.
  - **Graphite Dave:** in his Transit, the Southco latches rattled where the plastic latch met the metal clip, so he swapped the clip for 3/8″ rubber. His drawers run on a wood center guide instead of ball-bearing slides.
  - **grasslands_garage:** latch only the top drawer to the 80/20 rail and latch each drawer to the one above it.
  - **HighPockets:** McMaster 1659A15 is a $2.51 latch alternative.
  - **For this build:** Southco M1 latches into the 1515 face rails (next backlog item). Pad the strike with rubber if it rattles.

### Ventilation
- **#42208 "Maxxair fan location opinions (144)"** (2015–21):
  - **Inertiaman:** a closed Maxxair stands about 5″ above the roof. Cut with a jigsaw, ±⅛″ is fine because the flange covers it, and use a ~17″ ply shim ring with a 14″ opening. He put the fan up front for propane cooking.
  - **GeorgeRa:** fan at the rear with the front windows open gives excellent ventilation.
  - **For this build:** with a full-length CCV top there's no steel roof left for a Maxxair. Ventilation has to come from the top's canvas windows, any vent CCV builds into the cap, and the van's side windows. Ask CCV whether the cap takes a fan.
- **#77914 "Fan placement and ventilation"** (2019):
  - A fan near the front pulls weakly with everything closed. You need a matching inlet at the other end; a fan sucking against a sealed van moves little air.
  - **gltrimble:** one central Maxxair at 10–30% plus one front vent opening is enough.
  - **GSWatson:** two fans (push/pull) or a fan plus a rear vent.
  - **For this build:** when cooking on the Roam case inside, open a canvas window at one end of the top and a window or the slider at the other end, so air flows across the stove.

### Heaters
- **#125621 "Botched Chinese diesel heater install"** (2023–25): a "semi-pro" install smelled of burnt rubber.
  - **JackJHammer:** the combustion hoses were attached inside the cabin; exhaust leaks at that joint get drawn into the cabin intake.
  - **Airtime:** the heater sat over a ribbed floor area, so it couldn't seal. Mount it on a flat area (under a seat) with the gasket sealed to the steel.
  - **spaner:** use the small-bore hard fuel line, with the pump nearer the tank, and red high-temp sealant.
  - **vreihen:** turret mounts exist for passing through wood floors.
  - **Midwestdrifter:** Planar heaters are a cheaper, reliable alternative to Espar and Webasto.
  - **For this build:** mount on flat steel (or a turret through any subfloor) with the exhaust and intake joints outside. Planar is the value pick.
- **#64853 "Diesel heater under passenger seat floor"** (2018):
  - **Skippy and Emu:** a 2 kW Belief heater has run 2 years under a T1N passenger seat. He wrapped the outlet duct to cut heat loss under the swivel and drilled a 50 mm inlet hole in the seat base.
  - A dedicated small fuel tank can live inside under the bed.
  - Cycling mode uses more power, because the glow plug draws a lot on each restart.
  - **For this build:** under the factory bench (or the passenger seat) is the natural spot.
- **#11250 "Espar D2 heater installation question"** (2010):
  - Don't draw fuel from the very bottom of a tank (water and sludge). A separate small tank works for biodiesel or a gas van.
  - Under-seat mounting is quiet. A step-well mount can foul the door.
  - Route wiring through the factory under-seat grommet, away from the exhaust.
  - **For this build:** our Transit is a gas van, so a diesel heater needs its own small tank or a gasoline heater (Espar/Webasto make them).

### Passenger-van anchoring
- **#8481 "Stronger way to install bench seats"** (2009–23):
  - **Nautamaran:** found a bench held only by thin metric nuts welded into the floor pan. He welded 3/8″ plates to the frame box, which meant dropping the fuel tank.
  - **lindenengineering:** don't fit seats where the floor has no structure underneath.
  - **For this build:** the factory bench is on the passenger van's reinforced mounts, so keep it there. Use those same mounts for cabinet anchors rather than adding new holes in plain floor pan.
- **#39367 "A convertible Sprinter"** (2015):
  - E-track on the walls for the bed platform and cargo.
  - Drawers rattled only when empty.
  - The pump on a shelf above the water containers.
  - A 127 Ah house battery under the passenger seat, with the inverter and charger in a console.
  - **For this build:** use L-track or E-track on the walls if the van has to switch back to cargo. Plan to soak up drawer rattle with felt or latches.

### Insulation and thermal breaks
- **#108466 "Insulating wall/ribs"** (2022–24):
  - **99sport:** ¾″ polyiso over the roof ribs as a thermal break, held with magnets, with nylon spacers where panels bolt through so the foam isn't crushed.
  - **j.gerber:** a layer of EZ Cool foam between the ¾″ ply furring and the steel made a difference you can feel.
  - **kcshoots:** stuff Thinsulate through the ribs.
  - **GSWatson:** ¼″ good ply or neoprene pads at the rib contact points.
  - **99sport:** radiant barriers belong outside (white paint, solar panels with an air gap), not inside the van.
  - **For this build:** EZ Cool or neoprene pads between the 80/20 wall rails and the ribs, nylon or FR4 crush spacers at bolts, and Thinsulate in the ribs.
- **#56307 "Insulation and moisture mitigation"** (2017):
  - **hein:** Thinsulate SM600L is R 5.2 and needs no separate sound deadening.
  - **ptheland:** ventilation is part of moisture control.
  - **For this build:** Thinsulate plus good airflow beats chasing a perfect vapor barrier.
- **#51875 "Reflectix and Thinsulate SM600L"** (2016–24):
  - **hein:** Thinsulate fiber side against the skin, then optional Low-E SSR (preferred over Reflectix) before the panels. Both pass FMVSS-302 flammability.
  - Low-E and Reflectix need an air gap to do anything.
  - Havelock wool is an alternative.
  - **For this build:** skip Reflectix unless there's a real air gap behind the panels.
- **#43282 "Escape Pod adventure van" build** (12 pages, 2015–16):
  - Flanged L-track holds down sound and heat insulation layers on the floor and holds the wall panels, so the cabinets are modular and removable.
  - Victron solar controller and inverter.
  - One layer of Thinsulate: two layers lose loft and the air gap a Low-E layer needs.
  - **For this build:** L-track floor anchoring keeps cabinets removable, which suits the passenger van.

### Takeaways for the model and docs
- **Next backlog candidates:**
  - Southco M1 latches on the drawer fronts (already listed)
  - a removable 80/20 pump/heater module for the outdoor wash-up
  - a gasoline-heater option, since the van is gas
- **Ventilation needs rethinking for the full-length top:** there's no steel roof left for a Maxxair. Ask CCV about a fan in the cap.

## Round 9 (2026-11-29, 8:41 AM PT): 18 threads
Source: forum 5 (RV & Conversions Talk) sorted by views, pages 61–72 (about 240 titles). Titles were filtered by topic and against IDs already cited, then 18 threads were read in the user's Chrome.

### Water and the outdoor hookup
- **#56298 "Fresh water pump selection"** (2017–18), for a 5 gal jug system:
  - **GeorgeRa:** a 3 gpm Shurflo is smooth with no accumulator when there are 8′+ of ½″ flexible tube to the outlet (the tube buffers pulses). Put a strainer ahead of the pump. His pump sits in the bottom of the B-pillar.
  - **HuckFinn:** Flojet 03526-144A, 2.9 gpm, 50 psi, about $45, self-priming and fairly quiet.
  - **Graphite Dave:** a Topsflo TS5 solar centrifugal pump is silent and drains through. It needs a switch and a bleed back to the tank.
  - **Goofy foot:** a portable 13 gal "Big Kahuna" shower with two sprayers, one for the back doors and one for the side door.
  - **For this build:** a 2.9–3 gpm diaphragm pump with a strainer. A few feet of ½″ hose between the pump and the hookup port can stand in for an accumulator.
- **#79362 "Water inlet ideas help"** (2019–24):
  - **marklg:** every quick disconnect eventually leaks, and a disconnected hose drains back through its fitting.
  - **hein:** an inside fill overflows when you forget it. He uses pressure fill through a 3-way valve on the pump suction.
  - **Graphite Dave:** fills inside the slider door with a Milton radiator fill valve at the hose end, and the system is never pressurized.
  - **GeorgeRa:** never push city pressure into an unvented tank; it can burst.
  - **For this build:** the jug comes out to be filled, so there's no fill plumbing at all. That's a point in favor of the jug. Put the quick-connect on the outside face and add a drip tray under it.
- **#104302 "Shurflo water pump won't turn off"** (2021):
  - The Shurflo 4008's pressure switch shuts off at about 55 psi, and its bypass opens at about 40 psi, full at about 62.
  - Shurflo's fix for a mis-set switch: back the screw all the way out, then turn it in 9½ turns.
  - **elemental:** a bypass ("Revolution") pump suits a tiny system with no accumulator.
  - **For this build:** a bypass-type Shurflo is the right pick for a spray wand with no accumulator. Note the 9½-turn reset.
- **#91632 "Propane hot water heater inside van?"** (2020–21):
  - **umamiman:** "vent-free" tankless heaters with an ODS still dump their exhaust inside.
  - **marklg, citing NFPA 1192:** a non-vented heater is acceptable only if it can run only with the door open, drawing outside combustion air and not exhausting inside.
  - **Graphite Dave:** a sous-vide stick in a 14 qt Igloo cooler with a 12 V submersible pump makes a portable warm shower with no propane.
  - **For this build:** a warm-rinse option for the wash-up must sit outside on the ground, or use the sous-vide/cooler trick. Never run a propane water heater inside the van.

### Electrical
- **#113638 "Alternator charging limiter"** (2022–24):
  - **blutow:** only a DC-DC (B2B) charger precisely controls the charge current.
  - **autostaretx:** a "thin wire to limit current" just makes a resistor that heats up, so don't.
  - **borabora:** holding about 13.8 V reduces charge current but skips cell balancing.
  - **For this build:** use a DC-DC charger sized well under the Transit alternator's spare capacity (as the earlier notes say).
- **#64057 "Low temp cut off for lithium charging"** (2018): the BMS handles the cold cutoff. Victron's Cold Charge Disconnect kit opens a relay for every charge source. One owner ran an LFP bank to −4 °F with charging blocked.
  - **For this build:** pick an LFP battery whose BMS has low-temperature charge cutoff, or add a cold-charge relay.
- **#140820 "Choosing a house system battery voltage"** (2025, 5 pages):
  - **blutow:** chose 12 V because the gas heater, fridge and Maxxfan are 12 V-only.
  - **Midwestdrifter:** under about 1.5 kW of charging and 3 kW of output, higher voltage buys little. 48 V pays off above about 10 kWh and 8 kW.
  - **sprint2freedom:** with 24 V you lose house-to-engine jump starts, and there's no 24 V Maxxfan.
  - **For this build:** 12 V is the right call. The NRX 80C, a gasoline heater and the lights are all 12 V.
- **#93921 "Can I wire two DC fuse blocks in series?"** (2021): feed the second block from a fused output of the first, or wire both blocks in parallel from the bus. Size each feed wire for that block's total possible load (hilld's example: 80 A + 40 A in series needs 2 AWG to the first block).
  - **For this build:** one 12-way fuse block is likely enough. If you need a second, feed it from a fused output of the first.
- **#94324 "Conduit suggestions for van build?"** (2021–25):
  - **hein:** Smurf tube (ENT) for every 120 V run, with grommets through metal and edge guard on metal edges.
  - **Airtime:** ENT is rated to about 50 °C ambient.
  - **marklg:** split loom isn't listed for 120 VAC.
  - **Graphite Dave:** SOOW cord needs no conduit.
  - **For this build:** run 12 V in split loom along the 80/20 slots (or T-slot covers). Any 120 V goes in SOOW cord or ENT, never bare in the frame.

### Passenger van specifics
- **#95637 "Permanently insulating passenger Sprinter windows?"** (2021):
  - Don't spray-foam onto glass; it warps panels and makes glass replacement miserable.
  - A second pane without a sealed gas fill fogs. Use a sealed acrylic or polycarbonate inner pane with a breather hole, or insulated shades.
  - Plasti-dip the glass black behind any panel.
  - **For this build:** the passenger van keeps its windows. Use insulated covers on the windows behind the cabinets, painted black behind any panel.
- **#56347 "Wiring question swapping passenger bench for single OEM seat"** (2017–22): the seat harness carries belt-pretensioner and occupancy wiring.
  - Disconnect the battery and wait 5 minutes before touching seat or airbag wiring.
  - **For this build:** the factory 2-seat bench stays, so don't cut its harness when building the tall cabinet behind it.
- **#71903 "How to attach ¼″ ply to slider door?"** (2018–21): rivnuts (M6/M8) in the factory push-pin holes, stainless truss-head screws, and the factory panel as a routing template.
  - **marky:** use US hardwood-core ply (Appleply) rather than Baltic birch.
  - **For this build:** the slider's inner panel can be ply on rivnuts in the existing holes.

### Ventilation (the full-length pop top makes this matter more)
- **#69395 "Flettner wind powered vents vs Maxxair?"** (2018–26):
  - Passive wind-driven roof vents are silent while driving.
  - **yetiuk:** a small 19–67 cfm computer fan in a roof duct ran 6 months continuously and kept condensation away.
  - **For this build:** with no steel roof left for a fan, a small DC fan in the CCV cap (if CCV allows a hole) or in a window vent would handle condensation.
- **#66812 "Aftermarket windows & ventilation"** (2018):
  - **Midwestdrifter:** cross-ventilation needs a big vent area in light winds; a fan does the moving.
  - **Dannyboyski:** a closable floor vent with a car air filter pairs well with a roof fan.
  - **For this build:** open the pop-top windows at one end and the slider at the other, and consider a floor vent.
- **#101212 "Floor vents"** (2021–22):
  - **OrioN:** a floor vent plus a roof vent convects without running the fan. He mounts a Ventline vent on the slider-step fascia.
  - **hein:** a dust-collection gate valve closes the vent.
  - **sprint2freedom:** use a chew-proof fine screen against mice and mosquitoes. Check what's under the floor before cutting, and stay away from the exhaust.
  - **For this build:** a gated floor vent in the slider step riser feeds cool air up and out through the raised top.

### 80/20 and mounting
- **#89688 "Platform bed options – L-track vs 2x4"** (2020–26):
  - L-track on rivnuts or bolts into the ribs is plenty strong.
  - **ckid:** set a plusnut every 8″, with the track in full contact with a horizontal rib.
  - Double-stud L-track fittings bolt to aluminum angle.
  - **For this build:** L-track with double-stud fittings is a removable alternative to bolting the 80/20 wall rails.
- **#82161 "80/20 roof rack"** (2020–21):
  - **mbsprinter:** 80/20 1575 rails (max 102″ length), tapped ¼-20 with stainless bolts from inside, on ¾″ Dicor tape.
  - **Danga:** 1 mm rubber glued under the extrusion with Sudal T-Rex.
  - **For this build:** not needed with the full-length top. If CCV fits rails on the cap, 80/20 rails could carry an awning.
- **#42572 "Headliner storage/cabinetry attachment?"** (2015–16):
  - **GeorgeRa:** pulled the headliner to set rivnuts in the ceiling ribs plus an 80/20 1.5×0.75 mounting bar. High-roof maximum roof load is 330 lb.
  - **psuggmog:** compression posts through the headliner so mounting doesn't crush it.
  - **For this build:** the tall cabinet's top ties to the roof ribs or pop-top frame. Use compression spacers through any trim.

## Make-up scrape 2 (2026-11-29, 9:04 AM PT): 18 threads
Source: the rest of the forum 5 "most viewed" list, pages 61–72. These are titles that round 9 didn't read.

### Electrical
- **#96742 "Any problem connecting house battery directly to alternator?"** (2021):
  - **Midwestdrifter:** the diagram is fine if you fuse right at the LFP bank. Switch the relay from the alternator's D+ signal. The voltage settings on standard automatic charging relays don't suit LFP.
  - **autostaretx:** an alternator whose sense wire is at the start battery can overshoot when you tap it directly.
  - **3Play:** a 2/0 cable straight from a 220 A alternator, sleeved in PEX.
  - **Graphite Dave:** 300 W of solar and a 255 Ah AGM have covered his needs for 9 years.
  - **For this build:** stick with a DC-DC charger off the start battery (simplest on a Ford). If you ever tap the alternator directly, fuse at both ends.
- **#98376 "Do I really need a 3,000 watt inverter charger?"** (2021):
  - **blutow:** check the battery's continuous discharge rating as well as its amp-hours.
  - **45Kevin:** 12 V loads don't go through the inverter.
  - **Kajtek1:** cheap "3000 W" inverters ship with undersized #8 cable and overheat.
  - **cobratom:** a bigger inverter/charger buys charge rate (Samlex EVO-3012 charges at 130 A) and a 30 A transfer switch.
  - **For this build:** with no interior kitchen (cooking is on the Roam case's stove) and a 12 V fridge, a small inverter (1,000–2,000 W) or none is enough. Spend on battery and solar instead.
- **#115702 "Electrical System Design"** (2022):
  - **blutow:** an abrupt BMS cutoff can spike and fry an alternator. A small AGM on the alternator side is the accepted, if clunky, fix.
  - **Midwestdrifter:** 12 V LFP batteries in series drift out of balance.
  - **Graphite Dave and colddude:** a vehicle-powered inverter feeding the house charger, an approach Dave carried from his Sprinter to his Transit, avoids heavy cable runs and alternator worries.
  - **gltrimble:** a Balmar regulator with load reduction.
  - **For this build:** a DC-DC charger with a proper input avoids the BMS-cutoff spike problem. Dave's inverter-charger method is the low-risk alternative on the Transit.
- **#81763 "Help setting up LiFePO4 system w/ Victron components"** (2019–20):
  - BMV-712 synchronization settings.
  - **Midwestdrifter:** a 170 Ah LFP battery draws about 45 A at mid charge. More than 60 A for over 30 minutes stresses a stock alternator.
  - A Victron BatteryProtect, driven by the BMV, can cut charging.
  - **For this build:** a 30–50 A DC-DC charger is gentle on the Transit's alternator and charges a 100–200 Ah bank well on a day's drive.
- **#32441 "Wire size from alternator to inverter"** (2014):
  - Tinned marine cable, hex crimps and adhesive-lined heat shrink.
  - Don't use speaker wire or solid wire in a vehicle; vibration breaks it.
  - **For this build:** tinned, finely stranded marine cable and a hex crimper throughout.

### Heaters
- **#43211 "Espar D2 location advice"** (2015–16):
  - **sprocket3:** a bracket above the floor stops the base gasket from sealing. Mount it on flat sheet metal.
  - **GeorgeRa:** CO risk comes from exhaust re-entering through openings, or from a leak at the exhaust joint if that joint isn't below the floor.
  - **Inertiaman:** heat spreads evenly in a van, so an under-seat location is fine.
  - **Daybreak Express:** a Webasto AirTop 2000 under the passenger bench, with Thinsulate.
  - **For this build:** under the factory bench, sealed to flat floor steel, with the exhaust well away from the slider and windows. A gasoline Espar or Webasto suits the gas Transit.
- **#99616 "Espar S2: diesel smell from heater"** (2021–24):
  - The cabin air side and the combustion side are separate, so smells come from a broken base gasket, an exhaust leak under the van, a fuel-line leak, or the seat base pulling a vacuum.
  - Run a CO detector regardless.
  - **For this build:** seal the base gasket, keep the fuel lines short and hard, and fit a CO alarm. You need one anyway for cooking inside.

### Ventilation
- **#40765 "Window 12 V vent fan – removable"** (2015–20):
  - A 5″ computer fan moves about 225 cfm at 3.6 A but is loud (65 dB). Quiet fans move less.
  - A window insert with bug mesh and a fan gives cross-ventilation.
  - **Kevin.Hutch:** a factory step vent rattled and let in dust. He used PVC duct with foam filters behind the step.
  - **For this build:** a removable screened fan insert in a front door window, paired with an open pop-top window, gives cross-flow without a roof fan.
- **#74739 "Roof vent vs skylight"** (2019–21):
  - **autostaretx:** a MaxxFan 4500 with a manual lid; lid open and fan off does about 98% of the work by convection.
  - **hein:** Arctic Tern skylights, and the Maxxair "Mini" (non-opening).
  - **billintomahawk:** reseal the fan well.
  - **For this build:** the pop-top canvas does the skylight's job. Ask CCV about a vent or fan in the cap's top.
- **#38276 "Floor vents"** (2015–20):
  - **joylesshusband:** make the floor vent opening at least as large as the roof fan's.
  - **Graphite Dave:** his Transit floor vent is a 4″ square with a screen and a pull-cord cover. It drew worse than his Sprinter's, which he puts down to a shorter "chimney".
  - **Munmile:** a Beckson port on a box with a 5″ tube for a portable air conditioner.
  - **For this build:** size any floor vent near the area of the pop-top's open windows, put it low by the slider step, and screen it.

### Insulation and sound
- **#40216 "Noise and heat insulation"** (2015–17):
  - **Graphite Dave's floor:** bedliner paint, closed-cell foam in the corrugations, 1/8″ loaded vinyl, ½″ ply bolted to the van, then 1½″ 80/20 bolted to the ply with 1″ rigid foam between the extrusions, 1/8″ Masonite and 3/8″ gym mat. "Plywood is the thermal break between 80/20 and van steel."
  - **jostalli:** butyl sound deadener only damps panel vibration. With Thinsulate it matters less.
  - **For this build:** Orton's floor stack is the template for a thermally broken 80/20 floor frame.
- **#19743 "Closed cell spray foam"** (2012):
  - Canned foam is messy, and closed cavities can bulge the outer skin.
  - Do spray foam last, after wires and brackets are in.
  - **For this build:** use Thinsulate, not spray foam.
- **#44182 "Is soundproofing worth it?"** (2015–17):
  - **Roodster:** Thinsulate in everything, doubled in the big panels and doors, made the van very quiet with no deadener.
  - **dryerex:** Dynamat on all panels.
  - **For this build:** Thinsulate everywhere, plus a few butyl patches on big drumming panels.

### Mounting and layout
- **#35629 "L-track mounted three panel bed?"** (2014):
  - **d_bertko:** put posts to the floor under the bed rails so the wall track doesn't carry the load.
  - Double-stud L-track fittings take angle supports.
  - **For this build:** the cabinets already stand on the floor, so wall attachment is only for side load.
- **#9120 "Roof/ceiling fasteners"** (2009):
  - Rivnuts or plusnuts fit the roof cross-members' pre-drilled holes. Plusnuts are better in thin sheet; ¼-20 fits a 3/8″ hole. The existing holes are recessed, so the flange sits flush.
  - **For this build:** tie the tall cabinet's top to the roof ribs with plusnuts in factory holes, if any rib remains outside the pop-top opening.
- **#126674 "North/South or East/West bed"** (2023–24): most tall sleepers prefer north–south, to avoid climbing over a partner.
  - **For this build:** the crosswise bed is about 69–70″ wall to wall. Make sure that fits the user and partner (they chose it). The fold-down panel side gives a way out without climbing over.
- **#113208 "Help with seating & galley configuration"** (2022–25):
  - **blutow and Midwestdrifter:** design for crash safety; heavy items must be restrained.
  - **goldihop:** a Westfalia-style layout keeps open floor.
  - **For this build:** strap the jug, fridge and Roam case. The design already has notes on each.
- **#47312 "Lets talk basics: windows, seat swivels, fans"** (2016):
  - **GSWatson:** polyiso is better than styrofoam (fumes in a fire, squeaks). Peel the foil before gluing. Reflectix needs an air gap.
  - **hein:** fan adapters for roof bumps.
  - **For this build:** use polyiso over XPS wherever rigid foam goes.

## Round 10 (2026-11-29, 9:26 AM PT): 18 threads
Source: forum 5 sorted by views, pages 73–86 (about 280 titles, 148 on topic and not yet cited). Weighted toward propane and gasoline heaters, since the user's kitchen runs on a 5 gal propane cylinder and the Transit is a gas van.

### Propane (the user's 5 gal / 20 lb cylinder)
- **#105270 "Propane setup"** (2021–23): a 1 lb bottle unscrewed after cooking dumped enough gas to fill the van.
  - **marklg:** NFPA 1192 calls for a locker for any size tank inside, with two vents (one at the bottom for propane to escape, one for fresh air). His own scare: on a hot day in Phoenix the OPD valve on a tank in his hatchback let go and instantly filled the car. "Under the van in a vented enclosure sounds OK."
  - **borabora:** gas-tight caps for stored bottles.
  - **For this build:** never carry the 20 lb cylinder loose inside. Use a sealed locker vented at the bottom and top to the outside, or mount it outside or under the van. Disconnect at the cylinder outside.
- **#10367 "Propane tank and remote fill setup"** (2010):
  - **OrioN:** moved his spare tire to the rear door and put two 36 lb tanks (12″ × 32″) underneath.
  - **Rock:** Sportsmobile fitted a 26 lb Manchester under-chassis tank, with a lockable POL valve box (4″ × 6″ door) in the lower side panel, a solenoid shutoff switched from inside, and LP and CO sensors.
  - **For this build:** the permanent version is an under-chassis tank with a fill box. That's bigger than needed for a two-burner stove, but it removes the cylinder problem.
- **#33875 "Single burner propane vs butane stove"** (2014):
  - **bstory:** gasketed propane lockers for 5 or 10 lb tanks, one by the kitchen and one under the bed for cooking outside. Turn the tank off when not cooking.
  - **d_bertko:** keep serious cooking outdoors (heat, smoke, mess); a high-output two-burner stove outside.
  - **For this build:** a 5 lb cylinder in a gasketed locker inside the fixed section would serve inside cooking, with the 20 lb kept outside for long stays. The Roam case's quick-disconnect makes swapping easy.

### Heaters for a gasoline van
- **#138803 "Heater options for gasoline Sprinter"** (2025):
  - **The options:** a gasoline Espar or Webasto tapped into the fuel tank, a diesel heater with its own tank, or a Mr. Heater Buddy (portable propane).
  - **blutow:** an Espar B4 (petrol) ran 1,500+ hours over 3+ years before its first service, much of it above its rated altitude.
  - **250912a:** Espar Airtronic AS3 B2L 2 kW gas heater; "buy it once."
  - **Shawn182:** diesel with an external 2 gal tank. Heater Buddys use costly bottles, put moisture in the van, and shouldn't run while sleeping.
  - **marklg:** NFPA 1192 doesn't allow fuel tanks inside except a propane locker.
  - **For this build:** a gasoline Espar or Webasto drawing from the Transit's tank (a fuel-tank standpipe kit) avoids a second fuel tank inside. A diesel heater needs its tank outside or in a sealed locker.

### Electrical
- **#143851 "Lithium battery fire in Sprinter conversion"** (2025):
  - **blutow:** a separate BMS with a cutoff is easy to install or configure so it silently doesn't work. The likely cause was charge voltage too high or an unbalanced cell.
  - **Midwestdrifter:** for a battery in thermal runaway, water is your friend once nearby flammables are out. Don't breathe the smoke.
  - **jstar89crx:** Victron's Lynx BMS has a mechanical disconnect.
  - **For this build:** choose an LFP battery with an internal BMS (or a properly configured external BMS with a contactor). Set charge voltages to the battery maker's spec and carry an extinguisher.
- **#56849 "How do you secure your house battery?"** (2017): a 180 lb AGM is a deadly projectile.
  - Options: an 80/20 frame, a welded angle frame through-bolted to the floor, or 1/8″ angle "fences" plus hold-down straps.
  - **Inertiaman:** TIG-welded cages through-bolted inside the seat pedestals.
  - **For this build:** an 80/20 or angle cradle through-bolted to the floor with a threaded hold-down bar rather than a ratchet strap.
- **#121361 "Best options with DC-DC?"** (2023–26):
  - **wankel7:** with 200 Ah LFP on a 180 A alternator and 20 ft of 2 AWG, wire resistance kept charging near 70 A without a DC-DC charger. At 560 Ah he saw over 120 A and needed one.
  - **johncelliot:** Redarc BCDC1250D (50 A).
  - **blutow:** place the DC-DC charger near the house battery; input-side voltage drop matters little.
  - **For this build:** a 30–50 A DC-DC charger next to the battery in the electrical bay, with a breaker right beside it.

### 80/20 and cabinets
- **#145829 "Cabinetry – materials and methods, 2026 edition"** (5 pages):
  - **Midwestdrifter:** compares wood, metal and composite.
  - **blutow:** welded ¾″ thin-wall tube frames skinned in ¼″ hex ply and bamboo on rivnuts. Thin steel bends and absorbs crash energy, so it asks less of the anchors.
  - **hein:** expanded PVC glued with CA, which has held up since 2013 (a new Transit galley too).
  - Honeycomb aluminum panels are light but costly.
  - **For this build:** 80/20 stays the choice for the moving bed parts. Expanded PVC is a light option for non-structural panels (drawer fronts, end panels).
- **#83713 "Clarification on T-slot extrusion systems"** (2020–23):
  - T-slot profiles of the same nominal size from different makers often aren't interchangeable (Bosch-Rexroth, Blocan).
  - **GeorgeRa:** uses only 80/20 for the 2° drop-lock.
  - **Graphite Dave:** other T-slot brands also have the 2° feature. Even so, fasteners loosened until he switched to elastic stop nuts.
  - **For this build:** buy all extrusion and fasteners from one system (80/20 or one compatible supplier) and use elastic stop nuts where possible.
- **#38976 "80/20 hinged panel bed advice"** (2015):
  - **Graphite Dave:** a full-width continuous aluminum hinge (McMaster, no holes, drill your own), stainless flat bar with knobs, and 3-hole economy nuts.
  - **GeorgeRa:** 80/20 #2053 spring-pin latches, and 5370 stanchions with 1″ tube.
  - **For this build:** a 2053-style spring-pin latch is a clean positive lock for the fold-down panel's stowed position.
- **#66162 "Blade for cutting 80/20"** (2018): always clamp the work.
  - **Graphite Dave:** an unclamped piece jammed and threw. Blades: Skarpaz NF121N, then PopularTools NF1210 (12″, 100 tooth), with Lenox wax and Tap Magic for aluminum.
  - **For this build:** a 100-tooth non-ferrous blade, clamped stock, and wax or cutting fluid.
- **#73327 "Galley cabinet mounting in sliding door area"** (2019–21):
  - **kcshoots:** a floor tie-down about 12″ ahead of the slider opening and 3″ inside the step, plus the tie-down just behind the slider, held his cabinet solid enough to pull himself in by it.
  - **Dave D:** two ¼-20 bolts into the pillar, M8 into a stock tie-down, and an M12 into the stock bench-seat bolt location.
  - **For this build:** anchor the fixed 24″ section (jug and hookup) to the tie-downs and seat-mount threads around the slider, since there's little wall there.
- **#6666 "Bolting to floor"** (2009):
  - Through-bolt anything tall or heavy that can pry.
  - Drill a pilot hole from below to be sure you miss things.
  - **d_bertko:** 120 holes for L-track with ¼″ stainless bolts and large washers.

### Fridge, insulation, ventilation, plumbing
- **#36655 "Anchoring a chest fridge"** (2014):
  - Four corner anchors stop X/Y sliding better than one strap.
  - Handles are the weak link, so a strap over the top is safer.
  - Use anti-slip matting.
  - **For this build:** the BF65 is built in, so use a cleat plus a strap or screws into the 1515 floor frame (as the design doc says).
- **#16600 "Fridge vents"** (2011):
  - A 2-way absorption fridge wanted 30 sq in of vent top and bottom.
  - **cedarsanctum:** a compressor fridge didn't need outside venting.
  - **NBB:** even vented, a lot of heat stays inside.
  - **For this build:** the BF65 is a compressor fridge, so the chimney to the top grille is the right approach and there's no hole through the body.
- **#101986 "Van insulation thermodynamics"** (2021):
  - Reflectix needs at least an inch of air gap (per a Reflectix rep) and is nearly useless below about 100 °F.
  - 2″ of closed-cell spray foam still heat-soaks in a few hours.
  - Insulation that gets wet dries slowly, which risks rust.
  - **For this build:** Thinsulate, window covers, and ventilation; skip Reflectix.
- **#47183 "Van air vent fan vs Maxxfan?"** (2016–19):
  - **Paul_E_D:** a small Ventline fan plus cracked windows cooled the lower van and let the fridge cycle off, though air drawn in at window height worked worse than a stepwell intake.
  - **Midwestdrifter:** large roof cuts need structure replaced.
  - **For this build:** a stepwell floor intake is the key piece of ventilation under a pop top.
- **#95186 "PEX vs braided nylon"** (2021): braided vinyl band clamps leak in the cold until re-tightened. PEX-A expansion fittings stay tight and the tube survived freezing solid.
  - **hein:** Versilon C-544-A flexible pressure tubing.
  - **For this build:** PEX-A or quality pressure tubing with proper fittings from the pump to the hookup, not vinyl and band clamps.

## Make-up scrape 3 (2026-11-29, 9:50 AM PT): 18 threads
Source: forum 5 sorted by views, continuing from page 87. Weighted toward the heater, battery, floor and mounting questions still open in the backlog, plus two more propane threads.

### Heater (gasoline Espar or Webasto for this van)
- **#25279 "Choosing an Espar"**:
  - An Airtronic should run at high power at least half the time, or it fouls.
  - It takes 75 mm ducting.
  - **OrioN:** a D4 that idled 75% of the time fouled its glow pin.
  - **For this build:** don't oversize. A 2 kW B2 suits a 148″ low roof.
- **#126853 "Espar 2kw or 4kw for sprinter 170 extended?"** (2023–24):
  - **blutow:** a 4 kW B4 petrol unit with altitude compensation, in a 170 with a lightly insulated floor. It kept up easily into the single digits °F, and has run over 1,000 hours without service. He keeps the intake and exhaust very short, with no muffler, for high altitude.
  - **OrioN:** never mount a heater in the seat base. It's hard to service, it concentrates the heat, and hard hose bends hurt performance. His sits behind the sliding door, pointing forward, where it dries the wet floor and gear.
  - **Tim Hodgson:** two 2 kW heaters in a 170 4x4; both run at −17 °F, and one is turned down to 55 °F overnight.
  - **Franny:** set the altitude table in the mountains, or the heater cokes up.
  - **For this build:**
    - With the pop top down, 2 kW should be enough.
    - The pop-top canvas loses far more heat than the steel roof, so in real cold keep the top down at night.
    - A gasoline heater with altitude compensation (Espar B2/B4 high-altitude kit) matters for mountain trips.
    - Mount it where it can be serviced, not in a seat base.
- **#37334 "What is the best heater that is QUIET??"** (2015):
  - **RonR:** an external Propex under the floor behind the slider step is much quieter than an inside Atwood. Insulate the ducts, and put at least two 90° bends in them, or fan and road noise come straight through.
  - **GeorgeRa:** an Airtronic D2 steps 850 → 1,200 → 1,800 → 2,200 W and is quiet at 850 W once at temperature.
  - **Graphite Dave:** a 12 V heated pad under you, run on its lowest settings, while the van stays cold. The fridge then runs less too.
  - **For this build:** use insulated ducting with two bends, and set the heater's overnight setpoint low. A 12 V heated mattress pad is a cheap, quiet backup on the crosswise bed.
- **#51020 "Espar under seat, smell at the slider"**:
  - **Inertiaman:** routed 2 m of exhaust (the D2's maximum) under the chassis to exit behind the driver-side front wheel. That left only a smell at startup.
  - **For this build:** put the exhaust exit on the driver side, away from the slider and the outdoor wash-up, within the heater's maximum length.
- **#115515 "Diesel heater exhaust routing"** (2022–24):
  - **Happy29:** drill ⅛″ drain holes at every low spot so condensate can't freeze and block the pipe. Keep brackets tight to the underbody so they don't snag off-road. With 6 ft of exhaust, the muffler only adds restriction and soot above 5,000 ft.
  - **ddunaway:** the drain holes were learned the hard way. He stepped up the tube diameter after the muffler to offset the longer run.
  - **kindnesskillsinthegop:** smelled exhaust even with a Maxxfan pushing positive pressure, so the exit should not sit right under the van.
  - **For this build:** drill drain holes at the low spots, run the exhaust out to the side, clamp it close under the floor, and keep it clear of the gas tank strap.

### Battery and electrical
- **#72264 "Lithium battery heaters"**:
  - A Victron 200 Ah needs 5 °C to charge.
  - **hein:** use a battery wrap (Kats 22200) plus Thinsulate rather than a stick-on pad.
  - **For this build:** use LFP with a low-temperature charge cutoff and a built-in heater, or a wrap. Keep it inside the van.
- **#60998 "Battery location"**: under-van boxes (hein) against inside; either way, keep the battery at moderate temperatures.
  - **For this build:** an inside electrical bay keeps the battery warm, and is where the backlog already puts it.
- **#75160 "Electric wiring in floor - Bad idea?"** (2019):
  - **220629:** fused, properly sized, stranded wire under the floor is fine. Protect it from chafe and from floor screws, and don't hide splices there.
  - **kcshoots:** made his own slider step trim with a wiring channel (2/0 plus DC circuits). He ran AC, DC and water together in the floor channel, with no splices until they're up in the cabinets.
  - **Graphite Dave:** three SO cords in slots in the 1″ polyiso floor layer. He split the load across two fuse blocks to cut down on floor wiring.
  - **For this build:** one floor crossing under the aisle (fridge on the driver side, battery or electrical bay on the other) is acceptable. Use continuous runs in a slotted foam channel or conduit, with no splices. A fuse block on each side keeps that run short.
- **#114685 "Roof wire pass-throughs"**:
  - **kcshoots:** an Uxcell watertight box with glands.
  - Scanstrut DS multi-gland.
  - **Midwestdrifter:** use a rubber compression pass-through, not a blob of sealant.
  - **For this build:** solar would go through the CCV cap, not the steel roof. Use a Scanstrut-type gland, plus a service loop long enough for the full pop-top lift.

### Insulation and floor
- **#47658 "Insulation in cold winter temps"**: Reflectix is useless in winter, and a heater is essential.
- **#39340 "Floor insulation & redesign"** (2015):
  - **C O L E M A N F U:** sound deadening in the low channels, then thin insulation, the stock floor, thin insulation again, ¾″ OSB and glued-down hardwood.
  - **Midwestdrifter:** ½″ closed-cell foam glued under the floor to keep interior height.
  - **d_bertko:** an Airtronic D2 kept them warm without raising the floor.
  - **For this build:** with a 27″ bed and a pop top, headroom isn't the constraint, so a ½–¾″ foam floor layer under ply is worth it.
- **#92446 "Water proofing Baltic Birch Subfloor"** (2020–23):
  - **GJACK:** Baltic birch comes with water-resistant or waterproof glue. Coat it if it's the former, and seal the edges either way.
  - **bsqr:** worried about ski-boot water at the edges of track slots, he switched to ½″ HDPE, CNC-cut by hein.
  - **brownvan:** epoxy didn't cure over the acrylic adhesive on prefinished BB, so test first.
  - **billintomahawk:** just use exterior-grade ply.
  - **For this build:** use exterior or marine-glue ply for the subfloor, sealed at every cut edge and slot, especially at the slider (wash-up water) and the rear doors.

### Mounting and L-track
- **#42808 "L-track pointers, please"** (2015):
  - **d_bertko:** swivel rings for temporary tie-downs, threaded studs for long-term furniture, double studs for critical loads, and adaptor plates. Floor track is flangeless, routed flush and through-bolted; wall and ceiling track is flanged, on rivnuts, so the flanges also hold the panels.
  - **220629:** if cabinets aren't meant to come out, L-track is expensive overkill.
  - **For this build:** the 80/20 cabinets bolt down permanently, so skip floor L-track under them. Use short wall L-track runs for the mattress-pad straps and cargo at the rear doors.
- **#26536 "Mounting L-Tracks to walls..."** (2013):
  - **d_bertko:** floor track through-bolted with stainless spreader washers, wall track on rivnuts every 4″ or so, and ceiling track at the rib intersections.
  - **220629:** L-track is so rigid that its fasteners see mostly shear. Mercedes uses three per 5 ft.
  - **Graphite Dave:** with no thermal break, his 80/20 sits near outside temperature on cold nights. Put wood between the frame and the body.
  - **For this build:** rivnut the wall track into ribs, and add plywood breaks wherever 80/20 touches steel. The second point is already in the insulation notes.
- **#91768 "Fixing overhead cabinets"** (2020–22):
  - **pbansen:** 5/16″ rivnuts in the wall and ceiling ribs, connected to the 80/20 overhead frames with aluminum angle, plus 10-24 rivnuts for the wall panels. Headless 10-24 screws ground to a point locate the panel holes.
  - **Graphite Dave:** a cardboard template tapped over Plusnut heads.
  - **Philip53:** a wedge washer where the frame meets the curved ceiling.
  - **marky:** be careful reusing existing holes in the ribs.
  - **For this build:** the 51″ tall cabinet is scribed to the roof. Tie its top to the wall ribs with 5/16″ rivnuts and aluminum angle, using wedge washers where the wall leans. Use the pointed-screw trick to mark the wall panels.

### Solar under a pop top
- **#102998 "Rooftop solar panel - minimum air space?"** (2021):
  - **autostaretx:** at least 1″ of clear airflow under rigid panels. Flexible panels glued flat run hot and die sooner.
  - **marklg:** flexible panels bonded to twinwall polycarbonate, on 3D-printed ASA brackets with VHB tape and screws, so they can be replaced.
  - **For this build:** with a full-length pop top, any solar sits on the CCV cap and adds weight to the lift struts. Ask CCV about rack points and the weight limit. A flexible panel on twinwall with a small air gap is the lightest option.

### Propane (the user's 5 gal / 20 lb cylinder)
- **#105471 "Small kink in propane line bend - is it ok?"** (2021):
  - **ctmcdaniel (professional):** kinks in a fuel gas line that vibrates are "very much not okay"; they work-harden and crack.
  - **Cheyenne:** above the regulator, replace it; below, use a compression elbow and leak test.
  - **marklg:** have a propane shop inspect and leak-test the system.
  - **For this build:** the Roam stove runs from a hose on a quick-disconnect, with no hard line in the van. Use a UL 21 propane hose, keep it supported and off sharp edges, and leak-test the quick-disconnect with soapy water.
- **#123429 "How Do I Refill a 5lb Propane Tank?"** (2023): decanting from a 20 lb to a smaller cylinder needs proper fittings, and the check valves fight it.
  - **Diver160651:** an adapter unscrewed in the wrong order dumped unregulated propane.
  - **For this build:** exchange or refill the 20 lb cylinder at a station. Don't decant. If a small inside-locker cylinder is added later, have it filled at a station too.

## Make-up scrape 4 (run 2026-11-29, 12:55 PM PT; scheduled for 10:34): 18 threads
Source: forum 5 sorted by views, pages 87–100 (156 on-topic titles not yet cited). This run and make-ups 5–7 fired while the session sat idle and ran back to back once the user returned. Weighted toward propane mounting (the user's open question), latches and floors.

### Propane: where the cylinder goes
- **#13951 "Where did you mount your propane tank?"** (2010–23):
  - **jackbombay:** behind the rear axle there's room for an 11 gal tank, with a remote fill.
  - **Vanhandler:** a 12 gal tank in the same spot, with the muffler pulled over an inch and a heat shield on the tank.
  - **maint:** his RV shop checked an under-mount against the RV code before he finished the plumbing. He had nearly switched to a sealed, vented interior box for a 20 lb cylinder.
  - **For this build:** an under-chassis tank behind the rear axle is the permanent option. Have an RV or propane shop inspect it.
- **#82286 "Propane tank passenger side undermount"** (2020–23):
  - **sparkplug:** a Gas-It 25 L tank (200 × 884 mm) that bolts through the cross members.
  - **marklg:** UK tanks have different fittings, and without ASME certification US propane shops may refuse to fill them. Buy Manchester.
  - **For this build:** if you go under-mount, use a US ASME tank (Manchester) with a fill valve the local shop accepts.
- **#9119 "LP tank mount on under carriage"** (2009):
  - **d_bertko:** chose a gasketed, vented plumber's propane locker inside the van, holding a 20–40 lb cylinder for the outdoor kitchen. The 20 lb BBQ cylinder leaves room in the padlocked locker for valuables.
  - **Hit The Road Jack:** a permanent under-mount tank can't be refilled at cheap exchange or fill stations; he carries a 20 lb cylinder in a hitch box.
  - **For this build:** a hitch box and a vented locker both keep the swappable 20 lb cylinder. That suits the Roam's quick-disconnect better than a fixed tank does.
- **#32662 "Under the chassis LPG tank mounting"** (2014–15):
  - **d_bertko:** his used van's under-mount hung low, so refilling meant busted knuckles, and the guard bar showed rock hits.
  - **Inertiaman:** a Manchester 6811 (42″ × 8″, 6.72 gal usable) mounted on the passenger side above the slider step.
  - **For this build:** under-mount tanks have to be tucked high with a fill door, and that's a bigger job than a locker or hitch carrier.
- **#47711 "Propane cooktop"** (2016):
  - **d_bertko:** RV burners often have half a camp stove's BTUs. Big flames inside are a bad idea, so he cooks big meals outside.
  - **Graphite Dave:** counter space matters more than a built-in stove. His stove is portable, used at a picnic table, on a fold-down shelf out the slider, or on the counter at the slider so steam goes out the door.
  - **For this build:** the Roam case already follows this: portable, used at the slider or outside.

### Latches, slides and hinges
- **#45840 "Southco grabber latches, any good?"** (2016):
  - **hein:** Southco flush-pull slam latches hold the drawer snug against the face and stop rattles. They look best recessed about 0.030″. Southco adjustable-torque hinges hold up overhead doors with no struts.
  - **Graphite Dave:** part M1-63 (black, non-locking, for 0.475–0.675″ fronts) at about $11, in a 2″ hole. The last digit sets the front thickness: 4 is for 0.675–0.875″.
  - **For this build:** for ¾″ ply drawer fronts, use Southco M1-64 (the 4 suffix), or M1-63 with a ¼″ counterbore.
- **#127937 "Drawer slides and latches – sanity check"** (2024, 3 pages):
  - **barndoor:** soft-close Blum slides aren't strong enough to also set a Southco latch, so he cut about a third off the latch spring.
  - **gltrimble:** plastic Southco latches have been flawless for 6 years. The metal ones are heavy and reportedly rattle.
  - **Airtime:** stainless Southcos don't rattle at all.
  - **For this build:** plastic Southco M1 latches with ordinary full-extension slides, not soft-close (or trim the spring).
- **#109058 "Overhead cabinet door hinges and latches"** (2022–24):
  - **bsqr:** rubber bumpers where doors meet 80/20, and slam latches set to need firm pressure.
  - **Built.Vans:** Blum Aventos HK lift hardware (hinge, lift, stay and soft close in one).
  - **Dtronn:** soft duffel-style storage over the bed: no rattles or head strikes.
  - **For this build:** the tall cabinet's upper doors can use a Southco latch and rubber bumpers on the 80/20.

### Fasteners and mounting
- **#25572 "Which rivnuts for 80/20?"** (2013):
  - **Graphite Dave:** ¼-20 pre-bulbed inserts are easier than 5/16-18 and strong enough. Put a wood or plastic spacer between the 80/20 and the body, with one bolt into the van and one into the 80/20, so there's no metal path.
  - **autostaretx:** set PlusNuts with a hardened bolt tool, about 6 ft-lb on a ¼-20.
  - **For this build:** ¼-20 PlusNuts in the ribs, with a thermal-break spacer block between the van and the 80/20.
- **#111189 "L-track in floor, how did you do it?"** (2022):
  - Drill pilot holes up from below, or lay the track on the bare floor and drill only the ends as locators.
  - **99sport:** put rivnuts on the tops of the corrugations. A fastener in a valley needs a spacer, or it won't hold preload and will loosen. Use a ⅛″ bit with a drill stop so you can't hit the fuel tank.
  - **For this build:** anchor the cabinet floor rails on corrugation tops or factory tie-down points, with spacers anywhere else.
- **#113537 "Best screws for roof ribs and second skin?"** (2022):
  - **Midwestdrifter:** 10-24 rivnuts beat screws for panels. Mark panel holes with a center spike, and vacuum up metal shavings before they rust.
  - **3Play:** piercing-point screws leave no shavings. Stainless screws in plain steel speed up corrosion and are weaker anyway.
  - **For this build:** 10-24 rivnuts for wall panels, zinc-plated rather than stainless fasteners into the steel, and a magnet and vacuum after every hole.
- **#10881 "Building wall, how do I attach to the frame?"** (2010): use grade 5 or better bolts in rivnuts where loads matter (in a crash, cheap bolts shear), plus locking nuts. Prime every drilled hole. Steel rivnuts, not aluminum.
  - **For this build:** grade 5 or 8.8 hardware and nylon-insert nuts on the 80/20 floor anchors.

### Floors
- **#84595 "Need flooring thoughts (stock vs ply, insulating)"** (2020), on a 2018 passenger van:
  - **JIB:** 1½″ XPS wrapped in thin Thinsulate under the stock floor, bolted back down to the factory rivnuts with 70 mm M8 bolts and crush spacers.
  - **99sport:** ¾″ polyiso on top of the ribs, with the factory floor over it. Leaving the valleys open lets moisture escape; he found no rust after years.
  - **marky:** 1″ Foamular 250 under ½″ underlayment, bonded with SEM 1K seam sealer.
  - **For this build:** keep the passenger van's composite floor as the top layer over ½–¾″ foam, using longer bolts with crush spacers at the seat and tie-down points.
- **#55095 "Flooring – please prevent me from making another mistake"** (2017–20):
  - Thin ply left lying flat in a van warps.
  - **Goofy foot:** ½″ marine ply bolted down stiffens the floor.
  - **TooMuchHair:** Huber AdvanTech (19/32″) resists moisture far better than OSB.
  - **For this build:** marine or AdvanTech-type panel, sealed, if the factory floor is replaced.
- **#78021 "Flooring – before or after lower cabinets?"** (2019–26):
  - **Graphite Dave:** full floor first. Bolt the ply to the D-ring holes, the 80/20 floor frame to the ply, and the cabinets to that frame, so it's all one 80/20 structure.
  - **mtncrawler:** before laying the floor, set a grid of 3/8-16 T-nuts under it in the cabinet zones.
  - **ehamilton65 (Nov 2026):** 1″ XPS over the whole floor with HDPE thermal-break pucks under the 80/20 legs.
  - **For this build:** lay the insulated floor first, then the 80/20 floor rails on HDPE pucks, anchored at the tie-downs.
- **#52110 "Well designed floor layers"** (2016):
  - **hein:** minicell foam, ⅜″ in the corrugations plus ¼″ or more over them. It's waterproof, doesn't off-gas and meets FMVSS 302.
  - Mercedes' body builder guide shows a recommended floor insulation stack.
  - **For this build:** minicell in the corrugations is the moisture-proof base layer.
- **#79591 "Factory floor removal and reinstallation"** (2019):
  - **gth853s:** drilled out the floor rivets, set rivnuts, and used countersunk ¼-20 flat heads so the floor comes up again later.
  - **Midwestdrifter:** furring or spacers around bolts through insulation, so the floor doesn't sink.
  - **For this build:** a removable floor on rivnuts makes later wiring under the floor easy (see #75160).

### Layout
- **#96751 "Galley location debate: driver's side or sliding door?"** (2021):
  - **kcshoots:** the counter at the slider can jut into the door area for more counter; it becomes a bar for outdoor cooking.
  - **Graphite Dave:** seven reasons for the slider side, including the view, steam going out the door, and passing things to people outside.
  - **gltrimble:** ½″ Baltic ply under the factory floor extends over the step well to support a galley there.
  - **For this build:** the slide-out counter and the Roam at the slider are the classic arrangement. If the fridge moves to the rear bay, the fixed jug section moves 15″ into the slider opening, and per kcshoots that's workable.

## Make-up scrape 5 (run 2026-11-29, ~1:10 PM PT; scheduled for 11:19): 18 threads
Source: forum 5 by views, pages 87–100. All electrical, aimed at the next backlog item, the electrical bay.

### System design and fusing
- **#142667 "Roast my wiring diagram"** (2025, 4 pages):
  - **autostaretx:** fuse each run for its expected current (about 20% over steady state) but never above what the wire can carry. His example: an MPPT making 30 A on 8 AWG gets a 40 A fuse, not 70 A.
  - The OP's loads: fan, pump, fridge and diesel heater. The heater pulls about 125 W for the 20–30 s glow-plug warm-up.
  - **For this build:** use the autostaretx rule on every branch: about 1.25× the load, no more than the wire's rating.
- **#112151 "House battery question"** (2022, 5 pages):
  - **marklg:** put an MRBF fuse right on each battery terminal; they carry about 2× their rating for 5 s. Size wire generously, and never use wire to limit current.
  - **Nic7320:** fuses 25–100% above the maximum current.
  - **For this build:** an MRBF terminal fuse on the house battery, sized for the inverter's surge if there is one.
- **#38390 "Fuse vs circuit breaker on inverter"** (2015):
  - **Midwestdrifter:** LFP can push thousands of amps into a short, so the main protection must be able to interrupt it. A class T fuse can break about 20,000 A.
  - **icarus:** a big inverter doesn't make big loads sensible on a small bank.
  - **For this build:** a class T or MRBF main fuse at the battery, sized for the inverter (or a ~100 A MRBF if there's no inverter).
- **#80928 "Y.A.W.D. – yet another wiring diagram"** (2019):
  - A 125 A terminal fuse on the battery post, then a 60 A breaker as the switch.
  - A Blue Sea block under the driver seat, beside the factory fuses.
  - **HarryN:** the order on the negative side is vehicle ground, then the shunt, then every load negative.
  - **For this build:** every negative goes through the shunt, and the shunt is the only link to ground.
- **#111744 "Please review electrical diagram"** (2022):
  - **blutow:** solar needs a double-pole disconnect rated above the panels' open-circuit voltage. With a Cerbo GX and touch screen, the Digital Multi Control isn't needed (it disables remote control).
  - **HarryN:** many 12 V batteries in parallel with no way to isolate them is a design smell. At that size, go to 24 V or 48 V.
  - **For this build:** a small 12 V system with one or two batteries is fine. Put a DC-rated double-pole breaker between the solar and the MPPT.
- **#91069 "Wire gauge selection"** (2020–21):
  - Use the ABYC wire-size worksheet; voltage-drop choices matter more than ampacity on long runs.
  - **elemental:** an Espar D2 averages about 34 W on high, so 12 hours is about 34 Ah.
  - The OP drove Montreal to San Diego and back on the factory 92 Ah aux AGM, running a fridge, fan, heater and pumps.
  - **For this build:** a gasoline Airtronic overnight is about 20–35 Ah, a sensible number for battery sizing.

### Charging
- **#103323 "B2B chargers: Sterling 60 A vs Victron Orion 30 A"** (2021):
  - **blutow:** healthy LFP takes whatever current it's given until almost full, and the BMS is a safety valve, not a charge controller. So the charger sets the rate.
  - **SSTraveler:** two Sterlings overheated and delivered about 22 A of a rated 30. A Kisae DMT1250 (50 A, with built-in MPPT) under the passenger seat has been solid.
  - **For this build:** a Victron Orion-Tr Smart (30 A, or two in parallel) or a Kisae DMT1250 (DC-DC plus MPPT in one box). Give it ventilation.
- **#109271 "Best option to keep the starter and aux battery charged"** (2022–23):
  - **autostaretx:** the factory relay closes on the D+ (engine-running) signal, so solar on one battery doesn't flow to the other with the engine off.
  - Fixes: a trickle charger from the house bank, or a DC-DC charger in reverse.
  - **For this build:** for long sits, a small Victron Orion or a trickle charger from the house bank keeps the start battery topped up.
- **#53381 "Adding alternator inverter-based charging"** (2017):
  - **Graphite Dave:** a separate vehicle inverter powers the house charger while driving. Its negative bolts to the chassis at the passenger seat base, while the house 12 V system floats with two wires to every load.
  - **HarryN:** a DC-DC charger is worth it with a big bank, little solar, long cable runs or mixed battery types.
  - **For this build:** use a DC-DC charger. Note Dave's method (also on his Transit, per #115702) as the fallback.
- **#122108 "Victron float and absorption on lithium"** (2023):
  - **blutow:** holding LFP partly charged without ever reaching the top skips cell balancing, which can lead to early BMS cutoffs. Let it reach full now and then.
  - Synchronize the BMV-712 after changing to lithium settings.
  - **For this build:** use the battery maker's absorption and float voltages, and let it reach 100% regularly.

### Hardware
- **#140054 "Material for mounting inverter / electrical stuff?"** (2025):
  - **Larry M:** ⅛″ GPO-3 (fiberglass-polyester, flame resistant) for the board.
  - **oscarvan:** plywood ignites around 500 °F, so by then you're leaving the van anyway; ply is fine.
  - **blutow:** cabinet skins on hex bolts, removable in 5 minutes, and the main panel on industrial Velcro, so everything is reachable.
  - **For this build:** a ply backboard is OK, but make the electrical bay's face panel removable with a few bolts. Thinsulate (self-extinguishing) rather than foam around it.
- **#104354 "Wires from Home Depot?"** (2021–23):
  - **marklg:** a photo of solid-core Romex under his van that vibration rubbed through and shorted to the chassis. Use stranded SEOOW or SJEOOW for 120 V.
  - **MyOtherCar:** Del City automotive wire has thinner insulation, so bundles stay smaller; don't use it for 120 VAC.
  - **For this build:** stranded only; SEOOW for any 120 V.
- **#81892 "Lever nuts in a van build"** (2019–20):
  - Wago lever nuts suit low-current lights behind removable panels.
  - For damp spots or frequent disconnects: Deutsch DT connectors, or crimped butt splices with adhesive heat shrink.
  - Anderson plugs for the fridge.
  - **For this build:** an Anderson plug at the fridge, so it can move between the tall cabinet and a rear bay, and Wagos at light fixtures.
- **#88588 "Inexpensive battery monitor?"** (2020–24):
  - The AiLi ($40) is a basic coulomb counter with a 100 A shunt and no Peukert or efficiency settings.
  - **autostaretx:** a Hall-effect clamp version works on the positive cable, but it drifts and needs recalibration.
  - **For this build:** a Victron SmartShunt (Bluetooth, no display) is the usual step up and fits the electrical bay.
- **#104921 "Battleborn battery"** (2021):
  - **blutow:** LFP chemistry is safe, but the energy is large; build DIY packs only if you'll learn it properly.
  - **autostaretx:** LFP can go to 10% where AGM should stop at 50%. Never charge it below 0 °C unless it has heat or a cold cutoff.
  - **For this build:** use a packaged LFP with an internal heater or cold cutoff, as the earlier rounds also concluded.

### Lighting
- **#57052 "Dimmable 12 V LEDs and dimmer switches"** (2017–18): PWM dimmers with recessed pucks and LED strips. Two levels (bright work light and dim lounge light) is the common setup.
  - **For this build:** two dimmable zones, over the counters and over the bed.
- **#71151 "Flickering LEDs on 12 V"** (2018):
  - **ranchworld:** gave every dimmer its own ground wire back to the fuse panel, with no shared grounds and no body grounds, and had no flicker.
  - **Midwestdrifter:** a half-volt sag (a loose crimp, or a big load like an induction cooktop) makes PWM-dimmed LEDs flicker.
  - **For this build:** home-run the ground for each dimmer circuit to the negative bus.
- **#30884 "How clean is isolated house 12 V?"** (2014):
  - **treehouselab:** a mini-ITX computer on house 12 V for 5 years, with a reset about twice a year from an inductive spike.
  - **d_bertko:** laptop power bricks tolerate wide inputs.
  - **For this build:** laptops charge fine from a 12 V USB-C PD charger; no inverter is needed for work.

## Make-up scrape 6 (run 2026-11-29, ~1:20 PM PT; scheduled for 12:04): 18 threads
Source: forum 5 by views, pages 87–100. Water (the jug and wash-up hookup) and heater reliability.

### Water and the wash-up hookup
- **#62461 "On the necessity of hot water"** (2018), a jug-plus-sink plan with a pull-out sprayer out the slider:
  - **sprint2freedom:** a sous-vide stick heats a shower reservoir (or the D2 through a small heat exchanger).
  - **GeorgeRa:** a 1.5–3 gal insulated tank heated directly by a hydronic heater.
  - **Graphite Dave:** 800 W heats about 6 gal in about 30 minutes.
  - **For this build:** warm rinse water at the hookup is optional. A sous-vide in a cooler, or a kettle top-up, covers it without propane inside.
- **#49844 "How the pros do it – fresh water system"** (2016):
  - Outside Van puts fresh water in the wheel-arch area. Some builds have no grey tank and drain sinks to the ground, which isn't legal everywhere.
  - Watch the weight when tanks and the galley sit on one side.
  - **For this build:** the jug (98 lb full) and the slide-out sit on the passenger side, and the fridge and tall cabinet on the driver side. That's roughly balanced, and moving the fridge to a rear bay shifts more weight to the passenger side.
- **#50533 "Fresh water tank: what do I need to know"** (2016):
  - **Graphite Dave:** a pneumatic muffler on ¼″ tube as the tank vent, a ball valve in the slider step as the drain, and a separate shower-water tank heated whole, so no hot and cold mixing.
  - **GaryBIS:** to winterize, tee the drain off the pump inlet line.
  - **For this build:** with a jug, draining is just unhooking it. Put a ¼-turn drain on the pump's low point.
- **#133297 "2-speed 12 V water pump for sink/shower?"** (2024):
  - **Wrinkledpants:** years of Shurflo 4008 chatter at a trickle were cured by a Shurflo accumulator teed in after the pump.
  - **Midwestdrifter:** variable-speed pumps with a pressure sensor give smooth 0.5–3 gpm.
  - **Graphite Dave:** a small solar centrifugal pump, switched on only when needed, so a leak can't empty the tank.
  - **For this build:** a bypass Shurflo plus a small accumulator ends chatter at low flow. Switch it off at the hookup panel when you're not using it.
- **#19786 "Conversion house water pump"** (2012):
  - **david klair:** a Shurflo 4008 on its rubber isolators still pulses loudly enough to hear outside.
  - **Graphite Dave:** chose a variable-speed pump (Flojet 04405-143 class) with no accumulator, run only when needed.
  - **For this build:** mount the pump on soft isolators, on the floor frame rather than a panel (panels drum).
- **#16083 "RV plumbing"** (2011–15): PEX is easy, and holds up to freezing better than PVC or copper. SharkBite push fittings allow do-overs (use brass, not plastic); crimp fittings are cheaper for many joints.
  - **For this build:** ½″ PEX-A with brass push or crimp fittings, from the jug to the pump to the hookup.
- **#69699 "Inline water filter for RV system"** (2018–25):
  - **hein:** a separate 5 gal drinking-water tank with its own spout and NSF tubing was one of his best features.
  - **ENMeyer:** a touch of bleach before each trip.
  - **dm07:** caught Legionnaires on a trip; it's 10–30% fatal for older or immunocompromised people.
  - **Midwestdrifter:** Legionella needs inhaled mist from stagnant water.
  - **For this build:** sanitize the jug and hose regularly, and don't leave water standing in the wand. Use a separate drinking jug or a filter pitcher.
- **#98134 "Outdoor shower for Sprinter"** (2021–22):
  - **Twindaddy:** a Camplux instant propane heater on the rear door, angled for privacy.
  - **borabora:** a 2.5 gal solar shower.
  - **marklg:** even 1 lb propane cans shouldn't ride inside unless they're in a vented locker; use brass caps if you must.
  - **For this build:** the wash-up wand covers rinsing. A Camplux-type heater would run outdoors only, off the same 20 lb cylinder as the Roam stove.
- **#4867 "Water system questions"** (2008–11): cold-weather travel means winterizing (drain or RV antifreeze) when the van won't be heated.
  - **For this build:** drain the pump, hose and wand before a freeze, as the hookup note already says.

### Grey water
- **#69609 "Underbody grey water tank suggestions"** (2018):
  - **Graphite Dave:** a bottom-inlet grey tank needs no trap.
  - **ocbones:** a 21 gal grey tank in the spare-tire well of a 140, with the spare on the rear door.
  - **For this build:** there's no sink, so the hookup drains on the ground like an outdoor shower. If a sink is ever added, use a 5 gal jug under it.
- **#37897 "Spare tire space for grey water tank"** (2015): move the spare to a rear-door or bumper swing-out (Aluminess) to free the well for a tank.
  - **OrioN:** the door-mounted spare barely changed handling.
  - **For this build:** the spare-tire area is also a candidate for an under-mount propane tank (see #13951).

### Heaters (fuel-fired, for a gasoline Airtronic on this van)
- **#90599 "Espar heater fuel gunk & carbon buildup"** (2020):
  - **sprint2freedom:** the atomizer screen is a yearly service item for a full-timer; replacing it is easier than cleaning.
  - **OrioN:** his D4 has run 12 years, with one burner and two blower motors. He cleans with Carbon-Off.
  - **rollerbearing:** torch off the carbon, then crack the rest loose with a water spritz.
  - **For this build:** mount the heater where the burner can come out without pulling cabinets (see #126853).
- **#71487 "Espar fuel line question"** (2018–23):
  - **avanti:** an upfitter's Rixen install flamed out and smoked until the correct small-bore fuel line was fitted.
  - **Munmile:** the dosing pump's pulse needs stiff, small, matched tubing to atomize properly.
  - **For this build:** use exactly the Espar fuel-line kit (or Webasto's): small-bore hard line, no substitute hose.
- **#45009 "High altitude Espar pump on generic heater?"** (2016–18), from a 144 with a CCV pop top used at 5,000–12,000 ft:
  - Generic heaters flame out or shut down hot above about 6,000 ft.
  - **Midwestdrifter:** Espar's high-altitude pumps deliver about 15% less fuel per stroke.
  - **For this build:** a genuine Espar or Webasto with a factory altitude kit for Colorado use. Generic heaters at altitude are a fight.
- **#71980 "Rixen D5 Espar system – duty cycle"** (2018): short cycling cokes D5 hydronic heaters.
  - **Midwestdrifter:** run a heater monthly in the off season so the motor doesn't seize.
  - **For this build:** run the air heater for half an hour once a month in summer.
- **#103581 "Espar diesel heater and lithium batteries"** (2021–23):
  - **Lasertrapper:** on an EcoFlow pack, the glow plug dragged the voltage to 11.5 V, and the heater failed 3 ignition tries and threw a code.
  - **elemental and kcshoots:** LFP holds voltage better than AGM, especially cold. The cause is voltage sag in undersized wiring or packs, not lithium as such.
  - **For this build:** feed the heater from the house bus with properly sized wire (10 AWG for its 20 A start fuse), not a portable power station.
- **#126939 "Espar Airtronic D2 madness"** (2023):
  - **sprint2freedom:** worn blower brushes cause faults 31 and 33 at around 7 years.
  - **rollerbearing:** jump the yellow "enable" wire to rule out the controller; Espar's no-start PDF walks the multimeter checks.
  - **For this build:** keep Espar's troubleshooting manual with the van, and budget a blower motor after 5–7 years.
- **#95087 "Where to put an Espar if you have an electric seat"** (2021–22):
  - **99sport:** an Espar recirculates cabin air and takes combustion air from outside. Heating outside air from 20 °F takes about 10× the energy.
  - **sparkplug:** the D2 can be mounted on its side, exhaust down, glow plug up, which opens up other spots.
  - **For this build:** with the passenger seat base taken (factory battery and harness), mounting it on its side in a cabinet bay is an option. Check the gasoline Airtronic's allowed mounting angles first.

## Make-up scrape 7 (run 2026-11-29, ~1:30 PM PT; scheduled for 12:49): 18 threads
Source: forum 5 by views, pages 87–100. Pop top in winter, insulation, ventilation, windows and seating. This is the last make-up run.

### Pop top
- **#93383 "Pop tops and winter camping"** (2020–21): **the most relevant thread so far for this van.** odingrey has a 144 low roof with a **CCV 4-season pop top**, Havelock wool, a 1″ foam floor and a **Webasto Airtop 2000 STC** (2 kW) under the passenger seat.
  - At 41 °F outside, with the heater on full and the top up, it was 65 °F downstairs and in the 50s up top.
  - At 32 °F, after 3 hours of trials (top lowered, a blanket hung across, a fan blowing up, the Maxxair on recirculate), the 2 kW heater still couldn't heat the whole volume.
  - In the low 20s with 2 people and a dog it was "cold but not unreasonably": high 50s up top, low 60s down.
  - **kcshoots:** check the rear doors and lower walls, which outfitters often under-insulate, and the frame contact points.
  - **MT170:** 20+ years in a Sportsmobile pop top; they lowered the top to sleep when it was cold, and the heater then did fine. Also, many Montana and Wyoming campgrounds in bear country allow hard-sided campers only, and a pop top doesn't count.
  - **For this build:**
    - The crosswise bed is downstairs, so sleep with the top down below about 40 °F.
    - A 2 kW heater is right for the van with the top down. With the top up in the cold, either it struggles or you need about 4 kW.
    - Pack Thinsulate into the rear doors.
    - Note the hard-sided-only rule for bear-country campgrounds.

### Insulation
- **#113674 "First step: insulation!"** (2022–23):
  - **aksotar:** cut every hole in the body first (vents, windows), then deaden and insulate, then run wiring, then build.
  - **Shawn182:** "insulating" paint like Lizard Skin slows radiant heat but isn't real insulation.
  - **filmcan99:** Noico on about 25% of panels, Rockwool Safe'n'Sound in the walls, Thinsulate in the ceiling.
  - **For this build:** the CCV top and any wire glands come first (CCV installs the top), then Thinsulate, then wiring, then the 80/20.
- **#50405 "Approve my insulation + sound deadening"** (2016–20):
  - **Mendobob:** 4″ of snow on the van showed every gap in the insulation; snow melted where it was missing.
  - **This Old Light, on hein's advice:** ⅜″ minicell in the floor valleys plus ¼″ sheets, then the factory ply.
  - **Graphite Dave's Transit roof:** polyiso with Great Stuff in the gaps, Reflectix with an air space, and a Macrolux twin-wall ceiling.
  - **For this build:** after insulating, check for gaps with a thermal camera or a snowfall.
- **#36593 "DuPont Tyvek Thermawrap R5"** (2014–18): polyester batting with a breathable Tyvek face. **d_bertko:** R-5 is light for a van; heat is cheap to make up, but cooling is expensive.
  - **For this build:** Thinsulate SM600L is the same idea with better documentation.
- **#54406 "Rigid foam insulation – squeaky?"** (2017):
  - Foam rubbing on foam or metal squeaks.
  - **sprint2freedom:** 3M construction seaming tape at every contact.
  - **Graphite Dave:** glued Rmax with 3M 77, filled gaps with Great Stuff, and used Aerocel flexible foam where it curves.
  - **For this build:** foam goes only in the floor. Tape every foam-to-foam joint.
- **#34765 "Foam under fabric on walls"** (2014): 1/8″ ply, then thin Volara closed-cell foam, then vinyl, steam-stretched and stapled.
  - **glasseye:** heavy MLV fell off its adhesive in roof heat.
  - **d_bertko:** Reflectix has no real R-value without an air gap.
  - **For this build:** for upholstered wall panels, white Volara under fabric, and no MLV overhead.
- **#44071 "Insulation choices – kill me now!!!"** (2015–16):
  - **hein:** spray foam bridges gaps and traps air pockets at panel seams. Pull Thinsulate strips into the ribs with a string and a shop vac.
  - **Graphite Dave:** his Transit floor followed Orton's test floor (#40216).
  - **For this build:** the shop-vac string trick for the roof and pillar ribs.
- **#74569 "Insulating driver's door"** (2019–22):
  - **kcshoots:** insulating the front doors noticeably cuts road noise and makes the door warmer against your arm.
  - **gltrimble:** rear doors are sealed from outside and easy to do; front doors with roll-down windows can let moisture in.
  - **For this build:** Thinsulate in the rear doors (also #93383), plus the front doors if you can stand the trim clips.

### Ventilation and roof penetrations
- **#72720 "Exhaust fan for smaller location"** (2019–21):
  - **Gski:** a 3″ hole with a marine vent and a 43 cfm, 25 dBA computer fan for quiet continuous airflow.
  - **WannaSprint:** a roof fan barely moves air with everything shut; cracking the slider an inch unloaded it.
  - **For this build:** a small quiet fan with a matching inlet, since a fan with no inlet moves little.
- **#128479 "Side ventilation option"** (2024–25): Embassy's Class B uses four sidewall scupper vents with small fans instead of a roof fan, keeping the roof clear for a hatch.
  - **blutow:** exhaust should be high, where the warm, moist air is.
  - **For this build:** with the roof taken by the CCV cap, a low sidewall or floor intake plus a high exhaust in the cap or a window is the pattern.
- **#59699 "Sealant / adhesive for roof penetration"** (2017–25):
  - Sikaflex 252 bonds and seals, and Jiffy Seal works over a grommet.
  - **3Play:** nothing sticks to failed silicone or anything it touched. Sand it off and clean with toluene before resealing.
  - **For this build:** never use silicone on the body. Use polyurethane (Sikaflex) or butyl at any gland through the CCV cap.
- **#111222 "New, better ways to install Maxxair?"** (2022):
  - **Lagom:** a wooden frame inside, two layers of butyl tape, metal strips over the flange, then Dicor self-leveling.
  - **hein:** an adapter raises the joint above pooling water.
  - **For this build:** not needed with the CCV top. If CCV fits a vent in the cap, ask what sealant they use.

### Windows and stealth
- **#63788 "Replacing passenger van emergency window"** (2018–Oct 2026): the emergency window behind the driver comes out at its top bolts and clamps.
  - **TamagoVan:** a CR Laurence T-vent went in with sealant.
  - **RVBarry (Oct 2026):** AM Auto (Van Windows Direct), Motion Windows, and Mercedes OEM sliders.
  - **For this build:** if a passenger-van window needs to open, check for Transit versions of the AM Auto or CRL T-vents. An opening window plus the stepwell intake gives cross-flow without a roof fan.
- **#47718 "Opening window with screen for rear door?"** (2016–21): aftermarket rear-door vent windows exist (Van Windows Direct).
  - **GeorgeRa:** open rear windows can draw exhaust in while driving.
  - **For this build:** use an opening rear window only when parked.
- **#64875 "Is there a way to look stealthy with side windows?"** (2018):
  - **danpaul000:** his Espar exhaust plume at night gave him away to a polite police officer.
  - **For this build:** with a passenger van and a pop top, stealth isn't the aim. Insulated window covers do the real work.

### Seating
- **#96113 "Mounting 2-point seatbelts in a side bench"** (2021):
  - **Cheyenne:** side-facing seats cause severe hip and pelvic injuries in a crash; the EU banned travel in them in new motorhomes from 2007.
  - **autostaretx:** NHTSA hasn't crash-tested side-facing seats.
  - **For this build:** the factory forward-facing 2-seat bench stays the only rear seating. Don't seat anyone sideways on the cabinets.
- **#60590 "2 person seat"** (2017): shops convert the 3-seat bench to a 2-seater (Shop Dog Motors, New Image Vans, about $860).
  - **gltrimble:** a 31″ Ford Transit double seat from eBay.
  - **For this build:** the user's van already has a factory 2-seat bench; the Transit 31″ and 36″ doubles are the size references.
- **#105979 "Dinette with seat belt / shoulder harness"** (2022–23):
  - **RVCuisineScene:** a Transit double seat bolted through its tracks with ⅝″ grade 8 bolts, plus a Lagun table.
  - **Motormad:** a floor-to-ceiling steel bench frame with 12 M12 bolts into 5 mm plates, which doubles as a bulkhead.
  - **For this build:** the tall cabinet behind the bench is a natural bulkhead. Tie it to the floor and wall ribs firmly enough to stop cargo behind it.

## Round 11 (run 2026-11-29, ~1:45 PM PT; scheduled for 10:17): 18 threads
Source: forum 5 sorted by views, pages 101–112 (154 on-topic titles not yet cited). The model part of this round was v51 (water pump bay). The electrical bay was skipped because its location depends on the user's fridge decision.

### 80/20 and the bed
- **#96314 "Total weight of my 80/20 framing"** (2021): a 144 framed in 1515 modeled at 290 lb.
  - **Graphite Dave:** 1515-ULS weighs 0.079 lb/in ($0.39/in), and 1010 weighs 0.042 lb/in ($0.23/in). The same frame in 1010 would be about 154 lb. What matters is joint stiffness, not bolt strength; 15-series connectors make rigid joints cheaply. Make your own angle connectors from 3/16″ plate, with holes placed so carriage bolts fit.
  - **kcshoots, motoervan:** all-10-series builds, using 1×2 where loads are higher, and the joint design is what counts.
  - **For this build:** at about 0.08 lb/in, every 10 ft of 1515 is about 9½ lb. Add an 80/20 weight total to the model's cut list (new backlog item). Use 1010 or 1020 for non-structural pieces, like the panel-storage rails.
- **#82267 "Bed platform sheeting"** (2020–21): skin options for a welded aluminum frame: ½″ ply, foam-core composite, or hollow-core slab doors cut down and re-edged (Wheeljack).
  - **99sport:** in a sandwich panel each face carries the bending load, so the core-to-skin bond is everything.
  - **For this build:** the fold panel is ¾″ ply with edge battens. A hollow-core slab door, trimmed and re-edged, would be a lighter option.
- **#72466 "Composite panel for bed platform"** (2019):
  - **Graphite Dave:** each panel framed with 1″ aluminum tube at the ends and 1″ wood edges and stiffener, hung on a 27″ continuous hinge riveted to the tube and bolted to the 80/20.
  - **julie777, TTMartin:** Harbor Freight tri-fold aluminum ATV ramp sections as bed slats: 30 lb, rated 1,500 lb.
  - **For this build:** Dave's tube-edged panel on a continuous hinge is the same pattern as the fold-down panel.
- **#41709 "Anyone with a low roof, custom interior ideas"** (2015):
  - **Inertiaman:** a low-roof Sprinter has 63.2″ of standing height. Anyone over about 5′3″ ducks, and over about 5′9″ bends.
  - **For this build:** the full-length pop top is what makes the low roof livable. Cooking at the counter and dressing happen with the top up, and sleeping with it down in the cold (#93383).

### Heater
- **#52655 "Where did you install your air heater and why?"** (2016–23):
  - **Wrinkledpants:** under the passenger seat it's easy to rebuild, and blows across the floor like floor heat. Its exhaust exits behind the mud flap, so slush doesn't freeze it, and it takes combustion air from the frame rail like the factory block heater, so the air is clean when driving. It can be aimed at the slider to dry boots, or up to warm the bed at −20 °F.
  - **For this build:** passenger-seat base or the factory bench base. Take combustion air from the frame rail and exit the exhaust behind a mud flap.
- **#104540 "Heater under the passenger seat – why diagonal?"** (2021):
  - **Nightpanda:** moving the D2 from behind the driver seat to under the passenger seat made warm air flow front to back across the whole van, a "huge improvement".
  - **firebat45:** put his behind the driver-side rear wheel well, exhausting out the back under the bumper, near the bed.
  - **For this build:** blowing from the front toward the bed works. With the pop top, aim the outlet low and toward the rear.
- **#52230 "OK to run Espar D2 while driving?"** (2016–25):
  - Yes, and the manual supports it.
  - **Wrinkledpants:** frame-rail intake keeps dust out. Start it low and drive up to altitude rather than starting it high.
  - **borabora:** set a 23-hour maximum timer, because the thermostat makes it easy to forget the heater is on.
  - **For this build:** pre-warm the rear while driving to camp.
- **#31321 "Espar locations"** (2014):
  - **OrioN:** a D2 at 7,500 BTU against a Propex at 6,480: two 8 gal propane tanks last about 4 days running 24/7, while the same space as a diesel tank lasts about 21.
  - Don't wrap the heater in insulation; its thermistor needs airflow around it.
  - **For this build:** running a heater on the 20 lb cylinder would drain it in a couple of days of cold weather. The gasoline heater on the Transit's tank is the right call.
- **#56989 "Factory Espar vs aftermarket?"** (2017–21): Mercedes' factory heater is a D5 hydronic coolant heater.
  - **Graphite Dave:** Espar service centers couldn't fix it because it uses Mercedes controls; even Rixen's couldn't diagnose them.
  - **For this build:** an aftermarket gasoline Airtronic with Espar's own controller is serviceable by any Espar dealer.
- **#42015 "Catalytic heaters"** (2015):
  - **GeorgeRa:** stay away from any open-combustion heater, catalytic or not, in the living space. It adds moisture and can make CO, and the ventilation it needs defeats the heat.
  - **Inertiaman:** Propex's Expanse is an 8 L under-chassis propane water heater.
  - **For this build:** no Buddy-type heater inside, even with the propane on board for cooking.

### Battery
- **#108364 "LiFePO4 300 Ah heated"** (2022), a price survey running $1,512–$4,499:
  - **elemental:** Ampere Time says don't charge their unheated batteries below 0 °C at any current. The cutoff can live in the BMS, in an external relay, or in the charger.
  - **blutow:** a single battery is a single point of failure, since a BMS can die without warning; two batteries add redundancy.
  - **crockej:** a 300 Ah LiFeBlue died suddenly in the Mojave.
  - **For this build:** two 100 Ah heated batteries rather than one 200 Ah keeps lights and the fridge on if a BMS fails.
- **#76835 "Cold charging lithium"** (2019):
  - **Davydd and hein:** no LiFePO4 charges below freezing without a heat source. "Low-temp" batteries heat themselves from their own charge, so one that's fully drained can't warm itself.
  - **hein:** seat-heater pads with a digital thermostat, wrapped in Thinsulate, in under-van boxes.
  - **For this build:** buy self-heating batteries, and don't drain them flat in the cold.

### Solar
- **#112261 "2-pole solar disconnect switch"** (2022–23):
  - **Nic7320:** some cheap controllers switch the negative, so a single-pole break can leave parts live; a double-pole breaker covers every case. Some controllers can be damaged by panel voltage with no battery connected.
  - **Graphite Dave:** a Blue Sea 7208 (15 A) for 13 years. Keep the MC4 connectors off the roof where you can.
  - **For this build:** a 2-pole DC breaker between the cap's panel and the MPPT. Connect the battery first and disconnect solar first.

### Water and showers
- **#73889 "Water pump recommendations"** (2019):
  - **Midwestdrifter:** diaphragm pumps are loud. Fix with hose loops on the inlet and outlet, rubber isolation mounts, and a Thinsulate-lined box. Check valves and diaphragms can be replaced.
  - **OrioN:** restricting a pump's flow overheats it unless it has a bypass.
  - **For this build:** v51's pump bay already has rubber feet. Add a hose loop each side and line the bay with Thinsulate.
- **#115253 "Water fill spout – inside or outside?"** (2022–24):
  - **AllanB:** a hose under pressure can rupture a tank if the vent can't pass water; vents need a ½″ bore.
  - **Graphite Dave:** fills inside at the slider with a radiator-fill valve on the hose, and the system is never pressurized.
  - **For this build:** the jug is filled outside the van, so there are no fill or vent fittings at all.
- **#128942 "Hot shower discussion"** (2024):
  - **Wrinkledpants:** six years and 1.7 years full-time, showering at gyms 50% of the time and campgrounds 40%. An XPLR indoor shower into a collapsible dog pool covers the rest.
  - **Diver160651:** rarely uses his outdoor shower except to rinse muddy gear.
  - **For this build:** the wand at the slider hookup is the realistic "shower" for rinsing feet and gear. Body showers happen elsewhere.

### Cooking and windows
- **#83010 "Best 2-burner cooktop"** (2020–21):
  - **marklg:** the cheapest Dometic drop-in had broken cover hinges in 2 of 3 RV-show units; better models are fine.
  - **Graphite Dave:** a Camp Chef with 17,000 BTU burners and the regulator on the hose.
  - **For this build:** the user's Roam has its own built-in two-burner stove. Check its regulator is matched to the 20 lb cylinder's quick-disconnect.
- **#133214 "XPLR Outfitters 4-season window covers"** (2024): heavy, rigid, magnetic, and reversible (silver out in summer, black out in winter). They cover the windshield and fan.
  - **Onhiatus:** always crack the fan with covers on, or condensation builds.
  - **For this build:** XPLR-style covers for the passenger van's many windows are worth the money with a pop top. Keep a vent cracked overnight.

## Round 12 (2026-11-29, 1:57 PM PT): 18 threads
Source: forum 5 by views, pages 101–112. Weighted toward the user's new electrical plan (a 320 Ah LiFePO4, a Renogy 30 A controller, a 2,000 W inverter, 200 W of solar), plus floor insulation and window covers.

### Inverter and cabling (for the 2,000 W inverter)
- **#85199 "Inverter size – what did you go with? (poll)"** (2020–21):
  - **Graphite Dave:** two 1,000 W inverters, one engine-powered and one house. Run a smaller (600 W) microwave rather than buying a bigger inverter.
  - **billintomahawk:** a Xantrex Prowatt SW600 is plenty for coffee grinders and chargers when cooking and heat aren't electric.
  - **For this build:** with propane cooking and a gasoline heater, 2,000 W only matters for a hair dryer, an induction plate or power tools. Most of the time the inverter can stay off; its idle draw adds up.
- **#77843 "Inverter cables"** (2019), for a Xantrex Freedom 2000:
  - **Shawn182:** build cables yourself from bulk 2/0 with a proper crimper and cutters (about $100 in tools).
  - **autostaretx:** marine supply houses sell tinned cable and will crimp lugs. Measure each run with a pull-string first.
  - **HarryN:** a 2 kW system costs far more than the inverter and battery, and pros use 24 or 48 V at that size.
  - **For this build:** at 12 V and 2 kW, short 2/0 tinned cable with a hydraulic or ratchet crimper. The model's runs are under 3 ft.
- **#43680 "Inverter installation"** (2015):
  - **icarus:** 1,200 W pulls about 100 A from 12 V, so wire it straight to the battery with a fuse, not to the under-seat connector box.
  - Graphite Dave and LooseRocks: cable lengths measured with rope, and lugs from a battery store or a quality crimper.
  - **For this build:** the inverter feeds straight from the battery through the class T fuse and switch, never from the van's aux connectors.
- **#143764 "Second opinion for my electrical system build"** (Oct 2025, 4 pages):
  - **blutow:** an ampacity chart only says the insulation won't melt. Size for voltage drop too. His Victron 3 kW uses doubled 2/0, and he split 4 batteries into 2 banks each with its own 2/0 run.
  - The OP's batteries are rated 100 A continuous each, so each gets a 100 A MRBF fuse at its terminal.
  - **For this build:** the battery's continuous rating sets its fuse. If the 320 Ah battery's BMS is 200 A or less, the 2,000 W inverter is limited by it (see the model's check).
- **#67444 "Critique my electrical system"** (2018), with 360 Ah LiFePO4 and 400 W of solar:
  - **Letmehelp:** a PWM controller on 400 W of panels in parallel gives about 23 A at 12 V, so 400 W behaves like 276 W. LFP wants charge current near 1/8–1/10 of its capacity (36–45 A for 360 Ah).
  - **ThomD:** fuse both ends of the house-to-bus link. Wire panels series-parallel to keep amps down.
  - **For this build:** if the Renogy is the PWM Wanderer, expect about 70% of the panel's rating; an MPPT Rover gets nearly all of it. A 320 Ah bank would like 30–40 A of charge, so solar alone (about 15 A peak) is slow. That's another reason for a DC-DC charger.
- **#104191 "Battery meltdown… scary"** (2021–22): a Great West Sprinter's house battery cables melted, along with the wires under the van. A shop had left a positive lead loose after generator work, and it vibrated onto the steel battery box. Rewiring with in-line fuses cost $2,500.
  - **marklg:** an MRBF fuse on each battery terminal.
  - **For this build:** use a class T or MRBF fuse right at the battery positive, cover the terminals with boots, and keep loose leads off the steel. The battery on its ply shelf helps.

### Grounding and charging from the van
- **#73045 "AGM starter and lithium house battery – same chassis ground?"** (2019):
  - **avanti and autostaretx:** a chassis bond is normal, but if more than one house item (the inverter case, the solar) also bonds to the frame, current shares the frame path and shows up as voltage offsets.
  - **smead:** bonding a 24 V house system to the chassis upset his radio.
  - **For this build:** one negative path from the house system to the chassis, at the shunt's load side, plus the inverter's case ground lug. No other house negatives to the body.
- **#72421 "How much can the stock alternator deliver to the house battery?"** (2019):
  - **Graphite Dave:** Mercedes allows about 40 A for aux charging; respect it. 300 W of solar on an MPPT refills his 255 Ah daily, with alternator charging as a backup.
  - **For this build:** a 30–40 A DC-DC charger is the safe alternator draw on a Transit too. Ford's upfitter guide sets its own limits; check the BEMM for the 2022 Transit's alternator.
- **#117603 "Alternator charging cut-off?"** (2023–25):
  - **HuckFinnAdventures:** a Renogy 40 A DC-DC charger with its enable (D+) input wired through a toggle switch, so alternator charging can be turned off on demand.
  - **kcshoots:** a 200 A relay switched on by a 90-second delay after engine start lets the batteries settle first.
  - **For this build:** a Renogy DCC-class 30–40 A charger with an enable switch gives control without stressing the alternator.

### Battery heat
- **#94211 "Battleborn heated battery"** (2021):
  - **kcshoots:** four Battle Borns under his van for 4 years; only at 14 °F did the BMS block charging.
  - **blutow:** heaters that run only on charge current waste the start of a drive just warming the battery.
  - **borabora:** a battery's thermal mass and its own charge and discharge heat keep it above freezing on most 3-season nights.
  - **SSTraveler:** a Lithionics 315 Ah with an internal heater and Bluetooth.
  - **For this build:** the battery is inside the cabin behind the fridge, so it stays far warmer than under-van batteries. A heated battery matters only for winter trips that leave the van cold.

### Mounting
- **#69583 "Sheet metal thickness for plusnut / rivnut selection"** (2018–20):
  - **manwithgun:** Plusnuts hold better in thin sheet thanks to the bigger blind-side flare; rivnuts may seal the hole better. Where you can reach both sides, a plain bolt and fender washer is best.
  - **gltrimble:** a serious rivnut tool plus 60 rivnuts costs less than 60 Plusnuts.
  - **sparkplug:** M6 well nuts where weather sealing matters.
  - **For this build:** Plusnuts in thin wall sheet, through-bolts wherever both sides are reachable (the floor anchors), and well nuts at any exterior hole.

### Floor and insulation
- **#75274 "Thinsulate floor – securing problem"** (2019): PVC furring strips held screws badly.
  - **GSWatson:** use T-nuts from below or screw into the van floor. ⅜″ ply is too thin; go ½″ or more and join the edges.
  - **Sunny&75:** ¾″ MDO, biscuit-jointed, through-bolted with sealed washers.
  - **Robert-NE:** compressed Thinsulate under a floor does nothing.
  - **For this build:** firm foam (minicell or XPS) under the floor, not Thinsulate, with a fastener into the van at each panel edge.
- **#61673 "Looking for low profile floor insulation"** (2017–23):
  - **Midwestdrifter:** ½″ rigid foam plus ¼″ in the rib valleys is the sweet spot. With nothing under the floor, things freeze on it at −10 °C; with ½″, it stays above freezing. Set rivnuts in the factory rivet holes for cabinet anchors.
  - **Wanted:** slept on a bare floor in German snow and woke "borderline hypothermic".
  - **For this build:** ½–¾″ foam is enough, and the cabinets anchor at the factory holes.
- **#114561 "Radiant barriers – the facts"** (2022), quoting Joseph Lstiburek (building-science author): radiant barriers have no R-value. "Insulating" paint and bubble foil aren't insulation.
  - **Midwestdrifter:** a denser product always conducts more than real insulation.
  - **For this build:** this settles it: Thinsulate and foam only, no Reflectix or Lizard Skin as insulation.
- **#52254 "Thinsulate install tips"** (2016–19):
  - Cut it with sharp fabric scissors (Fiskars), not knives.
  - 3M 90 spray on both surfaces, let it get tacky, then press. Wear a respirator.
  - A wire fish pulls it into the ribs; small tight pieces need no glue.
  - **For this build:** buy scissors and 3M 90, and a respirator.

### Windows and ventilation
- **#116225 "DIY window covers"** (2022–23):
  - **Midwestdrifter:** Reflectix (shiny side out) helps in summer. In winter, use a dark side out and ½–1″ of batting; ½″ is the practical start.
  - **Onhiatus:** foil-foam covers with magnets under gaffer tape, 4 windows in about an hour.
  - **Pickleball:** Thinsulate AU4002 sewn in fabric.
  - **For this build:** DIY covers for the passenger van's many windows: Thinsulate in fabric with magnets, light side out in summer and dark side out in winter.
- **#37999 "Wall covering for winter camping"** (2015):
  - **RonR:** even thin HullLiner on bare metal turned cold, wet metal into "cool to the touch" with no condensation.
  - **d_bertko:** ½″ polyiso panels wrapped in fabric, pressed into the windows, were the warmest option in his house.
  - **For this build:** cover every bit of exposed metal around the slider and door frames with thin liner fabric, not just the panels.
- **#55675 "Floor vent modification"** (2017):
  - **julie777:** screen it with metal mesh against mice; it must close for dusty roads. A gate valve (RV dump-valve type), maybe cable- or dash-operated.
  - **sprint2freedom:** two 4″ screened deck plates; with the fan on high, each one sends a jet of fresh air up past waist height.
  - **For this build:** two 4″ screened deck-plate vents in the slider step area, paired with the pop-top windows.

## Round 13 (2026-11-29, 2:50 PM PT): 18 threads
Source: forum 5 by views, pages 87–112 (titles skipped earlier). Weighted toward the fuel-fired heater, the next model item, plus moisture and floors.

### Heater
- **#36627 "Aux battery AND Espar under passenger seat?"** (2014–21):
  - **Inertiaman:** fitted a D2, a 115 Ah battery, a 300 W inverter, a battery switch, a socket and a shunt in one passenger seat pedestal.
  - **ddunaway:** the heater body doesn't get very hot, but its outlet air reaches about 170 °F, so keep anything heat-sensitive away from the outlet duct.
  - **For this build:** under the bench there's room for the heater. Keep the first foot of outlet duct away from the foam, bags and wiring.
- **#43917 "Aux cabin heater: help getting started"** (2015–16), a Chinese heater at 6,000 ft:
  - **Colorado_Al:** a sea-level fuel pump run long above its altitude rating cokes up the burner. Espar sells a high-altitude dosing pump (about $170).
  - **220629:** run it on kerosene once a year to burn off soot.
  - **Nasko1:** the fuel pump only worked mounted near the tank; mounted near the heater, fuel ran back and it shut off.
  - **For this build:** mount the dosing pump close to the tank and angled per the manual, and get the altitude kit.
- **#93982 "Splitting your auxiliary line for Espar heater"** (2021–24):
  - **B_rad:** teed a D2 into the factory aux-heater fuel line with no problems, though he rarely runs both at once.
  - **mean_in_green:** drop the tank and fit a standpipe, which is the permanent fix.
  - **Kajtek1:** most fuel-line trouble is air leaks on the suction side.
  - **For this build:** the gas Transit has no aux fuel port, so a gasoline heater needs a standpipe in the tank (drop the tank, or use an installer).
- **#55202 "Webasto / Espar heater"** (2017):
  - **sprint2freedom:** the D2 steps through standby, low, medium, high and boost by itself, and takes an insulated van from 25–30 °F to 70 °F in about 10 minutes. Get the muffler.
  - **kcshoots:** air heaters are the easy route; a muffler is worth it near other campers.
  - **For this build:** fit the exhaust muffler. A larger heater spends more time on low and sooted more.
- **#51106 "Propex heat system – how much electricity?"** (2016):
  - **Capt Jack:** D2 output runs 2,100 BTU (low) to 7,500 BTU (boost), on 0.10–0.28 L/h of fuel. It handled −10 °F in an insulated 144.
  - **Midwestdrifter:** diesel holds about 1.5× propane's energy per gallon.
  - **For this build:** a 2 kW gasoline Airtronic uses roughly 0.1–0.28 L/h, so a cold night burns less than a gallon from the Transit's tank.
- **#83023 "Diesel heater shorting out power"** (2020):
  - **JoeyB:** "2 kW" is heat, not electrical draw. Draw is about 8–9 A during glow-plug start, then under 1 A.
  - **RVBarry:** if voltage at the heater is more than 5% below the battery during start, the wire is too small; more than 10% suggests a loose connection.
  - **For this build:** run 10 AWG to the heater from the fuse block, and check voltage drop at start-up.
- **#68978 "Webasto DualTop Evo 6 for high altitude"** (2018–25), from a Colorado owner at 10–11,000 ft:
  - **Wrinkledpants:** run high-altitude heaters at full power for 30 minutes at low altitude regularly, to burn them clean.
- **#70313 "Espar D2 fault code"** (2018):
  - The n5i (005) fault came from crossed control wires with the high-altitude kit and an EasyStart Select controller.
  - **Sdavis:** insulate every unused harness wire individually.
  - **vanski:** a correct wiring diagram for the 801 controller, the altitude kit and an aux sensor.
  - **For this build:** follow Espar's own diagram for the altitude kit, and cap each unused wire separately.
- **#143491 "12 V electric heaters"** (Oct 2025):
  - **autostaretx:** 600 W from 12 V is 50 A, so 100 Ah lasts 2 hours; DC heaters aren't the way to go.
  - **marklg:** a gallon of diesel holds 38 kWh.
  - **mkeys:** a 12 V or low-voltage heated blanket beats a bunk warmer for two.
  - **gltrimble:** a 350 W heater on shore power keeps a well-insulated van above 50 °F.
  - **For this build:** even the 314 Ah battery can't heat the van electrically. Use the fuel heater, plus a heated blanket for the bed.

### Moisture, insulation and floors
- **#33954 "Moisture barrier?"** (2014): most long-term owners skip a vapor barrier and leave the walls able to breathe.
  - **d_bertko:** spray-foamed walls held up through 1,000 nights.
  - **surlyoldbill:** two sleepers make a lot of moisture, so always keep some ventilation.
  - **For this build:** Thinsulate (no vapor barrier), plus a cracked pop-top window or the floor vent at night.
- **#40166 "Insulation temperature test"** (2015): with 132 °F sheet metal, Thinsulate against the metal then EZ Cool over it ran cooler than the reverse.
  - **hein:** 3M tests Thinsulate for salt spray, humidity, odor and mold, and it also damps panel resonance.
  - **For this build:** Thinsulate goes against the skin, and any foil layer goes inside it with an air gap.
- **#114380 "Flooring for wide temperature changes"** (2022): click vinyl planks gapped and swelled with temperature.
  - **Oilyhands:** ¼″ ply plus ¾″ of cork underlay under the factory floor, re-bolted with longer bolts at the factory tie-downs.
  - **hein:** porch paint plus rugs.
  - **For this build:** keep the passenger van's factory floor as the wearing surface over foam or cork, rather than planks.

### Fridge, frame, wiring, stove, vents
- **#112410 "3-way fridge install & sealing to wall"** (2022):
  - Absorption fridges need a sealed box ducted to outside vents.
  - **maint:** for anywhere in the western US, a compressor fridge wins on solar and on ease of install.
  - **For this build:** the compressor fridge (BF65 or whatever the user's is) needs only cabin air, so the rear bay's vent slots and gap are enough.
- **#40660 "Bed support question"** (2015):
  - **Graphite Dave:** his Transit's four hinged panels, framed in 1″ 80/20 at 30″ height, make a 54″ bed. He uses 80/20 for how easily things bolt to it, not for weight.
  - **Inertiaman:** compares stiffness (moment of inertia) of angle and tube.
  - **For this build:** the same panel-on-hinges idea as the fold-down panel.
- **#57311 "Truly waterproof wire splices"** (2017):
  - **rollerbearing:** from oceanography work, hot glue inside heat shrink seals splices even at depth.
  - Adhesive-lined shrink seals battery lugs.
  - **For this build:** use adhesive-lined heat shrink on every lug and any under-van splice (the heater and pump leads).
- **#4863 "Safe to cut into seat pedestal?"** (2008): don't cut seat pedestals, because the belt anchors depend on them. Pull the seat to fit things inside instead.
  - **For this build:** the factory bench and seat bases stay uncut. The heater sits beside or under the bench without cutting its legs.
- **#39639 "2-burner propane stove for a van"** (2015):
  - **d_bertko:** outdoor stoves run about 15k BTU on high pressure, while RV cooktops are low pressure. Don't mix their regulators.
  - **kjg912:** a sheet-metal heat shield behind the stove.
  - **Graphite Dave:** don't build a stove into the counter; a portable 17k BTU Camp Chef works inside or out.
  - **For this build:** the Roam's stove regulator must match its burners, and the case's lid panel needs a heat shield (already in the model's note).
- **#65717 "Solar over MaxxFan / Fantastic Vent"** (2018): panels over fans block the lid, though they do act as a rain cover. Side-venting fans fit under panels.
  - **For this build:** if CCV fits a vent in the cap, keep the 200 W panel clear of its lid.

## Round 14 (run 2026-11-29, ~5:55 PM PT; scheduled for 3:42): 18 threads
Source: forum 5 sorted by views, pages 113–124 (158 titles, filtered by topic and against the cited IDs). Weighted toward the fuel-fired heater (this round's model item), 80/20 bed and slide hardware (the last model item), thermal breaks and anchoring.

**80/20, beds and cabinets**
- **#113052 "Using HD drawer slides with 80/20"** (2022, 1 page): 80/20 linear bearings are poor for cantilevered loads, so use real slides.
  - **WarPhil:** use very low-profile bolt heads so they don't rub the moving slide member. Accuride 3732 slides are 1½″ tall, which suits 15-series.
  - **kcshoots:** 1/4-20 × ⅜″ round-head bolts (flanged where it matters) into profile nuts. 60″ lock-in/lock-out slides rated 600 lb carry a 48″ × 6 ft bike deck between two 80/20 wheel-well boxes.
  - **For this build:** check that the slide bolts for the counter's 3″ slides sit flush, or they'll rub the inner member. Flanged button heads (the same 80/20 3320 style) are fine.
- **#69066 "High Bed Install Using 8020?"** (2018–21, 1 page): a 45″-high 80/20 bed hung on the wall's two uprights.
  - **220629:** a steel ledger along the wall with slightly oversized through-bolt holes, so the body can flex; legs to the floor aren't needed.
  - **pbansen:** 80/20 shines at 90° (cabinets, overhead boxes); shimming it to a curved, leaning wall for a heavy dynamic load is hard.
  - **For this build:** supports the planned wall ledger under the 3″ butcher-block strip. Let it float slightly in oversized holes rather than tying the 80/20 rigidly to the wall.
- **#121912 "Fabricated high-bed wall supports"** (2023–24, 3 pages):
  - **Bbgq:** a sliding, hinged bed platform in Unistrut, with the channel opening sideways (about 4× stiffer that way). Leave about ¼″ of side play in any slide so the body can flex.
  - **Shawn182:** strut frame with a few wall bolts and four legs to the floor: "beyond rock solid".
  - **For this build:** the slide + flip design should keep a little side play in the counter slides too; don't shim them tight against the wall rail.
- **#68812 "Transverse bed ideas better than 2×4"** (2018–20, 2 pages): a crosswise bed is worth it in a 144 and gains little in a 170; you can't use the rear door curve.
  - **Graphite Dave:** a thin full-width platform could be 1½″ polyiso with ⅜″ ply faces, glued, with wood edges.
  - **gltrimble:** Transit doubles come in 31″ and 36″ widths.
  - **For this build:** confirms the crosswise bed in a 148. Polyiso-cored panels are a weight option for the fold-down panel.
- **#52328 "Cabinet weight reduction techniques"** (2016, 1 page):
  - **GeorgeRa:** 80/20 framing needs no structural backs; panels are cosmetic only (his are HDPE).
  - **Graphite Dave:** 15-series with baskets instead of doors, thermally isolated with plywood hangers. LED strip lights ride in the bottom slot on a ⅛″ × ¾″ flat bar slid in from the end.
  - **For this build:** skip backs on the slide-side cabinets (the wall is the back), and the slot-mounted LED trick fits the lighting backlog item.

**Anchoring and thermal breaks**
- **#64543 "Length of bolt for bench seat brackets"** (2018, 1 page): with about 1″ of floor added, the seat-bracket bolts need to be about 1″ longer.
  - **autostaretx, vavaroutsos:** the factory bolts are class 10.9 (M12 × 1.5). Replace them with 10.9, not 8.8 hardware-store bolts, because they hold belted passengers.
  - **For this build:** the frame sits on the OEM seat-mount points. Use 10.9 bolts there, the right length for the U-bracket stack, especially where the bench stays.
- **#54065 "Isolate L-track from wall"** (2017–21, 2 pages):
  - **cody:** ¼″ closed-cell foam under floor L-track, worried it lets the bolts loosen.
  - **Cheyenne:** oversized holes and nylon top-hat washers so the bolt never touches the track.
  - **LooseRocks:** dense wood is fine for most breaks; G10/FR4 where strength matters (wear a respirator when cutting it).
  - **For this build:** for the thermal-breaks backlog item, use hard breaks (FR4 or ply) under bolted 80/20 feet, not soft foam, which lets bolts lose preload.
- **#42141 "Add pop-up top to low roof"** (2015, 1 page): an early thread that ended with "go with Colorado Camper Van's pop top".

**Heater (the model item)**

The user told us mid-round that they run a portable Hcalory Toolbox 2S Plus diesel heater on the ground outside when parked, with its duct going in at the bottom of the passenger-side D-pillar and up to an outlet at the top. So the fixed-install notes below only matter for a future built-in heater; the lines marked "For this build" are written for the user's setup.
- **#125725 "Diesel heater exhaust routing"** (2023–24, 2 pages): a heater under the passenger seat with the exhaust exiting behind the front-right mud flap.
  - **blutow:** runs a gasoline Espar B4 at up to about 12,000 ft and smells nothing at the slider. He never opens the slider window while it runs and has a CO alarm on the ceiling behind the passenger seat.
  - **Happy29:** keep the intake and exhaust short and free-flowing; at altitude they run rich, not lean.
  - **Midwestdrifter:** a strong fuel smell in the exhaust means a combustion-air problem; extending the exhaust makes coking worse.
  - **For this build:** the same logic applies outside: a fuel smell at the van means the heater's combustion air or exhaust is wrong, and the exhaust extension should point away and downwind, not toward the slider or the duct.
- **#136339 "Heater with aux battery under the passenger seat"** (2024–26, 2 pages): a 2 kW heater and an AGM battery share the seat base, the heater on a CNC-cut mounting plate made from the manual's template, the battery held with ¼″ threaded rods.
  - **For this build:** not needed; the user's heater stays outside.
- **#92615 "Espar install questions"** (2020, 3 pages):
  - **Kevin H:** a D2 in a 170 with Thinsulate is plenty to the mid-20s °F.
  - **YOLOMOG:** the pump's ticking is more annoying than the fan; mount it outside on the rubber mount.
  - **Brian in BC:** mounted a D4 outside in a box after bench-testing it, ducting through a 5″ elbow.
  - **For this build:** Brian's outside box ducted in through a 5″ elbow is the closest match to the user's setup, and he found outside much quieter.
- **#54198 "Airtronic vs Hydronic"** (2017, 1 page): Airtronic (air) is simpler and very effective for cabins. Hydronic only makes sense for hot water, and it's best kept separate from the engine's coolant loop.
  - **For this build:** an air heater (the user's is). Hot water stays outside (the wash-up hookup).
- **#5376 "Where to fit an Airtronic D2"** (2009, 1 page): under a front seat is common.
  - **rlent:** mount it on the same side as the fuel tank so the fuel line never crosses the driveshaft or exhaust.
  - **d_bertko:** a few inches off the wall so the glow pin can be serviced; mid-van placement spreads the heat without long ducts.
  - **For this build:** only matters for a future built-in heater; the user's heater carries its own tank.
- **#65263 "Exhaust temperature near wood"** (2018, 1 page): the exhaust measures 300 °F+ in free air and browns paper quickly. Keep 2″ of air around it through any wood floor; use the mounting plate in a 5″ hole.
  - **For this build:** the user's toolbox heater has its outlet directly above its exhaust (per a review), so keep the first stretch of duct off the exhaust extension.
- **#82709 "Fuel pump zip-tied, not bolted"** (2020–22, 2 pages): hang the dosing pump at its 15–35° angle on vinyl-coated P-clamps or a rubber exhaust hanger, not zip ties, which fail. Only relevant to a fixed install.

**Electrical and water**
- **#83768 "Mounting Renogy inverter vertically"** (2020, 1 page): Renogy's manual says horizontal.
  - **calbiker:** vertical with the fans at the bottom may run cooler.
  - **Cheyenne:** "vertical" here means on a vertical surface; the risk is something falling into the fans.
  - **For this build:** the inverter on edge in the electrical bay should have its fans low and a guard so nothing in the bay can block them. Check its manual.
- **#123422 "DC-DC charging"** (2023, 2 pages): a Renogy 40 A DC-DC charger works with a smart alternator; its enable wire goes to an engine-running signal (D+ on the Sprinter) with a 2 A fuse, and it switches on 12–15 s after starting.
  - **For this build:** the Sprinter's fuse points don't apply to the Transit; Ford documents its upfitter connection points. Run the charger's enable wire through a switch, as 30all did.
- **#62783 "Where do you source/dump onboard water?"** (2018, 2 pages): jerry cans or military water cans are durable and simple; others fill a fixed tank from cans.
  - **For this build:** the pull-out 11 gal jug is the same approach.

## Round 15 (2026-11-29, 6:52 PM PT): 18 threads
Source: Write-Ups (forum 119) by views, pages 1–8 (151 build threads not yet cited). Picked for low roofs, pop tops, passenger and crew vans, 80/20 and mounting, the user's floor-anchor question (this round's model item), electrical and windows.

**80/20 and mounting**
- **#7757 "80-20 framing"** (2009–12, 2 pages): Graphite Dave's first 80/20 van.
  - The slot deforms when the bolt is tightened, which acts like a lock washer against vibration.
  - ¼″ ply under the floor frame isolates the 80/20 from the steel floor.
  - Wall attachment: slide 5/16-18 carriage bolts into the slot facing the wall, drill through the van's inner structure, and reach up from below to fit elastic stop nuts.
  - **For this build:** the same carriage-bolt-in-the-slot method suits the wall rail at window-sill height. Use elastic stop nuts on every through-bolt.
- **#12672 "Mounting overhead cabinets"** (2010–16): Graphite Dave bolts 3/16″ aluminum angle through each side of a roof rib, with tapered wood spacers so the angles sit square, rather than hanging weight from a rivnut in the rib face.
  - **For this build:** if anything ever hangs from the roof ribs outside the pop-top opening, clamp both sides of the rib rather than relying on a face rivnut.
- **#52227 "E-track rear deck bed support"** (2016–21), in a passenger van: E-track screwed over the plastic trim under the rear windows.
  - **pfflyer:** bed boards bolted at one end in an enlarged hole and left loose at the other, so the bed can "float" as the body flexes.
  - **For this build:** let one end of long members float (slotted holes) where the 80/20 meets the wall, matching round 14's advice.
- **#23285 "Telescoping lofted bed"** (2012): **d_bertko:** platform weight wants to go to the floor; reinforcing a whole wall adds weight. He spreads wall loads with L-track and 6″ backing.
  - **For this build:** the cabinets already carry the bed to the floor. The wall rail only needs to resist side loads.
- **#64321 "189 holes and counting"** (2018, 8 pages), a 170 crew:
  - Two Maxxfans sealed with butyl tape and a thick coat of direct-to-metal paint on every cut edge.
  - The water pump, air compressor and tank on a ⅜″ aluminum plate under the van on M10 Plusnuts.
  - The previous installer had moved the aux battery connection somewhere unsafe; he relocated it.
  - **For this build:** paint every hole you drill (DTM or primer) before fitting a rivnut or bolt.

**Passenger, crew and pop-top vans**
- **#53631 "Crew 144 pop-top camper for 5"** (2017–24, 5 pages): a factory crew low roof with a Sportsmobile pop top, kept for factory seating so kids ride in OEM seats.
  - Two years on: almost no problems.
  - 2024: the battery stopped charging because the pop top's upward-facing DC plug for the solar had corroded near the ocean. He swapped it for a plug that faces down so water can't sit in it. He also added a 10 A inline fuse at the panel output and covered every exposed positive terminal.
  - **For this build:** the 200 W panel's cable gland or plug on the CCV cap should face down or sideways, never up. Put a fuse on the solar lead near the panel.
- **#43256 "144 4x4 passenger/camper combi"** (2015–16): bench seats that unclip let a family van switch between hauling people and camping.
  - **jme3505:** a 12 AWG extension cord pushed through an existing hole as the shore-power inlet.
  - **Spike HG:** Mercedes' upfitter portal documents the alternator and aux battery retrofit.
  - **For this build:** Ford's equivalent is the Transit Body Builder's Layout Book and upfitter documents; check them for the customer connection points before wiring a DC-DC charger.
- **#46004 "T1N passenger van conversion"** (2016–24): wheel-well boxes and a galley that bolt to the factory floor seat brackets and wall PlusNuts, so the van can go back to seating.
  - **Paul Eisenberg (2023):** a heater bracket that lifts the exhaust, fuel and intake joints into the cabin is dangerous; use a sealed turret instead.
  - **For this build:** confirms anchoring the cabinets at the factory seat-mount points, as you've done.
- **#55218 "Greta Van Blau, '16 144 low roof"** (2017, 10 pages): a low roof with a **CCV pop top** (arctic insulation, paint-matched, with a Maxxair fan in the cap). He chose CCV after reading both the complaints and the Sportsmobile top failures. An Espar D2 with the high-altitude sensor ran 4 times a night in the mid-40s °F.
  - **For this build:** CCV does offer a Maxxair fan in the cap. That answers the open ventilation question: ask CCV whether yours has one or can take one.
- **#42550 "2014 low roof conversion, Wanderweg"** (2015–17): low roof with a Sportsmobile pop top. He sealed body tabs that went straight through to the outside with urethane before insulating, used Thinsulate, and dropped Reflectix from the floor once he learned it has no R-value.
  - **For this build:** look for open tabs and holes in the walls before insulating, and seal them.
- **#54995 "The Hoff," a 144 low roof** (2017–20): a Transit seat on a sliding-door cubby mount. An on-demand propane water heater on the rear door plus a pump in a fender box for a hot outdoor shower was "my lady's favorite upgrade by far."
  - **For this build:** the wash-up hookup could feed an outdoor propane water heater the same way, running outside only.

**Electrical**
- **#105940 "2021 Bike and Hike 170 2wd gas build"** (blutow, 2022–25, 7 pages): a gas van with a Multiplus 3000, Lynx distributor, SmartShunt, two 30 A B2B chargers, Blue Sea DC and AC panels and an inverter pre-charge circuit, all built on a panel and tested before it went into the van. An Espar gasoline heater was added later.
  - **For this build:** build and test the electrical board on the bench before mounting it in the bay. A pre-charge resistor avoids the spark when the inverter's switch first closes.
- **#36885 "Yet another DIY electrical build-out"** (Midwestdrifter, 2014–17):
  - **RonR:** an inverter's DC current rises as battery voltage falls (1,000 W is about 71 A at 14 V and 100 A at 10 V), so size cables and fuses at the low-voltage end.
  - **d_bertko:** if you drive often, the alternator does much of the work: daily use = solar + bank size ÷ days between drives.
  - **For this build:** the 2/0 cable and 250 A fuse already allow for the 2,000 W inverter at low voltage. A DC-DC charger matters more the more you drive.
- **#37857 "OrioN's electrical system"** (2015–17): only one neutral-to-ground bond may exist in the AC system at a time, at the active source. A fuse at each end of the alternator-to-house cable, since current flows both ways.
  - **For this build:** if you add a shore-power inlet, use an inverter/charger with a transfer switch that handles the neutral bond, and don't bond neutral at an outlet.

**Insulation, windows and curtains**
- **#39931 "Closed-cell spray foam: learnings"** (2015–22): it needs heavy prep (tape the ribs, degrease); fit rivnuts before spraying. Professional spraying warped some body panels (jackbombay).
  - **For this build:** Thinsulate remains the better choice.
- **#18615 "Orton DIY: headliner removal and insulation"** (2011–16): step-by-step B-pillar and headliner removal (seatbelt D-ring bolts are T-40; spring clips fall out, so have spares).
  - **For this build:** buy a bag of trim clips before pulling the D-pillar trim to fit the heater duct or insulation.
- **#22667 "DIY window double glazing with Lexan"** (2012–25): a Lexan panel inside each factory window, sealed to the surround. Condensation forms where air is stagnant; one owner left a breather gap, and another drilled small holes later.
  - **For this build:** for the passenger van's windows, an inner Lexan pane with a breather gap, or 3M shrink film, is a cheap upgrade from covers alone.
- **#15706 "Privacy curtains and window covers: magnets rock!"** (2011–17): neodymium magnets sewn into pockets in black cloth. Strip magnets are too weak; bare strong magnets scratch paint. Dual Lock also stops rattles.
  - **For this build:** sew the magnets into pockets for the window covers.

## Round 16 (2026-11-29, 7:45 PM PT): 18 threads
Source: forum 5 by views, pages 125–136 (146 titles not yet cited). Weighted toward thermal breaks and floors (this round's model item), the roof fan the user is about to install, the solar gland, the propane question that's still open, and the fridge bay's ventilation.

**Thermal breaks and floors (the model item)**
- **#121972 "Insulating the floor and sub floor"** (2023–24):
  - **Midwestdrifter:** anchor heavy items and cabinets straight to the chassis; the floor then needs only light fixing. Where rigid foam goes under the floor, use wood blocks in place of foam at the edges and under every through-floor bolt, or the foam crushes locally.
  - **OrioN:** glue foam to the steel and ply to the foam, and bolt anything that could become a projectile through the ply, foam and steel.
  - **99sport:** the foil or paper facing on foam board barely sticks to the foam; peel it before gluing.
  - **For this build:** the hard pads under the U-bracket anchors and post feet are exactly Midwestdrifter's wood blocks. Drawn in the model this round.
- **#53743 "Insulating cab pillars, floor & seat pedestals"** (2017):
  - **PaulDavis:** every exposed bit of metal is a direct path outside; insulation slows the big flat panels, but a van stays a tin can.
  - **hein:** pull Thinsulate strips behind the pillar trim with a string, clear of seatbelt mechanisms and airbags.
  - **DieselFumes:** Thinsulate under a floor mat squashes flat and stops working; use ⅛″ closed-cell foam there.
  - **For this build:** Thinsulate strips behind the D-pillar trim can share the cavity with the heater duct, as long as they stay off the hot end.
- **#59619 "Ready to insulate"** (2017): **hein:** Thinsulate's fibers don't absorb water and dry out; foam board can trap moisture. A breathable wall with no vapor barrier works well in vans, with the wall panels doing that job.
- **#80898 "Do weekend warriors need insulation?"** (2019):
  - **220629:** don't strip a passenger van's factory interior just to insulate for occasional camping. A 14 × 14 roof vent is the bare-minimum essential.
  - **marklg:** in mild weather, airflow matters most: screened windows and a roof exhaust fan.
  - **For this build:** with factory trim on the passenger walls, insulate only where panels come off anyway (behind the cabinets, the rear doors, the pillars).
- **#125249 "Condensation / winter camping / van storage"** (2023, 3 pages):
  - **Onhiatus:** 3–4 people sleeping all winter with a D2, and the Maxxair never below 40% on exhaust while camping.
  - **OffroadHamster:** watch the dew point; the inside humidity climbs to about 85% overnight, so run the fan when outside temperatures drop near the dew point.
  - **For this build:** with the new cap fan, run it on low exhaust all night in the cold, with the outside heater blowing dry air in.

**Roof fan and solar gland (the user's next jobs)**
- **#69832 "Maxxair and solar space, off-center mount?"** (2018–21): **gltrimble** fits panels both in front of and behind a center fan. **HarryN:** under about 400 W, the alternator does most of the charging anyway.
  - **For this build:** with the 200 W panel just behind the middle of the cap, the front is the natural fan spot (as the model now shows).
- **#111755 "Dead Maxxfan"** (2022–23): a solid green light is the fan's protected mode after a voltage spike, which MaxxAir support says is more common with lithium batteries. Pulling the fuse for a minute resets it. Airxcell sends free replacement boards for affected serial numbers.
  - **For this build:** put the fan's fuse somewhere you can reach easily, since pulling it is the reset.
- **#101141 "Maxxfan repair stories"** (2021–22): failed boards with the beep and green light; one installer's leak traced to silicone.
  - **For this build:** butyl and the sealant CCV recommends, not silicone, as the model's note says.
- **#97796 "Solar gland FAIL"** (2021): a glued-only gland lifted because stiff PV wires turning 90° lever it up.
  - **autostaretx:** drill 4 corner holes, butyl tape under the flange, small bolts with nylon-insert nuts, then Dicor over the screws and edge. Put the hole toward the front of the gland's footprint to cut the lever.
  - **SSTraveler:** Eternabond tape to rescue a lifting one; tie the wires off to relieve strain.
- **#65963 "How to secure the roof solar cable entry cover?"** (2018): same advice (screws, butyl and Dicor lap sealant). Graphite Dave keeps the MC4 connectors outside so the panel can be swapped.
  - **For this build:** check that the gland on your cap is screwed as well as sealed, with the cables tied off so they don't lever it, and pointing sideways.

**Propane (still waiting on the user's choice)**
- **#119642 "Safe way to transport a small propane bottle"** (2023): **marklg, quoting NFPA 1192:** a propane compartment needs two vents, one at the top and one at the bottom, each 0.5 sq in for every 7 lb of propane stored. NFPA 1192 5.2.3 doesn't list the rear wall or bumper among allowed outside mounting spots. A sealed box with no vents is dangerous: a leaking valve or regulator builds pressure until it bursts.
  - **For this build:** a 20 lb cylinder needs two vents of about 1½ sq in each (roughly 1⅜″ holes). A rear-door or bumper carrier isn't in NFPA 1192's allowed list, according to marklg; check that before choosing it. A hitch box or a floor-vented locker are the options to compare.
- **#48750 "Propane tank storage"** (2016–18): a sealed, floor-vented 20 lb locker; **rollerbearing:** vent area scales with the propane stored. **gltrimble:** a Manchester 10 × 23 under-mount tank on a 170 holds almost 5 gal.

**Battery, fridge, cabinets and heater**
- **#88497 "Battery over the wheel well, or behind it?"** (2020–21): over the well is fine; the slightly higher center of gravity matters little. **VanGoSki** sets cells on ¼″ minicell foam in the tray, and spreads battery and inverter around the well.
  - **For this build:** matches the battery on the saddle. A ¼″ minicell pad under the cradle helps with vibration.
- **#124668 "Battery bank securement"** (2023–25): **99sport:** an 80/20 frame bolted to the floor and the wall with rivnuts. **Midwestdrifter:** rated hook bolts or straps tensioned to D-rings.
- **#86023 "Air holes for the fridge cabinet?"** (2020): **gltrimble** wired an 80 mm computer fan in parallel with the fridge's own condenser fan, so it exhausts the warm air only while the compressor runs.
  - **For this build:** with only about ⅞″ behind the BF65 in its bay, an 80 mm fan on the compressor circuit pulling air out through the bay's vent slots is cheap insurance.
- **#117614 "Cabinet door hinges"** (2023–25): IKEA UTRUSTA (Blum-made) hinges work on ½″ fronts with 80/20 frames; Striker Fabrication sells Blum hinge mounts for 15-series.
  - **For this build:** the tall cabinet's doors can use these.
- **#125046 "Vertical L-track support"** (2023–24): L-track stiffness varies by maker; Unistrut behind recessed track spreads the load.
- **#82763 "Hazy inside from diesel heater"** (2020): a new heater burns off casting oil for the first hours, so run it on high outside first. A haze that stays means a gasket or core problem; use a CO alarm that shows ppm.
  - **For this build:** run the new Toolbox heater on high for a few hours before ducting it in.

## Round 17 (2026-11-29, 8:35 PM PT): 18 threads
Source: Write-Ups (forum 119) by views, pages 9–16 (156 build threads not yet cited). Picked for passenger vans, 80/20 practice and fasteners, the roof fan and air inlets, the heater, walls and shore power.

**Roof fan and air inlets**
- **#23817 "MaxxFan install at rear of 170"** (2012–16): fans fitted over a roof rib by notching it and building up aluminum flat bar.
  - **220629:** his plastic vent flange cracked after about 7 years; Eternabond tape resealed it. "My next van and vent will have a metal flange."
  - **For this build:** the CCV cap has no steel ribs, but check the flange and sealant every season, and keep Eternabond in the van as the fix.
- **#14979 "Orton DIY: air vent"** (2011–17): Graphite Dave's 3½ × 4½″ floor vent ahead of the rear wheel well, framed with 80/20 and wood blocks, with a ¾″ ply cover on a ¼″ closed-cell gasket that lifts on a pull cord. It feeds air past the fridge coil and up to the roof fan.
  - **GaryJ:** the van's body has pressure-relief vents behind the rear corner bumper covers, with rubber one-way flaps; removing the flaps turns them into an inlet for a roof exhaust fan (dust and exhaust are the risk).
  - **For this build:** the cap fan's inlet could be a gated floor vent like Dave's near the slider, or the body vents. Check where the Transit's are before relying on them, and keep the heater duct's port capped so the fan doesn't pull through it.
- **#98293 "2018 144 passenger 'partial' conversion for 4 seasons"** (2021–23, 4 pages): Onhiatus kept the factory passenger interior, had a shop install the fan and heater, and camped 40–50 winter nights. He added a heater snorkel to cut condensation.
  - **For this build:** the same "metal tent first, then build" path as this van.

**80/20 and fasteners**
- **#53977 "Removable 80/20 sleeper storage benches"** (2017): after 800 lb of particle-board cabinets, the owner switched to 80/20.
  - **Graphite Dave:** set panels ⅛″ back from the extrusion's face rather than in the slot; that stops rattles and lets panels come off. His F connector is for removable panels and G for fixed ones.
  - **For this build:** mount drawer-bay and end panels on clips behind the face, not in the slot, for quiet panels that come off for access.
- **#65091 "Sourcing 80/20 or T-slots"** (2018–20): 80/20's own shipping can double small orders; Grainger is sometimes cheaper for long lengths, and tnutz.com sells cheaper clone fasteners (mixed reviews). Don't mix metric and inch profiles.
  - **GeorgeRa:** buy fasteners from 80/20 or McMaster; an off-brand eBay batch was a mistake.
- **#50314 "Plusnut, jack nut, well-nut installation"** (2016): Plusnuts for thin sheet, rivnuts for thicker. Deburr each hole so the nut grips, and prime it before inserting.
- **#36306 "Side wall structure height and strength"** (2014–24): the horizontal beam at sill height is strong enough to bolt a bed rail to; PaulDavis recalls a wall load spec of around 400 lb. **d_bertko** still puts the weight on columns to the floor.
  - **For this build:** the wall rail at sill height only needs to take side loads, because the cabinets carry the bed to the floor.
- **#42719 "Elevated three-panel bed kit"** (2015–17): Unistrut rails on four 5/16″ rivnuts per side; 1⅝″ Unistrut can rub bench seats, so use ¾″ there.

**Heater**
- **#59064 "Living in a van at 9,600 ft: Webasto 2000STC review"** (2017–20): running it on low too long at altitude without burning it clean on high at lower elevations ended in an error code and a service visit (jed212). Kerosene burns off soot.
  - **For this build:** the Toolbox heater's altitude mode plus regular high-power runs, as earlier rounds said.
- **#38168 "Homemade silencers for an Eberspacher heater"** (2015): moving the ticking dosing pump to the side and wrapping it loosely in foam made it silent; intake and exhaust silencers exist. **hein:** don't wrap a solenoid pump tightly, since it gets warm.
  - **For this build:** with the heater outside, set it on a rubber mat so it doesn't drum on the ground.

**Walls, floors and insulation**
- **#17877 "Orton DIY: walls"** (2011–21): about half of Graphite Dave's wall stiffeners weren't glued to the skin at the factory, so he finished them with structural adhesive before insulating. He kept wiring out of the walls, using a 1½″ square wireway up high instead.
  - **For this build:** check the stiffeners behind the panels you remove, and run new wiring in the cabinets or a wireway, not the walls.
- **#91548 "Radiant barrier experiment results"** (2020–21): a ¾″ air gap between the hot skin and the insulation cut heat transfer most in desert sun. Compare temperatures as differences, not percentages of °F.
- **#29297 "Composite flooring: waterproof, rotproof, DIY"** (2013): a fiberglass-skinned foam-core floor, with closed-cell foam strips at the wall edges so wall liners lap over them and keep water out.
- **#25247 "Interior trim: final finishing touches"** (2013–14): wheel-well covers and pillar trim from ply, foam and vinyl, templated in cardboard.

**Passenger vans, shore power and galley**
- **#85636 "2019 passenger van weekender"** (2020–24): the passenger van's speakers, rubber floor and finished interior save cost over a cargo van. Run wiring, deadening, insulation and fan work while the headliner is down. Fuse panel under a seat.
- **#26465 "Upfitting 2013 Sprinter family passenger van"** (2013–14): an upfitted seating layout; seat rows can be reversed by moving the floor plate.
- **#33053 "ELCI circuit breaker in a conversion"** (2014–16): if you add shore power, the shore ground goes to the chassis through the inverter/charger, and Victron's manual for the 12/2000 calls for an earth-leakage breaker on the input.
  - **For this build:** only matters if shore power is added later.
- **#58567 "Portable galley project"** (2017–20): a removable galley on L-track, using carriage bolts ground down to slide into the track, with a fender washer and wing nut.

## Round 18 (2026-11-29, 9:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 137–148 (about 140 titles, filtered by topic and against the cited IDs). Picked for the family's sleeping and seating, propane, ventilation, the fan, solar mounting, wiring and window covers.

**Seating and the toddler**
- **#22790 "Child car seat in conversion Sprinter"** (2012): a family with an infant needed a real forward-facing belted seat for the car seat.
  - **Colorado_Al:** fitted a factory bench seat behind the driver, and built a top bunk for the child over the rear side bench.
  - **GeorgeRa:** in an '85 Westfalia the kids slept in a cab hammock on the door posts. One morning in Yosemite he found bear prints on the window beside his youngest.
  - **For this build:** the son's car seat belongs on the factory forward-facing bench, as now. Measure the seat installed against the tall cabinet (the model shows about 14 5/16″ from the bench's front edge to the front seat backs). Child bunks in pop tops and cab bunks are a long tradition, but they all rely on a real barrier on the open side.
- **#53958 "2nd row of rear-facing seats?"** (2017): rear-facing rows are legal in some places, but check locally; some kids get carsick facing backward.
  - **For this build:** no reason to move the bench; keep the factory seat and its mounts.

**Propane (still the user's open choice)**
- **#106829 "Manchester 6813 propane tank or alternative"** (2022–Jan 2026): the 5–8 gal under-floor Manchester 6813/6814 went on backorder for months.
  - **ionlyski (2026):** a new 6813 arrived with liquid sloshing in it. Manchester's customer service was helpful; small horizontal tanks can foam when filled fast by powerful dispensers, so fill them gently.
  - **marklg:** Manchesters fit the passenger-side undermount if you can get one.
  - **For this build:** an undermount is still the permanent option, but check availability first; a hitch box or vented locker keeps the swappable 20 lb cylinder.
- **#26229 "1 lb Manchester tank inside the van?"** (2013): refillable 1 lb cylinders have a positive shutoff, but all of Manchester's listed uses are outdoors and few stations have the right filler. **d_bertko:** a 12 V-heated portable shower avoids propane inside entirely.
- **#7477 "Cool propane tank"** (2009): composite see-through cylinders (Ragasco, Lite Cylinder) show the level and are about half the weight of steel. Some states only fill white-painted tanks, so check locally.
  - **For this build:** a 20 lb composite cylinder would let you see how much is left for the Roam stove and the outdoor water heater, and it doesn't rust.

**Ventilation and drying**
- **#52317 "Fresh air while using a Webasto Airtop"** (2016–20), for ski trips near 0 °F:
  - **Midwestdrifter:** a Y-branch flap valve on the heater's intake lets you blend outside air and recirculated air, so you choose how much fresh air comes in.
  - **Wrinkledpants:** a cracked window or roof vent lets spindrift in, and airflow depends on the wind.
  - **AKCub:** a floor vent with a hose to the ceiling pulls warm, wet air from up high.
  - **For this build:** the user's outside heater already blows in outside air, which dries the van; the cap fan on low gives it a way out (as the model notes say).
- **#33659 "RV ventilation"** (2014): fans slow down by pulsing 12 V on and off (PWM), not by lowering voltage. Windows and vents you can leave open in rain (awning-style) help most.
- **#17832 "Passive vent source"** (2011): fuel smell right after refueling comes in through the door seals when a front window is opened and the cabin pressure drops. Sidewall flip-vents can scoop air in or out.
  - **For this build:** after refueling, run the dash fan on fresh air before opening a window.

**Roof fan and solar mounting**
- **#133411 "LeMans low-profile fan feedback"** (2024–Oct 2026): **hein** runs a LeMans in his Transit low roof; fuse it at 10 A, and reversing it while it still spins blows the fuse (a resettable breaker avoids that). It's louder than his AirPlus; RVBarry measured about 7 A at spin-up and 6 A running.
  - **For this build:** another data point for the fan fuse: fans like these draw well under 10 A, so check the pre-run wire's gauge against the existing 20 A fuse, as the model note says.
- **#121159 "Solar panel air gap and VHB tape?"** (2023): **marklg (+7):** never mount a heavy panel on VHB alone; panels coming off at speed can kill someone. **Graphite Dave:** four feet bolted through the roof have held his 300 W panel for 7 years. **kj4oll:** VHB on a fiberglass roof worked, but holding an aluminum frame the panel bolts to, with Dicor over the tape edges. **autostaretx:** panels close to the roof can vibrate against it.
  - **For this build:** check how the 200 W panel is fixed to the CCV cap: bolted feet or a bonded frame with sealed edges, with a little air gap and no contact with the cap.

**Electrical and insulation**
- **#122616 "Second fuse block"** (2023): **kcshoots** runs 8 fuse blocks, each near its loads, with one feed from the battery; voltages stay within hundredths. **HarryN:** prefers 24 V for 2 kW systems.
  - **For this build:** the cubby fuse block beside the fridge, plus a small second block at the front for the existing lights and fan feeds, keeps runs short.
- **#79583 "Inverter chassis ground necessary?"** (2019): code calls for the inverter's case ground wire regardless of mounting (Graphite Dave). With shore power, a mis-wired pedestal can make the skin "hot", so bond it.
  - **For this build:** bond the inverter's case lug to the body, as the electrical note says.
- **#79221 "Freezing temps, lithium batteries"** (2019–21): Victron batteries block charging below a set temperature (5 °C default, down to 2 °C). **aksotar:** ½″ cork plus Thinsulate around his batteries was fine at −20 °F.
  - **For this build:** the self-heating Renogy inside the cabin covers this; a cork pad under it adds a little insulation.
- **#91524 "Wiring or Thinsulate first?"** (2020–21): **hein:** Thinsulate first, wires inside it, with grommets, split loom or edge guard and ½″ clearance from metal edges (SAE). **Montucky's order:** deadening, roof fan, flares, insulation, heater, wiring and plumbing, floor, ceiling, walls, cabinets.
- **#51141 "Insulated window covers (how we did it)"** (2016): DIY covers took much more work than expected, and loose magnets didn't hold; covers need to overlap the frame. A buyer quoted about $500 for a full set from an eBay maker.

**Latches, water and fridge**
- **#13399 "Catches and latches"** (2010–18): Sportsmobile uses Southco; NBB's stainless ones hold 150 lb. GJACK used Sea-Dog square rim latches.
- **#69414 "5 gallon jugs for water system"** (2018): jug owners like filling anywhere and drying the jugs between trips; a separate drinking jug avoids taste worries.
- **#99012 "Dual-zone fridge, who's using one?"** (2021–22): with one battery and a cloudy weekend, the freezer is the first thing to lose. Some run two separate fridges instead.

## Round 19 (2026-11-29, 10:20 PM PT): 18 threads
Source: Write-Ups (forum 119) sorted by views, pages 17–24 (156 build threads not yet cited). Picked for pop tops and CCV, families with small children, passenger vans, lighting (this round's model item), latches and the roof fan. From this round on, vehicle-specific Sprinter details are marked as such.

**CCV pop top**
- **#77350 "Sportsmobile pop top vs Colorado Camper Van pop top comparison"** (2019), from slamit, an installer who has owned both several times:
  - **CCV:** much larger in height, width, bed and windows; an insulated winter option; a rear window; zippered blackout shades with curved zipper corners; and room for a roof fan. Almost anyone can sit up in it. Its base price includes everything except paint match. It keeps the C-pillar intact, which he says helps rigidity in wind.
  - **Sportsmobile:** lower profile, opens the whole van without moving panels, a nicer interior finish, usually a bit cheaper, but a narrower T-shaped bed (40″ at the legs, 53″ at the shoulders).
  - **CCV bed on a low-roof Sprinter:** 54 × 80″; 75″ from the floor to the closed top, 66″ to the bottom of the bed boards. On a high roof the bed narrows to 45″.
  - **Farfrumwork:** CCV installs can take 3+ weeks; slamit says 5–8 days for a top-only install.
  - **For this build:** these bed and height figures are **Sprinter-specific**. The model's upper bed is a 53 × 76″ placeholder; measure your CCV bed boards (length, width, and height from the floor) and the model will match. A 54″-wide bed is plenty for a parent and a toddler, but the edge barrier still matters.
- **#42440 "Weekender #3, campervan pop top daily driver"** (2015–16), slamit's crew low roof with a CCV top: the top bed is 7 ft × 48″+ and 40″ tall, LED lighting top and bottom, and a roof fan he calls one of the most important things to have, paired with pop-out windows.
- **#105194 "High roof 4wd pop top build, Weekender 5.0"** (2021–22): a CCV top on a high-roof crew van for a family of 5+, a bolt-on light bar with no holes drilled, a 47 gal tank.

**Families and small children**
- **#16698 "Family camper"** (2011): a factory bench (more comfortable than a folding bench) plus bunks for three kids, including a bunk over the front seats.
  - **treehouselab:** a canvas hammock hooked to anchor points by the front windows made a bed for an infant in a '71 VW camper.
  - **For this build:** upper bunks for small kids are a long tradition, but each relies on a real barrier on the open side, as the pop-top bed note says.
- **#92853 "Weekend warrior for family of 4"** (2020–Nov 2026), a toddler and a second child planned:
  - The first winter, short trips meant the power sliding door and dash cam kept running the starting battery down; they moved them to the house side.
  - A 175 W Renogy panel on custom brackets to the factory roof rails, Scanstrut gland, an Espar heater, and a CO alarm.
  - A digital rearview mirror after a rear-door bike rack blocked the view.
  - **For this build:** your lights and roof fan run from the starting battery today; once the Renogy is in, move them to the house fuse block so short trips can't flatten the start battery.
- **#59918 "Crew camper lite for a family of four"** (2017–18), a standard-roof crew van replacing a Vanagon: kept the factory windows and relied on front vent windows and good airflow; worried about weight up high; storage boxes under the crew bench; a simple alcohol stove.
- **#18967 "Family of five travel van"** (2011–12): **boardster** warns that awning windows in the sliding door take a beating when the door is slammed open; one or two roof fans with rain sensors instead.

**Passenger vans**
- **#42631 "2016 Sprinter passenger van conversion"** (2015): the buyer switched to a 2015 Transit. Before drilling a passenger van, find the upfitter drawing showing where holes can safely go.
  - **For this build:** for the Transit, that's Ford's Body Builders Layout Book.
- **#41840 "144″ passenger van to adventure Sprinter"** (2015): the rearmost seat was bolted to the wall, giving two more attachment points without pulling trim. The bed sits on Cooper B-Line strut channels with a vinyl-wrapped ply base.
  - **For this build:** Sprinter-specific; check whether any of your removed passenger seats left wall-mounted points you can reuse.
- **#30174 "Removing rear heater and AC from passenger van"** (2013–14): the factory rear heater came out with 4 screws; plug the coolant lines.
  - **For this build:** Sprinter-specific. Many Transit passenger vans have a rear heater and A/C too; check what's behind your rear trim before planning cabinets there.
- **#46767 "Shop4Seats integrated seat-belt seat installed"** (2016–17): an aftermarket belted seat needs its own frame brackets and must sit over one of the frame beams; one owner removed a muffler heat shield.
  - **For this build:** another reason to keep the factory bench for your son.

**Lighting (the model item)**
- **#11782 "LED lights"** (2010): individually switched reading lights at each bunk so one person can read while another sleeps (Mrdi). Warm-white LEDs behind a glass shade from Sailor Sam's (bstory); d_bertko's 10 W xenon reading lights equal about 2.4 W of LED.
  - **For this build:** a switched warm-white reading light at each bed (downstairs and up in the top), separate from the main ceiling lights.
- **#20383 "Orton DIY: 12 V bed heating pad"** (2012): a 36 × 60″ 12 V bunk warming pad between the foam and mattress pad. On its lowest setting (1 of 7) at 39 °F he slept warm, and the battery used less overnight because the fridge ran less in the cold van.
  - **For this build:** a 12 V heated pad for the downstairs bed, and a low-setting one for the pop-top bed if it has a timer and overheat protection (check the maker's guidance for use with a toddler).
- **#22370 "Orton DIY: privacy/thermal curtains"** (2012): magnets fell off when doors closed; he set ¼-20 inserts in the factory trim holes with carriage bolts as buttons, and curtains with buttonholes hang on them. Cab curtains in two overlapping pieces with a Reflectix insert for winter. Put the wider curtain on the door you open second.

**80/20, latches and the fan**
- **#37942 "80/20 to L-track"** (2015): Outside Vans screws L-track to ⅛″ stainless plates fastened to the ribs; one owner added more 14 ga plate riveted to the body.
- **#74632 "DIY easy drawers and boxes"** (2019–20): **GeorgeRa** recessed his drawer fronts so Southco M1 latches engage the 80/20 1.5″ profile directly. **monoloco:** epoxy adds no strength over PVA in drawer joints.
- **#30444 "Hinge source"** (2014): **Graphite Dave:** pushbutton latches opened on the road; Southco M1-63s work and make opening easier. Southco's E6 adjustable-torque hinges hold doors open overhead.
- **#63994 "Fan rattle"** (2018–21): MaxxFan Deluxe lids can rattle; felt pads under the lid, or leaving it open, fixed it. The supplied rattle fix worked for Graphite Dave. **bcman:** the MaxxAir Plus has been rattle-free for 5 years.
  - **For this build:** when you install the cap fan, keep some felt pads handy.

## Round 20 (2026-11-29, 11:15 PM PT): 18 threads
Source: Write-Ups (forum 119) sorted by views, pages 25–32 (160 build threads not yet cited). Picked for families, passenger vans, 80/20 beds, electrical (parasitic loads, bus bars), insulation and window covers. Vehicle-specific Sprinter details are marked.

**Families and passenger vans**
- **#54874 "Family Sprinter conversion, final build"** (2017): a family of five with three young kids, skiers and bikers in Calgary, on a 144; others praise the big wheel-well storage.
- **#108303 "My 2011 170″ build (4 kids + wife who hates camping)"** (2022): seating for six, with added OEM seat brackets ("the most intimidating part"); beds on L-track with 1/16″ steel backing plates and IKEA support beams; a mini-galley so small kids can brush their teeth before bed.
  - **For this build:** don't add seat brackets yourself; keep your son on the factory bench (Sprinter-specific bracket work aside, the same holds on any van).
- **#72781 "Family explorer van"** (2019): a mechanical engineer's requirements list for four seated and four sleeping. Floor: ½″ anti-fatigue mats in the corrugations, 1″ Super TUFF-R, then the factory ply.
- **#74815 "My 144 family of 4 van"** (2019): chose the passenger van for the windows. **OffroadHamster:** with two little girls, all the glass hasn't been a problem, even winter camping at 15–20 °F. **GSWatson:** two roof fans, one pushing and one pulling, plus a vent window. The owner worried about losing the passenger van's rear A/C for the kids in Florida heat.
  - **For this build:** passenger-van glass is livable in the cold with good window covers (the next backlog items).
- **#59707 "Bessie Blue, family adventure vehicle"** (2017): a passenger van chosen for light and seating flexibility; Thinsulate throughout; a 260 Ah AGM under a seat.
- **#79051 "Passenger 144 weekender"** (2019–20): kept one three-seat bench and cut it to two seats; Thinsulate and Noico; on a roof with A/C, room for one 60-cell panel (about 51 × 76″ of flat roof).
- **#100975 "140 passenger low roof"** (2021–22): removing the factory rooftop A/C (evacuate the refrigerant first, $40 at a shop); the factory floor ply is riveted in, with no insulation under it.
  - **For this build:** Sprinter-specific; on the Transit, check whether your passenger van has a rear heater or A/C and what's under the factory floor before planning around it.
- **#66265 "Family weekender on a budget"** (2018): side steps because kids and adults struggled to climb in; polyiso instead of Thinsulate to save money.

**80/20 beds and fasteners**
- **#110902 "8020 bed on L-track"** (2022): a 15-series bed frame on aluminum channels bolted to L-track stud fittings, with plain corner brackets. **mike2016 (+3):** use 4-hole gussets at the corners, especially at the front where you climb in; L-brackets alone loosen over time and let the beam rotate. 5/16″ PlusNuts every 18″ or so into the body.
  - **For this build:** matches the model's advice to swap in 4338 8-hole gussets at the corners that carry the bed and the slide-out.
- **#61929 "Platform bed quick-release fastener"** (2017): a ¼ × 2″ aluminum bar that fits the 15-series slot, locked with Rockler quick-release cams, holds a platform to 80/20 benches; gaffer tape on the bar stops rattles.
- **#18946 "Orton DIY: 80/20 tie-down bolt"** (2011): a 5/16″ × 1″ T-bolt (80/20 #3295) that turns 90° in the slot, with a nylon washer and a female eyebolt, makes a tie-down anywhere along the 15-series slot.
  - **For this build:** a cheap way to add strap points for the Roam case, the jug and the mattress pads.
- **#22360 "Brainstorming 8020"** (2012): a futon-style 80/20 frame over drawers; 80/20 sells hinges for 15- and 30-series; ready-made jackknife RV sofas are the alternative.

**Electrical**
- **#37613 "Parasitic prevention"** (2015): **Graphite Dave:** a switch on each light rather than one central switch; his 1,000 W inverter left on overnight with no load used 7% of a 255 Ah battery. **PaulDavis:** with solar, 100 mA loads aren't worth worrying about. **hein:** put the electrical center close to the batteries and loads to keep runs short.
  - **For this build:** switch the 2,000 W inverter off when not in use; its idle draw is the biggest parasitic load you'll have.
- **#38020 "Copper bus bars"** (2015): **hein:** 3/16 × 1″ copper bar from inverter to disconnect; copper work-hardens if it flexes, so stack thin strips and use generous bends; don't jumper batteries with straight bars (vibration stresses terminals); insulate the positive bar. **ColoradoTom:** Eriflex Flexibar laminated copper for flexing connections.
  - **For this build:** your runs are short 2/0 cable, which is fine; if you use a bar anywhere, insulate it and keep it off the battery terminals.

**Insulation, doors and windows**
- **#13642 "Foam filling the back door?"** (2010): bare rear-door metal pulled heat out at 31 °F. Curtains, even thin ones, make a big difference; suction-cup insulated covers on the front windows had a "huge impact"; shrink-film window kits make a cheap dead-air layer. **Colorado_Al:** spray foam glued his door latch rod; he had to pry the door open.
  - **For this build:** Thinsulate in the rear doors, kept clear of the latch rods, plus window covers.
- **#65103 "Roof insulation, headliner sagging"** (2018): 1½″ Thinsulate pushed a factory headliner down and popped its fasteners. **hmbltn:** glue the Thinsulate to the roof with 3M 90; a Reflectix layer pressed against it does nothing.
  - **For this build:** most of your roof is the CCV cap, but any Thinsulate above the remaining factory headliner should be glued up, not resting on the panel.
- **#120415 "Insulation for heat"** (2023): **Midwestdrifter:** insulation reduces heat gain; aim for insulation everywhere rather than thick insulation in some places (R1 to R2 on floor and windows beats R4 to R6 in walls). **marklg:** shiny "insulation" does little without a big air gap; in the desert, park in the shade.
- **#13465 "Cheap venting rear windows"** (2010): teardrop-trailer windows cut into the rear doors. **Old Crows:** don't leave them open while driving; exhaust gets drawn in.

## Round 21 (2026-11-30, 5:45 PM PT; scheduled for 12:01 AM, delayed): 18 threads
Source: Write-Ups (forum 119) sorted by views, pages 33–40 (160 build threads not yet cited). Picked for the electrical item (charging), window covers, fridge restraint, through-bolting, lighting and passenger vans. Vehicle-specific Sprinter details are marked.

**Charging and the battery**
- **#108386 "Lithium battery charger"** (2022), a 100 Ah LFP with a Renogy 40 A DC-DC charger and solar, no inverter, wanting shore charging:
  - **borabora:** a 15 A shore outlet could feed far more than a 100 Ah battery needs; 15–30 A of DC charge fills it overnight. Victron makes suitable chargers.
  - **TrackSprinter:** an inverter/charger is the most flexible; his charges 200 Ah at 70 A in about two hours. Size the AC wiring for the worst case.
  - **HarryN:** an Iota DLS-45 with the IQ4 module is bulletproof.
- **#137893 "Did my new LiFePO4 kill my converter?"** (2025): an 18-year-old RV converter stopped charging after a switch from AGM to LFP. **OrioN:** old converters don't recognize LFP's higher resting voltage and sit in float, too low to charge it. **SSTraveler:** a small Victron AC charger is the fix; a 10 A (AC) model gives roughly 100 A of 12 V charging. **borabora:** check that solar and alternator charging are set for lithium too; voltage is a poor state-of-charge gauge for LFP.
  - **For this build:** set the Rover to lithium (already in the model's notes), and if you add shore power, buy an LFP-capable charger rather than a generic converter. The DC-DC charger (this round's model item) is the main way to charge from the van.
- **#104780 "Battery tray upgrade from factory auxiliary battery"** (2021–23): an under-hood dual 6 V tray replacing the factory aux battery; removing the washer reservoir and relocating the ECU.
  - **For this build:** Sprinter-specific. On a 2022 Transit, check Ford's Body Builders Layout Book for the customer connection points and whether your van has a factory second battery before planning DC-DC wiring.

**Fridge and through-bolting**
- **#56574 "Engel chest fridge anchor turnbuckles"** (2017): four 5/16″ stainless eyebolts through the 80/20 frame and the floor (fender washers, nylon lock nuts) anchor the frame and give tie points; four 3/8″ turnbuckles with shackles hook the fridge's handles. Engel owners report very little heat from the fridge.
  - **For this build:** the BF65 stands in its bay, but the same eyebolt-and-strap idea makes a solid hold-down for the fridge, the jug and the battery.
- **#69459 "Through-bolt backing plates"** (2018): wheelchair-securement backing plates (Q'Straint, Sure-Lok) are made for this; stainless fasteners and fender washers hold up far better in road salt than plated graded ones. Galvanized strut offcuts from tower contractors make cheap backing.
- **#97754 "Securing a box over rear wheel wells"** (2021): bolts through the floor with big fender washers underneath hold best (the floor flexes before the bolt fails); self-tappers spread over many points with CA on the threads survive off-road use.
- **#98019 "Questions about 80/20 and ventilation"** (2021): someone planned to glue a 10-series floor frame onto MLV and foam; replies push toward mechanical anchoring, and **RVBarry** calls the plan's elaborate insulation "possibly overkill".

**Window covers and curtains (next backlog items)**
- **#55498 "Window covering tutorial"** (2017): dark felt street side, Warm Windows insulating fabric, a raw-silk room side, quilt binding, and rare-earth magnets in sewn tabs.
- **#94180 "Sprinter privacy curtains DIY"** (2021): a cab curtain copied from Canyon Adventure Vans' design for under $90: fabric with ¾–1″ foam backer rod and a dowel, split near the driver's seat so it rolls up out of the way.
  - **For this build:** magnets in sewn tabs (not loose) on the side windows, and a split cab curtain behind the front seats for privacy and warmth.

**Lighting**
- **#17267 "Orton DIY: ceiling lights"** (2011): West Marine LED fixtures with switches on each fixture, the front one with 4 red LEDs for night use; 16/2 cords to a screw bus on 12/2 from the panel, inside a high Panduit wireway.
  - **For this build:** a red or amber night setting, as the model's lighting note suggests for checking on your son.
- **#57842 "Add-ons to factory dome lights"** (2017): LED bolts in the headliner wired back to the factory dome light; the factory lights are always-positive and switched on the ground side, so add-ons wired to them must be too.
  - **For this build:** the principle (check how the factory circuit is switched) applies; the Transit's wiring differs, so check before tapping a dome light.

**Passenger vans and ventilation**
- **#100226 "Weekender passenger van conversion"** (2021): a 15-passenger 170 with 1″ 80/20 kitchen, beds and fridge unit, anchored with custom aluminum angle to the seat rails, D-rings and floor bolts; he redirected the factory rear heater's vent around a cabinet with a 3D-printed shroud, and a floor fan moves a lot of air quietly.
- **#94053 "Non-slip cover for passenger-van floor with seat tracks"** (2021): the factory floor is slick; vinyl runners with crosswise grooves or entry mats give grip and keep the seat tracks usable.
  - **For this build:** a cut-to-fit mat in the aisle keeps the factory floor (and its mounts) intact.
- **#29829 "Exhaust fan mod"** (2013): a 10″ radiator fan on a 7 A PWM controller behind exterior louvers, whisper-quiet at low speed in Death Valley.
- **#95913 "Removing MaxxAir Deluxe to fit a carport"** (2021): the low-profile MaxxFan is about 2.85″ tall but has fewer speeds, no thermostat and no rain cover; an underbody fan (Pika) pushing air in through the floor is another option.

**Water and standards**
- **#36182 "How I winterize my fresh water system"** (2014): a 3-way valve before the pump selects the main tank, an antifreeze tank, or a portable jug.
  - **For this build:** with the jug system, winterizing is just running the pump dry with the jug out and blowing out the hose, as the notes already say.
- **#53433 "Freeze protection thermostat"** (2017–19): about the house left behind, not the van: a mechanical backup thermostat so a dead battery in a programmable one can't freeze the pipes.
- **#57713 "RVIA/ANSI/NFPA RV construction standards"** (2017): NFPA 1192 drafts can be read free with an account.

## Round 22 (2026-11-30, 6:30 PM PT): 18 threads
Source: Write-Ups (forum 119) sorted by views, pages 41–48 (160 build threads not yet cited). Picked for latches, bed supports, seating with child seats, slides, ventilation, window covers, electrical and propane. Vehicle-specific Sprinter details are marked.

**Seating and kids**
- **#116292 "Transit two-seater, left or right version, bolted in 2nd row"** (2023): Transit double seats come in 31″ and 36″ widths with the legs on either side. **jmole**, with child seats installed, put the belt retractors on the aisle side so they don't stick into the walkway and the buckles are easy to see and reach (car seats only work buckled). **MyTime** bolted Transit seat rails through ⅛″+ plate and the floor, and found one leg over the fuel tank, needing the tank lowered and 3/16″ steel brackets under the frame.
  - **For this build:** these are Transit seats, so this one applies directly. Keep your son on the factory bench and its factory mounts; when you fit the car seat, check you can reach its buckle with the tall cabinet in place.

**Latches, drawers and beds**
- **#145450 "Cabinet and drawer latches, still looking"** (Jan–Apr 2026): an owner who finds finger-pull slam latches painful went with Serg Supply's adjustable slam latches (6–18 mm fronts, 25 × 86 mm cut-out) and is "extremely happy". **blutow:** slam latches on drawers are no harder than normal pulls; the cost is the only drawback. **vreihen:** toolbox-style full-length grab handles that release the latch as you pull.
  - **For this build:** the model's Southco M1-64s are one option; full-width handle latches are kinder to small hands, which matters as your son grows.
- **#142911 "IKEA Skorva bed supports FTW"** (2025): four Skorva beams and brackets ($60), two sheets of ⅜″ Baltic birch and L-track fittings make a removable bed for a fraction of a commercial system.
- **#136706 "EngineersWhoVanLife: 80/20 galley drawers"** (2024): a guide to under-mount drawer slides, which need no cross frames.
- **#97403 "Garage slide-out: drawer slide vs linear slide"** (2021): linear slides aren't full-extension and don't lock; a pickup bed-slide has both and a much higher rating.
- **#114849 "Hinged top on an 80/20 bench"** (2022–23): **Graphite Dave:** full-length aluminum piano hinge without holes (3″ open, ¼″ pin, 0.090″ leaf) drilled where you need it; on extrusions with the angled anti-vibration slot lips, add a flat washer under the hinge so it sits flat.
  - **For this build:** the same tip applies wherever a hinge or bracket bolts flat onto the 15-series slot face.

**Ventilation and windows**
- **#57661 "Step vent project"** (2017): a 10 × 4″ laser-cut acrylic step vent with stops for closed, half and full open, as the roof fan's inlet.
  - **For this build:** close to the planned slider floor vent (backlog).
- **#85441 "Ventilation"** (2020): **gltrimble:** fixed glass in the slider; venting windows there get pounded by the door and rattle. **MT170:** a slider window helps see the lane when merging.
- **#63579 "Reflectix with an air gap"** (2018): foam backer rods glued behind Reflectix make an air gap, but **avanti** warns it creates a sealed space that pumps in humid air and can't dry out.
  - **For this build:** no sealed air gaps behind panels; Thinsulate, and window covers on the inside of the glass.
- **#138822 "Max fan spacer"** (2025): one owner poured liquid rubber into a dam to make a level seat for a roof fan's flange.

**Electrical**
- **#72920 "Ground interior house batteries to frame"** (2019): any bare-metal body point with a big enough bolt and cable works for a chassis ground; others run a dedicated negative to every load.
  - **For this build:** one chassis bond from the shunt's load side, as the electrical notes say; the DC-DC charger's negative goes to a chassis point near the driver's seat pedestal.
- **#86882 "Battery disconnect relay"** (2020): Gigavac latching contactors or Blue Sea remote battery switches, driven by the battery monitor's relay, cut the house feed on low voltage.
- **#94677 "LiFePO4 top balancing"** (2021): DIY cells top-balanced in parallel at 3.65 V for 236 hours; use an accurate meter.
  - **For this build:** your Renogy is a packaged battery with its own BMS, so none of this is needed.
- **#51240 "Shore power cord hazards"** (2016): corroded or loose shore connectors overheat; **GeorgeRa** switched to a 30 A SmartPlug inlet.
- **#104183 "LED cube light mounts to factory hole"** (2021): a lit switch has a third terminal for its own light's negative.

**Water and propane**
- **#136707 "EngineersWhoVanLife: camper van water system"** (2024): a guide to tanks, PEX-A vs PEX-B and hot water. **KomradQuestion** filters on the fill side; earlier threads warn that carbon on the fill strips the chlorine that keeps stored water clean (electrical-plumbing-heat-research.md).
- **#93931 "Over the wheel well water tanks"** (2021): curved 20–24 gal wheel-well tanks (Agile Off Road, Northwest Conversions, Titan Vans).
  - **For this build:** Sprinter-specific shapes; your jug system doesn't need one.
- **#149510 "Mopeka tank monitors"** (Nov 2026): Mopeka's ultrasonic sensors were less accurate on water tanks than Wema/KUS; they come from propane gauging. **marklg:** foil-backed insulation near SeeLevel sensors throws them off.
  - **For this build:** a Mopeka sensor stuck under your 20 lb propane cylinder is what it's made for: a phone gauge of how much is left for the Roam stove.

## Round 23 (2026-11-30, 7:20 PM PT): 18 threads
Source: the last Write-Ups pages (forum 119, pages 49–51, where the list ends) and forum 5 by views, pages 149–156. Vehicle-specific Sprinter details are marked.

**Battery, charging and electrical**
- **#117411 "Installing Renogy LiFePO4 battery vertically"** (2023): **autostaretx:** the old rule is any position but upside down. **blutow and elemental:** most of these batteries use prismatic cells with vents on top, and cell makers restrict orientation, so prefer upright and check with the battery maker. **borabora:** Renogy doesn't build its own cells, so press them for the cell maker's guidance; Battle Born's "any orientation" applies to its cylindrical cells only.
  - **For this build:** the model already flags that Renogy doesn't say which face is up on the Reserve Mini. Stand it upright (terminals up) unless Renogy's manual says otherwise.
- **#70051 "Best battery charger for occasional shore power"** (2018–19): a 30–40 A bench charger with a lithium mode is the simple answer if you rarely plug in; skip a big inverter/charger.
- **#87990 "Add 2nd alternator"** (2020): **gltrimble:** a Nations 280 A second alternator pushes 80–100 A into 420 Ah of lithium.
  - **For this build:** Sprinter-specific bracket and kit; your Transit's CCP2 plus a 50 A DC-DC (model v73) covers it, and Ford offers its own dual-alternator option if you ever want more.
- **#121010 "Tapping into factory ceiling LED lighting"** (2023–24): the factory headliner lights run off the starting battery and come on with the doors; keep camp lighting on the house battery. **hippy:** extend the factory lights to useful spots and keep them for "lights on when I unlock".
  - **For this build:** matches the lighting note: move your lights to the house fuse block once the Renogy is in.
- **#41414 "12 V LED recessed lighting help"** (2015): warm 2.5 W LED pucks from Sailor Sam's; push-lens LEDs that switch at the fixture save wiring.
- **#111315 "Battery bank cooling fan with thermostat"** (2022): **blutow:** LFP batteries make little heat; an inverter/charger running hard makes more; venting a bay to outside just pulls hot air in elsewhere.
  - **For this build:** the fridge bay fan (v71) is the one that matters; the battery bay's vent slots are enough.

**Heat, insulation and windows**
- **#143498 "Sizing diesel air heater"** (2025): a 144 passenger van with windows all round and no covers. **Wrinkledpants:** their D2 nears 20,000 hours full-time in Tahoe; with XPLR 4-season covers they hold temperature to 0 to −10 °F, without covers it runs medium to high in the teens. **borabora:** two 2 kW heaters give redundancy in real cold.
  - **For this build:** your outside 8 kW-rated heater has plenty of reserve; window covers (model v74) are what make the glass livable.
- **#44922 "Insulating rear wheel wells"** (2016): **hein:** bedliner spray on the outside of the wells, Thinsulate wrapped inside.
- **#135002 "Family adventure van build"** (2024): butyl and Thinsulate behind the window trim rings.
- **#77514 "Squeak prevention for wood on van walls"** (2019): 2 mm foam underlayment glued with 3M 90 wherever wood or metal can move; neoprene foam tape; or bond with Sikaflex or VHB.

**Ventilation**
- **#96528 "Fan that sits flush with the roof"** (2021): low vents and fans (Ventline 3¼″, Flettner slimline, G&C LeMans) for under solar panels.
- **#63548 "Forward-mounted MaxxAir fan"** (2018–23): **hein:** fans at the most forward roof position aren't noticeably noisier from wind, and an insulated vent cover cuts the noise further.
  - **For this build:** your fan goes in the CCV cap's front, which the model already shows; the cap isn't a Sprinter roof, so the rib positions don't apply.
- **#149696 "Aftermarket replacement PCBs for MaxxFan"** (Nov 2026): a 10-year-old MaxxFan board died from moisture; Maxxair's replacement board is priced near a new fan; an open-source replacement controller ("Minuet") is in the works.

**Seating, kids and mounting**
- **#77971 "Bunk bed over cab/crew seat"** (2019): a removable plywood platform across the front seats (on magnet-held 2×4 legs) for small kids, about 63″ between the door armrests in an Express.
  - **For this build:** another option for your son later, but the pop-top bed is the plan for now.
- **#143352 "Limitless or Alpine Van Works double bench swivel?"** (2025–Nov 2026): swivel bench bases flex some under a tall seat back; Alpine's $2,000 base is sturdier.
  - **For this build:** keep the factory bench fixed; a swivel would complicate the car seat.
- **#105983 "Number of PlusNuts per bed rail"** (2022–23): owners use about 10 × ¼-20 PlusNuts per rail with extra at the ends, or 3 × M6 rivnuts at each of 4 mount points; **autostaretx:** think about point loads like knees climbing in.
- **#149561 "Tactic Engineering magnetic mounts"** (Nov 2026): 123 lb-pull magnets hold traction boards and a 2 gal water can (about 19 lb) on the rear panels with no paint damage after 3 years.
- **#71907 "Digital temperature controller in a compressor fridge"** (2018): a link to a build page; nothing to add.

## Round 24 (2026-11-30, 8:15 PM PT): 18 threads
Source: forum 5 sorted by views, pages 157–164. Vehicle-specific Sprinter details are marked.

**Kids and seating**
- **#140013 "Retrofitting a seat belt into a bench seat for child seats"** (2025), new parents with a homemade wooden dinette bench:
  - **autostaretx** gives the federal numbers: 3,000 lbf at each lap-belt anchor, 1,500 lbf at a shoulder-belt anchor, and 5,000 lbf for the whole belt assembly in a sled test.
  - **gltrimble:** a 31″ Transit double seat (36″ also made) on ½″ bolts through the Transit floor rails with ¼″ backing plates under the floor; it tilts forward on its factory latch.
  - **sprint2freedom:** treat the seat and belt as one engineered, tested unit, not a belt added to a home-built bench.
  - **For this build:** applies directly. Your son's car seat stays on the factory bench, which is that tested unit; don't put a car seat on anything you've built. The model's next item draws it there.
- **#127523 "Anyone else like lower bed heights?"** (2023–24): a 5′3″ owner dislikes climbing into a high bed; marklg's couch-bed at 20″ suits a 5′ partner.
  - **For this build:** your crosswise bed at about 27″ is easy to sit on and climb into; it's the pop-top bed that's the climb.
- **#45685 "Custom foam mattress recommendations"** (2016): IKEA's cheapest 4″ foam cut to size with an electric knife is comfortable; memory foam sleeps warm.

**Electrical**
- **#140183 "New Victron Orion XS 1400 DC-DC charger"** (2025): still 50 A on 12 V, adds 24 V support and cooling fins; a firmware update lets it trickle-charge the starter battery from the house side. **Happy29:** 98.5% efficient, barely warm at full output, but give it airflow (he runs a low-rpm fan only when the engine is running).
  - **For this build:** the modeled 50 A Orion XS sits in the open cubby beside the fridge, which has airflow; a Bluetooth starter-battery top-up is a nice extra for long sits.
- **#105574 "DC-DC charger vs. dual battery isolator"** (2021–22): a DC-DC charger acts like a fixed load (40 A in his case) and stops when the house battery is full; set its start/stop voltages between the van's engine-off and engine-running voltages.
- **#115850 "B2B charger for starter battery"** (2022–23): a small Victron Orion-Tr 18 A can keep the starter battery up from the house bank.
- **#54546 "Custom electrical bus bars"** (2017): 1 × 3/16″ C110 copper bar replaces short heavy cables; match the cross-section, bend in an S if the studs are at different heights, insulate it.
- **#4801 "Safe battery location inside van?"** (2008): sealed batteries in a box behind a seat, screwed or bracketed to the floor; the seat back helps stop them in a crash.

**Ventilation and the fan**
- **#99453 "MaxxAir fan modification advice"** (2021): **Graphite Dave**, quoting MaxxAir's manual: the MaxxFan must be fully open or fully closed while driving; his gearbox broke driving with the lid part-open.
- **#74528 "MaxxAir fan rattles"** (2019): a newer fan's lid rattled when closed; **Graphite Dave:** MaxxAir supplied a plastic roller and a rubber U-strip for the lid's edge to stop rattles.
  - **For this build:** when you install the cap fan, close it fully before driving, and keep the anti-rattle strip on the lid.

**Window covers, curtains and insulation**
- **#130960 "Video disproving window covers?"** (2024): **Midwestdrifter:** foil-faced covers make a dramatic difference in direct sun; in winter, face the foil in, or use black out. **gltrimble:** the windshield is the weak spot; XPLR's four-season windshield cover overlaps the A-pillars and seals round the mirror.
  - **For this build:** matches the window-cover note (v74); add a fitted windshield cover for the cab.
- **#52311 "Insulated curtain material"** (2016): **sprinterPaul** (who later started XPLR) used Diamond ripstop with 150 g Thinsulate and 100 N35 12 × 3 mm magnets for about $18; moving blankets on screws are the quick fix.
- **#86645 "Lazy headliner insulation"** (2020–23): Thinsulate slid above the cab headliner without removing it; watch the side airbags. **yetiuk:** a heavy curtain between cab and rear made an immediate difference.
- **#77035 "Preventing floor squeak"** (2019): marine-grade flexible adhesive between wood, foam and metal; **hein:** a thin layer of Thinsulate TAI1547 between hard layers stops squeaks.

**Propane, heaters and beds**
- **#98994 "Using an Igloo cooler to store a propane tank?"** (2021): **marklg:** no; a propane locker needs to be airtight to the cabin with two vents to outside, and he'd rather keep propane outside, especially overnight (NFPA 1192).
  - **For this build:** still waiting on your propane choice; a cooler isn't a locker.
- **#137193 "Propane vs. diesel heaters"** (2025): propane furnaces need less service; diesel heaters modulate output and cost less to run. **RVBarry:** never an unvented "Buddy" heater inside.
- **#59526 "Mounting beds to the void in the rear window area"** (2017–18): **220629:** van walls easily carry loft beds; commercial beds like Adventure Wagon's MOAB hang on one stud per corner.
- **#84065 "Cabinet latch?"** (2020): cheap latches rattled and let drawers open on turns with kids; Southco M1-64 plastic latches (17 in one van, no trouble) or elbow catches set to need slight pressure fixed it.

## Round 25 (2026-11-30, 9:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 165–172. Vehicle-specific Sprinter details are marked.

**Pop top, solar and fan**
- **#113381 "Buffeting with solar panel"** (2022): a Chevy Express with a fiberglass high top shook at 40–75 mph after a 100 W rigid panel went on. **3Play:** it's likely the fiberglass roof resonating, not the panel; stuff a foot-square block of polyethylene foam between panel and roof, or add stiff foam supports mid-span; VHB-mounted side supports avoid more holes (tinman).
  - **For this build:** your 200 W panel sits on a fiberglass CCV cap; if you hear drumming at speed, foam pads under the middle of the panel are the first fix.
- **#73736 "MaxxAir Fan Deluxe + solar + surfboards"** (2019): a roof rack about 4″ above the vents lets boards ride over them; GSWatson prefers side-mounted board racks.
- **#62759 "Awning-type windows vs sliders"** (2018): awning windows can stay open in rain and give full opening; sliders give half but have no mechanism to fail.

**Electrical**
- **#124007 "Causes for voltage drop in electrical system"** (2023): a full-timer's inverter low-voltage alarms grew over months; the cause was oxidation between a fuse and its washer, found because that joint got hot. **autostaretx:** measure voltage drop across each joint under load and compute resistance (V/A); **marklg:** an 8-ton crimper with dies chosen by cross-section, and test crimps cut open.
  - **For this build:** after the first trips, feel or IR-check every 2/0 joint (battery, class T fuse, switch, shunt) under inverter load; warm means redo it.
- **#61672 "Disconnecting solar when below freezing for LiFePO4"** (2017): an ITC-1000F thermostat driving a contactor, or a Victron BMV's temperature relay, or a BatteryProtect's remote input, stops charging below freezing.
  - **For this build:** the Renogy Reserve Mini self-heats and pauses charging below 32 °F, so you don't need this.
- **#128486 "12 V to 12 V starter battery maintainer"** (2024): a Victron Orion-Tr 18 A from house to starter battery with a switch, or a BatteryMINDer on shore power, keeps a starter battery up on long sits.
  - **For this build:** the Orion XS (v73) can do this by firmware; Sprinter's "battery low" texts are Mercedes-specific.
- **#69929 "Electrical system stress test"** (2018): a 1,500 W microwave on a 12 V system; **Graphite Dave:** an MPPT turns panel volts × amps into battery amps, so higher-voltage panels gain more.
- **#20530 "Fridges 101: real-world power usage"** (2012): a compressor fridge's rated amps are while running; its daily use depends on duty cycle, which climbs with cabin temperature. **NBB:** small thermostat fans on the condenser cut consumption.
  - **For this build:** another vote for the fridge bay fan (v71).

**Insulation and floors**
- **#31521 "Why don't people insulate the pillars?"** (2014): **hein** dropped a string and pulled rolls of Thinsulate into the pillars and channels. **d_bertko:** the cab glass loses far more; an insulated windshield and front-door cover does the most.
- **#62121 "Insulating ceiling ribs"** (2017–18): don't spray foam the ribs (the metal bypasses it anyway); pull Thinsulate through for sound, and run wires in a surface raceway you can add to (HarryN, Legrand wiremold).
- **#64781 "Passenger/crew van floor: add insulation or plywood?"** (2018–21): most keep the factory passenger floor and add minicell in the corrugations or a thin layer under it.
  - **For this build:** matches keeping your factory floor and its seat-mount holes.
- **#57804 "Landau vs minicell foam"** (2017–19): both are cross-linked polyethylene; minicell is firmer under heavy cabinets, tanks and batteries.

**Mounting, beds and water**
- **#72290 "Rear door wire fish"** (2019): getting wire from the rear pillar into the rear door through the rubber boot is fiddly; work from the door side after unclipping the boot's plastic ring.
  - **For this build:** Sprinter-specific door; the Transit's rear-door boots differ, but the same patience applies if you add a light on the rear doors.
- **#18151 "Removable rear bed and two-passenger setup"** (2011): "oven rack" side brackets at two levels let a platform sit low as a bench or high as a bed; Graphite Dave's table/bed converts in 10 minutes on T-bolts in a floor 80/20 rail.
- **#55854 "High bed platform for a passenger van"** (2017): keeping the windows means a platform at about 30″ (below the sills) or spanning the windows with 80/20 or Unistrut.
- **#92035 "Cabinet build for weight"** (2020): skip backs against walls, use thin skins, avoid ¾″ ply where not structural (Midwestdrifter).
- **#130701 "Pictures of your water tank enclosure"** (2024–26): **blutow** put a 46 gal tank in his galley base, keeping weight centered rather than over the rear axle; **Twindaddy** found PEX leaked in his setup and moved to residential push connectors with a service loop.
- **#69221 "Wiring a thermostat to a Planar heater"** (2018–19): Planar's CP-031 control panel works as a thermostat if set to use its own temperature sensor rather than the heater's inlet sensor.
  - **For this build:** your Hcalory remote is also the thermostat; keep it where you sleep, not by the duct outlet.

## Round 26 (2026-11-30, 9:55 PM PT): 18 threads
Source: forum 5 sorted by views, pages 173–180. Vehicle-specific Sprinter details are marked.

**Condensation, insulation and covers**
- **#91875 "Water condensation drips, how to prevent?"** (2020): at −2 °C outside and 23 °C inside with a D2 running all night and two sleepers, water dripped from the cab dome light. **sprint2freedom:** Thinsulate above the headliner, a Low-E sheet tucked so drips drain down the A-pillars, conformal coating on the overhead console's (and a MaxxFan's) circuit boards, and limit air exchange behind the headliner. **borabora:** every bit of moisture you add has to leave the van, so ventilate.
  - **For this build:** three sleepers in the van and the heater blowing in; run the cap fan on low at night and seal the cab headliner's edges if it drips. Coat the MaxxFan board when you install it.
- **#119496 "What's wrong with foam board insulation?"** (2023): XPS on floors and Thinsulate on walls; PE packing foam is only about R3–4; **scurvydog** stuck Thinsulate up with 3M double-sided film tape rather than spray glue.
- **#136778 "DIY pop-up roof tent from a fiberglass van roof?"** (2024): **Midwestdrifter:** a DIY pop top is very hard (hinge geometry, a stiff perimeter that seals against water and dust); a Vanagon top grafted onto a Sprinter is the known DIY case.
  - **For this build:** a reason to keep CCV's seals and struts maintained rather than modify the top.
- **#42050 "Filling in seat floor brackets on a passenger 144"** (2015): plywood strips or a flat floor over the seat-track slots stop tripping.
  - **For this build:** Sprinter-specific tracks; your Transit's seat-mount points stay in use for the anchors.

**Lighting and the fan**
- **#63619 "How many ceiling lights?"** (2018): **Graphite Dave** had too many pucks in his Sprinter; in the Transit he put lights only where needed (rear doors, counter, shower, strips under cabinets) and switches where he'd be standing or lying. **sprint2freedom:** about three switch zones; **glasseye:** task lights over flood lights.
  - **For this build:** matches the model's zones (counter strips, ceiling strips, reading lights).
- **#107104 "Flickering ceiling lights"** (2022): LED lights flickered when the heater started; the cause is voltage drop on shared wiring. **marklg:** wire the heater straight to the battery with big enough cable; ferrites help only with noise.
- **#112722 "MaxxAir fan stopped working above 30%"** (2022–24): after 2 years the fan shut off above 30% with 14 flashes; cleaning carbon from the motor's commutator fixed it (about 2.5 A at 100%).
- **#85828 "Odd MaxxAir Deluxe airflow"** (2020): with the interior garnish fitted under a low ceiling, intake air spreads along the ceiling instead of down; on a cap fan, exhaust mode is what you'll use most.
- **#48223 "Wiring up the fan"** (2016): temporary fan power from a dome-light circuit can blow its fuse; run it from a proper fused circuit.
  - **For this build:** your pre-run fan wire and its own fuse are the right way.

**Electrical**
- **#101063 "Lithium battery charge in cold?"** (2021): pad heaters on thermostats or batteries with internal heaters (Lithionics); you can discharge below freezing, just not charge.
  - **For this build:** the self-heating Renogy covers it.
- **#106569 "House battery or a portable power station?"** (2022): a built-in system with a DC-DC charger (or an Orion-Tr feeding a Bluetti) both work; size by measured use.
- **#84496 "More power or a better fridge?"** (2020): **marklg:** measure amp-hours over a day with the battery monitor before buying more; an efficient fridge can beat more solar.
- **#116372 "Wiring a battery bank safely"** (2023): parallel batteries need equal-length cross connections; one class T fuse protects the run to the switch; be skeptical of YouTube wiring diagrams.
- **#97389 "Rack / solar panel fairing"** (2021–22): a fairing ahead of a roof panel reduces wind noise and lift; **autostaretx** uses a cross-bar as a wind break.

**Water, heaters and seating**
- **#125470 "Shurflo accumulator tank"** (2023): an accumulator teed in anywhere on the pressure side ended years of pump chatter; **AllanB:** it slows cycling rather than stopping it.
  - **For this build:** the optional accumulator in the pump bay (v51) is worth fitting.
- **#78619 "Hacks for LCI 5 gallon water jerry cans"** (2019): food-grade O-rings in the caps stop seeping on slopes and rough roads.
  - **For this build:** worth checking on your 11 gal jug's cap and the dip-tube fitting.
- **#93850 "Diesel heater location?"** (2021): behind the driver's seat is a common installer spot, close to the tank with short lines; **sparkplug:** 2 kW is plenty in a well-insulated van.
  - **For this build:** not needed with your outside heater.
- **#91452 "Finding a 2-person bench seat"** (2020–21): FMVSS-certified seat kits exist (JMG Systems); Transit doubles sell for about $220–250, and the 31″ leaves more aisle than the 36″.

## Round 27 (2026-11-30, 10:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 181–188. Vehicle-specific Sprinter details are marked.

**Moisture and mold**
- **#116429 "Mold woes"** (2023): mold after two months living in the PNW. **Midwestdrifter:** living in a van needs air exchange plus heat, about 10 air changes a day, to keep the dew point below the coldest surfaces. **blutow:** let the heater heat and an exhaust fan with a cracked window exchange air, so each can be set on its own. **kcshoots:** no wood but the counter in his van, because mold feeds on it.
  - **For this build:** your heater blows in dry outside air, which helps; still run the cap fan on low and crack a window. Seal the butcher block well.
- **#48882 "Mold under flooring, insulation advice"** (2016): **Graphite Dave:** a dehumidifier pulled ½″ of water overnight using about 7% of his battery; he put minicell and MLV on the corrugated floor. **d_bertko:** kept the factory floor and uses commercial welcome mats to catch wet and sand.
- **#97965 "Breathable wall options"** (2021): adding fibrous insulation can make the outer skin colder and wetter; just use materials that don't mold, and ventilate.
- **#66866 "Thinsulate vs. Thermawrap, test results"** (2018): soaked samples: Thinsulate absorbed about half as much water as Thermawrap and dried much faster; Thinsulate also absorbed more high-frequency sound; Thermawrap burned with a visible flame.
- **#96050 "Musings on installing Thinsulate"** (2021): several owners installed Thinsulate with no glue, tucked into the ribs and held with tape until panels went on, so it can come out later.

**Ventilation and fan**
- **#99860 "Additional vent to improve roof fan"** (2021): a MaxxAir on exhaust felt weak until it had an inlet; **OrioN** fits a Ventline vent in the slider kick panel; another owner hid an inlet behind the rear license plate, through the door cavity, to adjustable inside vents.
  - **For this build:** the modeled slider floor vents (v75) are this inlet.
- **#84400 "Roof vent front or rear for a 144"** (2020): **hein:** rear is the most popular, over the bed as a skylight, with front windows cracked for cross-flow.
  - **For this build:** your fan goes in the front of the CCV cap, set by the panel position; the floor vents give the cross-flow instead.
- **#37454 "Eternabond for vent installation?"** (2015): Eternabond tape over the flange seals well and is easy to slit if the vent ever comes out.
- **#56626 "Slider door insect screen"** (2017): a magnetic-center screen hung from the slider's track bolts or held by the door's weather-stripping, magnets down the sides.
  - **For this build:** a slider screen lets you leave the door open on summer evenings with your son inside.

**Electrical**
- **#133619 "Grounding Renogy inverter/charger"** (2024–25): **Nic7320:** bond the inverter/charger case to the chassis whether or not you're plugged in; remove the neutral-ground bonding screw in any AC sub-panel; Victron inverter/chargers switch the neutral-ground bond with a relay, others may need a transfer switch. Renogy's docs don't show a ground point.
  - **For this build:** the model's note already says bond the 2,000 W inverter's case; if it's a Renogy, ask them where.
- **#97108 "Dometic chest fridge low battery voltage"** (2021): a fridge on a cigarette-lighter socket showed low-voltage faults; **cc_windsurfer:** wire it directly to a fuse block with 12 AWG.
  - **For this build:** the BF65 gets its own fused 12 V circuit (or an Anderson plug) from the cubby fuse block.
- **#67954 "Lithium charging, Outback published info"** (2018): shallower cycles last much longer; absorb about 13.9–14.2 V for short periods for LFP.
- **#99340 "Turn the inverter on/off automatically"** (2021): a relay driven by an engine-run signal across the inverter's remote switch contacts.

**Mounting, beds and propane**
- **#63360 "Removable bed in a '17 passenger van"** (2018–23): keep the side walls clear if you ever want to refit the rear benches; one owner secures an 80/20 frame to the removed D-ring points.
  - **For this build:** Sprinter-specific bench mounts, but the principle (don't block what you may want back) fits your passenger van.
- **#72399 "Covers for seat base holes"** (2019–2025): plywood fillers in the seat-anchor channels under a floor covering, or doormats; keep the anchors, they're valuable tie points.
- **#36038 "Rock 'n roll bed with factory mounts?"** (2014–18): crash-rated rock-and-roll beds are hard to source in the US; GeorgeRa built his own.
- **#109395 "7.9 gal propane tank under a 2020 Sprinter"** (2022): a Manchester 6814 on rivnuts under the floor; **OrioN** worries about fatigue around rivnuts as the tank sways; **lady3jane:** through-bolt with washers and lock nuts.
  - **For this build:** Sprinter-specific underbody; for an under-mount on the Transit, through-bolt and have a propane shop inspect it (propane choice still yours).
- **#113725 "Breather for water tanks"** (2022): fresh-tank vents run up high and terminate inside or behind a door; **Graphite Dave** uses a pneumatic muffler on the vent tube.

## Round 28 (2026-11-30, 11:35 PM PT): 18 threads
Source: forum 5 sorted by views, pages 189–196. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#88798 "DC to DC charger, can't get 14.4 V"** (2020): LiFePO4 charges at the battery's own voltage, about 13.5–13.7 V, during bulk; it only climbs to 14.4 V near full, briefly (99sport, OrioN). Some chargers don't float lithium at all (borabora).
  - **For this build:** 13.6 V on the Orion while driving is normal, not a fault. Judge charging by amps on the battery monitor.
- **#70561 "Auxiliary battery wire size"** (2018): size the chassis-to-house cable for the fuse, and for the starting current if you'll ever combine batteries to start. **Midwestdrifter:** 2/0 to 4/0 on a 200 A ANL, with about 0.2 V drop at 50 A. Marine tinned cable (Ancor) costs about the same as welding cable and has a tougher jacket.
  - **For this build:** a DC-DC charger never sees starting current, so the model's 2–4 AWG on CCP2 stands. Size to the CCP2 fuse.
- **#72591 "Negative wiring with a Sterling B2B and a BMS"** (2019): where more than one battery shares a common negative, only one negative goes to the shunt/common point. Battery monitors give an estimate, not a fact (HarryN).
- **#92968 "Victron DC-DC in a Quantum Sprinter"** (2020): the DC-DC's input goes to the wire from the chassis battery (bypassing the old isolator solenoid); output to the house bank; the input negative can be chassis ground.
  - **For this build:** Sprinter-specific isolator. On the Transit, the Orion's input is CCP2, not a solenoid.

**Water**
- **#117266 "Two water tanks?"** (2023): join two tanks low with a ½″ balance line; it carries more than enough flow (kcshoots). Vent every tank to a high point. **HuckFinnAdventures:** two 20 gal over the wheel wells draining to a 10 gal underslung tank, all ¾″ PEX, valved so one inside tank can run alone in the cold.
- **#47345 "Tank capacities and usable volume"** (2016): usable volume is less than the label, because the outlet pulls air before the tank is empty. Budget about 2 gal per person per shower; 30 gal lasts 2 people about 5 days.
  - **For this build:** with three people (one a toddler), plan on using about ⅞ of the tank's label size.
- **#134502 "Grey tank discharge hose"** (2024): a standard 3″ RV bayonet connection works at any dump site (marklg). **Shawn182** gave up on the RV gate valve and just uses an electric ball valve with a ¾″ NPT to hose-thread adapter.
- **#72847 "Fresh water tank maintenance"** (2019): drain only to avoid freezing; sanitize with a kit or bleach each spring; change the inline filter a couple of times a season.

**Weight and mounting**
- **#50264 "4 batteries over one wheel well, plus water"** (2016): about 350 lb more on one side; spread the heavy items side to side. Never put flooded batteries inside (they gas).
  - **For this build:** the electrical bay and the water both sit on one side; check the corner weights when the van is loaded.
- **#61303 "Cabinet attachments"** (2017): **RonR** (Sprinter-turned-Transit owner) bolts 1″ × ⅛″ aluminum angle to the walls and ceiling and screws cabinets to it every 6″; at the floor the angle bolts through the floor into the high points. **camillo:** cabinets on flat bar to L-track on rivnuts every 4″.
- **#90061 "Rivnuts through the floor over the frame rails"** (2020–21): owners drilled through the two layers (floor plus rail top) with no trouble; going through two layers makes drilling and setting harder. **Eric Experience:** M8 about 200 mm apart roughly keeps floor strength.
  - **For this build:** Sprinter-specific floor. On the Transit, check what's under each hole before drilling (fuel lines, wiring, the tank) and avoid the rails if a factory anchor point is close.
- **#53089 "Bolting through floor box members"** (2017): there are nuts welded inside the frame at the original seat locations (Hendo67); use them or a plate across them. For a through-bolt into a box member, cut an access hole in the bottom rather than crushing the box.
  - **For this build:** Sprinter-specific, but the Transit passenger van also has threaded seat anchor points; they're the strongest tie points you have.
- **#125893 "Fixing plywood to 80/20, panel retainers"** (2023): **Graphite Dave** sets ¼″ ply ⅛″ back from the face of the 15-series, on DIY angle brackets with a tapped hole and two button-head screws per panel. Others use S-shaped retainers or flat joining plates.

**Floor and insulation**
- **#126741 "Opinions on floor insulation"** (2023–24): a soft closed-cell foam (minicell) under the plywood damps road noise (hein); rigid connections make the floor drum. You need solid blocking where cabinets and seats bolt down.
- **#128027 "Thermal bridge"** (2024): bare ribs show as cold lines, but thermal bridging is small next to the windows; covers and a cab divider matter more.
  - **For this build:** your window covers (v74) and cab curtain do more than extra rib insulation.

**Bed**
- **#130381 "Stairs to a platform bed"** (2024–25): a folding step stool beats most built-in ladders; others use a slide-out step under the bed.
  - **For this build:** the pop-top bed ladder still matters; a folding stool also helps your wife lift your son up.
- **#50765 "Foam mattress suggestions"** (2016): 4″ HD36 foam from Foam Factory is firm enough; avoid air mattresses with altitude changes.
- **#77717 "Honeycomb boards for bed slats"** (2019): hollow-core doors are light and strong for bed boards, but knees can crack them; put a closed-cell foam layer under the mattress.

## Round 29 (2026-12-01, 12:25 AM PT): 18 threads
Source: forum 5 sorted by views, pages 197–204. Vehicle-specific Sprinter details are marked.

**Water pump and accumulator**
- **#32749 "Shurflo pump, expansion tank, cycling"** (2014): set an accumulator's air charge with the pump off and a tap open, so the system has no pressure; to set a pressure switch, fit a gauge on the pressure side near the pump outlet, run with taps closed and read where it stops (Dingo). A pump that only runs after a knock usually has a worn microswitch, which can be replaced.
  - **For this build:** matches the v80 note on the accumulator's pre-charge.
- **#86260 "Does this water system look right?"** (2020–21): **hein:** the small Shurflo 182-200 accumulator "is not great"; the larger Jabsco does better. Metal fittings threaded into plastic leak, especially where they get hot.
  - **For this build:** the model now names the larger Jabsco as the step up (v80 note).
- **#29115 "Noisy water pump"** (2013): tighten the pump's mounting nuts only until they just squash the rubber bushes; tight nuts stop the rubber isolating. Mount it on something rigid, and use flexible hose with a loop on each side (Oldfartt). Trapped air makes pumps much louder.
  - **For this build:** the pump in the bay sits on its rubber feet on a ¼″ shelf; keep those nuts snug, not tight.

**Electrical**
- **#58843 "Fuses vs breakers"** (2017): **Graphite Dave:** a Blue Sea fuse block is enough; put each switch where you'll be standing when you use it, not on a central panel. He switched from a pressure pump to a small centrifugal pump turned on by switch, so a leak can't empty the tank while he's away.
  - **For this build:** the lit pump switch on the hookup panel does the same job; switch the pump off when you leave the van.
- **#116018 "Solar breaker, battery switch, both?"** (2022): **Nic7320:** a single panel can't push enough current to trip a breaker, so what you need is a way to disconnect it (an inline connector, a switch, or a breaker used as a switch). Automotive blade fuses are only rated to 32 V. **marklg:** Powerpole connectors work if crimped with the right tool.
  - **For this build:** the modeled 2-pole solar breaker is your disconnect.
- **#73243 "DC wire sizing: run length"** (2019): wire-size charts mean the round trip, out and back, not one-way distance.
- **#119856 "Long, heavy wire to the starter battery"** (2023): 4 AWG over 15 ft drops about 0.6 V at 50 A, enough to make a DC-DC charger think the engine is off; put the charger near the house battery and check its input threshold (mikeme). **blutow:** run big cables under the floor through a gland rather than through the cabin; **Dann:** a fuse block on each side of the van saves crossings.
  - **For this build:** the Transit's CCP2 is on the driver's seat pedestal, and the Orion XS sits in the cubby; size the input cable for voltage drop (2 AWG, as the v73 note says), and set the Orion's engine-on detection or use the Engine Run wire so voltage drop can't switch it off.
- **#120410 "DC-DC to the main battery terminals?"** (2023): connect to the battery side, not the alternator; the battery smooths ripple and the factory wiring is sized for the alternator's full output (marklg, borabora). Connect on the vehicle side of any battery current sensor.
  - **For this build:** Sprinter-specific pre-fuse block. On the Transit, use CCP2, which Ford provides for this.
- **#148531 "LiFePO4 in extreme heat, 12 V AC load"** (Aug 2026): a 12 V air conditioner cut out on low voltage in 115 °F heat; the cause was undersized 10 AWG cable (warm to the touch). Doubling it fixed it. **Midwestdrifter:** if the voltage drops more than 5% from battery to load, the cable is too small; anything hot to the touch is wrong.
- **#116073 "Quiet inverter"** (2022–23): a humming inverter is usually a cheap transfer relay; most charging can come from USB-C PD and 12 V chargers instead.

**Mounting and 80/20**
- **#28822 "80/20 rails high on the wall, parallel?"** (2013): van walls lean about 5°; shim between the wall and the rail with wood blocks, which also break the cold path (Graphite Dave). Fix the narrow end first, then measure across and shim the other.
  - **For this build:** matches the model's EPDM strip and wedge washers behind the wall-side rails.
- **#82312 "80/20 hook options"** (2020): ¼″ or 5/16″ eyebolts in slide-in or drop-in T-nuts, with nylon washers to protect the profile (GeorgeRa).
- **#65098 "Floor-mounting objects"** (2018): **sprint2freedom:** aluminum bolted straight to the steel floor goes ice-cold in winter. **Graphite Dave:** an 80/20 frame bolted to the D-ring tie-downs and through the floor in 7 places carries every cabinet. **bobloblaw:** wood battens under heavy spots so the floor doesn't compress.
- **#109740 "Metric equivalent of L-track"** (2022–23): standard L-track has 20 mm holes on a 25.4 mm pitch; Europe uses 25 mm pitch, and most single-stud fittings fit both.

**Bed, fridge and rodents**
- **#71434 "Bed height vs windows"** (2018): most people set bed height by what's under it or by seating height; **glasseye** likes his face level with the window bottom for breezes.
  - **For this build:** your crosswise bed at about 27″ sits below the sills; the window covers matter more than the height.
- **#61735 "Drawer fridge vs top load"** (2017): a chest fridge holds more and you can stuff it top to bottom; the "cold air falls out of front-loaders" worry is overstated (Graphite Dave).
- **#113460 "Fridge not staying cold"** (2022): usually not enough battery, an old battery, or a fridge in hot surroundings; check the low-voltage cutoff setting matches the battery's voltage range (Nic7320).
  - **For this build:** set the BF65's battery protection to its lowest level, since LiFePO4 holds voltage near 13 V until almost empty.
- **#79281 "Rodent wire damage"** (2019–21): rodents chew for nesting material and salt; capsaicin-coated wiring tape (Honda) deters chewing; peppermint oil didn't work for one owner.

## Round 30 (2026-12-01, 1:15 AM PT): 18 threads
Source: forum 5 sorted by views, pages 205–208 (the 8-page listing timed out in Chrome, so this round listed 4 pages). Vehicle-specific Sprinter details are marked.

**DC-DC charger (corrects the model)**
- **#136753 "Victron Orion XS 50 A max wire size"** (2024): the Orion XS's screw terminals take 4 AWG at most, and even stripped 4 AWG tinned cable measured about 7.2 mm against a 6.3 mm terminal; amplifier reducer pins didn't fit the terminal spacing. Owners running bigger cable put a breaker or junction near the charger with short 4 AWG tails. **marklg:** crimp, don't solder.
  - **For this build:** the model's v73 note said 2 AWG; it now says 4 AWG fine-strand cable with ferrules (about 3% drop over your ~15 ft at the charger's input current, fine when Engine Run switches it on), or 2 AWG joined to short 4 AWG tails near the charger.
- **#116682 "DC-DC to charge the starter battery?"** (2023): no single DC-DC charger works both ways; **mkeys** uses two Victron units switched by an ignition-on wire. **blutow:** don't draw from your only starting battery except in an emergency.
  - **For this build:** the Orion XS's firmware can top up the starter battery from the house side; that's enough.
- **#77952 "B2B and solar, proper combination?"** (2019): a DC-DC charger (or a combined DC-DC + MPPT unit like CTEK's) gives proper charge stages, while a simple combiner leaves lithium undercharged.
- **#104605 "80% lithium charging on MPPT"** (2021): LiFePO4 voltage is so flat that partial-charge targets by voltage don't work well; **borabora:** don't baby it, these batteries are commodities now. Avoid sitting at the low-voltage cutoff or above 3.5 V per cell for long, and keep them cool (blutow).

**Battery wiring and grounding**
- **#117220 "Individual battery fusing"** (2023): with several batteries, bring every positive (and every negative) to one bus with equal-length cables, put everything through the shunt, and don't ground a middle battery to the frame (**autostaretx** shows the half-volt offset that causes).
  - **For this build:** one Reserve Mini, so this only matters if you add a second battery later.
- **#102887 "Battery cable size and grounding"** (2021): size cables for the inverter's continuous current and voltage drop, not its brief surge; a smaller cable is fine only if its fuse matches the cable (Kajtek1, bigb).
- **#121501 "12 V ground example"** (2023): a floating house system isn't a shock hazard, but tie the house negative to the same chassis point as the van's system so components share one reference (MyOtherCar); corroded grounds cause odd faults.

**Fridge**
- **#70040 "Lowest power draw fridge?"** (2018): published amps are the maximum; the average over an hour is what matters (about 0.85 A for a well-insulated fridge). **Midwestdrifter:** 12 V compressors are similarly efficient; insulation thickness and fridge size make the difference.

**Floors, walls and wiring**
- **#116058 "Post-conversion floor heating"** (2022–23): a cold floor in winter fixed without tearing it up: a BedRug-type foam-backed liner (**aksotar**, 4 years in Alaska) or 3/8″ foam puzzle tiles under rugs (Onhiatus).
  - **For this build:** with your son crawling and walking, foam tiles in the aisle are an easy winter add.
- **#61294 "Material between the ribs and the inner wall"** (2017–23): don't bond panels rigidly to ribs with butyl mat; heat expansion warped one owner's skin. Use something flexible (3M 560 body-panel adhesive was suggested).
- **#134796 "Structural supports for interior panels"** (2024–25): ¼″ birch ply bends to the curves on rivnuts in the ribs, with thin battens over the ribs; ½″ ply strapping at 16″ spacing on PlusNuts is the other route.
- **#45098 "Routing wires across the van"** (2016): fish wire down inside the wall cavity, or through the D-pillar cover; the C-pillar is blocked at the bottom.
  - **For this build:** Sprinter-specific pillars; on the Transit, your heater duct already uses the passenger D-pillar, so keep wiring out of that cavity.

**Water, propane and ventilation**
- **#87978 "Quiet galley pump"** (2020–21): an accumulator, flexible hose (not PEX) right at the pump, and fewer 90° elbows quiet any pump (Jonnyfive); a Whale submersible pump benched at 45 dB.
  - **For this build:** use a short flexible hose loop between the pump and the PEX in the pump bay.
- **#93280 "Lost in the propane world"** (2020): RV shops often won't touch a DIY van; **sparkplug** fits a tank solenoid switched from inside and burns the line empty after cooking; rubber hose perishes outside, copper can crack from vibration.
- **#113833 "Floor vent triggered off the MaxxFan"** (2022): skip a fan in the floor vent; a manual gate or an automated damper is enough. **Onhiatus:** a spring flap damper chatters when driving.
  - **For this build:** the modeled floor vents have manual gates, which suits this.

**Layout and curtains**
- **#84710 "Void between bed and rear doors"** (2020): **MsNomer** left an 11″ gap on purpose so they can open the doors in rain and stand there to make the bed; Kajtek1 notes the factory body vents are in the rear low corners, so don't block them.
  - **For this build:** your fridge bay sits at the rear doors; check where the Transit's body pressure vents are before closing that corner in.
- **#111935 "Insulated privacy curtain"** (2022): **Graphite Dave:** a curtain to trap heat around the bed only worked a couple of degrees, because air leaked round its edges; it must seal all round. TerraX makes custom insulated cab curtains with a heater pass-through.
- **#110767 "Cabinetry options"** (2022): 80/20 frames with light panels, or soft hanging bags (Adventure Wagon Mule bags) and gear hammocks that don't rattle or hurt when you hit them.

## Round 31 (2026-12-01, 2:10 AM PT): 18 threads
Source: forum 5 sorted by views, pages 209–212. Vehicle-specific Sprinter details are marked.

**Inverter, charging and wiring**
- **#107472 "Inverter/charger heat venting"** (2022): **borabora:** an inverter turns roughly 10% of its load into heat, which is a lot for a closed 6 cu ft cabinet; vent it actively. **Graphite Dave's** 600 W inverter in a part-open enclosure tripped on heat in 100 °F weather until he enlarged the openings and added a fan. **Motormad** uses thermostat-controlled PC fans powered only when the device runs (including under his Orion DC-DCs).
  - **For this build:** your 2,000 W inverter sits in the electrical bay behind a vented panel; under a big load (a hair dryer, an induction plate) that's ~200 W of heat. Added a backlog item for a small thermostat fan in the bay.
- **#85697 "Marine vs automotive wire and terminals"** (2020): a crimp is only as good as the tool; soldering adds nothing to a good crimp and can crack under vibration (Midwestdrifter). **Graphite Dave:** stranded SO cord and cheap crimps with heat shrink, no failures in 10 years across his Sprinter and Transit.
- **#104598 "Another wiring diagram review"** (2021–22): fuses belong at the bus bar, upstream, where they protect the whole wire run (blutow); a Victron Lynx Distributor combines positive and negative bus and fuses. Give a separate charger its own feed to the bus, not through the AC panel.
- **#92805 "Inverter/charger vs inverter + charger + ATS"** (2020–21): an inverter/charger adds automatic switching, better charge profiles and battery-temperature sensing; a separate inverter and charger avoids a single point of failure. Victron's Phoenix inverters suit a weekender that never plugs in.
- **#74308 "Wall outlet from an inverter"** (2019): don't strip an extension cord into the wall; use the inverter's hardwire terminals or its AC input/output with the internal transfer switch, and a GFCI outlet.
- **#85009 "Solar to the starting battery"** (2020): options are a Blue Sea ML-ACR, a voltage-sensing relay, or (Graphite Dave) keeping the two systems fully separate.
  - **For this build:** the Orion XS can top up the starter battery from the house side; no relay needed.
- **#73117 "Always-on 12 V plug"** (2019): in that Sprinter the dash socket ran from the starting battery, not the aux one (autostaretx); one passenger van had both rear and seat sockets on the aux battery.
  - **For this build:** Sprinter-specific wiring. With your dual-battery Transit, check which battery each 12 V socket uses before running a cooler or charger overnight from one.
- **#85749 "House battery choices"** (2020): Lifeline AGMs are premium if you stay with lead; heated LiFePO4 (or batteries wrapped in heating pads and minicell) handle the cold.

**Lighting and outdoor**
- **#117324 "Clever 12 V lighting"** (2023): deck lights by each door, a light bar under the slider, red lights to keep night vision, and 3-way switches (one by the slider, one at the dash). **GaryJ (+10):** bright outside lights and colored light bars ruin dark-sky camping for neighbors; keep outside lights low and warm.
  - **For this build:** a 3-way switch for the counter lights at the slider and at the bed fits your layout; keep any outside light small and warm.
- **#76004, #41167, #41849 "Road Shower" / outdoor solar showers** (2015–24): rack-mounted solar showers (Road Shower) get very hot and need pressurizing; a solar bag hung from L-track on the last roof rib, or from a bar across the open rear doors, works; a tarp round the rear doors gives privacy.
  - **For this build:** your wash-up wand covers rinsing; a solar bag hung inside the open rear doors adds a warm shower without plumbing. The CCV cap isn't a place for a heavy shower tube.

**80/20 and cabinets**
- **#73714 "1-inch 80/20 construction"** (2019): 10-series is plenty for cabinets (kcshoots framed everything in 1″ bolted to the factory tie-downs); use 15-series where it's structural like a bed. **Graphite Dave:** panels go in more easily on 15-series, and carriage bolts work in angle connectors if one hole is offset.
- **#73438 "Southco cabinet hardware"** (2019): Southco M1 latches and E6 friction hinges work; in Graphite Dave's *Transit* the latches rattled until he swapped the metal strike for ⅜″ rubber.
  - **For this build:** worth knowing on your Transit too; pad the strikes if they rattle.
- **#98063 "80/20 service times"** (2021): custom-cut 80/20 orders ran 11–14 weeks then; raw extrusion took 3–4 weeks; TNutz cuts were cleaner.
- **#119716 "Van cabinet joinery"** (2023–25): **barndoor** (30-year cabinetmaker): glue joints must close tight; real Baltic birch is heavy (½″ ≈ ¾″ of other ply); avoid look-alike imported ply with thin core veneers; formaldehyde-free ply and sealed edges for air quality.

**Heater and stove**
- **#107021 "Using an Espar heater 24/7"** (2022): it works, but keep the batteries charged and the fuel up, and run a CO alarm; one owner ran his for 48 hours at a time with one gelled-fuel hiccup near 10 °F.
- **#37427 "Glass stove cover explodes"** (2015–16): tempered glass stove covers can shatter, sometimes after being closed on a hot burner.
  - **For this build:** never close the Roam case's lid with a burner lit or hot.

## Round 32 (2026-12-01, 2:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 213–216. Vehicle-specific Sprinter details are marked.

**Water and plumbing**
- **#90823 "Clear PVC hose source"** (2020): cheap braided clear vinyl hose (even "potable" ones) made the water taste of vinyl after hours of flushing. **Larry M:** Trident 162 potable PVC tubing has no taste; **hein:** US Plastic's flexible hose, with Kynar (PVDF) fittings that survive freezing; **turbo911:** stainless-braided appliance supply lines.
  - **For this build:** the v84 flexible hose loop at the pump should be a potable-rated hose like these, not hardware-store vinyl.

**Floors and mounting**
- **#82499 "Subfloor: insulation compression, rigidity, noise"** (2020): a lattice of pine slats under ½″ ply creaked like an old house floor. **Montucky:** ¾″ Baltic birch, biscuit-joined and glued, over a full sheet of ¼″ minicell with minicell strips in the rib channels, is solid and silent. **gltrimble:** minicell in the grooves flush with the ribs, factory floor back on top, no squeaks.
- **#67996 "Subfloor out for sound insulation?"** (2018): **hein:** minicell under the floor; spend sound money on Thinsulate in the walls and roof instead. Owners who added mass-loaded vinyl under the factory floor and up the wheel wells found it made a big difference.
- **#50338 "D-ring and L-track bolt question"** (2016): factory tie-down bolts are high grade; **hein:** use M8 × 1.25 class 10.9 with a steel spacer through a raised floor.
  - **For this build:** Sprinter thread sizes; check your Transit's tie-down and seat-anchor threads before buying longer bolts (the model's anchor note already calls for class 10.9 on the seat mounts).
- **#39404 "Strong connections for beds and cabinets"** (2015): **220629:** don't tie a bed rigidly across the van wall to wall; the body flexes and point-loads the sheet metal. Use legs to the floor and let one side float.
  - **For this build:** your crosswise bed sits on the cabinets, not the walls, so it's fine; keep the wall-rail bolts in slotted holes.
- **#42271 "Framing a wall to the roof curve"** (2015): set a true vertical reference, then template the curve in cardboard before cutting plywood.

**Electrical**
- **#97553 "Common ground between starter and house"** (2021): **autostaretx:** size a breaker about 25% above the expected load, and the wire for the breaker; a 60 A DC-DC charger wants a 75–80 A breaker. **Zundfolge:** run the DC-DC's negative the full round trip, or use a chassis point near the house battery.
  - **For this build:** the Orion XS at 50 A out draws about 55–60 A in, so a 70–80 A breaker at CCP2 on 4 AWG.
- **#86327 "Wire AWG size adapter"** (2020): when a device's terminal is too small for the cable you want, don't clip strands; land the big cable on a stud or fuse block next to the device and run a short smaller lead (HarryN).
  - **For this build:** the same answer as the Orion XS's 4 AWG limit in round 30.
- **#86427 "Troubleshoot LiFePO4 voltage drop"** (2020): a Renogy battery read 0.5 V in protection mode when connected; a load wired backwards (the fan) was the likely trip. Check polarity on every load before connecting the battery; a MaxxAir's black wire was positive in that install.
  - **For this build:** check the pre-run fan wires' polarity with a meter before connecting them to the fuse block.
- **#32470 "Fuses, solar related"** (2014): every wire leaving a battery positive gets a fuse close to the battery, including charger leads, because the battery can drive a short from that end.
- **#47973 "Charging without panels"** (2016): Graphite Dave's vehicle-powered inverter feeding a shore charger, or a DC-DC charger; leaving a 1,000 W inverter on overnight cost 7% of his battery.
- **#17816 "High-pitched hum under the passenger seat"** (2011): a stuck charging solenoid humming; anything energized and humming deserves tracing.
- **#44706 "Basic wiring questions"** (2016): the factory aux-battery cutoff relay separates the batteries when the engine is off.
  - **For this build:** Sprinter-specific; your Transit's CCP2 already handles this.

**Heater and propane**
- **#127808 "Diesel heater 1″ intake hose"** (2024): the combustion intake doesn't need extending (a long one hurts combustion); keep the exhaust the one that goes away from the van, 2 m at most, with no muffler or intake silencer if you want clean burning (Happy29, Cheyenne).
  - **For this build:** your outside Hcalory: keep its short intake clear of its own exhaust and point the exhaust downwind.
- **#81765 "Espar kerosene vs additive"** (2019): run kerosene now and then to clean it, not a diesel additive; expect several start attempts while the line primes.
- **#84021 "Braided propane hose across the van"** (2020): run hoses where you can inspect and replace them, secured with fir-tree clips, away from the wheel wells where a flapping tire can rip them. **sparkplug:** a tank solenoid with a red reminder LED by the bed.

**Layout and sleeping**
- **#103165 "Diagonal sleep, bed length"** (2021–22): a 72 × 57″ crosswise bed by building out as little as possible at the sides. **glasseye:** with a crosswise bed someone is trapped against the wall and climbs over the other.
  - **For this build:** you sleep downstairs alone, so that's not a problem for you.
- **#124230 "Kitchen base cabinet reinforcement"** (2023): flat-pack particle board doesn't survive vans; **Airtime** mounts a Transit bench against the wall or forward-facing as needed.

## Round 33 (2026-12-01, 3:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 217–220. Vehicle-specific Sprinter details are marked.

**DC-DC charger and battery**
- **#141880 "Where to connect an Orion DC-DC to the starter battery (NCV3)?"** (2025): the Sprinter's under-seat bus is limited to 25 A, so a 50 A Orion goes to the battery or the pre-fuse block. **filmcan99 (+1):** a cable between two batteries needs a fuse at *both* ends, because either battery can drive a short. NOHMA specified an 80 A fuse at the starter end and another 80 A at the Lynx.
  - **For this build:** Sprinter-specific connection points; on your Transit it's CCP2. The model's DC-DC note now says 70–80 A at CCP2 and another 70–80 A fuse at the house-battery end.
- **#107452 "Monitoring LiFePO4 without Bluetooth"** (2022): voltage is too flat for state of charge; a shunt monitor counts amp-hours and needs resetting at full. **hein:** a battery's *internal* heater draws its current before the shunt sees it, so the monitor over-reads in the cold. **marklg:** never buy LiFePO4 without a built-in low-temperature charge cutoff.
  - **For this build:** your self-heating Reserve Mini has the cutoff; in winter, expect the shunt's state of charge to read a little high and let it resync at full.
- **#46692 "Making 4/0 battery cables"** (2016): a ratcheting PVC pipe cutter cuts big cable cleanly; marine and battery shops will crimp lugs on their bench tools for little cost (autostaretx).
- **#42990 "Inverter reliability"** (2015): a vehicle-powered inverter big enough to charge a house bank can overload a stock alternator; Graphite Dave capped his at 1,000 W.

**Mounting and rust**
- **#125915 "Rust prevention best practice"** (2023): **Midwestdrifter:** cold galvanizing compound (zinc-rich) on drilled hole edges stops rust even without a perfect seal, where paint won't hold on a sharp edge; **blutow** sprays it into a cup and brushes it on.
  - **For this build:** use zinc-rich cold galvanizing on every hole you drill for anchors, rivnuts and the floor vents.
- **#105167 "Ribs supporting a wall-only bench"** (2021): **blutow:** the load on a fold-down wall bench is mostly pull-out at the top brackets, not weight; PlusNuts or bolts with wide washers into ribs, never sheet-metal screws. **220629:** vehicle brackets are often glued to the skin, so spread loads.
- **#107954 "Extra rib support for ceiling panels"** (2022): flanged L-track over an aluminum backing angle, set with a PlusNut through both the angle and the rib (Matt Foley); about a bolt per foot.
- **#93978 "Drilling L-track"** (2021): cobalt or step bits in aluminum; a turned slug with a centre hole makes accurate pilot marks; match the countersink angle if you use L-track fasteners.
- **#122957 "Bike hooks on the rear door via L-track"** (2023–25): **hein:** rails bedded on VHB and through-bolted with large plates near the door's stiff bends, tied together by a vertical member; the OP gave up and bought a rear-door carrier rather than drill.
- **#128512 "Fill in bench seat tracks"** (2024–25): fill unused seat-track holes with ply plugs bolted at the factory points, shimmed to the floor; **autostaretx:** never throw seat anchors away.
  - **For this build:** your factory seat-anchor points carry the cabinet anchors, so keep them.
- **#77956 "Move a 4-seat bench forward?"** (2019): factory benches are tested only in their factory position and configuration; extra wall straps exist for the 4th seat.
  - **For this build:** keep your factory 2-seat bench where Ford put it, which is what the model shows.

**Windows, screens and lights**
- **#126606 "Front door window screens"** (2023–24): Skeeter Beater-style magnetic screens over the outside of the door frame, wearable while driving; Larry M made his own from fiberglass screen with magnets sewn into bias binding.
  - **For this build:** pair them with the slider screen (v81) for cross-flow with the bugs out.
- **#109051 "Standard 12 V LED puck light"** (2022): Acegoo-type dimmable pucks with color-temperature remotes are the common choice; check dimmer compatibility before buying a set.
- **#102774 "12 V USB-C chargers"** (2021): panel-mount industrial 12–24 V USB-C PD chargers (60–75 W) charge laptops without the inverter; many only reach 60 W on 24 V.
  - **For this build:** a 60 W USB-C PD outlet at the bed lets you skip the inverter for laptops and phones.

**Propane, beds and pop tops**
- **#83785 "Review my propane installation plan"** (2020): **marky:** Coast Guard–approved stainless-braided nitrile hose from a marine supplier, with bulkhead fittings into the cabin; never copper or stainless tubing, which fatigue-crack. **WarPhil:** regulator on the tank, flare fittings throughout, an isolating valve before each appliance.
- **#64850 "Leveling bed"** (2018): a rolled moving blanket or foam wedge under one side of the mattress; head high.
- **#83177 "170 extended body pop top?"** (2020): CCV fits pop tops on long-wheelbase vans; Kajtek1 notes Sprinter roof bows are about 22″ apart.
  - **For this build:** Sprinter rib spacing; your CCV top on the Transit is already done.

## Round 34 (2026-12-01, 4:35 AM PT): 18 threads
Source: forum 5 sorted by views, pages 221–224. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#127102 "Fine-stranded wire and terminations"** (2023): getting 6 AWG fine-strand into the Victron Orion's screw terminals; **bigb** found #6 ferrules didn't fit the Orion at all; ring-cutting the insulation and giving the strands a light twist worked. **marklg:** don't solder big cable (it goes brittle); prefer crimped lugs with adhesive heat shrink where you can.
  - **For this build:** the model's DC-DC note no longer says "ferrule"; it now says ring-cut and twist, as this owner found.
- **#140622 "Conserving the starter battery during long stays"** (2025): opening doors at camp wakes the dash and drains the starting battery over 2–3 days; **blutow** keeps a trickle charge from the house side on the chassis battery all the time (a Victron Multiplus's trickle output, or a DC-DC run backwards).
  - **For this build:** the Orion XS can trickle the starter battery from the house battery; turn that on for long stays.
- **#120144 "Battery monitor not seeing DC-DC charging"** (2023): a DC clamp meter finds current in each wire fast; a charger in absorption or float sends very little, so a monitor showing near zero may be right.
- **#108044 "Electrical questions from a first-timer"** (2022): an AC breaker belongs between the shore inlet and the inverter/charger; the only house-to-chassis link in that build was through the Orion's negative.
- **#98026 "A good battery maintainer"** (2021): Victron's Bluetooth chargers let you set float to suit the battery; measure at the battery terminals, because the voltage at the charger reads higher than at the battery.
- **#93106 "12 V multi-port USB charging"** (2020): **kcshoots** fitted two dozen Blue Sea USB ports; RVBarry uses Blue Sea switched 12 V sockets with Anker USB-C PD plugs, easy to upgrade as standards change.
  - **For this build:** the USB-C PD outlet at the bed is next on the backlog.

**Solar on a fiberglass top**
- **#115844 "Solar on a fiberglass roof with no rails"** (2022–23): **kcshoots** bonded aluminum pads to a Sportsmobile fiberglass top with Click Bond epoxy and bolted the panel to them; pulling up, the roof broke before the bond. **Graphite Dave** bolted through with wood stringers between the ribs underneath.
  - **For this build:** applies directly to your CCV cap; ask CCV how your 200 W panel is fixed and whether bonded pads were used.

**Insulation, windows and condensation**
- **#62107 "More condensation than expected"** (2017): an uninsulated van at 17 °F with an unvented propane heater dripped from the ceiling. **avanti:** only one vapor barrier, and the van's metal is already it; never add a second. **sprint2freedom:** crack the roof vent or run the fan on low; warm wet air collects at the top.
  - **For this build:** your heater is vented and outside, so the main moisture source is breathing; run the cap fan on low.
- **#40730 "DIY dual-pane windows"** (2015): 3 mm Lexan on the window rubbers made a big difference; a small hole in each corner stopped fogging. Sealed panes fog unless they have desiccant.
- **#54887 "Best practices for insulating"** (2017): foam soaked with water insulates poorly; rock wool resists mold; whatever you use, cover flammable foam.
- **#63514 "Underbody insulation and sound"** (2018): closed-cell foam and wool under the factory rubber floor and up the wheel wells cut road noise and warmed toes (kcshoots); butyl mats on the big flat panels; **hein:** Thinsulate strips poked into frame holes block noise and come back out if they don't help.
- **#47508 "Vent in the rear door?"** (2016): a rear-door vent sits in the low-pressure area behind the van and pulls in dust and fumes while driving (Old Crows); **RonR** made one work with a damper.
  - **For this build:** keep the cap fan as the exhaust and the slider floor vents as the inlet; don't add a rear-door vent.
- **#61647 "Concealing floor gaps at the edges"** (2017): closed-cell backer rod in the gap, then a flexible caulk; it lets the floor and walls move without squeaks.
- **#104404 "Lauan for upholstered wall panels?"** (2021): cheap lauan's top veneer delaminated under adhesive; ¼″ Baltic birch with Volara foam and fabric glued with 3M 90 has lasted since 2016; painted 3/16″ lauan has held up for another owner.

**Seats, beds and heater**
- **#88409 "Second-row seat after the floor?"** (2020–22): seats can go in after the floor, bolted through steel plates underneath, with steel bars in the subfloor round the mounts so it doesn't compress.
  - **For this build:** your factory bench stays on its factory mounts, so this doesn't apply.
- **#97081 "Bed height analysis paralysis"** (2021): 20″ of headroom over a bed is too tight to roll over; sleep on a temporary platform first.
  - **For this build:** check the headroom over the pop-top bed with the top up when you measure it.
- **#52937 "4-person sleeping with half-height bunks"** (2017): a UK family van with stacked half-height berths for two small children.
- **#82369 "Espar D2 blower motor at 3,551 hours"** (2020): brushed blower motors last about 2,000–3,500 hours (fault 31); the newer S2 has a brushless motor rated about 5,000.

## Round 35 (2026-12-01, 5:25 AM PT): 18 threads
Source: forum 5 sorted by views, pages 225–228. Vehicle-specific Sprinter details are marked.

**Sliding door and kids**
- **#6815 "Keeping the slider open with a stop"** (2009): the open slider holds on mild slopes, but **BaywoodBill:** on even a 5° incline it can close with the gentlest touch; the OP worried about crushing a small child or dog. **OrioN** fitted the factory two-stage hold-open; others clip a strap to hold it.
  - **For this build:** Sprinter-specific hardware, but the risk applies to any slider with a toddler about. Check how firmly your Transit's slider holds open on a slope, and add a strap or stop. Added to the backlog.

**Electrical**
- **#112105 "Renogy DC-DC draining the battery?"** (2022–24): a warning to leave the engine running turned out to be a loose battery terminal. **marklg:** a DC-DC with an enable signal shouldn't draw when the engine is off; some owners add a switch anyway. A DC clamp meter finds these faults fast (autostaretx, blutow).
- **#114001 "Voltage drop when turning on the inverter"** (2022): the cause was a loose chassis ground, not the battery. **blutow:** amp-hours set how long a battery lasts; its continuous current rating sets the inverter it can run. Switching power onto a "cold" inverter can look like a short to a BMS.
  - **For this build:** leave the inverter's DC switch on and use its own on/off, or use a pre-charge, so the Reserve Mini's BMS doesn't trip.
- **#98728 "Electrical system fine tune"** (2021–24): **Midwestdrifter:** one fuse sized for the wire protects the whole run; a second fuse of the same rating downstream adds nothing but a failure point. Battle Born batteries are now old tech next to cheaper heated LiFePO4 with built-in monitoring.
- **#76636 "Alternatives to Victron battery monitors"** (2019): cheap shunt monitors can miss charge current if wired or powered wrongly; check that they count both directions.
- **#64125 "Charging house batteries off the alternator"** (2018): an alternator's rating isn't what it delivers; a DC-DC charger sets the current.
- **#43224 "3rd draft electrical diagram"** (2015): size the charge path generously, and a DC-DC laptop supply beats an inverter for laptops (calbiker).
- **#140403 "Van conversion electrical system"** (2025): an inverter feeding a plug-in charger from the van's battery made the fridge misbehave from fluctuating voltage; a proper DC-DC charger avoids that.
- **#46407 "Charging off shore power"** (2016): a fan at 2 A for 10 hours plus lights is about 25 Ah a day.
- **#97620 "Queen-size 12 V heated mattress pad"** (2021): **Graphite Dave:** two $95 ElectroWarmth pads failed; a $20 12 V rear-seat heating pad works for one person; one owner measured about 100 W steady (≈8 A, so ~60 Ah a night if left on).
  - **For this build:** a 12 V pad on low for your bed is affordable on the 314 Ah battery; for your son upstairs, check the maker's guidance on children first.

**Water and fridge**
- **#124485 "Plastic tank vs brass fitting"** (2023): **Midwestdrifter:** brass into a plastic tank is fine cold and low-pressure with gel sealant, not too much tape, and no overtightening; support long fittings so they don't lever the boss. **sprint2freedom** switched to a plastic adapter after the threads started to deform.
  - **For this build:** applies to the jug's dip-tube cap; don't overtighten brass into the jug.
- **#30805 "Closeable fridge venting"** (2014): a compressor fridge needs no outside vent (d_bertko); a closable floor vent plus a roof fan works for the van (Graphite Dave).

**Body, noise and trim**
- **#98989 "Factory roof rail"** (2021): factory rails seal with their own compression strip; don't add sealant (OrioN); add jam nuts inside if the nuts sit crooked.
- **#98100 "Sound damping on the floor"** (2021): **glasseye:** the floor matters more than anything else for noise; **CJPJ:** most sound comes through small gaps in the insulation.
- **#48929 "Interior window trim"** (2016–21): expanded PVC (Celtec) heat-forms into window trim rings and resists UV (hein).
- **#32567 "Slider-side galley drawbacks"** (2014): it works well; round the forward counter corner for traffic flow, and keep upper cabinets out of the doorway.
  - **For this build:** your slide-out counter is on the slider side; the model's counter corners are square, worth easing at the doorway end.
- **#103915 "Three-way propane splitter"** (2021): **3Play:** propane locker vented at top and bottom, with the outside vent baffled so driving pulls air out rather than ramming it in; propane sinks, so put an LP alarm low.
- **#37891 "Shorten exhaust"** (2015): an exhaust turned down about 2 ft past the muffler (allowed by the upfitter guide); a chrome tip rusted fast.

## Round 36 (2026-12-01, 6:15 AM PT): 18 threads
Source: forum 5 sorted by views, pages 229–232. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#127098 "Diesel heater electricity source?"** (2023): power a heater from the house battery, never the starting battery, so a cold night can't leave you unable to start; heaters draw about 8 A at startup and complain of low voltage on thin wire, so run 10 AWG and size for 1% drop (marklg).
  - **For this build:** your outside Hcalory's 12 V lead should come from the house fuse block, not a lighter socket on the starting battery.
- **#115906 "Did I nuke my starter battery with a trickle charge?"** (2022): a converter putting out exactly 12 V never charged the battery; maintaining lead-acid needs 12.7–13.2 V or more (autostaretx, borabora).
  - **For this build:** use the Orion XS's proper trickle mode for the starting battery, not a fixed 12 V supply.
- **#93269 "DC-DC charger installation"** (2020–22): mount the DC-DC near the house battery with short output leads; give it ventilation. **borabora:** a chassis ground near the charger is fine for 30–40 A; above that run a wire. Grounding a house system to the starter battery's negative post can bypass the van's master disconnect.
  - **For this build:** Sprinter-specific master disconnect; the principle (one clean ground path) applies on the Transit too.
- **#81757 "Monitoring battery temperature"** (2019): for lithium, the temperature sensor matters most for blocking charging in the cold; it can also drive fans in the heat.
- **#124032 "Solar connector intermittent problems"** (2023): cheap MC4 pins pull back in sloppy bodies and can open the circuit or arc. **HarryN:** buy a pre-made MC4 extension and cut it, keeping factory crimps on the roof; **Nic7320:** leave a strain-relief loop by each connector.
  - **For this build:** check the 200 W panel's MC4s on the cap have slack and factory crimps.
- **#97244 "PlusNut: how tight to pull?"** (2021): over-pulling deforms the threads so bolts won't start; the bolt should thread in by hand. Chase a deformed one with a tap.
- **#112959 "Interior switch panel"** (2022): make your own from ⅛″ aluminum with exactly the switches you want; label with a label maker.
- **#90065 "MaxxFan 1-switch wall control"** (2020–21): the 4-button wall control plugs into the fan's data port with a phone cable; on a manual-lid fan its lid buttons do nothing.
  - **For this build:** a wall control by the bed works for the cap fan's speed even if your lid is manual.

**Floors and insulation**
- **#106335 "Floor insulation question"** (2022): minicell strips in the valleys plus a full 3/8″ layer over the ribs (kcshoots); **campskunk:** you *will* get water on the floor, and open channels let it drain out.
- **#65439 "Skipping floor insulation"** (2018): with a heater, the floor matters more for noise than heat; MLV under the factory floor cut road noise a lot. Rugs keep feet warm.
- **#112398 "Insulation in bags"** (2022): wrapping fibrous insulation loosely in landscape fabric contains dust; sealed bags trap moisture (Midwestdrifter, Inertiaman).
- **#42195 "Hot windows against the mattress"** (2015): dark passenger-van glass gets very hot in sun; foam board or insulated covers between the mattress and the glass.
  - **For this build:** your crosswise bed meets the side windows at each end; the window covers (v74) double as that barrier.

**Slider galley, water and propane**
- **#114207 "Flip-down tray for a sliding-door galley"** (2022): a piano hinge with coated support cables (twisted so they coil out of the way), or locking flip-up hinges; sash lock to hold it up.
  - **For this build:** a flip-down shelf on the fixed section's end panel would add counter space at the wash-up.
- **#48918 "Quiet on-demand water pump"** (2016): braided stainless supply hoses coiled into a loop, the pump on industrial rubber, and an accumulator; looped flex lines helped most.
  - **For this build:** matches v84's flexible hose loop.
- **#77237 "Propane hose and fitting question"** (2019): RV quick-disconnects go after the regulator; put a shutoff valve just upstream of any quick-disconnect in case it leaks.
- **#31659 "Removing the slider door panel"** (2014): trim-clip tools pop the slider's inner panel off; plan to insulate it last.
- **#102363 "Drilling straight through 80/20"** (2021): bolting floor rails straight through the extrusion's centre to the factory anchor points works (kcshoots); use a drill press or a 90° guide.

## Round 37 (2026-12-01, 7:05 AM PT): 18 threads
Source: forum 5 sorted by views, pages 233–236. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#107780 "Powering a 12 V fridge with speaker wire"** (2022): 14 AWG speaker wire to a 4.4 A fridge burned at the spade connectors twice. It turned out to be copper-clad aluminum; poor crimps and loose spades made it worse. **rollerbearing:** wires heat evenly, so burning at a connector means a bad crimp or a loose female spade.
  - **For this build:** the v83 fridge note's 12 AWG copper circuit stands; use pure copper (not CCA) and crimped ring or Anderson terminals, not spade connectors.
- **#69584 "Seat base bolt for ground"** (2018): don't use the chassis as the return for an inverter's high current; run positive and negative cables to the battery (Boxster1971).
  - **For this build:** your inverter's negative already goes to the battery through the shunt; the chassis bond is only the case ground lug.
- **#110971 "Victron solar charging, this can't be right"** (2022): a SmartShunt jumped to 100% each morning because its "charged voltage" was set to float and the tail current tripped as solar fluctuated. **blutow:** set charged voltage just under absorption, not float.
  - **For this build:** applies to any shunt monitor you add; set it so solar's ups and downs don't fake "full".
- **#77129 "Solar charging lithium and the starter battery"** (2019): a one-way DC-DC won't let solar reach the starter battery; **marklg** uses a guarded manual switch and relay to join them in an emergency.
- **#128466 "PWM pump control"** (2024): PWM controllers slow a pump smoothly where a resistor stalls it; heaters that monitor their own pump current won't tolerate one.
- **#108997 "PlusNut: minimizing spinners"** (2022): blue Loctite (heat to about 400 °F to release) or a dab of rubber cement on the bolt; **OrioN:** hundreds of PlusNuts without a spinner. **Graphite Dave:** on the *Transit* the body holes were already the right size for PlusNuts; put a stop on the drill bit.
  - **For this build:** applies directly to your Transit; check the factory holes before drilling.

**Body penetrations and outside**
- **#84306 "Floor holes: bulkhead, grommet?"** (2020): **hein** makes generous holes lined with a durable rubber sleeve (EPDM, not inner tube, which perished) so cables can be added later; marklg uses waterproof cord glands with Dicor where wet.
  - **For this build:** the one floor crossing for the CCP2 cable wants a gland or sleeved hole, sealed, with room to add a wire later.
- **#114697 "Exterior wall-mount lights"** (2022): avoid holes in the body skin (leaks, and replacements may not match); mount lights under the van aiming outward, on a rack, or use magnetic solar lights (Midwestdrifter, Twindaddy).
  - **For this build:** with a fiberglass cap and no rack, magnetic or clamp-on lights fit best.
- **#116830 "Reinforcing a Renogy solar panel"** (2023–24): after reports of panels failing at the leading edge, owners frame them with 80/20 (rounded profile at the front) bolted every 6″, plus VHB against vibration.
  - **For this build:** worth checking on the 200 W panel's front edge on the cap.
- **#109604 "Storage box ventilation for a gas can"** (2022): carrying gasoline at the back is a fire risk in a rear-end crash; Rotopax cans or diesel are safer choices (marklg).
- **#72316 "Rear-door table / work bench"** (2019): fold-down tailgate tables, or a Lagun pedestal table with receivers at the slider and rear.

**Floors, insulation and air**
- **#126768 "Finished flooring options"** (2023): genuine Lonseal coin flooring stayed scratch-free for 5+ years under bikes and boards; cheap imitations scratch easily.
- **#96441 "Temperature-stable waterproof vinyl plank"** (2021): every vinyl plank shrinks in the cold and gaps open; roll vinyl (Lonseal, Altro) glued down is what pros use.
- **#43447 "Condensation grate material"** (2015): an air gap behind insulation like an airliner's skin vs. closed-cell spray foam that keeps moist air off the skin; either way the van has to breathe (about 400 ml of water a day per person from breathing).
- **#65808 "Air filter for roof vents"** (2018): axial roof fans can't pull through a filter; a small blower ducted from a window or floor vent through a pleated filter makes the van slightly positive-pressure and keeps dust out (Midwestdrifter).
- **#86627 "Venting a fresh water tank"** (2020): a vent line that terminates below the tank's top siphons water out after filling; vent from the top and keep the outlet high.
- **#94458 "UV water purifying"** (2021): UV kills microbes but needs a sediment filter ahead and a flow rate it can handle; it doesn't remove chemicals.
- **#41150 "Mounting L-track to walls"** (2015): 1/8″ aluminum flat bar or angle behind the track bridges between wall uprights; Unistrut is the cheap alternative.

## Round 38 (2026-12-01, 7:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 237–240. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#116110 "Let's see your wiring setup!"** (2022–23): **autostaretx:** a 150 A surface-mount thermal breaker was fine at 75 A continuous but dropped out every couple of minutes at 100 A. **blutow** fits everything over the rear wheel well under the bed, leaving the garage clear.
  - **For this build:** the model's DC-DC note now prefers a MIDI or ANL fuse at CCP2, or a continuous-duty breaker, since a cheap breaker run near its limit can nuisance-trip.
- **#66283 "Fuse for the house battery?"** (2018–25): size the inverter fuse and cable from the inverter's manual (one 2,000–3,000 W unit called for 300 A and 1/0 or two 2/0 runs); fuse below the cable's ampacity; marklg sizes for 1% drop and adds a 100 A MRBF per battery.
  - **For this build:** check your 2,000 W inverter's manual for its fuse and cable; the model's 250 A class T and 2/0 follow the usual numbers for 2 kW.
- **#93558 "220 A alternator, low DC-DC charge current"** (2020–21): a Sprinter with Mercedes' fuel-economy alternator option backed charging off to 8–10 A; owners without it see 60–85 A.
  - **For this build:** Sprinter-specific option codes. Ford's smart charging on your Transit is why CCP2 exists; with the Orion on Engine Run you should see its full ~50 A.
- **#94692 "Using the starting battery for the heater"** (2021): fine for half an hour, but overnight risks a dead van in the cold; **marklg** has drained one system or the other more than once and can charge each from the other.
- **#131878 "Victron Blue Smart IP22/IP65 charger"** (2024): a compact 15–20 A Victron charger tops up the starting battery on shore power in winter, and doubles as a jump-start backup.
- **#125543 "Victron Multiplus behavior"** (2023): a Multiplus that wouldn't invert after charging was fixed by a firmware update.
- **#99583 "Inverter, compressor and battery"** (2021): an 1,800 W load pulls about 200 A from 12 V; a rule of thumb is no more amps than the battery has amp-hours; a stock alternator supplies roughly 50 A of that.

**Mounting and panels**
- **#112661 "Attaching 80/20 benches and units to the wall"** (2022–23): L-track on the walls with brackets, or 80/20 half-profile along a wall to bolt cabinets to; **Graphite Dave:** for a bed, short walls just inside the wheel wells, cantilevered to the van walls, not spanning wall to wall.
- **#135180 "80/20 as a slide for a bed"** (2024): 15-series and ¾″ ply worked for one owner's sliding crosswise bed; a sliding frame has to be stiff and square for 80/20 slides to run smoothly.
  - **For this build:** your slide + flip bed uses real drawer slides on 1515 rails, which is the robust version.
- **#114536 "Finishing panels without major framing"** (2022): **hein:** residential PVC trim stock as furring on roof bows (flexible, moisture-proof, holds screws), attached with VHB and a few screws.
- **#90741 "Ceiling tie points for a hammock"** (2020): roof ribs are light and only hold the skin; a hammock can load its points beyond 1,000 lb. Use the wall steel or a frame to the pillars and floor.
  - **For this build:** don't hang a hammock or a heavy load from the CCV cap or the van's roof bows.

**Solar, water and propane**
- **#86202 "Help with a solar panel mount"** (2020): **gltrimble:** two people he knew lost VHB-only panels on hot days, one hitting the car behind; bolt them.
- **#96565 "Mount a Shurflo pump outside?"** (2021–25): one owner's under-van pump has run 10 years rubber-mounted high behind the rear wheel; blutow keeps his inside on the slider step so it can't freeze.
- **#130779 "Van Owl propane mount"** (2024): rear-carrier propane mounts are common and legal, though trade groups advise against them; **marklg:** only ASME tanks are built for under-mounting, not portable DOT cylinders.
  - **For this build:** another data point for your propane choice (still waiting on you).

**Floors, fans and beds**
- **#88622 "Flooring on top of the OEM ply floor"** (2020): many skip floor insulation entirely and use rugs; **OrioN:** filling rib troughs is a waste of time with an inch of foam above.
- **#81726 "Tiled floor with double-sided tape"** (2019): use removable adhesive for tiles; make a template for sheet goods with a pointed "story stick" (rollerbearing).
- **#69688 "Front vs rear vent fan"** (2018): a fan right at the front can buffet in the wind; middle or rear is common; two fans (one in, one out) move the most air.
- **#62550 "Costco seat/bed option"** (2018): an IKEA slatted sofa bed raised on bigger wheels between the wheel wells, held by the factory tie-downs.

## Round 39 (2026-12-01, 8:40 AM PT): 18 threads
Source: forum 5 sorted by views, pages 241–244. Vehicle-specific Sprinter details are marked.

**Pop-top bed and kids**
- **#123638 "Minimum head height for an upper bunk"** (2023): you need at least enough room to roll over (shoulder or hip width plus some); enough to sit up is far better; **mean_in_green:** about a metre is fine, a little less is workable. **marklg** dislikes cabover sleepers ("like a cave").
  - **For this build:** when you measure the pop-top bed, also measure from the mattress top to the cap at the bed's front edge with the top up; your wife needs room to sit up to tend to your son. Added to the backlog.

**DC-DC charger and electrical**
- **#128927 "Dual Victron Orion DC-DC install"** (2024–25): **blutow:** mount DC-DC chargers near the house battery, so the long run is on the input side; voltage drop matters far more on the output, and the charger then reads the battery voltage accurately.
  - **For this build:** the model already puts the Orion XS in the cubby beside the battery with the long 4 AWG run from CCP2.
- **#45014 "Shunt and fuse on the same line?"** (2016): electrically fine, but in a vehicle the fuse belongs on the positive, because the negative is bonded to the body; MRBF terminal fuses save space but sit about 1.5″ high and need their own insulating cover.
- **#136310 "Grounding multi-voltage systems"** (2024): **Midwestdrifter:** bond the DC negative to the chassis wherever any load or source (like the alternator path) also uses the chassis; AC safety ground is a separate thing from DC bonding.
- **#141808 "Starter battery charger cable for Victron IP65"** (2025): an owner's inline fuse holder on a Victron charger lead melted into a blob after 4 years; check fuse holders on any long-term charger lead; avoid leads with indicator LEDs that drain a parked battery.
- **#71642 "Renogy lithium batteries"** (2018): a new Renogy battery gave off a chemical smell for its first cycles; others report brief outgassing from new cases. Check wiring and connections too if it persists.
- **#139393 "Lithium prices jumped"** (2025): LiFePO4 prices rose 20% in spring 2025; still preferred over lead.

**Solar on the cap**
- **#91537 "Solar on a curved fiberglass roof"** (2020): short brackets at each corner rather than full-length rails, so each foot sits on a locally flat spot (sprint2freedom); twinwall polycarbonate under flexible panels for stiffness and air (marklg); sparkplug bonded *and* screwed semi-flexible panels.
  - **For this build:** applies directly to your CCV cap.
- **#131926 "Flexible 200 W panel with tape"** (2024–25): **Midwestdrifter:** never trust tape alone on a vehicle roof; **hein:** moisture trapped under flexible panels corrodes. One owner uses VHB with Eternabond over the edges without trouble.
- **#76956 "Solar near the roof edges"** (2019): **hein:** VHB-only feet need about 3× the contact area and shouldn't sit back from the leading edge, where wind gets under; add screws.
- **#67390 "Rigid panels' dirty secret"** (2018): framed panels collect debris at the low corners; a mop from a ladder keeps them clean.

**Sealing, mounting and squeaks**
- **#98907 "Dicor and/or Eternabond around fans"** (2021): Dicor beads can crack in desert sun within months; Eternabond over the flange or a modern roofing sealant; inspect and touch up every spring and fall. Metal fan flanges outlast plastic.
  - **For this build:** check the cap fan's sealant each season.
- **#100735 "Spacer between L-track and sheet metal"** (2021): plastic cutting-board or ply washers rather than a continuous strip; you needn't bolt through every L-track hole (factory track uses three per length).
- **#33136 "Removing an under-floor support"** (2014): don't remove factory floor struts; they kill resonance and carry odd loads (Body Builder guide).
  - **For this build:** applies to the Transit too; work around underbody bracing.
- **#12337 "Squeaky cabinetry"** (2010–11): undersized screws in factory cabinets were the usual cause; bigger fasteners fixed it.

**Heat and air**
- **#58905 "Heating type and moisture"** (2017): breathing and any unvented propane add the moisture; vented heaters that bring in outside air dry the van; ventilation is the cure.
- **#88894 "MaxxAir fan with a cheaper second fan"** (2020): one MaxxAir on exhaust plus a passive inlet works; a 35 cfm fan is far too small to matter; a floor inlet gives a chimney effect.

## Round 40 (2026-12-01, 9:30 AM PT): 18 threads
Source: forum 5 sorted by views, pages 245–248. Vehicle-specific Sprinter details are marked.

**Batteries and electrical**
- **#127425 "Two of three lithium batteries dead after 'battery voltage ripple'"** (2023): at 30% charge, a 3,000 W Multiplus boiling water plus an Espar starting tripped two Renogy batteries' BMS; lights flickered first. **elemental:** systems get wonky in the lower half of charge with big loads; wiring size, connections and battery balance all matter.
  - **For this build:** with one 314 Ah battery and a 220 A BMS, keep big inverter loads (a kettle, a hair dryer) for when the battery is well charged, and don't start them as the heater fires.
- **#121577 "Renogy charger: cell over-voltage warning"** (2023): a solar controller's lithium preset had a 15.5 V charge limit; 14.0–14.4 V absorption fixed it (marklg: 3.6 V a cell, 14.4 V tops).
  - **For this build:** set the Rover 30 A to Renogy's own Reserve Mini values, not a generic preset.
- **#91262 "Jumping the Sprinter from the house bank"** (2020): possible with heavy cables, but a lithium jump pack is far handier (Mr. Bills); or run a starter-battery charger from the inverter for half an hour (borabora).
  - **For this build:** the Orion XS can push current back to the starting battery, but a jump pack in the van is the quick fix. Added to the backlog for the safety kit.
- **#79655 "Ground and negative battery connection"** (2019–24): **avanti:** a properly engineered chassis ground point carries more current than any practical wire; **john61ct** prefers full wired returns for high-current loads. Either way, bond the inverter case.
- **#110358 "12 V thermostat-controlled fan"** (2022): Arctic temperature-controlled PC fans ramp with a probe, run from the D+ line for a DC-DC charger; AC Infinity cabinet fans.
  - **For this build:** an Arctic-type temperature-controlled fan suits the electrical bay fan (v85).

**Heaters**
- **#127320 "Noise from diesel heaters"** (2023): four noise sources: intake, exhaust, dosing pump and blower; rubber under the pump mount cuts the clicking; a conical paper-type intake filter is quieter than the stock intake muffler (TrackSprinter).
  - **For this build:** set the Hcalory's pump side on rubber and try a better intake filter if it's loud by the slider. Added to the backlog.
- **#72284 "Planar heaters, reviews?"** (2019): Planar (Autoterm) heaters work well and draw under 3 A on low; use a mode that cycles off so pets aren't overheated.

**Bears, water and propane**
- **#140702 "Refrigerator in bear country"** (2025): **AK_Sprinter** (many seasons in bear country): keep a clean camp, nothing smelly left out, van closed and locked; a fridge inside a hard-sided van is low on the worry list. Rules vary by park; some require hard-sided vehicles.
  - **For this build:** your pop top is soft-sided when up; check each park's rules, and keep food in the closed van with the top down where they require it.
- **#44875 "Water when boondocking"** (2016): dump-station water is labeled non-potable for a reason; carbon filters don't remove metals; keep separate potable and non-potable jugs (Midwestdrifter).
- **#124899 "Routing propane lines"** (2023): run high-pressure lines outside under the van where they can be inspected; **gltrimble** replaced three braided high-pressure hoses in 5 years as the rubber inside hardened; OrioN's lasted 15 years.

**Interior and insulation**
- **#93397 "Thinsulate SM600L doubled up?"** (2020–22): owners doubled Thinsulate in doors, the slider, wall cavities and the cab roof, and stuffed B-pillars; it lofts back after settling.
- **#122570 "¼″ ply ceiling under the headliner"** (2023–25): ¼″ ply is too thick for factory headliner clips; longer clips from clipsandfasteners.com, or strap tabs.
- **#127821 "Wall panel to factory headliner transition"** (2024–25): the headliner clips allow only about ¼″ between panel and sidewall; notch panels around the clips and stop the foam where the headliner starts (asimba2).
- **#98896 "Hehr bunk window install"** (2021–22): set bunk windows parallel to the slider track, not the sloping upper body line.
  - **For this build:** Sprinter body lines; the CCV cap's windows cover this.
- **#63397 "Paint protection for the roof"** (2018): white elastomeric RV roof coating under a rack held up 2+ years and helped seal a fan mount.
- **#19385 "Cabinet fastening questions"** (2012): build cabinets to hold together in a crash, not just their backs to the wall; adhesive plus screws; through-bolted L-track.
- **#128716 "Common L-track floor locations"** (2024): one owner's longitudinal floor tracks are 7.5″ from the sill, 41.5″ apart.
- **#19455 "Filling empty seat mounts"** (2012): leave the receivers as tie-down points, or fill with ply shaped to them.

## Round 41 (2026-12-01, 10:15 AM PT): 18 threads
Source: forum 5 sorted by views, pages 249–252. Vehicle-specific Sprinter details are marked.

**Pop top and condensation**
- **#63288 "To pop the top or not?"** (2018): the case for a pop top is a bed that's always made and out of the way, plus standing room in a low roof; the Sportsmobile bed is narrow-ish and short for tall sleepers.
  - **For this build:** matches your CCV setup, with the upstairs bed ready for your wife and son.
- **#129053 "Condensation dripping from the headliner"** (2024): **blutow:** open vents reduce condensation; exhaust at the ceiling where the warm, wet air collects, even at 10–20% fan speed overnight (Lagom). **Midwestdrifter:** heat plus some ventilation lowers relative humidity; surfaces below the dew point still sweat unless insulated.
  - **For this build:** the cap fan on low exhaust overnight with the slider floor vents open is the setup the model shows.

**Heat**
- **#107295 "360 W electric radiant floor heat: warms feet only"** (2022): a 360 W mat under vinyl kept feet comfortable but barely warmed the van; run from the inverter while driving it pre-warms the floor (hein). **gltrimble:** a 350 W space heater on shore power keeps a well-insulated van at 50–60 °F in sub-20 °F weather.
  - **For this build:** not worth it off battery; your outside heater does the real work. Foam tiles (round 30) are the cheap warm-floor fix.
- **#70829 "Espar sucking in, not blowing out"** (2018–21): the heater's intake and outlet were swapped because an end cap was loose in the box; check the arrow on the casing before ducting.
  - **For this build:** worth checking on the Hcalory's duct connection at the D-pillar port.

**Water and electrical**
- **#123814 "Water pump won't shut off"** (2023–24): a Shurflo 4048 runs on if the system can't reach 55 psi (a leak, an inline filter, or a pressure switch needing adjustment); in this case the pump was faulty. Even a pinhole leak makes it cycle.
  - **For this build:** if the hookup pump won't stop with the wand closed, check fittings first, then the pressure switch screw.
- **#59447 "Converter vs inverter/charger combo"** (2017): a 1 kW inverter draws about 90 A from 12 V; combo units handle switching and charging; separate units allow universal-voltage chargers.
- **#104344 "Wiring advice sought"** (2021–22): to switch between two charge sources into one controller, use a double-pole switch; better still, purpose-built gear (a DC-DC charger) instead of rewired laptop chargers (elemental).
- **#137442 "Mixing solar panels"** (2025): panels in series must share current ratings, in parallel voltage ratings; mismatched panels often need their own controller; shading 3–5% of a panel can kill most of its output.
- **#138262 "Solar tilting idea"** (2025): tilting toward the sun gives about 50% more in winter (calbiker, 19 years); a microswitch alarm stops you driving with a panel or vent up (AllanB).
  - **For this build:** the same microswitch idea could warn if the pop top isn't down when the engine starts.

**Mounting, 80/20 and hardware**
- **#137077 "80/20 fractional vs metric"** (2024): TNutz is cheaper with decent quality; 80/20 uses stronger 6061 alloy and more inch profiles; Misumi sells metric cut to length; blutow used steel tube for much of his structure.
- **#124773 "L-track installed vertically"** (2023–24): thinner track (Adventure Wagon's, Vanessential's) bends to the wall's curve; US Cargo Control track is too stiff for that but great on the ceiling.
- **#50766 "D-ring anchors in the ceiling"** (2016): climbing bolt hangers or eyebolts in rivnuts in the roof ribs, for light loads only; the ribs depend on the skin for strength (220629).
- **#74079 "Latching cabinet hardware"** (2019): Southco M1 latches, or Southco C3 grabber catches; magnets let drawers open on braking; a pull-ring pin through cabinet and drawer is cheap and secure.
- **#97096 "Seat swivel drawbacks"** (2021): swivels raise the seat about 1½″ (tight under the steering wheel for tall drivers); the seat must be adjusted before it rotates; service access to a heater in the base gets harder.
- **#40708 "Hard-to-reach spots to insulate"** (2015): put Thinsulate on the back of trim pieces; pull strips into pillars with a string; a length of Romex pushes insulation into door cavities.
- **#43524 "Fill between floor ribs?"** (2015): foam strips in the deep channels are cheap and add a little; with ½″ ply over foam, filling isn't needed for support.
- **#95555 "Foam insulation for the floor"** (2021): graphite polystyrene (GPS) runs 10–33 psi; pick the higher-rated board where rib tops concentrate the load (RVBarry).
- **#57814 "Interior window coverings"** (2017–18): magnetic insulated covers (Ripplewear, Strawfoot); radiant-barrier fabric for summer.

## Round 42 (2026-12-01, 11:05 AM PT): 18 threads
Source: forum 5 sorted by views, pages 253–256. Vehicle-specific Sprinter details are marked.

**Safety**
- **#147775 "Bet it wasn't a battery fire"** (June 2026): an RV explosion started a 30-acre wildfire in Arizona. **filmcan99** (wildfire work): propane tanks in fires usually vent violently through their relief valve rather than explode; **ironhydroxide:** they can still BLEVE if heat weakens the tank faster than the valve vents. **MyOtherCar** lists the NFPA 1192 tank features: UL 132 relief valve, excess-flow vapor valve, 80% stop-fill, two-stage regulator.
  - **For this build:** another reason to keep the cylinder outside or in a properly vented locker (still your choice).
- **#69077 "Panel-mount outlet safety"** (2018): 120 V can kill hand-to-hand where a 12 V fault just pops a fuse; GFCI-protect inverter outlets, support every splice, and use a box where there's anything combustible behind.
  - **For this build:** any 120 V outlet off the 2,000 W inverter goes on GFCI with proper boxes.
- **#60484 "Battery voltage climbing?!"** (2017): a battery monitor showing 16 V and a gurgling AGM with no charger on; AGMs inside want a vented box; a monitor's relay driving a latching relay can disconnect on high or low voltage.
- **#101639 "Chassis grounding for shore power"** (2021–24): bond only the green ground wire to the body; never bond neutral anywhere but the source; test campground pedestals with a plug-in tester (autostaretx).

**Heaters**
- **#115052 "Espar D2 blower stalled"** (2022): a blower stiffened in the cold, then the heater coked up; cleaning, resetting the blower-wheel gap and chasing overheat codes followed. Debris in the intake was a suspect.
- **#79484 "Air heater options and maintenance"** (2019): yearly maintenance on an Espar is mostly a $7 glow-pin screen (a slotted 12 mm deep socket helps); site the heater where you can reach it.
  - **For this build:** your outside Hcalory is easy to reach; keep its intake clear of leaves and bugs.

**Water**
- **#132603 "City water option"** (2024–25): a city-water inlet with a check valve lets you run off a hose at full hookups and back-flush sediment out of a tank; one owner never used his in 3 years.
  - **For this build:** with a jug, not relevant; the wash-up pump covers you.

**Beds, cabinets and finishes**
- **#142077 "Lippert / Project 2000 bed lift"** (2025): electric lift beds on webbing straps let a bed stay made and rise out of the way; designing around one takes much more work than a fixed bed; Alibaba copies exist.
- **#106208 "Wall-mounted linear actuators for a bed lift"** (2022): van walls aren't vertical, so square the structure to the floor and mount actuators to a frame, not straight to the curved wall; 80/20 slots with HDPE slides act as guides.
- **#126664 "Retractable bed"** (2023–25): a bed's sweep space can't hold storage, which pushed cabinets forward and made one van feel claustrophobic.
  - **For this build:** your slide + flip bed sweeps only the aisle, which is part of why it works.
- **#53973 "Cabinet hinges and struts"** (2017): **VeloVan** (Blum employee, cabinetmaking teacher): Blum Aventos HK-XS lift arms with soft-close hinges for overhead doors; plan cabinets around frameless hinges (Midwestdrifter).
- **#106537 "Paperstone countertop?"** (2022): Paperstone/Richlite is very tough and workable like hardwood but heavy; Corian is another option.
- **#98611 "Cheap plywood for walls and ceilings"** (2021): Lowe's RevolutionPly is light and cheap but its veneer tears out; score cuts and don't power-sand.
- **#34824 "Gap between panel and window"** (2014): template the window return in poster board, cut it from door skin, and glue it, then cover.
- **#27160 "Weatherproof flooring"** (2013): horse-stall mats float on a layer of old carpet underlay for sound; a removable washable liner over them for wet gear; welded hospital-style vinyl runs up the walls.
- **#127557 "Magnum vs Victron Multiplus"** (2023–24): an air conditioner that resets an inverter usually needs a soft-start (Micro-Air EasyStart), and the cables may be undersized; 4/0 suits a 2–3 kW unit.
- **#37115 "Fuse panel for a DIY'er"** (2014): don't overload a fuse block's feed cable just because it has many slots; size the feed and its fuse for the total.
- **#31242 "Dash removal to insulate?"** (2014): not worth it; slide sound deadener under the factory firewall blanket from inside.

## Round 43 (2026-12-01, 12:00 PM PT): 18 threads
Source: forum 5 sorted by views, pages 257–260. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#146737 "Amateur relay wiring question"** (2026): dash toggle switches can switch house-powered loads through a relay, so only thin trigger wire runs to the dash; pin 85 is conventionally ground and 86 the switch side. **VanDerBlasts** fed his switch from the under-seat source with ignition so lights can't drain the starter battery.
  - **For this build:** the same pattern (ignition-fed trigger, relay near the load) is how the pop-top-up buzzer in v95 is wired. On the Transit, take ignition-switched 12 V from a CCP or an upfitter switch, not the Sprinter seat-base posts.
- **#91486 "DC-DC charger to starter battery"** (2020–21): the DC-DC goes straight to the battery terminals (fused); relays are only for people without a DC-DC; 60 A units run on stock alternators with no reports of damage (RVBarry).
  - **For this build:** yours comes off CCP2, already covered.
- **#77047 "Espar voltage drop"** (2019): a heater shutting off on "low voltage" was a chronically undercharged 265 Ah AGM reading 10.6–11.5 V at night; wire length is rarely the issue, bad connections and a dying battery are (220629, Midwestdrifter).
  - **For this build:** matches the v94 heater power note; lithium avoids most of this.
- **#96566 "Are shore power and inverter amps additive?"** (2021): a Victron MultiPlus's PowerAssist adds inverter power on top of a limited shore or generator input; set the input current limit to the pedestal.
- **#61117 "Electrical diagram review"** (2017): series panels add voltage, not current; one aux ground to chassis inside the van; size cables for under 1% drop over the round trip (calbiker).
- **#59054 "Blank breaker panels"** (2017): Blue Sea A-series breakers fit a round hole in any small box; size each breaker to its wire, not a stock 15 A.
- **#95786 "12 V light switches"** (2021): SuperBrightLEDs dimmers; **odingrey** used Outwater dimmers because the **Colorado Camper Van pop top** uses them, so they match.
  - **For this build:** worth asking CCV which dimmer they fit so the downstairs switches match.
- **#97787 "AGM battery upgrade"** (2021): AGM vs flooded vs golf-cart batteries; lithium gives usable capacity well past 50%.
- **#67474 "Solar panels and micro-cracks"** (2018): a large panel can crack from flexing mid-span on a roof; use the panel's own mounting holes on the long sides, about a quarter of the length in from each end, so the unsupported span is short; a brand replaced cracked panels without question.

**Heat, insulation, cooling**
- **#73456 "Warm or cold heater intake?"** (2019): pulling return air from the living area is a little more efficient; pulling from under the bed keeps that space dry (sprint2freedom: unheated "garage" space grows mould); a long intake duct starves a D2 (Midwestdrifter).
  - **For this build:** your heater is outside; its return air choice is the intake grille position, already drawn.
- **#135712 "Thinsulate orientation"** (2024): the black scrim side goes toward the metal; Low-E behind ceiling panels helps more than on walls (hein, DIYvan).
- **#45949 "Quiet Ride insulation kit"** (2016): ask for R-value first; Thinsulate beat that kit.
- **#103312 "SmartFloor: insulate the valleys?"** (2021): the aluminum floor's valleys are only ⅜″, so fill them with closed-cell foam that can't soak up a leak; the ridges still bridge heat (Sprinter-specific product).
- **#113276 "DC roof air"** (2022–23): a passenger van with windows has 3–4× the midday heat load of an insulated cargo van; ceramic window film and shade help most; an AC fan without the compressor warms you (marklg).
  - **For this build:** your passenger Transit has a lot of glass; window covers matter more than for cargo vans.
- **#63638 "New fan leaks"** (2018): water pooling behind a new roof fan; dampness was condensation through the fan as much as a leak; dye-test first (GeorgeRa's butyl + Dicor sequence).
- **#72010 "Is rust-proofing worth it?"** (2018): inside rust is rare; coat any bare metal from drilling and cutting (Midwestdrifter).
- **#101140 "Fridge defrosting"** (2021): defrost at ½″ frost; bungee the door, catch melt in the tray, a fan speeds it up.
- **#99383 "Wallowing"** (2021, Class B on a 3500): sway bar first; the thread drifts to surge protectors (Progressive hard-wired on isolator mounts, so no hum at night).

## Round 44 (2026-12-01, 12:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 261–264. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#91509 "Smoked out, melty wires"** (2020): a used conversion's house wiring, run through un-grommeted holes in the driver's seat base, rubbed through and melted the factory harness; the van wouldn't start and the dealer quoted a whole harness. **marklg** had a 120 V short to chassis take 10 years to rub through.
  - **For this build:** every hole your cables pass through (seat pedestal at CCP2, cabinet frames, the D-pillar) needs a grommet or edge trim, and cables clamped so they can't chafe.
- **#114939 "Cheap alternator charging"** (2022): a lighter socket can't pass more than about 15 A; joining a flat house battery straight to the starter battery makes a huge current surge; a DC-DC limits it. The **EK1 D+ terminal under the seat is Sprinter-specific**; on your Transit the CCP2 + Engine Run signal does this job.
- **#42610 "Battery capacity deception"** (2015): an Espar draws far more for its first 90–120 s (glow pin) than its rated running current, so long thin feed wires drop voltage at start-up and trip its low-voltage cut-off; LED lights flicker on the same circuit (Rensho, avanti).
  - **For this build:** another reason the heater gets its own 10 AWG run (v94), and the start-up surge counts in the fuse block total (v96).
- **#72653 "Hydraulic crimper"** (2019): cut the first crimp open to check; Temco's 1/0 and 2/0 dies ran large; sand lug and post faces to fresh metal and seal with lacquer (hein); lug hole close to the stud size.
- **#61353 "Wiring LED lights: what connector?"** (2017): no junction boxes needed at 12 V if connections are insulated and protected from chafe; never mix 12 V and 120 V in one box; 18–20 AWG for small LEDs; alternate male/female spades so polarity can't swap; most builds have too many lights (Graphite Dave).
- **#94501 "Show off your electrical panels"** (2021): DIN rail for tidy layouts; hein's distributed system with sub-panels; access matters for upgrades.

**Solar and roof**
- **#117436 "Narrow solar panels"** (2023): 30–50 W panels fit either side of a roof fan; a panel over a fan's shade costs output (9-busbar cells shade better). **Graphite Dave** replaced his MaxxAir with a pancake fan and a panel over it.
- **#103308 "DIY solar brackets"** (2021): 1″ aluminum square tube on the roof rails, or ⅛ × 4″ flat bar bent in a vise; leave air under the panel for cooling. **Roof rails and DIYvan sliders are Sprinter-specific;** on your van the panel is on the CCV cap.
- **#65620 "Roof solar install advice"** (2018): Sikaflex 252 bond is only as good as the paint under it; flat-roof brackets need a thick bead on a curved roof; a nail in a hole marks it through the sealant.
- **#46197 "Tiny rust specks on roof"** (2016): hot swarf from cutting rusts overnight; cover the area, vacuum while cutting, nibblers over a jigsaw, drive the van to blow it off.

**Cabinets, floors, walls**
- **#140296 "Rivnut question"** (2025): ¼-20 PlusNuts (crossnuts) hold better and spin less than plain rivnuts; FarOutRide's insert guide; stainless on stainless galls, so use anti-seize and no impact driver.
  - **For this build:** applies to any wall-rail bolts into the Transit's sheet metal.
- **#7751 "Cabinet install, anchors"** (2009): a yacht cabinetmaker and an upfitter fix front corners to the floor and rear sides to the wall, because the body flexes over bumps.
- **#27849 "Wall reinforcement"** (2013): rather than reinforcing a wall for bed rails, put posts under the rails about a quarter of the way in from each end so the floor takes the load (d_bertko).
  - **For this build:** your 80/20 posts already do this.
- **#95264 "Flooring question"** (2021–25): don't glue layers, since the van twists and glue lines fail; bolt at the factory points; "no hard surfaces touching" stops squeaks (hein).
- **#125745 "Sliding cabinet doors"** (2023–24): 80/20 makes sliding doors easy; many prefer open fronts with baskets (no rattles, nothing falls out, lighter).
- **#71075 "Slider door insulation"** (2018): Thinsulate, since extra weight on the slider can stop it closing as designed.
  - **For this build:** same on the Transit's slider.
- **#81220 "Insulating body cavities"** (2019): pull Thinsulate strips through ribs with a string or fish tape; don't fill rockers with foam, which traps water and rusts.
- **#136522 "How to empty water tanks"** (2024–25): dump stations or full-hookup sites; a composting toilet avoids a black tank. Not relevant to your jug setup.

## Round 45 (2026-12-01, 1:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 265–268. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#93898 "Charging LiFePO4 to 100%"** (2021): there's little capacity above 3.5 V a cell (14.0 V), so charging to 13.8–14.2 V is gentler and nearly penalty-free; float at about 13.3–13.5 V or not at all; store idle packs at 80% or less (borabora, Midwestdrifter, OrioN).
  - **For this build:** set the Rover and the Orion to about 14.2 V absorb and 13.5 V float (or the Renogy battery's own figures).
- **#136313 "Sudden low-voltage disconnect"** (2024): a system cutting out at about 60% charge was an aging battery's BMS; Midwestdrifter's resting-voltage guide for LiFePO4: 13.3 V ≈ 80–90%, 13.0 V ≈ 30%, under 12.8 V a disconnect is close.
- **#120459 "Jumping the starter battery from lithium"** (2023–24): a start can pull 400–600 A, which trips many built-in BMSs; safer is a small reverse DC-DC or a trickle (diode plus resistor) to keep the starter battery topped up.
  - **For this build:** your jump pack (v93) covers a flat starter battery; don't jumper the Renogy to it.
- **#95981 "Inverter fixed to the vehicle battery"** (2021): a 300 W inverter draws about 28 A; feed it from an ignition-switched source so its idle draw can't flatten the starter battery; a 12 V laptop charger skips the inverter.
- **#96186 "Fuse for an aux battery tap"** (2021): **99sport:** add up the 12 V loads, multiply by 1.25 for the main fuse, then size wire to that fuse. The aux tap under the seat is Sprinter-specific.
  - **For this build:** matches the v96 feed check (64 A × 1.25 = 80 A).
- **#136629 "Using the hole in the side of the seat base"** (2024): Sprinter owners pass cables and mount switches through an opening in the seat base; cheap panel plugs on 14 AWG get hot over 15 A (marklg). **Seat-base openings differ on the Transit;** check your pedestal for a factory knock-out near CCP2 before drilling, and grommet whatever hole the cable uses.
- **#16688 "Back door wire looms"** (2011): self-draining split PET loom spans door hinges where rubber boots are too short.

**Heat**
- **#71185 "Diesel air heater sizing"** (2018): a D2 holds about a 40 °F difference in a well-insulated 158″ van with covered windows; uncovered glass or fast warm-up wants about 4 kW (Midwestdrifter); two heaters give redundancy.
- **#59855 "Mr. Heater Buddy"** (2017): handy portable heat but adds moisture and needs a window open; a 12 V heating pad (about 20 W) under the sleeping bag buys about 15 °F.
- **#93844 "Safe interior heater"** (2021): electric heaters draw too much for batteries; Graphite Dave's trick is a 750 W heater off the engine-run inverter plus a 12 V seat pad.

**Floors, seats, layout**
- **#111506 "Factory D-ring tie-downs"** (2022): owners bolt 80/20 framing straight into the D-ring holes (M8 × 1.25 on the Sprinter); put a short bolt back in any unused hole so it's sealed from outside. **Thread size is Sprinter-specific;** check the Transit's tie-down bolts before buying.
- **#124556 "Composite subfloor"** (2023): don't glue the floor down so it can breathe and drain; Graphite Dave (a Transit owner) anchors his 80/20 to the tie-down holes plus 4 through-bolts.
- **#72452 "Spinning floor bolts"** (2019): factory seat bolts go into nuts welded inside the frame members; a spinning one means the nut broke free, and it may need an access hole or the fuel tank dropped.
  - **For this build:** torque your M12 anchors with care; a spun cage nut is a big job.
- **#60975 "Ford Transit double seat in a Sprinter"** (2017): a Transit 36″ double fitted Sprinter brackets after spreading its legs from 16¼ to 17½″ (Sprinter-side info).
- **#122831 "Slider galley depth"** (2023–24): 21–24″ is typical; 15″ works where seats need the room; keep the galley narrower near the door so long items still load.
- **#123742 "Bed direction poll"** (2023): crosswise beds slope with road crown; lengthwise lets you choose head-uphill.
  - **For this build:** with the crosswise bed, park level side to side, or head toward the high side.
- **#105742 "Bench that converts to a kid bed"** (2021–22): Scopema/Rock-and-Roll seat beds; Storyteller's Groove Lounge isn't sold separately.
- **#88115 "Fridge decision"** (2020): check where a fridge's condenser and fan are and keep airflow to it; one owner's condenser fan was pointing the wrong way, and a second fan into the "garage" cooled a warm butcher-block counter.

## Round 46 (2026-12-01, 2:15 PM PT): 18 threads
Source: forum 5 sorted by views, pages 269–272. Vehicle-specific Sprinter details are marked.

**Pop tops and screens**
- **#100938 "Don't waste money on a Sportsmobile pop top"** (2021): a new pop top leaked at both front corners in the first rain, with headliner screws into nothing and peeling weatherstrip; owners advise documenting everything and having the installer (or a better shop) adjust the seal compression.
  - **For this build:** after the first hard rain, check the front corners of your CCV top, where the cap meets the roof flange.
- **#99004 "Slider door screen"** (2021–23): Bug Wall nets clip to the pinch weld with small automotive upholstery clips rather than crimping the door seal (one owner damaged his seal that way); magnetic split screens and Rolef are the other styles.
  - **For this build:** matches the v81 screen; if yours clips on, use the clips, not the seal.

**Electrical**
- **#102875 "House batteries the right way"** (2021–25): don't tap the rear lights for a fan; a Sprinter has a rubber floor boot under the driver's seat for running cables, sealed with a zip tie (Sprinter-specific; find the Transit's equivalent pass-through before drilling); a LiFePO4 house battery needs a DC-DC.
- **#52442 "Lithium battery box material"** (2016–17): plywood is fine; the risk is a short, since low internal resistance can dump huge current, so secure the battery well and fuse every cable (Midwestdrifter, Surly Biker).
- **#77321 "A couple electrical questions"** (2019): size the main fuse to the real maximum load (a 3,000 W inverter rarely needs more than 100–120 A at 24 V); bond the inverter case to the chassis ground per the manual.
- **#96051 "Electrical cabinet layout review"** (2021): add an obvious inverter shut-off; FarOutRide's wiring guide.
- **#82436 "Power in the sliding door"** (2020): there's no usable feed in the slider; an LED strip under the sill below the door, switched at the B-pillar, lights the ground without glare (gltrimble); a magnetic work light is simpler.

**Water**
- **#101291 "Drinking water hose"** (2021): white drinking-water-rated hose (Camco TastePURE, Zero-G, Flexzilla); replace cheap factory ends with brass couplers.
- **#58434 "Drinking water from the tank"** (2017): shock-chlorinate each season, drain after each trip, fill with chlorinated city water.
  - **For this build:** for the jug, rinse it with a dilute bleach solution every few trips and let it dry open.
- **#36921 "Shurflo pump recommendation"** (2014): cheap 2 GPM pumps can drop to a trickle; rubber mounts and hose loops cut noise; a strainer on the inlet; variable-speed pumps need less accumulator.

**Walls, beds, mold**
- **#103941 "Mold question"** (2021–22): a wet cushion grew mold on ply in 24–48 hours; vinegar penetrates wood better than bleach; seal after with Zinsser 123 or Kilz.
  - **For this build:** stand the mattresses up to air after damp nights, and slat or vent under them.
- **#68168 "Covering windows on a passenger Sprinter"** (2018): owners left windows in but used quilted Reflectix covers almost permanently, and some wished they had panelled over a few.
  - **For this build:** your passenger Transit's covers (v74) do this without losing the glass.
- **#68252 "Wall panel glue failed in the heat"** (2018–20): spray contact cement let go in summer; Dap Weldwood Landau Top & Trim (sprayed) holds.
- **#64423 "Bed platform and body twist"** (2018): bolt cross members with one bolt per end so the frame can pivot as the body twists; pad metal-to-metal joints against squeaks.
  - **For this build:** your 80/20 frame with slotted wall holes (v65) allows for that.
- **#98639 "Drop-down Murphy bed"** (2021–25): piano hinges with good screw holding; Froli spring systems under the mattress.
- **#122032 "Rear seats won't clip into brackets"** (2023–24): aftermarket eBay seat brackets were drawn too deep a radius and the seat hooks wouldn't lock; buy OEM parts from known sellers.
- **#107465 "Priming window cutouts"** (2022): deburr and round the cut edge so paint doesn't pull away; cold-galvanizing paint or a DTM epoxy on exterior holes.
  - **For this build:** prime the floor vent holes (v75) and any new roof holes this way.
- **#65080 "L-track shelves and water jug"** (2018): L-track studs and cargo fittings secure jugs and bags without new holes.

## Round 47 (2026-12-01, 3:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 273–276. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#48548 "Fuse box suggestion?"** (2016): a common-source blade fuse block with the same fuse style as the van (so spares are interchangeable); a main fuse near the battery protects the feed cable (hein).
  - **For this build:** matches the v96 feed check; Ford uses blade fuses too, so one spare kit covers both.
- **#104772 "DC-DC charger questions"** (2021): a breaker at the DC-DC doubles as a switch to isolate the house system for van servicing (elemental); 4 AWG over a long run (SSTraveler, Kisae 50 A); Mercedes raised the under-seat tap limit to 80 A for 2021 (Sprinter-specific).
  - **For this build:** isolate the house system before Ford service; your CCP2 fuse holder can be pulled for that, or use a switch-rated breaker.
- **#76542 "Through-roof gland for solar wire"** (2019–20): step-drill, prime the edge, grommet, VHB base, sealant, cap (DIYvan puck); freeze a rubber gland to drill it undersize and use wire-pull lube.
  - **For this build:** your CCV top routes the panel cable on the cap; check how CCV brings it through the lid seal.
- **#123458 "MaxxFan buttons stopped working"** (2023–24): old 10A27275K control boards fail from moisture; newer 10C21275K boards are conformal-coated (MaxxFan support 574-547-9235); coat a replacement board yourself.
  - **For this build:** worth knowing for the cap fan, since the top's canvas lets in damp air.
- **#87035 / #108198 "Solar rails, awning and rack"** (2020–23): long panels crowd awning brackets and fans on Sprinter roof rails; Zamp panels aren't perfect rectangles (Sprinter-roof specific).
- **#40781 "Temporary mount for a small panel"** (2015): a magnetic tool bar stuck to the panel's back holds it firmly to a steel roof; 3M Dual Lock is the removable option.

**Heat and fridge**
- **#115602 "Espar at the rear of the van"** (2022–23): owners who put the heater under the passenger seat regret it at service time; a rear cabinet with ducting forward works; line the exhaust hole with metal duct (hein).
  - **For this build:** your outside heater is the most serviceable of all.
- **#125265 "Extra insulation on a compressor fridge"** (2023): rigid foam or Thinsulate round the cabinet cut summer run time a lot (an Isotherm held 30 °F inside on a 100 °F day); keep the vents and fan paths clear (smoove_ride, Philip53).
  - **For this build:** foam the BF65 bay's sides and top, not its vent slots or the ⅞″ gap behind it.
- **#81430 "Expand a chest fridge?"** (2019): don't; seal leaks pull in moist air that condenses and loads the compressor.

**Cabinets, beds, floors**
- **#78310 "Anchoring kitchen cabinets"** (2019): rivnuts in the band just below the windows and T-nuts through the floor; 80/20 rails under the headliner for upper cabinets.
- **#104423 "Bed frame design"** (2021): dimensional lumber is strong enough; a glued ply–foam–ply panel is stiff and light (Graphite Dave).
- **#93064 "Under-bed pull-out table"** (2020): a table that rides on top of a shallow drawer's slides, or a wood-on-wood channel with edge banding; laminate surface.
  - **For this build:** idea for the bench side, if you want a table that pulls out over your son's car seat area.
- **#129403 "Adventure Wagon MOAB mattress"** (2024): a 4″ tri-fold foam mattress (1½″ memory foam top) stacks with removable bed panels; two 33 × 75″ halves keep it modular.
  - **For this build:** a tri-fold or two-part mattress suits your slide + flip bed and stows in less space.
- **#39335 "Waterhog mats"** (2015): washable commercial mats inside and a big one outside the slider catch dirt before it gets in.
- **#44527 "Better wall panel fasteners"** (2016): push-pin clips or black #8 flange-head screws; rivnuts with button heads for panels that come off often.
- **#70227 "Shurflo pump pulsing"** (2018): pulses every few seconds with no leak mean a sticky check valve or debris (fit an inlet strainer); don't just turn down the pressure switch.
  - **For this build:** your pump bay has the strainer (v51); if it cycles, clean the strainer before adjusting.
- **#81721 "Swivel seat horror story"** (2019): long back-orders from one maker; check delivery times before planning around a part.

## Round 48 (2026-12-01, 3:55 PM PT): 18 threads
Source: forum 5 sorted by views, pages 277–280. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#120085 "Warm wires"** (2023): 4/0 cable warm (not hot) at 90–100 A charging is normal; a clamp meter shows the real current and an IR thermometer finds a bad joint by its hot spot (borabora).
  - **For this build:** matches the v79 joint heat check.
- **#97703 "B2B charging"** (2021–22): owners who skipped a DC-DC added one after snow covered the panels; with only one choice, several would pick the DC-DC over solar for winter (Franny, Shawn182, aksotar).
  - **For this build:** your 50 A Orion on CCP2 is the winter workhorse.
- **#124511 "Used lithium batteries?"** (2023): it's usually the BMS that fails, not the cells; pay half a new current battery's price, not half of what was paid; parallel batteries share current poorly near their combined limit.
- **#79438 "Solar system shutdown"** (2019): the "inverter" cutoff switch was wired as the battery cutoff, killing the whole system at night; size fuses to the circuit's real maximum, not far above it.
  - **For this build:** label each switch and test them one by one at night with the panel covered.
- **#97856 "12 V outlet stopped working"** (2021): check whether the fuse box is fed from a controller's "load" output that got switched off; check socket polarity (tip positive) and loose connections.
- **#56319 "Powered fan vs passive vent"** (2017): **NCV3 cargo-light circuits are computer-dimmed** and not a clean 12 V feed (Sprinter-specific; don't tap Transit interior lights either; feed the fan from the house fuse block).
- **#69794 "Rear door LED wiring"** (2018): wire through the factory rubber boot between door and pillar; run conduit with a pull-string before panelling ("wire first, then panel").

**Roof, insulation, water**
- **#101595 "Seeking roof repair advice"** (2021–24): seal old screw holes with sealing pop rivets plus 3M 5200 (hein) or Dicor self-leveling; welding the roof isn't worth it.
- **#33085 "Butyl tape and fan plastic"** (2014): many layers of butyl to fill roof ribs let a fan's plastic flange warp; level the ribs with ⅛″ aluminum flat stock and use one layer.
  - **For this build:** your fan sits in the CCV cap's flat fiberglass, so no ribs to fill; one layer of butyl plus Dicor.
- **#145772 "R-66 vacuum insulation panels"** (2026): very high R per inch but can't be cut, fragile, and lose vacuum over a decade or two; the metal frame is the real heat leak anyway (blutow).
- **#140897 "Gray water drain route"** (2025): flexible pipe between hard points so body flex doesn't crack PVC; long traps can empty while driving.

**Beds, seats, layout**
- **#60258 "Platform bed"** (2017): air mattresses lose pressure overnight in the cold and insulate poorly; 4″ is the minimum foam, 7″ luxury; HD foam with a memory-foam top.
  - **For this build:** foam rather than air for both beds, especially your son's.
- **#34176 "Cushion cover material"** (2014): canvas breathes and is nicer to sleep on; vinyl wipes clean but sticks in summer (use an open-mesh bottom).
- **#95773 "How far into the side door step?"** (2021): owners leave 23–27″ of slider opening clear, and enough clearance that the closing door's trim doesn't rub a cabinet edge.
  - **For this build:** check the fixed section's end panel clears the slider's inner trim when it closes.
- **#145538 "Under the passenger seat"** (2026): a builder kept the heater off the Sprinter's passenger side because the fuel line would run beside the vehicle exhaust (Sprinter-specific routing), and for service access.
- **#133047 "Do you use your awning?"** (2024): split; side walls and guy ropes make it usable in wind; others skip one entirely.
- **#102014 "Back-of-seat storage"** (2021): seat-back organizers; check they don't stop the seats swivelling.

## Round 49 (2026-12-01, 4:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 281–284. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#126265 "Class T fuses"** (2023–25): use a Class T (or MRBF for a single small battery) as the main battery fuse, because ANL fuses have a low interrupt rating and can arc-flash on a dead short; holder rating depends on its bus bars (Midwestdrifter).
  - **For this build:** your 250 A Class T at the battery is right; ANL/MIDI are fine for branches like the DC-DC.
- **#94947 "DC-DC questions"** (2021): never feed a DC-DC from trailer 7-pin wiring; Victron's cable table for a 30 A unit runs 10 AWG at 0.5 m to 6 AWG at 5–10 m, with a fuse at each battery.
- **#112180 "DC-DC charger"** (2022): an RV shop said a DC-DC was redundant; commercial RVs often use an undersized relay that limits current by accident; on NCV3/VS30, grounding to the frame can bypass the master disconnect (Sprinter-specific).
- **#113444 "Induction cooktop power levels"** (2022–23): cheap induction plates cycle full power on and off below a middle setting (a Duxtop pulled about 95 A at the battery at level 5); a 2,000 W inverter ran an 1,800 W plate for 5 years.
  - **For this build:** if you ever cook on induction off the 2,000 W inverter, it'll draw up to about 180 A; the Roam propane stove avoids that.
- **#43829 "Hardwire 120 V from an inverter"** (2015): plug a short cord from the inverter's GFCI outlet into a wired box rather than opening the inverter.
- **#95188 "Tricky electrical readings"** (2021–22): cheap digital panel meters can show 20 V on a converter's switching ripple while a multimeter shows 12.8 V; trust a proper meter.
- **#84559 "Isotherm fridge runs nonstop"** (2020): its Smart Energy Control reads above-13 V as "charging" and runs flat out, which is fooled by lithium and DC-DC voltages (marky).
  - **For this build:** the BF65 doesn't have this, but turn off any "eco/turbo when charging" modes if a future fridge has them.

**Structure and mounting**
- **#123627 "Securing 80/20 to roof ribs"** (2023–25): **Graphite Dave (Transit build):** PlusNuts in the side of the rib, an aluminum angle bolted to them, and ½″ ply between the angle and the 80/20 as the thermal break; others use foam tape on aluminum angles.
  - **For this build:** a Transit-proven way to tie the frame's top to the ribs if you ever add uppers.
- **#63903 "Conduit through roof ribs"** (2018): don't cut big holes in roof ribs, which get their strength from shape; run conduit in the wall–roof corner or use surface wire channel.
- **#50720 "How the factory floor is secured"** (2016–19): Sprinter floors are held by the D-ring bolts and velcro; longer bolts in those holes anchor furniture.
- **#56438 "Garage sliding drawers"** (2017): bolt slide rails to rivnuts in the floor, not wood screws, because a loaded slide-out levers hard when extended; weigh the van at a truck scale partway through the build.
- **#146508 "Bunk bed for a snorer"** (2026): a fold-down bunk on Superstrut with rivnuts and Dyneema straps (6,300 lb each) did 4,000 km; posters urged a sleep study first.
- **#96637 "80/20 roof rails"** (2021): 15-series on the factory roof mount points with carriage bolts and sealed rubber washers (Sprinter roof points).
- **#115060 "Awning on a fiberglass roof"** (2022–23): fiberglass high tops carry awnings fine; tarp-and-pole alternatives.
  - **For this build:** ask CCV before hanging anything off the pop-top cap.

**Water and fans**
- **#123759 "Fresh tank drain?"** (2023): a small siphon drain off the pump inlet empties a tank without a big floor hole.
- **#124103 "Tank fitting in a tight spot"** (2023): a male-thread 90° elbow straight out of the tank port avoids pinching the pump hose.
- **#61589 "Roof fan installed backwards"** (2017): works, but the lid once popped open in gusty wind and stripped the lift gear; never drive with it open.
  - **For this build:** close the cap fan before driving.

## Round 50 (2026-12-01, 5:35 PM PT): 18 threads
Source: forum 5 sorted by views, pages 285–288. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#82832 "Sizing down 1 AWG into a Sterling B2B"** (2020): running heavier cable for the long stretch and stepping down at the end is fine; join with crimped lugs on a stud (Blue Sea), not set-screw ANL blocks that loosen; use bootlace ferrules in screw terminals that lack a clamp plate (where they fit).
  - **For this build:** matches the v73/v82 DC-DC cable notes.
- **#111958 "Cable size for a house battery"** (2022): on a 30 ft run, plan on roughly a third of the alternator's rating for charging and use a DC-DC rather than a bare cable.
- **#116336 "Inverter cable length"** (2023): mount the inverter near the battery and run a 120 V extension instead of long DC cables; motor start-up can pull 5× running current.
  - **For this build:** your inverter sits beside the battery already.
- **#71987 "Wiring review, switches, fuses"** (2018): size fuses to the wire; a breaker between the controller and battery doubles as a switch; Victron says a fuse between panel and controller isn't needed for a single string.
- **#98858 "3-way switch with a dimmer"** (2021–22): plain 3-way switches can kill lights from two places, but dimming from both needs a 3-way-rated dimmer or a wireless system; relays on long switch runs.
- **#46947 "Fan wiring and switch"** (2016): a MaxxFan needs no wall switch (its buttons and remote do it), but the feed needs a fuse; a switch or pulling the fuse lets you work on it safely.
- **#35137 "Where did you install your inverter?"** (2014): a cheap inverter's fan cycling all night by the bed is maddening; an inverter running a 120 V fridge wastes power; a 12 V fridge lets the inverter stay off.
  - **For this build:** your BF65 runs on 12 V, so the inverter can stay off at night.
- **#68814 "Roof AC draw on lithium"** (2018): a roof AC drew 80–100 A at 12 V through an inverter in heat and humidity; about 1 kW continuous to cool a van.
- **#132616 "Pre-made conversion wiring?"** (2024): no off-the-shelf harness; plan the system as DC-DC + distribution (Lynx) + 12 V fuse panel + battery; add more USB stations than you think.

**Water, roof, freezing**
- **#109553 "Securing an extra water container"** (2022): a 6 gal jug is about 50 lb and needs restraint rated for 10–20 g in a crash (500–1,000 lb), so a slot or cradle, not bungees; keep heavy things low; propane inside only in a sealed, vented locker (NFPA 1192).
  - **For this build:** your jug sits low in its own section; add a strap across its top rated well above 50 lb.
- **#70126 "Water jug and sink for a cabinet"** (2018): two-jug systems (fresh and gray) with a Whale Gusher foot pump keep hands free; Scepter jugs.
- **#143958 "Heating water compartments against freezing"** (2025): a thermostat outlet with two small PTC heaters (or appliance bulbs) kept enclosed tank and plumbing compartments above freezing; a small fan evens out the heat.
- **#126163 "Roof sealants"** (2023–25): reseal every roof penetration first; Flex Seal paint-on and Dicor were both used.
- **#140829 "Minor roof damage"** (2025): a garage clip dented the roof around a fan; a body shop jacked it back from inside, but water still pooled by the fan, which invites leaks.
  - **For this build:** watch your height in garages with the CCV top on; it adds several inches.
- **#84576 "Auxiliary LPG tank"** (2020–22): don't improvise extra propane connections; built-in systems are safest.
- **#62016 "Propane furnace soot"** (2017): the "soot" was baked bugs; fit insect screens on vents.

**Cabinets**
- **#34502 "Solenoid drawer latches"** (2014): don't add electrics; Southco M1 slam latches close a drawer left open when the van turns (hein, Graphite Dave).
  - **For this build:** matches v66.
- **#59776 "Seat bolt receptacles on all models?"** (2017): factory cargo frames don't have seat nuts; crew and passenger vans do (Sprinter-specific).
  - **For this build:** your passenger Transit has the factory seat-mount points your floor anchors use.

## Round 51 (2026-12-01, 6:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 289–292. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#84598 "Sterling B2B blowing its breaker"** (2020): a cheap 40 A resettable breaker in the hot engine bay tripped under a 30 A charger, because fuses and breakers derate with heat (capacity can halve at 175–200 °F); check real current with a clamp meter.
  - **For this build:** your CCP2 fuse sits on the seat pedestal, not under the hood, which helps; still size it per v85/v90.
- **#90027 "Wiring a DC-DC with solar"** (2020): a DC-DC and solar controller can both charge the house battery at once; wire the DC-DC close to the starter battery (or its connection point), not at the alternator, since the battery buffers spikes.
  - **For this build:** CCP2 is that connection point.
- **#75565 "Calculating load for wire size"** (2019): size wire for the load, then the fuse at 125%, then go a size up for voltage drop; every crimp, switch and breaker adds resistance; use higher-temperature insulation in hot spots like under a dark roof.
- **#50097 "Why wire-size charts disagree"** (2016): charts differ on acceptable voltage drop; calculate it yourself (mΩ/ft × length × amps); at RV loads, sizing is about efficiency more than heat.
- **#107594 "Battery internal vs monitor temperature"** (2022): a monitor's terminal-mounted sensor read 6–8 °F above the battery's internal one; don't "calibrate" them to match; stack the BMS lug under the cable, not on top (firebat45).
- **#131954 "Lithium compatibility"** (2024): a shop claimed a fuse block was "incompatible" with lithium, which posters called nonsense (a fuse block doesn't care about chemistry); check for CCA "car audio" wire and loose shunt connections instead.
- **#121952 "Planning house power"** (2023): don't run a 120 V dorm fridge off an inverter 24/7 (idle draw near 1 A); a 12 V fridge saves the most.
- **#93645 "Beginner doing my own electrical"** (2020–21): start with cable sizing and voltage drop; plan how you'll put power back in, not just what you'll use.
- **#58769 "12 V outlet on top of the dash"** (2017): USB ports drilled into the dash cubby (two plastic layers) with wires behind the stereo (Sprinter dash).
  - **For this build:** the Transit's dash has its own USB and upfitter points; check before drilling.

**Heat, insulation, flooring**
- **#94622 "Portable diesel heater"** (2021): all-in-one boxed heaters still need their exhaust and intake outside; never pipe a heater's air in through the cabin filter box.
  - **For this build:** matches your outside Hcalory, ducted in.
- **#59002 "Heated roof"** (2017): melting snow off panels with engine coolant or heater pads; posters doubted it was worth it.
- **#35906 "Door insulation"** (2014): water normally runs down inside door skins; keep the factory moisture barrier over the inner skin and don't block the drains.
  - **For this build:** applies to Transit doors too; Thinsulate only, and leave the drains clear.
- **#47170 "Flooring expansion"** (2016): vinyl and composite are stable; a few mm over 3–4 ft is fine.
- **#40918 "DIY new floor"** (2015–21): don't rely on adhesive, because the floor moves as the van twists; through-bolt with large washers or plates under heavy items; T-nuts from below.

**Cabinets, beds, windows**
- **#35105 "Stove to overhead cabinet distance"** (2014): 24–30″ over burners is common; check the stove's label; moisture from propane combustion matters as much as heat.
  - **For this build:** the Roam stove's lid sits open under the pop-top opening; keep the canvas well clear of the burners.
- **#123962 "North-south raised bed"** (2023): Unistrut frame with poplar slats and breathable landscape fabric under a latex mattress for airflow; IKEA Skorva rails on L-track.
  - **For this build:** matches v100 (air under the mattresses).
- **#115583 "Arctic Tern window blind rattle"** (2022–23): roller bearings with play rattle while driving; Thinsulate strips and shims quiet them.

## Round 52 (2026-12-01, 7:10 PM PT): 18 threads
Source: forum 5 sorted by views, pages 293–296. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#126670 "House battery power loss"** (2023): a sudden total power cut at "100%" was a shunt that had lost track of charge (or was wired so not every negative went through it); every load's negative must go through the shunt, and the monitor needs a real full charge to resync (marklg, autostaretx, SprintMoto).
  - **For this build:** after install, charge the Renogy fully (solar plus a long drive) before trusting the monitor's percentage, and check nothing but the shunt touches the battery's negative post.
- **#77266 "Inverter plus shore power"** (2019): never let shore power back-feed an inverter without a built-in transfer switch; switch both hot and neutral; use stranded wire, not Romex; don't stack many lugs on one battery post, use bus bars.
- **#106453 "12 V GFCI"** (2022): doesn't exist and isn't needed; 12 V can't push dangerous current through skin, so fuses protect the wiring; the real hazard is a short through a metal ring or tool.
- **#139037 "Control a 120 V circuit with a 12 V switch"** (2025): a relay does it (coil 85/86, contacts 30/87); only use UL/ETL-listed relays on 120 V.
- **#95952 "Inverter AC out 2"** (2021): heavy 120 V loads (water heater, induction) on their own breakers; you can't run both off a 2,000 W inverter.
- **#128782 "DC-DC vs auxiliary alternator"** (2024): a stock alternator charges hard for a few minutes then drops to about 13.8 V, which is why a DC-DC helps lithium; aux alternators have their own regulators (Sprinter-specific numbers).
- **#119549 "B2B charge rate and battery size"** (2023): AGMs actually prefer higher charge rates; LFP batteries are far less fire-prone than the NMC packs in EVs.
- **#85157 "Temperature-controlled fan for the electrical box"** (2020): an Inkbird 12 V dual-stage thermostat (10 A relay) runs the fan; give an exhaust fan a make-up air inlet, ideally filtered.
  - **For this build:** matches the v85 bay fan; add a filter on the low slots if the bay gets dusty.

**Structure and 80/20**
- **#80718 "Rubber end caps for 80/20"** (2019): no vibration issues on two 80/20 vans bolted to the floor, but serrated flange nuts loosened; use nylon-insert (elastic stop) nuts (Graphite Dave); seal panels in slots so they don't rattle.
  - **For this build:** nylock nuts on every floor-anchor and bracket bolt.
- **#121696 "Bolts for Bosch Rexroth profile"** (2023–24): carriage bolts slid in from the end of 15-series are simple and captive; drill corner-bracket holes 1″ from the angle so nuts don't clash.
- **#98702 "Extending bed"** (2021): full-extension slides plus fold-down front legs, because people sit on the edge and exceed slide ratings (GeorgeRa).
  - **For this build:** your slide + flip counter rests on the aisle rail when made up; don't sit on it while it's still sliding.
- **#31581 "Space above the slider"** (2014): shallow shelves with fiddles or elastic-net pockets for keys, headlamps and bug spray; a grab handle.

**Water, roof, heat**
- **#139412 "12 V potable pump"** (2025): rubber-impeller and pond pumps aren't drinking-water rated; Graphite Dave (Transit) uses a quiet non-pressurised centrifugal pump below the tank.
  - **For this build:** your Shurflo diaphragm pump is potable-rated.
- **#122621 "Water filter"** (2023–26): 2–3 stage input filters before the tank, or a separate filtered drinking jug.
- **#52517 "Dual heaters for redundancy"** (2016): design the water system to fail gracefully (easy to drain, freeze-tolerant lines) since batteries, fuses and fuel fail too; a 40 °F line/tank heater on a thermostat.
- **#83449 "Roof vent leaking"** (2020): wood spacers on the roof rot and move; build up roof ribs with butyl or an adapter; Eternabond tape for repairs.
- **#76147 "Roof cable entry plate"** (2019): a VHB-bonded NEMA 4X box with glands and a grommet on the roof hole lets you add cables later.
- **#37828 "Solar over a working fan"** (2015): tilt the panel or use a louvered cover.

## Round 53 (2026-12-01, 8:00 PM PT): 18 threads
Source: forum 5 sorted by views, pages 297–300. Vehicle-specific Sprinter details are marked.

**Safety**
- **#125016 "CO/propane reminder"** (2023): a mother and two sons died of CO in a camper; posters: cook with the roof fan exhausting and a window open, never run an unvented propane heater or water heater inside, and replace old alarms. **Tim Hodgson:** a CO alarm's test button only tests the battery and buzzer, not the sensor, so replace alarms by their end-of-life date.
  - **For this build:** your v77 alarms note says to replace by end-of-life; with your son sleeping upstairs, treat that date as firm.

**Electrical**
- **#124414 "Lights flicker when the pump runs"** (2023): the fix was a PWM dimmer from the same maker as the LED lights; some LEDs flicker with small voltage dips (also when a diesel heater's glow pin starts); a clamp meter checks pump current.
  - **For this build:** buy the dimmers and strips from one maker (v70).
- **#139782 "Electric cooking on a 1,000 W inverter"** (2025): a "600 W" microwave draws about 1,050 W, which is 105 A at 12 V and trips a 100 A BMS; size the inverter at 1,200 W or more and work out an energy budget.
  - **For this build:** your 2,000 W inverter and 220 A BMS cover a small kettle; induction at full power is the limit.
- **#86636 "Inverter/charger vs separate units"** (2020–21): an all-in-one with a transfer switch (MultiPlus) is simplest for shore power; heavy, short cables between charger and battery so it reads voltage correctly; keep LiFePO4 between 20 and 80% when parked on shore power.
- **#50143 "Lithium system questions"** (2016): a battery monitor (BMV) matters more than a display hub; a single clear display helps others who use the van.
  - **For this build:** worth it for your wife, who'll be checking the battery when you're not there.
- **#109324 "Patch a hole in the roof"** (2022): aluminum plate on urethane sealant, or aluminum tape under Eternabond.

**Heat and windows**
- **#80209 "Planar 2D at 10,000 ft"** (2019–20): Planar (Autoterm) heaters compensate for altitude automatically; buy the North American/EU version.
- **#98101 "Espar high-altitude module location"** (2021): the altitude sensor just needs to be in a dry spot open to air (inside the van is fine).
  - **For this build:** your Hcalory's altitude mode is set on its controller; check it works at your usual camping heights.
- **#78110 "Insulated window inserts in the Arctic"** (2019): Thinsulate-plus-Reflectix covers beat Reflectix alone in both seasons; the seal to the frame matters more than the material; a passenger van's glass is the big loss.
  - **For this build:** matches v74; make the cover edges seal well.
- **#57308 "Floor-mounted fan concept"** (2017): bathroom-type blowers move air through ducts where axial fans can't; listen to them in a store to pick a quiet one.
- **#61455 "EZ-Breeze fan"** (2017): low-profile vents (LeMans) let solar go over the top.

**Roof**
- **#62137 "Plasma cutting fan holes"** (2017–18): it works but needs bare metal for the arc, and the slag set the cardboard catch sheet on fire; a jigsaw or nibbler is simpler.
- **#101283 "PlusNuts for roof rails"** (2021): PlusNuts are fine for light loads like solar but through-bolt a full rack; their shoulder lifts a rail about 1/16″, so shim or bed it in butyl (Sprinter roof rails).
- **#112157 "SCA pop top"** (2022): a European pop top with a 47 × 78″ bed; it had no roof vent, which owners found too hot at 105 °F.
  - **For this build:** your CCV top has the fan; keep it.

**Cabinets and beds**
- **#137516 "What wood for cabinets?"** (2025): Baltic birch or Europly (no edge banding needed), marine ply with waterproof glue lines, Okume where weight matters.
- **#133189 "Countertop options"** (2024): thinner tops with thickened edges save weight; a balancing sheet under any laminate; seal every edge.
  - **For this build:** seal the butcher block's underside and end grain too, not just the top.
- **#112346 "Shower walls in 80/20 slots"** (2022): twin-wall polycarbonate needs a backing or caulk pulls away in vibration; FRP is proven.
- **#103097 "Bolt-in platform bed"** (2021): Van Compass Flip & Load, RB Components panel beds.

## Round 54 (2026-12-01, 8:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 301–304. Vehicle-specific Sprinter details are marked.

**Heat**
- **#105489 "Espar smells like an old diesel"** (2021): intake and exhaust too close together under the van let the heater breathe its own exhaust; route the exhaust past the pinch weld, drill a 1/16″ drain at low spots in the exhaust, check for icing (hdaniels, Midwestdrifter).
  - **For this build:** your Hcalory sits outside, so point its exhaust away from its own intake and from the duct port.
- **#43692 "Espar fan noise outside"** (2015): an intake silencer quiets the heater outside the van as much as the exhaust muffler.
  - **For this build:** matches the v94 noise note (keep a silencer or filter on the intake).
- **#105158 "Diesel heater on the aux fuel tap"** (2021–23): a tee that wasn't airtight stopped fuel delivery (Sprinter aux heater line). Not relevant to your self-contained Hcalory tank.

**Electrical**
- **#108887 "Orion-Tr real output"** (2022–23): 30 A Orions run above rating at first, then heat up and throttle below 30 A; they don't talk to the Cerbo; small fans on the heat sinks help (blutow).
  - **For this build:** the Orion XS runs cooler, but leave airflow around it (v85).
- **#67355 "BMS vs battery monitor"** (2018): the BMS protects cells; the monitor counts amp-hours; you want both.
  - **For this build:** the Renogy's built-in BMS plus a shunt monitor (v91 note).
- **#53535 "Van life without an inverter"** (2017): many run all-12 V with a small 300 W plug-in inverter for occasional charging.
- **#91014 "AC/DC fridge wiring"** (2020): keep it simple on DC only; some Dometic CFX3s mustn't have AC and DC connected at once.
- **#62201 "Long-term battery storage"** (2018): float at 13.4–13.6 V for lead acid, or top up every 60–90 days; cold slows self-discharge.
- **#101615 "Connectors for awkward spaces"** (2021): heat-shrink solder-seal butt connectors where a crimp tool won't fit; lever or spring connectors for LED runs.
- **#96339 "675 W of free solar"** (2021–22): "you can never have too much solar on a van": it shades the roof, quiets rain and helps in winter (Midwestdrifter).
- **#142256 "Factory swivel damaged seat wiring"** (2025–26): power-seat wiring snagged on an added OEM swivel; rerun it straight up and forward with slack, in split loom, and swivel the same way each time.
  - **For this build:** if you ever add swivels, check the harness through the full travel with a flashlight.

**Windows, fans, comfort**
- **#103737 "Blackout curtain or window covers, or both?"** (2021): both: insulated covers for nights, a curtain behind the seats for quick privacy (changing, naps); XPLR polar covers held to about −15 °F.
  - **For this build:** matches v74/v78 (covers plus the split cab curtain).
- **#75724 "Roof vent shades"** (2019): a 1″ closed-cell foam plug, slightly oversize, blocks light and insulates (Graphite Dave); MaxxShade and magnetic covers for the MaxxFan.
  - **For this build:** a foam plug for the cap fan for cold nights, with the fan off.
- **#111004 "Computer fans for fridge and air circulation"** (2022): 12 V PC fans on $5 temperature controllers; turn the fridge's own condenser fan to pull from the front; don't test a 12 V fan on a 9 V battery wired backward (it smoked).
- **#55881 "Insulation for noise"** (2017): Thinsulate is sold as acoustic insulation and quieted a 170 a lot; butyl deadener at about 25% coverage stops panel drumming.
- **#70955 "Duck cloth for a couch or bed"** (2018): canvas duck is tough and washable; marine vinyl glued with HH-66.
- **#84932 "Overhead cabinet lift hardware"** (2020): Blum Aventos HK-XS lifts with soft-close hinges beat springs, which slam a door shut if bumped.
- **#90197 "Dometic fridge slide mounting"** (2020): bolt through the floor and sheet metal, or put flush L-track down so it can move later; the slide isn't truly full-extension.

## Round 55 (2026-12-01, 9:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 305–308. Vehicle-specific Sprinter details are marked.

**Safety and heat**
- **#120500 "Small on-demand propane water heater"** (2023): unvented instant heaters are meant to run outside; inside they eat oxygen and make CO (borabora); a Joolca HotTap mounted in a rear-door box with the tank outside avoids it.
  - **For this build:** if you ever add hot water, keep any propane heater outside the van, like your Roam stove at camp.
- **#120182 "Chinese diesel heater install"** (2023): a stainless sleeve through the floor keeps the hot exhaust clear of plywood; the kit's mounting plate seals the hole (Sprinter-specific aux-battery wiring).
- **#109184 "Insulation: will it help?"** (2022): insulation slows heat both ways; in sun, a dark uninsulated van's loft bed got unbearable at 60 °F outside; ventilation is what cools, insulation only delays the peak.
  - **For this build:** the upper bed in your pop top gets the sun-warmed canvas; open the zip windows and run the cap fan on warm days.
- **#141879 "Wind-driven roof vent"** (2025): turbine vents move little air and aren't reversible or predictable; a powered fan plus a window by the bed works better.
- **#136539 "MaxxFan Dome Plus"** (2024–26): rated 200 CFM (50–100 real with a screen) vs about 800 CFM for a 14″ MaxxFan.
  - **For this build:** keep the full-size cap fan.
- **#57406 "MaxxFan 7500K air-in doesn't work"** (2017): reversing a fan that's still spinning can damage its switching circuit; stop it first; MaxxAir support replaced a remote.

**Electrical**
- **#138866 "Turning off the DC-DC"** (2025): smart Orions detect engine running by voltage, but an ignition-controlled relay or the engine-run enable is more certain; a "House2Start"-type trickle keeps the starter battery topped from the house battery.
  - **For this build:** your Orion XS is enabled by the Engine Run signal (v73), which is the certain way.
- **#138556 "Blue Sea ACR with LiFePO4"** (2025): a voltage-sensing ACR can stay latched with lithium's high resting voltage; use a DC-DC or Victron Li-ct (Sprinter D+ wiring).
- **#100627 "Wire selection"** (2021): 12 AWG THHN works for small loads, but finer-stranded marine wire is more flexible and corrosion-resistant; aim for 1–2% drop.
- **#117175 "Switch between two power sources"** (2023): an SPDT (center-off) battery selector works when both share a ground.

**Cabinets, panels, hardware**
- **#108563 "Accuride 3832 slides"** (2022–23): heavy-duty and push-to-open slides still let drawers open on bumpy roads; use latches (Blum Tip-On opened on city streets).
  - **For this build:** your Southco latches (v66) are the fix.
- **#136391 "Rust Bullet/POR-15 with rivnuts"** (2024): paint or epoxy-prime the hole and set the rivnut wet; grade 8.8 bolts strip before a Sherex rivnut; ⅛″ rubber between panels and steel.
- **#78581 "Pointed stud for marking holes"** (2019): pointed set screws or a ground all-thread stud in each rivnut mark the panel; or tap cardboard over the PlusNuts.
- **#57855 "Interior panel fasteners"** (2017–23): Christmas-tree clips by the hundred; clipsandfasteners.com.
- **#132130 "Bolt sources"** (2024): McMaster-Carr for quality and dimensioned drawings; Bolt Depot.
- **#129659 "L-track spacing for seats"** (2024): no standard; SmartFloor rails are 173 mm apart; commercial bases adjust in width.
- **#39087 "Mounting bed rails level"** (2015): nothing in a van is square; hang a reference board from a roof rib and measure down from it.
  - **For this build:** for the wall-side top rails, measure from a common reference, not the curved floor.
- **#109621 "Fridge placement"** (2022): a chest fridge at the end of the counter by the slider loads from outside; "truck fridges" are the same Indel unit as an Isotherm Cruise for less.

## Round 56 (2026-12-01, 10:15 PM PT): 18 threads
Source: forum 5 sorted by views, pages 309–312. Vehicle-specific Sprinter details are marked.

**Pop tops**
- **#136072 "Pop Rak pop top impressions"** (2024–25): a cheaper SCA-style top ($11–16k installed) compared with Sportsmobile, Field Van, SCA and Colorado Camper Van; a year later the poster warned the company appeared to have gone out of business, with deposits lost.
  - **For this build:** another reason your CCV top is a good choice; keep CCV's warranty papers and parts contacts handy.

**Electrical**
- **#88916 "Battery monitor always says 100%"** (2020): a shunt installed backwards (the heavy cables, not just the sense wires) reads discharge as charge; also check the monitor's "full" voltage setting, which resyncs it.
  - **For this build:** after install, check the monitor shows a negative current when the fridge runs.
- **#112777 "Fridge with AC/DC transfer"** (2022): with a charger on shore power, a DC-only fridge just runs off the charger, with no battery wear.
  - **For this build:** your BF65 on DC is fine.
- **#70803 "Running a wire through the roof"** (2018): cable glands and deck seals (Scanstrut) pass connectors that don't fit standard solar entries; use round SOOW cord through a gland, not flat cable.
- **#121610 "Ditching propane for all-electric"** (2023): a 400 Ah battery holds about 5 kWh; a gallon of propane holds 27 kWh; for cooking and heat, fuel still wins; solar fails under trees (marklg, lady3jane).
  - **For this build:** your Roam propane stove plus diesel heat plus lithium for 12 V is the mix these owners recommend.

**Structure, beds, cabinets**
- **#87424 "Happijac bed lift and frame flex"** (2020–22): let one end of a lift frame float in a guide so body flex doesn't bind it; a full bed is 53 × 74″ in a Sprinter (Sprinter width).
- **#126425 "Reinforcing 80/20 beds"** (2023): extra 80/20 cross members beat steel straps; ATV ramps across wall rails make a light, strong bed base.
- **#43717 "Overhead cabinet reinforcement"** (2015): oak blocking or 2×4s bolted between roof cross braces, L-track on rivnuts, or PlusNuts into the roof and side rails.
- **#94460 "Garage wall coverings"** (2021–23): ABS panels on the factory push-pin holes, or Lonseal/PVC flooring glued up the wall, take hits from gear.
- **#48226 "Fastening wall panels"** (2016): pressure-sensitive adhesives fail in van heat; use contact cement (3M 90) and mechanical fasteners; flanged L-track holds panels and is adjustable.

**Windows, noise, water**
- **#148090 "Sliding-door window style"** (2026): awning (bottom-opening) windows can stay open in rain; some sliders leaked within two years; Arctic Tern's screw-tightened gasket can be re-squeezed; water-test new windows within days of fitting.
  - **For this build:** your passenger Transit has fixed factory glass; this only matters if you swap one for a venting window.
- **#50705 "Popping road noise"** (2016): check for loose items and drop rear tire pressure from 70 to a sensible load pressure; Thinsulate and rubber shelf liners quiet things.
  - **For this build:** run the tire pressures on your Transit's door sticker for your loaded weight, not the max on the sidewall.
- **#75623 "Sanitizing the water tank"** (2019): bleach solution through a raised jug or hose; Thetford sanitizer kits once a year.
- **#81695 "Chinese diesel water heater"** (2019): aluminum heat exchangers corrode if fresh water goes straight through; use a coolant loop.
- **#111832 "Removable slider bug screen"** (2022): turn-button fasteners and snaps on the pillar instead of permanent clips let the screen come down.
  - **For this build:** matches your v81 screen; snaps make it removable.
- **#37028 "Non-conventional insulation"** (2014): a closed-cell camp pad cut to fit the roof-vent opening stops frozen condensation dripping in the morning (hein).
- **#59393 "Solar panel overhanging the front"** (2017): an overhanging panel catches air and can chatter and crack; add a fairing or use one longer panel.
- **#50955 "Trimming a new floor at the doors"** (2016): reuse the passenger van's step trim pieces, raised to the new floor height.

## Round 57 (2026-12-01, 11:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 313–316. Vehicle-specific Sprinter details are marked.

**Heat and cold**
- **#137997 "Coldest camping with a diesel heater"** (2025): owners camped at −6 to 0 °F with 2 kW heaters; if the heater was flat out at +7 °F, expect the inside about 14 °F colder at −7 °F (Midwestdrifter); dose antigel when you fill in the cold; plan what you'd do if the heater failed (could you drive out, run something else?).
  - **For this build:** your 8 kW Hcalory has plenty of margin; carry diesel antigel and keep the van's tank and the heater's tank above a quarter in deep cold.
- **#107498 "Let the heater cycle or run constantly?"** (2022): cycling isn't ideal but running twice as many hours is worse; most sooting comes from install problems (air starvation) and a sooted glow-pin screen (Midwestdrifter).
- **#103073 "Upgrading a 2 kW Chinese heater to 5 kW"** (2021): a 2 kW couldn't keep up with a slider opened often for a dog and kids.
- **#100034 "MaxxFan in Texas heat"** (2021–23): with every door open the fan pulls from all of them and you feel nothing; open one small window far from the fan to make a "wind tunnel" (Matt Foley, marklg).
  - **For this build:** for the pop-top bed, crack a zip window at the far end from the fan, not every window (v109).

**Electrical**
- **#105388 "One house battery dead"** (2021): one of two parallel AGMs read 11.8 V at rest after full charge (defective); unequal cable resistance between parallel batteries strains one more (keep cables equal length).
- **#109366 "Switches and breakers for chargers"** (2022): DC breakers above 12 V need magnetic-hydraulic types (Carling, CBI); fuses and breakers protect wires, not electronics; an IR thermometer checks connections at full current.
- **#123704 "Where's your DC fuse box?"** (2023): keep fuse blocks reachable when the garage is full; owners regretted burying them; several small blocks near the loads, fed by one larger cable each, shorten wiring.
  - **For this build:** the cubby fuse block faces the rear doors; keep that face clear of stored gear.
- **#125416 "Solar for the starter battery"** (2023): find the parasitic draw first with a clamp meter; a small MPPT and 25 W panel keep a VS30 starter battery topped up (Sprinter-specific drain levels).
  - **For this build:** CCP2 times out, but a Transit parked for weeks still drains its batteries; a small trickle panel or a DC-DC with reverse charging helps.
- **#113259 "Goal Zero and 200 W portable solar"** (2022): 200 W with shade and clouds didn't keep up with a 30 W average fridge; panels underdeliver and fridges overdraw in heat (HarryN).
  - **For this build:** your 200 W on the cap matches that warning; driving (the Orion) does the heavy lifting (v73, v94).
- **#55029 "12 V LiFePO4 system testing"** (2017): measure voltage drop across each cable and joint under a known current to find bad connections.
- **#139610 "Wireless and roof antennas"** (2025–26): Peplink Antenna Max puts the router on the roof with one Ethernet (PoE) cable down; don't run 12 V to the roof for it.

**Cabinets, windows, insulation**
- **#74324 "Electric blinds"** (2019): accordion blinds (RB Components) with blackout and screen sections fold small; motorized roller blinds in the panel recess are possible but fiddly.
- **#65310 "Passenger-van bed ideas"** (2018): 80/20 rails riv-nutted to the wall, legs at each end, motorcycle-ramp panels as the deck; 5/16″ grade 8 rivnuts.
- **#41270 "Temporary wood bed frame"** (2015): rails through-bolted to the walls carry a bed without floor posts.
- **#91443 "Gluing fabric to wall panels"** (2020): Landau adhesive smells for a long time; 3M 90 held as well for 2 years; spray thin and let it tack up.
- **#72313 "Open-cell spray foam"** (2019): open-cell foam holds water against the metal and promotes rust; closed-cell or Thinsulate instead.
- **#124326 "MaxxFan with no gasket"** (2023): it doesn't come with one; butyl tape or Sikaflex 221 plus Dicor over the flange.
- **#105063 "Contactless water level sensor"** (2021–22): capacitive sensors stuck to a tank's outside (SeeLevel) read levels without holes.

## Round 58 (2026-12-01, 11:55 PM PT): 18 threads
Source: forum 5 sorted by views, pages 317–320. Vehicle-specific Sprinter details are marked.

**Pop top**
- **#89873 "Pop Top DIY Install – Colorado Campervan"** (2020): a Sprinter 170 owner with a family of four asked about installing a CCV top himself because of the wait; a reply linked a long "Colorado Camper Van Review – Buyer Beware" post on Expedition Portal (by Offroadhamster) about problems that another poster put down to a rushed install.
  - **For this build:** worth a careful look over your CCV install: the seal all round the cap, the roof flange cut edges (primed?), the lift struts and their mounts, and the wiring. Water-test it with a hose before your first trip in rain.

**Electrical**
- **#98316 "B2B wiring, 80 A limit?"** (2021–23): Mercedes's body builder guide allows 80 A of auxiliary load on the 240 A alternator; getting to the under-seat studs means removing the EK1 relay tray (Sprinter-specific).
  - **For this build:** Ford's BEMM is your equivalent; CCP2 is rated 175 A, and your 50 A Orion draws about 60 A, well inside it.
- **#79579 "Charging LiFePO4 straight from the alternator"** (2019): owners saw 80–85 A into lithium from a stock alternator through a Cyrix-Li; Battle Born's isolation manager cycles 15 min on, 20 off to protect the alternator; smart alternators behave unpredictably (avanti).
  - **For this build:** the Orion limits the current, so the Transit's alternator is protected.
- **#43397 "Dual batteries and an inverter"** (2015): a factory aux battery (here a Sprinter's) is far too small for an inverter running cooking loads; 1,500 W is about 140 A.
  - **For this build:** your Transit's second battery is a starting reserve, not a house battery; keep the inverter on the Renogy.
- **#91364 "Dead Sprinter battery in storage"** (2020): a 1.25 A trickle charger couldn't keep up with the chassis's sleep draw plus a propane monitor; disconnect at the battery switch and measure the charger's voltage at the terminals.
  - **For this build:** for long storage, use the Transit's battery saver or disconnect, and check the voltage with a meter.
- **#84084 "Overhead light switch and dimmer wiring"** (2020): two-location switching with a dimmer at one end; RF remote dimmers avoid long switch runs (hein).
- **#73263 "Electric blanket or furnace when dry camping?"** (2019): a D2 uses about 12 W running; a 12 V heating pad under the bedding beats an electric blanket over it; a balaclava keeps your head warm.

**Cabinets, walls, seats**
- **#76712 "Stay-close drawer slides"** (2019–24): they only hold small side-facing drawers; springs weaken; use latches (Southco latches clip straight into 80/20 slots, GeorgeRa).
  - **For this build:** matches v66.
- **#124540 "Plywood direction for walls and ceiling"** (2023): Sportsmobile uses bendable ⅛″ luan run vertically on walls, with 2 × 2″ stringers where cabinets hang; carpet-faced luan lets things Velcro on.
- **#124805 "Wall and ceiling material"** (2023–26): ⅛″ aluminum composite panel bonded with Sikaflex as a one-piece ceiling; RevolutionPly 5 mm poplar is cheap.
- **#116302 "Swivel seat jiggle"** (2023): aftermarket swivels (Scopema, Alpine) keep a little play; OEM swivels are solid; swivels add about 1¾–2″ of seat height.
- **#45447 "8020 puzzle"** (2016): fold-down legs on pivot blocks for a folding second bed.
- **#95387 "Do windows make the van heavier?"** (2021): glass replacing metal is a marginal change; chase pounds (batteries, water, framing), not ounces.

**Heat, fridge, roof**
- **#64113 "Espar D2 grinding"** (2018–20): the blower impeller rubbed a distorted housing; sanding the scar fixed it; check the mounting bolts aren't warping the case.
  - **For this build:** if your Hcalory starts grinding, check the fan housing before replacing anything.
- **#103508 "Isotherm vs RecPro"** (2021): treat published fridge consumption figures sceptically; a 115 L Danfoss fridge used about 564 Wh/day in real use (marklg).
- **#126583 "Most common Dometic fridge"** (2023): single-compressor two-zone fridges can't hold both zones perfectly; use a remote min/max thermometer.
  - **For this build:** a cheap wireless fridge thermometer for the BF65 helps you trust it in heat.
- **#46094 "Avoiding rust with solar mounts"** (2016): VHB tape over the whole bracket face plus screws (not over-tightened), then self-leveling sealant at the edge (hein).

## Round 59 (2026-12-02, 12:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 321–324. Vehicle-specific Sprinter details are marked.

**Cold, damp and heat**
- **#115235 "Ice on the inside of the roof behind 1.5″ Thinsulate"** (2022): at single digits with the van at 55 °F, moisture froze on the roof steel behind the insulation; the fixes are fewer moisture sources (cooking, propane, breathing), a lower inside temperature, and real air exchange (an exhaust fan with a window cracked, or a dehumidifier); a taped vapour layer behind panels helps (wankel7, elemental, gs850gx).
  - **For this build:** in deep cold keep the cap fan on low with a window cracked even with the heater running; your diesel heater is dry heat, so the moisture is breathing and cooking.
- **#63500 "DIY Espar D2 maintenance"** (2018): yearly: clean or replace the burner screen and glow pin, fuel filter; carry a spare burner, glow pin, screen and filter for winter trips at altitude.
  - **For this build:** carry a spare glow plug and fuel filter for the Hcalory on winter trips.
- **#81399 "Espar D2 install"** (2019): the exhaust got hot enough to melt waxy underbody protection; keep the pipe clear of anything that can burn and of passers-by.
  - **For this build:** your outside heater's exhaust extension points away from the slider; keep it off grass and away from the tires.
- **#70155 "Hot-weather insulation and noise"** (2018): radiant barrier in an air gap wastes space; Thinsulate against the metal insulates and damps; keep a vent fan running with windows open all day to stop heat soak (Midwestdrifter, ThomD).
- **#114464 "Insulating behind cabinets for thermal bridging"** (2022–23): the ribs stay freezing; isolate brackets from ribs with neoprene strip and nylon washers; Thinsulate loses value when compressed.
  - **For this build:** matches your v65 thermal breaks and the v103 rib mounting.

**Electrical**
- **#47553 "Fuse block vs fused switch panel"** (2016): a fuse block for circuits plus separate switches for things you turn off often; fuses as close to the battery as possible; 3 A fuses for small LED circuits.
- **#134959 "12 V touch-screen control panel"** (2024): S-Pod/Bantam touch controllers or Spyder; rocker switches are bulletproof and cheap to replace.
- **#138810 "Voltage and amps jumping"** (2025): a direct alternator-to-house connection on a Euro 6 smart alternator misbehaved; a DC-DC is needed (Sprinter Euro 6).
  - **For this build:** your Orion on CCP2 is the right way on the Transit's smart charging system too.
- **#76189 "Solar trickle charger"** (2019): cheap sub-20 W panels in the lighter socket are mostly useless; some leak current back at night without a diode or controller.

**Floors, windows, plumbing, layout**
- **#143058 "Flooring choices"** (2025): peel-and-stick vinyl was "an unmitigated disaster" (OffroadHamster); click-lock vinyl and loose-laid rolled vinyl under the tie-downs worked; marine EVA foam flooring.
- **#79412 "Two MaxxFans in a 170?"** (2019): two fans far apart help when there's no other inlet; drill pilot holes at the corners through roof and headliner to line up the cut.
- **#46129 "Walking on the roof"** (2016): the roof sheet flexes and dents under point loads; work from a plywood platform or the rails.
  - **For this build:** with the CCV cap fitted, ask CCV where (if anywhere) it can be stood on before fitting the panel or fan.
- **#123621 "Acrylic awning vs bonded glass windows"** (2023): good acrylic lasts 10 years with polishing; awning windows can stay open in rain.
- **#117413 "Under-sink plumbing"** (2023–24): slip joints work loose with vibration; a threaded marine drain to a barb and hose to a tank bottom needs no P-trap.
- **#125878 "Solid partition behind the cab, no door?"** (2023): a partition helps in a crash, but think about escape: the slider can jam, so keep the rear doors usable as an exit.
  - **For this build:** with the bed made, make sure the rear doors can still be opened from inside as a second exit.
- **#88597 "RB Components wall braces vs Adventure Wagon"** (2020–23): RB braces are cheaper and pick-and-choose.
- **#36009 "Repairing floor rust"** (2014): grind, rust converter, primer and two coats; Eastwood Rust Encapsulator.

## Round 60 (2026-12-02, 1:35 AM PT): 18 threads
Source: forum 5 sorted by views, pages 325–328. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#76629 "Grounding questions"** (2019): if every DC load has its own negative wire, the house negative doesn't strictly need a chassis bond (some prefer isolated systems), but a DC-DC/alternator connection and the inverter's AC side do need bonding per the manuals (deleted member, calbiker).
  - **For this build:** with a DC-DC from CCP2, bond the house negative to chassis at one point as the Orion manual directs, and bond the inverter case.
- **#141975 "Always-on cigarette socket for Starlink Mini"** (2025): a Mini averages 11–24 W but peaks near 100 W and needs at least 12 V at its end; a 100 W USB-C PD adapter on a house-fed socket works; don't run it from the starter battery.
  - **For this build:** your 60 W USB-C outlets (v87) may be marginal for a Mini; a 100 W PD outlet on its own fuse would cover it.
- **#78497 "LiFePO4 with built-in heater"** (2019): self-heating batteries for cold; insulate battery boxes.
  - **For this build:** the Renogy is self-heating already (v55).

**Floors and beds**
- **#139141 "Glue vs screws for the floor"** (2025): many owners skip glue so the floor can come out for maintenance; reuse tie-down points and back new holes with steel plates; grade 10.9 bolts (Sonntag69).
  - **For this build:** matches your unglued floor and U-bracket anchors (v62).
- **#81614 "Bunk or raised platform for kids"** (2019): E-track pop-riveted to the wall with cross supports carries a platform without legs.
- **#92187 "Webbing or rope platform bed"** (2020–23): trampoline mesh or 3″ ratchet webbing between wall rails gives a sprung bed; spreader bars stop the walls being pulled in; the CaveVan hammock is a commercial version.
  - **For this build:** for a future toddler bunk, a tensioned net or hammock is light and safe-sided.
- **#103746 "Lontape flooring tape"** (2021): double-sided flooring tape holds vinyl very strongly (hard to lift later).
- **#122308 "144″, seat 6, sleep 4"** (2023): families use fold-down bunks above a bench, a pop top for two, and a rotated bench plus swiveled seat as a long bed.
- **#40633 "Seating a third person"** (2015): add a single seat on its own base behind the driver, but check under the floor for the fuel tank before drilling.
  - **For this build:** on the Transit the fuel tank sits under the driver-side floor too; check before drilling any anchor holes there.

**Pop tops and roof**
- **#108867 "Awning with an SCA pop top"** (2022–23): the Roambuilt Poptoprack never shipped; awnings mount to the OEM roof rails with brackets (Sprinter rails).
- **#85865 "MaxxFan clearance between panels"** (2020): a MaxxFan Deluxe body is 16.4″ wide; about ½″ each side is enough for the lid.
- **#113727 "Preventing rust at rivnuts and window cuts"** (2022): file, zinc primer (Rustoleum GalvaZinc) or 2K paint on cut edges; set rivnuts in wet adhesive, which also stops them spinning; seal under bolt heads outside.
- **#131895 "CR Laurence window leaks"** (2024): leaks were the window-to-skin seal and uncovered factory vent holes around the opening; tape test, then Dicor tape over the vent holes, and tighten the trim ring enough to compress the seal.
  - **For this build:** your passenger Transit's factory glass is bonded; if any window leaks, tape-test it first to find which seam.

**Water, heat, cooking**
- **#48818 "Water tank placement"** (2016): design tank mounts for about 4× the full weight (1,000 lb for 32 gal) because of dynamic loads; fill tubes need a vent.
- **#139125 "Are plumbing valves necessary?"** (2025): not strictly; carry PEX clamps, a splice and end plugs; a pump that cycles with nothing open means a leak.
  - **For this build:** matches v84's pump flex note; a few PEX spares in the kit.
- **#115851 "Espar D2 vs D4"** (2022): a D2 pulling cold outside air only gains about 30 °F; recirculating inside air gains 60+ °F; aim the outlet across the floor; floors stay the cold spot.
  - **For this build:** your outside heater draws outside air, so on very cold nights it will heat less than a recirculating unit; check whether the Hcalory can take a return-air duct from inside.
- **#46124 "Removable stove top"** (2016): tension or draw latches hold a camp stove on the counter and release fast.
- **#74197 "Identifying insulation"** (2019): grey felt may be denim or jute, not Thinsulate (white with a black scrim); pull a panel to check.

## Round 61 (2026-12-02, 2:20 AM PT): 18 threads
Source: forum 5 sorted by views, pages 329–332. Vehicle-specific Sprinter details are marked. (#36454 was a joke thread; nothing to log.)

**Electrical**
- **#135193 "Have you had a LiFePO4 fail?"** (2024): overcharging is the commonest failure mode; a 10-year-old first-gen pack survived abuse with little capacity loss, but a BMS sense board failed and shut everything down; cold only matters for charging, and the BMS blocks that.
  - **For this build:** the Renogy's self-heating covers charging in the cold; keep its charge voltages per v97.
- **#121819 "12 V plug keeps melting"** (2023–24): a fridge on a cigarette-lighter plug melted twice, fuse holder and all; use a proper connector (XLR, Anderson) or hard-wire; cheap fuses have no real interrupt rating.
  - **For this build:** matches v83: hard-wire or Anderson for the BF65.
- **#74225 "Yet another grounding question"** (2019): house ground to the frame rails along the van is fine; bond the inverter's case (8 AWG per Xantrex's manual for RVs) separately from its DC negative.
- **#67970 "Batteries not holding charge"** (2018): a 35 L fridge plus lights drained new 6 V batteries overnight; "amps per hour" isn't a thing; work out amp-hours per day and test the batteries on a shore charger first.
- **#42972 "Fridge pulling a big parasitic load"** (2015): a "15 A" draw from a switched-off fridge turned out to be a wiring problem; test at the fridge's harness and at the battery to split the fault.

**Water and winter**
- **#114872 "Hot water bypass to winterize?"** (2022): not needed if you blow lines out with air (30–40 psi, below the heater's relief rating); open every outlet including spray-select positions; ice only does damage around the freezing point.
  - **For this build:** for the jug system, drain the pump and lines and leave the hookup valve open in freezing weather.
- **#123596 "Propane hose through the floor"** (2023): a sleeved, grommeted pass-through beats a bulkhead fitting with two sets of connections; some braided "high pressure" hoses failed after 18 months.
  - **For this build:** your Roam cylinder stays outside, so no propane through the floor.
- **#109007 "Kitchen sink faucet"** (2022): a pull-out sprayer reaching out the slider puts water at the main entrance; a quick-connect hose at the rear door is easier.
  - **For this build:** matches your wash-up hookup at the slider (v36), with the fold-down shelf (v90) to keep things off the step.

**Insulation, interior, structure**
- **#104595 "Cutting body panels to fit insulation"** (2021–22): "get a new advisor"; never cut structural metal; drilling through Thinsulate wraps it round the bit.
  - **For this build:** don't stuff Thinsulate where you'll later drill rivnut holes, or pull it back first.
- **#69720 "Corrosion risk from insulating closed areas"** (2018): Sprinters have weep slots in the rockers for condensation; keep low enclosed spots drainable; an 18-month-old step well was spotless under its trim.
- **#97920 "Ceiling-to-wall transition"** (2021): the factory harness runs along the ceiling ribs at the wall corner (Sprinter); a removable cover over the gap makes a wiring chase.
- **#121788 "Metric L-track bolts"** (2023): L-track countersinks are 100°, not 82°; undrilled L-track lets you choose; epoxy-paint stainless bolts black.
- **#121078 "Sliding sofa bed on drawer slides"** (2023): a gaucho that slides out on heavy slides converts in seconds; dark slip covers hide spills.
- **#122925 "Shovel on L-track"** (2023–24): Decked Quick Fist with an L-track adapter.
- **#78390 "MaxxAir 7500 colours"** (2019): white or smoke lids (tint in the UK); a MaxxShade blacks it out.
- **#72028 "Digital thermostat for a DC fridge"** (2018–19): Isotherm's SEC or an Inkbird controller gives a set temperature instead of a dial.
- **#29591 "Exhaust heat near batteries"** (2013): keep batteries well away from the tailpipe.

## Round 62 (2026-12-02, 3:05 AM PT): 18 threads
Source: forum 5 sorted by views, pages 333–336. Vehicle-specific Sprinter details are marked.

**Heat**
- **#119667 "Diesel heater install question"** (2023): mounting a heater under the van and ducting only the hot air in means it heats outside air; **gltrimble:** "A 2k heater that draws return air from inside the van will outperform a 5k heater that uses outside return air"; most heaters aren't rated for wet outside mounting (Shawn182, vreihen).
  - **For this build:** directly relevant to your outside Hcalory (v114).
- **#126748 "Winter readiness: floor insulation and gray tank"** (2023–25): ¾″ EVA gym mats laid on the floor for winter kept a 2 kW heater up with single digits for two weeks in Utah; they lift out in spring for headroom.
  - **For this build:** cheap foam tiles on the aisle floor for winter trips, stowed in summer.
- **#127894 "Routing fuel line to an inside tank"** (2024): owners advise against carrying fuel inside (NFPA); diesel drips when filling.
  - **For this build:** your Hcalory's tank stays outside with the heater.
- **#104684 "Espar 'No Heater' fault"** (2021–23): intermittent controller mismatch faults cleared by pulling both fuses; triggered by forcing quick shutdowns.
- **#81741 "Cold-weather outdoor shower"** (2019): small tankless heaters struggle near freezing and vary temperature with on/off flow; a sous-vide heater in a bucket gives an even temperature.
- **#70259 "Spray foam under the floor"** (2018): possible but permanent and collects road grime; heat tape alongside PEX is a simpler freeze guard.

**Electrical**
- **#115884 "House electrical quit on the road"** (2022): everything died because the main disconnect switch had a bad connection; washboard roads loosen bolted joints; with solar connected, voltages look fine, so disconnect solar and trace from the battery (blutow, Motormad).
  - **For this build:** after rough roads, check the battery switch, Class T and bus-bar lugs (v79, v106).
- **#72625 "Charging lithium via an Enerdrive DC-DC"** (2019): use the D+/ignition signal as the trigger; one negative from the house battery to the factory chassis point (Sprinter EK1).
  - **For this build:** your Orion uses the Engine Run signal (v73).
- **#71210 "Induction cooktop makes the inverter hum"** (2018): the cooktop's resonant circuit interacts with some inverters even on standby; unplug it when not in use; one inverter set a blender on fire while just plugged in.
- **#89732 "Brushless inverter fridge compressors"** (2020): variable-speed compressors save power but these were 120 V only; marklg sceptical of "half the current" claims.
- **#104956 "Renogy 50 W flexible panel"** (2021): fine as a portable trickle; flexible panels glued flat get hot spots and crack; mount on drilled ply with standoffs for air.
- **#94364 "Solid roof rack to shade the roof"** (2021): a shade platform with an air gap lowers the cabin temperature (Land Rover's safari roof); paint the underside white.
- **#87529 "Can I run a dorm fridge?"** (2020): about 80 Ah a day plus 15–20% inverter loss; home fridges also dislike being off-level.

**Interior, water**
- **#88545 "Removable fridge cabinet"** (2020): a glued fiberglass–polyiso–fiberglass box is lighter than 80/20; follow the maker's vent area; bolt the fridge through its own mounting points.
- **#116321 "Sound insulation in the slider step well"** (2023): Thinsulate under the step-well trim (hein), Dynamat, or foam on the back of an edge angle; road noise through the step was loud in rain.
  - **For this build:** worth doing when the floor-edge backer rod goes in (v89).
- **#73694 "Fill roof ribs with foam?"** (2019): pulling Thinsulate strips through with a fish tape was the easiest part; expanding foam risks distortion.
- **#89091 "Water filter"** (2020): clear housings show filter condition; grease O-rings with food-safe silicone and don't over-tighten; carry spare O-rings and a wrench.
- **#98301 "Folding bench/bed on OEM seat mounts"** (2021): rock-and-roll beds usually need L-track floors; one owner built his own on the passenger van's seat threads.

## Round 63 (2026-12-02, 3:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 337–340. Vehicle-specific Sprinter details are marked.

**Water and winter**
- **#115431 "Recycling heated tank water to stop freezing"** (2022): a Shurflo isn't suited to constant low-flow circulation; use a small separate pump on a thermostat; ice only forms at 32 °F and moving or insulated water resists it.
  - **For this build:** for the jug, simplest is to drain the pump and lines before a freeze (v115).
- **#60261 "Webasto Dual Top"** (2017–18): its frost-protection drain dumped the whole fresh tank when the pump was left on; keep 12 V on so frost protection works.
- **#75424 "Red water from the faucet"** (2019): RV antifreeze (pink, non-toxic) is pumped through lines, not the tank; flush and bleach-sanitize after winterizing.
- **#101940 "Plumbing layout"** (2021): fit the pump and accumulator where you can still reach the accumulator's pressure valve; FRP beats sealed plywood for wet walls.
- **#134865 "Dual fresh water tanks"** (2024): a dip tube leaves ¼–¾″ in a flat tank; a transfer pump can balance two tanks; don't pressurize tanks by stacking one above another.
- **#126830 "Sink and faucet with on/off at the nozzle"** (2023): a $2 wash tub in the sink saves the most water; flat-bottomed sinks pool when off-level.

**Heat**
- **#69461 "Espar D2 above 9,800 ft"** (2018): with the altitude kit, a D2 flamed out between high and boost above about 8,900 ft (fine on kerosene); the D5 was fine.
  - **For this build:** if the Hcalory struggles at high camps, run it at a steady medium rather than boost, and check its altitude setting.
- **#108429 "Air heater placement"** (2022): seat-pedestal installs are noisy and hard to seal; behind the driver's seat on the floor with exhaust under the driver-side running board keeps fumes away from the slider.
  - **For this build:** your outside heater already puts the exhaust away from the slider.

**Electrical**
- **#96299 "Back-feeding from a second battery"** (2021): a flat 200 Ah lithium can pull 200–300 A from another battery; any breaker in that path needs a high interrupt rating (Blue Sea 285 series: 3,000 A); an Anderson plug left disconnected with a warning tag is a safe emergency link.
  - **For this build:** don't jumper the Renogy and the van batteries without a fuse rated for it.
- **#120824 "My take on an electrical system"** (2023): flexible conduit inside the walls over the ribs for later runs; wire before panelling.
- **#74885 "Aux fuel tank tap"** (2019–20): drilling a fuel-tank standpipe hole hit a spot shaped around a body member; drop the tank and drill at the sender (Sprinter tank).

**Interior, windows, roof**
- **#67102 "3M VHB for solar brackets"** (2018): VHB holds only as well as the paint; one owner's 3M 4950 brackets survived 20,000 miles on the Dempster Highway, but many add a screw or two; flat brackets on a curved roof tape poorly.
- **#132814 "Roof rack around a pop top"** (2024): pop tops delete the roof rails; aluminum channel bonded to the fiberglass top carried solar and racks; Roambuilt's rack is $6k+.
  - **For this build:** ask CCV what's approved before bonding anything to your cap.
- **#133950 "To MaxxFan or not?"** (2024): owners call a roof fan essential for moisture; bunk windows by the bed plus a fan at 10–20% give a cross breeze at night; MaxxFans can stay open in rain.
- **#105168 "Rear window leak"** (2021): the urethane bead must stand taller than the rubber spacer; a thin bead leaked; fixes usually mean cutting the window out and redoing it.
- **#92913 "Mount cabinets to floor AND walls?"** (2020): most bolt to both with a thin foam layer to stop creaks; one high-mileage overloaded cargo van cracked at the mounts.
  - **For this build:** your frame bolts to floor anchors and the wall rail with slotted holes (v65), which allows for flex.
- **#65217 "Under the front seats: Dynamat or Thinsulate?"** (2018): Thinsulate compresses under mats, so use deadener plus foam there; Thinsulate in pillars, kick panels and pedestals.
- **#138006 "XPLR window cover fit"** (2025): the maker remade covers until they fit; push back on gaps at the bottom.

## Round 64 (2026-12-02, 4:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 341–344. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#53279 "Distribution of power from the house battery"** (2017): six lugs stacked on one battery post (ABYC allows four); put only the main cable on the post and everything else on a bus bar or Blue Sea PowerPost; a copper bar needs 10–20% more area than the equivalent cable, and flat, clean contact faces.
  - **For this build:** used in v116's rough-road note.
- **#149596 "Electrical advice needed"** (Nov 2026): a battery tender charging the starter battery from the house battery while the DC-DC is enabled sends current in a circle; enable the DC-DC only with the engine running (D+ on a Sprinter).
  - **For this build:** your Orion is enabled by the Transit's Engine Run signal (v73), so a shore-power tender on the starter battery is fine.
- **#104945 "Victron Smart BMS CL 12/100 or Orion DC-DC"** (2021–24): the CL 12/100 limits alternator current by its fuse size (one owner fused at 60 A on a 250 A Sprinter alternator); owners report Orion 30s running very hot.
  - **For this build:** the CL 12/100 only works with Victron batteries, so it doesn't apply to the Renogy; give the Orion XS air.
- **#126402 "Victron AC/DC charger"** (2023): in a parallel bank, charge each battery separately to full before connecting, or the BMSs can trip as they balance.
- **#42225 "Circuit breaker instead of fuse?"** (2015): a breaker on the house side doubles as a charging disconnect; one 8-year-old breaker failed from age.
- **#64233 "Solar switch or breaker"** (2018): a breaker between panel and controller lets you work on the controller; Renogy says never connect panels without the battery connected first.
  - **For this build:** when servicing the Rover, switch solar off first and reconnect it last.
- **#52280 "LED lights in two zones"** (2016–17): crimp butt splices with heat shrink rather than tap splices, which damage wire; 2 A fuse per lighting zone.

**Water**
- **#125614 "Protecting water below freezing"** (2023): drain, blow out or fill with pink antifreeze anything where water can sit (valves, traps, low spots); water expands below about 40 °F.
- **#99531 "Using all the water in a tank"** (2021): a dip tube from a top fitting empties the tank without bottom fittings.
- **#89248 "Shurflo pump to faucet"** (2020): a Shurflo elbow adapter plus a ½″-to-⅜″ reducer, or a brass barb, connects a jerry-can pump to a faucet line.
- **#82844 "Quick connects for plumbing"** (2020): CPC HFC-series couplings for drinking water; Koolance no-spill couplings.
- **#109764 "Wheel-well water tank"** (2022): a 29 gal wheel-well tank fits the Transit; ask for a 5″ cleanout bung.

**Structure and mounting**
- **#114563 "L-track on side walls"** (2022): a bolt, washer and nut outperforms a PlusNut for pull-out but needs access behind; lubricate the bolt when setting PlusNuts.
- **#40399 "Different floor install method"** (2015): ⅛″ foam tape under floor battens noticeably damped sound.
  - **For this build:** supports the cabinet foam isolation item.
- **#46459 "Bed rail on sliding doors"** (2016): don't hang bed rails on a slider; mount to the B and C pillars.
- **#113427 "Long slides for 15-series 80/20"** (2022–23): Accuride 3732 slides match 15-series; long slides can be stacked.
- **#50216 "Vent holes between roof ribs"** (2016): a roof fan can sit right against a rib; an HDPE adapter flattens the corrugations (Sprinter roof).
- **#90736 "Espar through 1.5″ of floor insulation"** (2020): a square-to-round duct transition as a heat shield around the heater's intake, exhaust and fuel lines.

## Round 65 (2026-12-02, 5:30 AM PT): 18 threads
Source: forum 5 sorted by views, pages 345–348. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#117387 "MPPT wire and fuse sizing"** (2023): fuse the controller-to-battery wire per the controller's manual (rated output plus 10–20%, rounded up: 35 A → 45 A max); size the wire to that fuse with a 1–3% drop calculator; thicker wire is fine.
  - **For this build:** the Rover 30 A usually wants a 40 A fuse on the battery side; check its manual.
- **#64280 "Breaker from starter battery to house bank"** (2018): Mercedes' own aux battery link uses a 150 A fuse (Sprinter); Sterling calls for 80 A fuses at both ends of a 60 A DC-DC; keep house charging to ~30% of alternator output.
  - **For this build:** matches your 70–80 A at CCP2 and at the house end (v85).
- **#96717 "Electrical diagram for a Sprinter build"** (2021): a 2,000 W inverter works out to about 231 A with margin, so a 250 A fuse and 3/0 cable; a charger can't be fed from its own inverter (loop); panels on an MPPT under its voltage limit.
- **#67349 "Battery monitor help"** (2018–20): if the house negative ties to the chassis on the battery side of the shunt, the monitor sees only drain, not alternator charge.
  - **For this build:** the DC-DC's negative must land on the shunt's load side too (v110 note).
- **#125456 "Ground the fuse box to the chassis?"** (2023–24): a metal-cased AC appliance needs a fault path so a breaker trips; floating-neutral inverters complicate it; follow the inverter manual's ground lug.
- **#95857 "Solar for the starter battery"** (2021): some controllers top up the starter battery once the house battery is full; a disconnected starter battery holds charge about 6 months.
  - **For this build:** the Transit's batteries also feed CCP loads; a shore tender or DC-DC with a starter-trickle output are the options.
- **#99049 "Mixing solar panels"** (2021): don't mix panel voltages on one MPPT; size wiring for future panels now.
- **#126283 "ICECO fridge repair"** (2023): a corroded thermostat-sensor quick connect on an ICECO caused errors; a ratcheting crimper fixes it.
  - **For this build:** your BF65 is ICECO; keep its back away from damp, and check that connector first if it throws sensor errors.

**Heat**
- **#70197 "Espar install gone wrong"** (2018): heaters refuse to start when the low-voltage cutoff is set too high; Thermo King dealers will diagnose Espars.
- **#116606 "Diesel heater exhaust clamps"** (2023): 304 stainless T-bolt clamps for 25 mm exhaust instead of the kit clamps.
  - **For this build:** worth swapping on the Hcalory's exhaust extension.

**Water**
- **#142891 "Plumbing fittings"** (2025): NPSM swivel fittings on Shurflo pumps seal on their gasket, hand-tight plus a little; over-tightening cone washers fails more often than under-tightening; avoid copper (work-hardens); PEX with expansion rings; long leak test before closing up.

**Structure, mounting, finishes**
- **#87721 "80/20 bed platform frame"** (2020): 1515-Lite frame with ½″ ply, floor-bearing, plus L-track carriage bolts; 80/20's lead times ran long.
- **#85070 "Hand clamp for L-track cabinets"** (2020): L-track double-lug threaded studs with hand knobs make cabinets removable without tools.
- **#90917 "Bunk across the rear"** (2020): curved Sprinter walls make horizontal rails hard; mount to pillars.
- **#109810 "Awning leg mounts on plastic cladding"** (2022): mount to metal, never to clip-on cladding.
  - **For this build:** same on the Transit's side cladding.
- **#109872 "Cork ceiling bubbles"** (2022–25): SM90 spray failed in humidity; contact cement held.
- **#125966 "Sealing under-floor holes"** (2023): cable glands plus Dicor or polyurethane sealant from below; not silicone.
  - **For this build:** applies to the DC-DC cable's floor exit and the heater duct port.

## Round 66 (2026-12-02, 6:20 AM PT): 18 threads
Source: forum 5 sorted by views, pages 349–352. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#115436 "Mismatched solar panels"** (2022): panels with different voltages on one MPPT make it hunt; give a mismatched panel its own (even cheap) controller.
- **#112070 "Third 325 W panel"** (2022): mixing 60- and 70-cell panels calls for two controllers; two controllers also make faults easier to spot by comparing yields.
  - **For this build:** used in v118's note on adding a second panel.
- **#130801 "Running wire under the van"** (2024): cross the exhaust as far back from the catalytic converter as possible; semi-rigid conduit, a stainless heat shield with an air gap, or Techflex high-temperature sleeve; follow the factory harness along the frame rail; cable glands where it comes in.
  - **For this build:** check where the 2022 Transit's exhaust runs relative to your CCP2-to-rear cable before routing it.
- **#83503 "Replacing the aux relay with a B2B charger"** (2020): keep the factory relay ahead of the B2B so the charger's input isn't live 24/7; or run a relay path as a backup if the B2B fails (Sprinter factory aux battery).
- **#98020 "Battery Protect: do I need it?"** (2021): a low-voltage disconnect sheds non-essential loads before the BMS shuts everything off; don't put inverters behind one (their capacitors look like a short).
- **#109073 "Battery charging question"** (2022): a house battery stuck at 12.3 V with the engine running traced to an isolator relay with corroded contacts; equal voltage on both big posts means the relay is closed.
- **#124405 "Supplemental alternator cooling"** (2023): alternators cut output when hot; in traffic on a 95 °F day with A/C on, one LFP bank was discharging.
  - **For this build:** expect less from CCP2 in hot idling traffic; the Orion's input limit protects the alternator.
- **#43563 "House battery discharge"** (2015): an unknown load turned out to be a Sprinter factory relay circuit tied to the brake system.
- **#64843 "Battery hold-down"** (2018): band clamps or a metal frame bolted through floor with a backing plate; ratchet straps only inside a floor frame.
- **#115840 "Where to put the roof cable entry"** (2022–23): put entries where convenient inside a cabinet, under the solar panel so sun doesn't age the sealant; small 2- or 4-cable entry pucks.
- **#147871 "Show us your wiring diagram"** (2026): clamp meters that graph current over time help find drains.

**Heat**
- **#107821 "8 kW diesel heater review"** (2022): with uncovered, uninsulated windows the van cooled fast when the heater stopped; glass is the problem, not the heater.
- **#80343 "Second fuel filter for a D2"** (2019–22): an inline filter before the pump, and not letting the pickup reach the tank bottom, keeps the pump screen clean; some run kerosene periodically to burn off carbon.

**Water**
- **#69039 "Simple water tanks: clean and drain"** (2018): tubing left wet for weeks grew slime; drain after each trip, keep tubing and jugs dark, a capful of bleach per fill then flush.
- **#107775 "Tank clean-outs"** (2022): fresh tanks rarely need a hatch, just occasional bleach and drain.

**Interior**
- **#127642 "Notching a galley for the C-pillar"** (2023–24): a Transit owner notched the cabinet top to the C-pillar profile, keeping 1″+ between slider and counter for fingers.
  - **For this build:** same ½–1″ finger gap your v102 slider-clearance check asks for.
- **#125305 "Finished floor over Advantech"** (2023): ply plus double-sided vinyl tape lets a damaged piece be replaced; woven marine vinyl.
- **#132875 "Cab-to-cargo floor transition"** (2024): aluminum angle or a threshold strip over the joint; a timber ramp under the cab mat (Sprinter OEM trim pieces).

## Round 67 (2026-12-02, 7:10 AM PT): 18 threads
Source: forum 5 sorted by views, pages 353–356. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#86782 "Distance from power source to fuse"** (2020): ABYC says within 7″; when that's impossible, keep the unprotected run short, sheathed and clear of chafe; MRBF fuses mount right on the battery post; cover bare fuse terminals so a dropped tool can't short them.
- **#130830 "Slow-charging house battery"** (2024): chargers dropping into absorption at 70% SOC pointed to voltage drop in cables or connections; network chargers to the shunt for true battery voltage.
- **#70540 "Storing LiFePO4 in winter"** (2018): LiFePO4 stores fine below freezing but can't be charged below 32 °F; leave it near full and disconnected, or keep solar on a battery with low-temperature charge protection.
  - **For this build:** your Renogy self-heats, but the heater runs off the battery or charger; see the new backlog item.
- **#115154 "Low-temperature cutoff on budget batteries"** (2022): some BMSs block discharge as well as charge in the cold; check which.
- **#83842 "Adding a cable to the battery terminal"** (2020): piggyback a lug on the clamp bolt or add a fused stud; a switched link between starter and house battery for emergency jumps needs a high-amp switch.
- **#80821 "Securing a battery bank"** (2019): threaded rods through the floor and a crossbar over the battery; a frame bolted to the body.
- **#26345 "Battery terminals under the van"** (2013): magnesium chloride road de-icer turned lugs green; clean, re-crimp if it's inside the lug, dielectric grease and a splash shield.
  - **For this build:** used in v119's under-van cable note.
- **#138702 "Labeller for wires"** (2025): heat-shrink label printers (Epson LW-PX400) last; tape and marker fades.
- **#125061 "MaxxFan wires"** (2023): leave slack and a quick-connect above the trim ring so the fan can be swapped.
- **#94663 "MaxxFan screen rattle"** (2021): the screen's plastic tabs rattle; shave or cushion them, or rotate the screen; a Velcro-on cover cuts wind noise.

**Water**
- **#121522 "Venting fresh water into grey"** (2023): never connect fresh and grey vents; air and bacteria move from grey to fresh.
  - **For this build:** your wash-up water drains outside, so nothing to change.
- **#112013 "Rocker-panel holes for plumbing"** (2022): Sprinter rocker cavity ports take a 1″ pipe through a cut plug; a freeze zone in winter; seal against mice.

**Structure and interior**
- **#136856 "Poorly built cabinet repair"** (2024): stapled particle board fails in heat and dry air; threaded inserts (E-Z Lok) and epoxy fillets hold best in wood.
  - **For this build:** use threaded inserts wherever ply panels get screws that come in and out.
- **#72912 "Aluminum bed platform"** (2019): aluminum composite panel with 12 mm holes for mattress airflow over a light frame.
- **#105731 "Leave the OEM floor?"** (2021–22): the OEM floor is phenolic ply, strong and water-resistant; many leave it and insulate on top.
  - **For this build:** check what the 2022 Transit passenger van has under its rubber mat before deciding.
- **#79452 "Second kid: seat ideas"** (2019): a fourth belted seat legally needs a tested seat; owners added a second-row bench or captain's chairs.
- **#120202 "SCA pop top and awning"** (2023): awning brackets that fit under the raised pop-top sides on a Hymer; Roambuilt's rack never shipped for some.
- **#113396 "Why interiors look like cubicle walls"** (2022): foam-backed fabric hides panel imperfections and is easy to make look finished; aluminum composite for ceilings.

## Round 68 (2026-12-02, 8:00 AM PT): 18 threads
Source: forum 5 sorted by views, pages 357–360. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#139580 "DC-DC install on a 2023+ Mercedes"** (2025): new bus bars under the driver's seat; an add-on T-bar with a 60 A MIDI fuse on a 6 mm stud (Sprinter-only; your Transit uses CCP2).
- **#38308 "Van body with a charge on it"** (2015): odd fridge and pump behavior traced to poor grounds; bare metal at every ground point; RV "hot skin" on shore power is dangerous.
  - **For this build:** sand to bare metal and use a star washer at the chassis ground for the DC-DC negative.
- **#84712 "Always-hot 12 V outlet"** (2020): hard-wire a dash cam rather than swap outlet fuses (Sprinter fuse panel).
- **#77347 "Electrical diagram review"** (2019): a fridge, fan and lights add up to about 1,200 Wh a day; a laptop on an inverter draws ten times its AC amps from 12 V; use a 12 V laptop charger.
  - **For this build:** your USB-C PD outlets (v87) avoid the inverter for laptops.

**Heat and air**
- **#84520 "Espar exhaust to the driver side"** (2020): an extra meter of exhaust tube routed through the crossmember; a 1/8″ drain hole at the low point for condensation; muffler near the heater.
  - **For this build:** worth a drain hole at the low point of your Hcalory's exhaust extension.
- **#52795 "Cheaper than fixing the old Espar"** (2016–17): a genuine D2 for about $200 more than a clone buys parts, service and consistency.
- **#109190 "Rear-door vent fans"** (2022–24): air takes the shortest line from intake to exhaust; put intakes low and where you want fresh air (by the bed); opening the slider can leave the rear stagnant.
  - **For this build:** with the cap fan at the front, the floor vents at the slider and the rear zip windows upstairs are your intakes.
- **#47156 "Rear-door ventilation device"** (2016): rooftop and door ACs draw 36–80 A at 12 V.

**Windows and insulation**
- **#98227 "Bunk window support"** (2021–26): cutting the Sprinter's window-area bracing leaves the panel flexing; aluminum strips or brackets bonded with urethane stiffen it.
- **#86567 "Wavy sheet metal after bunk windows"** (2020): a tight cutout buckles the skin; leave 1/16″ clearance and bond a wood backing ring.
- **#125729 "Window questions"** (2023): VWD sliders leaked behind the trim; sealant around the top and sides, bottom left open to drain.
- **#139890 "Insulate over the walls instead of in the cavities"** (2025): pro closed-cell spray foam over ½″ furring was the best-insulated van one owner saw; stuffed cavities plus Reflectix still condensed.
- **#39375 "Polyiso against the metal"** (2015): no air gap needed; hydrophobic insulation matters most.
- **#53172 "Attaching Reflectix to the ceiling"** (2017): overlap pieces on foil tape; use 3× the length in tape.

**Interior**
- **#135752 "Hanging a thermal cab curtain"** (2024): stopping airflow matters more than the curtain's own R-value; twist-lock fasteners, snaps, or steel discs glued on so magnets hold.
  - **For this build:** applies to the split cab curtain (v74); see the new backlog item.
- **#143363 "Removable interior panels"** (2025): 80/20 slide-in panel channels rattle unless bonded; magnets and stapled Velcro; rivnuts over sheet-metal screws on washboard roads.
- **#100166 "FVC cabinets"** (2021–24): prefab uppers don't latch; add magnetic locks.
- **#95431 "Cab window vents"** (2021): screened clip-in vents for the front windows (Sprinter fit).
  - **For this build:** look for a Transit-fit pair; they let the cab windows stay cracked in rain.

## Round 69 (2026-12-02, 8:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 361–364. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#104505 "Anyone ever lose a solar panel?"** (2021): highway wind lifts panels, worst near the windshield slope; aluminum fairing along the leading edge, blue threadlocker, T-nuts plus VHB, and check them a few times a year; a panel off a caravan caused a fatal crash in Tasmania.
  - **For this build:** see the new backlog item for the panel on your cap.
- **#64267 "Partial shading on solar panels"** (2018): a single 12 V panel loses most of its output with even partial shade; MPPT can't recover it.
  - **For this build:** keep the cap fan and anything else from shading the panel (v64 clearance).
- **#139595 "Charging from solar, alternator and 120 V"** (2025): keep charging sources independent so one failing leaves the other; parallel chargers just add current when set to the same voltages.
- **#82656 "D+ and lithium"** (2020): Sprinter seat terminals are for signal, not charging current.
  - **For this build:** CCP2 is rated for the charging current (v73).
- **#80156 "Connecting to the negative battery post"** (2019): on newer Sprinters a ground straight to the battery negative bypasses the firewall disconnect, a hazard for anyone working on airbags; use a factory ground point.
  - **For this build:** the same logic applies to the Transit: ground the DC-DC to a body ground point, not the battery post.
- **#83278 "Final steps of electrical install"** (2020): keep voltage drop on a DC-DC's input and output to about 1%; mount the charger near the house battery.
- **#113054 "Big chassis ground on a 3,000 W inverter"** (2022): the inverter's chassis ground is a fault path if a positive shorts to its case; size it as the inverter manual says.
- **#102677 "GoalZero draining the starter battery"** (2021–23): a link module in the wrong mode drained the van battery; a clamp meter confirms current where there shouldn't be any.
- **#40502 "LiFePO4 balancing"** (2015): top-balancing individual cells (DIY packs).

**Heat**
- **#80862 "Heater running unattended"** (2019): diesel heaters are designed with interlocks and run for hours; they can lock out and need a reset; aim exhaust away from grass.
- **#126331 "Fuel level with a diesel heater"** (2023): a heater drawing from the van tank can leave you stranded if the gauge reads wrong; the heater pickup should sit at about a quarter tank (Sprinter).
  - **For this build:** the Hcalory has its own tank, so the van's fuel is safe.
- **#136766 "Bad smell when firing up a diesel heater"** (2024–26): a melted base gasket on a Lavaner let fumes in; check the glow plug and exhaust connection; a $10 silicone gasket fixed it.
  - **For this build:** your Hcalory sits outside, but its duct carries air in, so check that gasket if the air ever smells of diesel.
- **#128055 "Ice inside the windshield"** (2024): humidity from breathing freezes on the glass; tight-fitting covers and a cracked vent help; exterior covers can freeze to the glass after rain.

**Water, floor, insulation**
- **#92056 "Plumbing fail, water to the subfloor"** (2020): a SharkBite not fully seated soaked the subfloor; heaters, fans and driving dried it.
  - **For this build:** pressure-test the PEX run with a long leak check before closing the panel.
- **#55542 "Expanding foam fail"** (2017): one-part foam over 2–3″ thick stays gooey and can dent the skin as it cures; do it in thin stages.
- **#92571 "Flooring and flanged L-track"** (2020–22): bolt L-track through the steel floor with backing plates for anything load-bearing; an upfitter adds steel brackets under the frame for seat rails.
- **#67412 "Stock floor washers"** (2018): Sprinter floor hardware is reusable.
- **#73081 "New floor covering"** (2019): one-piece roll vinyl keeps dirt and liquids out of seams.

## Round 70 (2026-12-02, 9:30 AM PT): 18 threads
Source: forum 5 sorted by views, pages 365–368. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#109421 "Sterling B2B showing negative input"** (2022): the charger's negative went straight to the house battery post, bypassing the shunt, so charging read as discharge; everything except the shunt's own cable goes to the shunt's load side.
  - **For this build:** confirms the v110 monitor note.
- **#123881 "Kisae DMT1250 issues"** (2023): erratic DC-DC charging traced to a weak ground; a Sterling 30 A overheated at about 22 A out; some Sprinters only charge their own battery to 80% (smart-alternator management).
  - **For this build:** the Transit also manages its alternator; CCP2 load-shedding can pause charging, which is normal.
- **#111954 "Parallel vs series solar"** (2022): moderate shade can cut a panel's output by 90%; parallel lets unshaded panels keep working; a 60 W USB-C charger saved 25 Ah a day over the inverter.
- **#140715 "A house alternator"** (2025): a second alternator can charge the house bank, but idling won't run a roof AC; one owner burned two alternators charging a big bank directly.
- **#85223 "Overwhelmed by aux battery options"** (2020): for light loads, a single AGM on a relay with a shunt monitor is enough.
- **#93531 "Warm 12 V LED lights"** (2020): 3,000–3,500 K dimmable lights feel homier than 5,000 K; two overlapping circuits give options.
  - **For this build:** matches the warm-white, two-zone lighting (v70).

**Heat**
- **#97269 "Espar D2 carboning at the glow-plug vent"** (2021): the glow-plug screen and vent hole carbon up even when the chamber is clean; more likely with lots of low-power running and restarts; a 7 mm tap pulls the screen to burn it clean.
- **#115351 "Fan bearings failing on an Espar D2"** (2022): blower motors wear out around 1,000–3,000 hours; brush dust can grind; a few oil drops buy time.
  - **For this build:** see the new heater service backlog item.
- **#60649 "Vent slots for an Espar under the seat"** (2017): marine louvered vents give return air through a pedestal cover.

**Water**
- **#81051 "Water tank configuration"** (2019): ½″ NPT low for fill/supply/drain, ½″ vent on top, 2″ manual fill; NFPA 1192 chapter 7 covers RV plumbing; Orton's Transit tank drawings (Transit fit).

**Structure, doors, interior**
- **#83061 "Rear doors at 270°"** (2020): both rear doors open 270° with a detent at 90°; a spare-tire carrier limits one to 90°.
  - **For this build:** check your Transit's rear door hinges before adding a carrier, since it affects the second-exit door (v113).
- **#100903 "Vertical L-track on the D-pillar"** (2021–25): the pillar narrows to ¾″; flat steel plates riveted across the recess give a flat face; thin recessed L-track bends to the wall when tightened.
- **#142009 "East–west beds"** (2025–26): 80/20 frames bolted to the walls with M8 and resting on a tank box; one owner gave up east–west because of climbing over a partner at night.
  - **For this build:** your crosswise bed has the same climb-over issue for whoever sleeps by the wall.
- **#91257 "Drawer slides for a galley"** (2020): build drawers 1/32″ narrow and shim the slides; Blum undermount slides adjust better than side-mount.
- **#109760 "Roof rack wind noise"** (2022–23): shifting the rack slightly fore or aft can change the noise.
- **#35449 "Sealing exterior bolt holes"** (2014): prime, fill with Sikaflex, touch-up paint.
- **#40338 "Fantastic Fan questions"** (2015): flat-lid models need lid clearance to open.
- **#63108 "Drawer safes"** (2018): a biometric safe through-bolted under a cabinet holds laptops and cameras.

## Round 71 (2026-12-02, 10:15 AM PT): 18 threads
Source: forum 5 sorted by views, pages 369–372. Vehicle-specific Sprinter details are marked.

**Heat**
- **#105455 "New Espar S2 keeps shutting down"** (2021): on newer Sprinters the van's power-saving cuts the circuit the heater was on; power the heater from the house battery. Cutting power mid-run skips the cool-down cycle, which fouls the chamber.
  - **For this build:** your Hcalory runs from the house fuse block; never switch it off at the fuse or battery switch while it runs. See the new backlog item.
- **#95453 "Central heat and air"** (2021): one Dometic thermostat can run AC and a hydronic heater.

**Electrical and solar**
- **#138185 "One 420 W panel or two 200 W?"** (2025): one big panel needs no rack, weighs less and has less drag; owners fit panels around fans. A MaxxFan's gearbox broke from driving with the lid partly open; it must be fully open or closed when moving.
  - **For this build:** see the new backlog item for the cap fan.
- **#94609 "DIYVan tower brackets"** (2021): four towers per panel, or shared towers between panels side by side (Sprinter roof rails).
- **#71613 "Inverter efficiency"** (2018): a "600 W" microwave drew 960 W AC and 1,200 W from the battery; inverters are less efficient below full load, plus fan and cable losses.
  - **For this build:** budget about 25% over an appliance's AC draw when sizing inverter use.
- **#67757 "Cheap AC-to-DC charger"** (2018): measure real loads with a Kill-A-Watt before sizing the battery for AC; 200 W of solar refills slowly.
- **#61937 "Solar and alternator charging"** (2017): don't feed alternator current through a plain solar controller; mixed chemistries need care with equalization.
- **#51394 "When lithium batteries go boom"** (2016): LiFePO4 is far harder to set alight than other lithium-ion chemistries; abuse tests show it rarely catches fire.

**Beds**
- **#107184 "Panel bed questions"** (2022): perforated ¼″ PVC over 1″ 80/20 at 12″ spacing carried two people and vents the mattress; slats under a 6″ memory foam held up for three years; 1/8″ steel strips bonded to the walls under bed rails.
- **#70971 "Elevated bed platform"** (2018): bent aluminum rails, 1×2 aluminum supports, ½″ ply and 5/16″ PlusNuts; dense rubber between rails and wall.
- **#42989 "Condensation under a platform mattress"** (2015): sweat as well as condensation soaks in; slats or vent holes, and flip the mattress.
  - **For this build:** matches the v100 mattress-damp note.
- **#139345 "Folding bed for a toy hauler"** (2025): a folding foam sofa bed sideways with its end dropping into the slider well.

**Structure and interior**
- **#108569 "80/20 interior finishing"** (2022): many leave cabinets open to the wall for airflow against mold; ¼″ ply backs bend to the wall's curve; floors bolted to the tie-downs with T-nut inserts.
- **#79867 "PlusNuts, crossnuts, rivnuts"** (2019): rivnuts for sheet metal, PlusNuts for ply or plastic; Bollhoff or McMaster.
- **#62549 "Rear seat mount reinforcement"** (2018): Unistrut as a backing for seat mounts and L-track.
- **#41695 "A vestibule for the slider"** (2015): awning rooms or a simple screen on the doorway.
  - **For this build:** the slider screen (v81) does the same job.
- **#143840 "Propane storage"** (2025–26): a propane locker needs two floor vents, one with a short riser, so a slow leak drains out instead of pooling.
  - **For this build:** relevant to the waiting propane-location item.
- **#135918 "How long does propane last?"** (2024): a 5 gal tank lasted 20 days for cooking and a fridge in BC.

## Round 72 (2026-12-02, 11:05 AM PT): 18 threads
Source: forum 5 sorted by views, pages 373–376. Vehicle-specific Sprinter details are marked.

**Heat**
- **#72927 "Espar D2 won't start"** (2019): a new install may need two or three start cycles to prime the fuel line; a cold, weak battery stopped it lighting until it was warmed and charged.
  - **For this build:** used in v124's heater note.
- **#91099 "Chinese heater install"** (2020): owners put 2–5 kW heaters in the slider footwell under a box; grommet the wiring; a separate diesel can avoids tapping the van's fuel line.

**Electrical**
- **#88127 "Wire run calculations"** (2020): choose wire for voltage drop, then fuse no higher than the smallest wire's ampacity and no lower than the load; one wire size throughout avoids mistakes.
  - **For this build:** see the new backlog item for the fuse block's branch circuits.
- **#125750 "Battery and alternator troubleshooting"** (2023): extra wires on the starter battery's negative post bypass the Sprinter's master disconnect; a loose house-battery connection can upset the alternator.
- **#52169 "Charging a house battery with no chassis ground"** (2016): a single chassis ground cable is simpler than switching both poles.
- **#140298 "Shore power with a Victron Multiplus"** (2025): an inverter/charger passes shore power through and charges automatically; a 30 A breaker belongs between the inlet and the inverter.
- **#147736 "280–330 Ah lithium choices"** (2026): narrow "mini" 314–330 Ah batteries fit tight boxes (7.4–7.6″ wide).
- **#72369 "How much battery?"** (2019): convert AC loads to watts, then watt-hours per day; size with margin.
- **#129185 "Isotherm fridge won't shut off"** (2024): check the condenser fan's wiring on the Danfoss F terminal and the airflow around the condenser.
  - **For this build:** the BF65's rear needs its air gap (v71 bay fan).

**Water**
- **#131923 "Sink not draining"** (2024): a rise in the drain line holds water and gunk; an air admittance valve stops the air lock; blow out the trap every few months.
- **#112550 "Jerry cans instead of a wheel-arch tank"** (2022): cans are cheaper but heavy to carry; secure 50 kg of water to tie-downs; never keep grey water in an open container inside.

**Interior**
- **#143002 "Attaching cabinet panels"** (2025): magnets hold removable panels more reliably than Velcro; where Velcro fails, it's the adhesive, so glue and staple it; 3M Dual Lock wears out in about two years.
- **#100110 "Van walls and kids"** (2021): marine vinyl or silicone "sil leather" wipes clean; tweed held up 4½ years with a toddler.
  - **For this build:** worth choosing wipe-clean fabric for the pop-top's bed surround and the lower walls by the bed.
- **#99859 "Rubber gym flooring"** (2021): grips cargo but smells in sun for years and is hard to clean; interlocking gym tiles add warmth underfoot.
- **#139816 "Attaching wall panels with adhesive"** (2025): self-tapping screws let you get behind panels later; a Transit rear-row seat (31″) fit a Sprinter.
- **#123598 "Flare insulation"** (2023): flares have a honeycomb core; thin foam lining is enough for most (Sprinter flares).
- **#71308 "TouRig window covers"** (2018): well insulated; Velcro the gap around the mirror; straps through the door glass can trip the daytime running lights.
- **#128392 "Murphy bed or pop top"** (2024): a Murphy bed is warmer and cheaper; owners note pop-top beds are cold and windy and need a climb at night.
  - **For this build:** reinforces the pop-top heat and wind notes (v67, v109).

## Round 73 (2026-12-02, 11:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 377–380. Vehicle-specific Sprinter details are marked.

**Pop top**
- **#97375 "Recent Colorado Camper Van pop top experience"** (2021): an owner who had seen both found CCV's install work superior to Sportsmobile's (clean cut, primed edges, tidy wiring), after being explicit about expectations; their one regret was not discussing CCV's solar prewire, since their DC-DC limited input voltage.
  - **For this build:** your CCV top has fan wiring pre-run; ask CCV what gauge and fuse their solar prewire is, if any, before choosing panel wiring.

**Heat**
- **#126902 "Diesel heater sizing and carbon buildup"** (2023–24): a well-insulated van with good window covers stays warm on 2 kW down to single digits at 7–9k ft; altitude-adjusted heaters lose about 4% per 1,000 ft; a slider latch air leak and an insulated cab divider matter.
- **#107272 "Espar D2 temp sensor issue"** (2022): erratic room-temperature readings from a failed remote sensor; a cheap NTC replacement works.

**Electrical**
- **#130517 "LiFePO4 ventilation?"** (2024): owners judge venting a LiFePO4 box unnecessary; focus on fire prevention in wiring (good cables, no chafe, quality switches); a melted master switch was one owner's only event.
- **#134669 "Renogy inverter/charger setup"** (2024): a shunt monitor drifts and needs a full charge to resync; set the inverter/charger's battery type and voltages per Renogy for your bank.
- **#125581 "Shore charging without an inverter/charger"** (2023): any lithium-capable charger on the bus works; fuse it at the bus end too, since the battery can feed back.

**Water**
- **#133594 "Pulled my fresh tank after 4 years"** (2024): translucent tank and fill lines grew algae and sludge; opaque PEX stayed clean; a few bleach flushes a year keep a tank clean.
  - **For this build:** supports v120; use an opaque jug or keep it covered.
- **#116957 "Water pump is pulsing"** (2023): a pump that pulses every minute or two with taps closed has a tiny leak or a leaking check valve (often debris from a filter change); cap the pump outlet to test; an inlet strainer prevents it.
  - **For this build:** see the new backlog item.
- **#116345 "Exterior water fill location"** (2023): a low fill behind the rear wheel collects road dirt; use a check-valve inlet and a large vent.
- **#112248 "Conduit for gas and water across the floor"** (2022–23): follow a crossmember, gas-rated copper, rubber-lined P-clips every foot, grommets; NFPA 1192 in the US.

**Structure and interior**
- **#97509 "80/20 bed frame to the D-rings with zip ties"** (2021): zip ties can't take shock loads; a crash is 10–30 g, so use rated ratchet straps or bolts.
  - **For this build:** matches the jug restraint note (v104).
- **#147667 "Insulation critique"** (2026): condensation is worse without insulation; block rodent entry points; heavy moving blankets on a curved rod make a decent cab divider.
- **#115956 "Coin flooring over the existing floor"** (2022): Roberts 2310 adhesive after sanding; cheap coin flooring scratches.
- **#85118 "Warping sheet metal at window installs"** (2020): bond a ply backer first, and let the screws thread into the backer rather than the sheet metal.
- **#63368 "Sliding window leaking"** (2018–22): an under-filled urethane bead failed a water test; a glass shop reinstalled it for $150.
- **#112313 "Upholstered panels with no visible screws"** (2022): Velcro, OEM-style trim clips or Keku concealed clips.
- **#110782 "Flarespace CRL bunk windows leaking"** (2022): spray front to back when washing; drain holes at the bottom.
- **#51874 "Two-person bench in factory fittings"** (2016): cutting down a factory bench (Sprinter).

## Round 74 (2026-12-02, 12:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 381–384. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#105532 "House electrical ground"** (2021–22): tie the DC-DC's grounds together to the nearest chassis bolt, as long as the source battery's negative is also on the chassis.
- **#140723 "Victron DC-DC triggered by a battery charger"** (2025): a charger on the starter battery raised its voltage enough to trigger a voltage-sensing DC-DC, which then cycled on and off; an engine-run (D+/ignition) enable stops it.
  - **For this build:** your Orion is enabled by Engine Run (v73), so a tender won't trigger it.
- **#111846 "Downsizing a solar charge controller"** (2022): MPPT controllers limit their own output when over-paneled, but run hot at their limit; mount with air around them.
  - **For this build:** the Rover 30 A has plenty of headroom for 200 W.
- **#120154 "Electrical system design for review"** (2023): keep gear off the floor in case of water; 400 W of solar refilled 8 kWh by 10 am with DC loads only.
- **#76270 "Inverter or inverter/charger?"** (2019): many find a small inverter or 12 V laptop charger covers real needs; a cheap laptop brick on a solar input can fake sun for shore charging.
- **#68021 "Cleaning solar panels"** (2018): diluted dish soap, squeegee and hose every few months from a step ladder; a microfiber mop reaches across.
  - **For this build:** with the panel on the pop-top cap, clean it with the top down, from a ladder.

**Fridge**
- **#62382 "Running the fridge all the time"** (2018): leaving it on costs 7–14% overnight, which solar replaces; turned off, prop the door open and wipe it dry or it grows mold.
- **#72156 "Frozen fridge in winter"** (2018): in an unheated van at 0–10 °F, the fridge contents froze, since a compressor fridge can't heat; cans can burst.
  - **For this build:** see the new backlog item.

**Structure and 80/20**
- **#124023 "Fixing floor creak"** (2023): Hein's rule is something soft between all rigid materials; camper-shell seal tape on the joists; VHB tape.
  - **For this build:** matches the v117 creaks note.
- **#132242 "Anchoring 80/20 to the floor"** (2024): longer bolts and big washers through the factory tie-downs held one owner's whole frame; T-nuts pressed into the subfloor's back.
- **#132247 "20 mm extrusion for a full build?"** (2024): 20-series is too light for a van-width bed; 1″ and 1.5″ profiles with cross braces every foot were plenty.
  - **For this build:** your 15-series is well within this.
- **#137361 "80/20 T-Matic connectors"** (2025): screw into the end of a bar for flush joints where a bracket won't fit.
- **#86419 "Removable wheel-arch water system"** (2020): 250 lb of water at 10 g is 2,500 lb; pocket-screwed ply isn't tough enough; bolt or strap to the D-rings and wall.
- **#70728 "T-slot linear guide for a bed"** (2018): heavy drawer slides for a rock-and-roll bed.
- **#101402 "Happijac chain rattles"** (2021–25): an HDPE or Delrin block behind the chain stops the rattle.
- **#116720 "Magnets for window covers over plastic trim"** (2023): 20 lb block magnets hold through ⅛″ plastic trim; or a screw head behind the trim for the magnet.
  - **For this build:** applies to the cab curtain and window covers on plastic trim (v122).
- **#116038 "Sound absorbing for a home office"** (2022): window covers make the biggest difference; moving blankets for calls; uncovered Thinsulate absorbs noise.

**Heat**
- **#113814 "Espar in the slider footwell sideways"** (2022): heaters have allowed tilt limits; the glow plug must stay up or fuel pools.
  - **For this build:** set the Hcalory on level ground at camp.

## Round 75 (2026-12-02, 1:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 385–388. Vehicle-specific Sprinter details are marked.

**Condensation and insulation**
- **#144541 "Condensation"** (2025–26): one cold, wet ceiling panel near the front despite a fan on low; drawing dry outside air into the heater helps; the windshield cover is often the weak, loose-fitting spot; small fans moving air into corners stop condensation in cupboards.
  - **For this build:** your outside heater already blows in drier outside air (v114).
- **#109924 "Insulating the remaining hot spots"** (2022): an IR camera showed the top of the rear doors and the slider's window frame as cold spots; pull Thinsulate strips through with an electrical fish tape rather than foam, which plugs before filling.
  - **For this build:** see the new backlog item.
- **#102723 "Window covers"** (2021): XPLR covers well reviewed; interior windshield covers left the cab an oven in 105 °F, so exterior covers do better in heat; DIY layers of Sunbrella, Reflectix and Thinsulate with sewn-in fishing magnets.
- **#63880 "Heat-control window films"** (2018): house window films turn van glass into a mirror at night; automotive film only.

**Electrical and solar**
- **#143415 "House battery not recharging"** (2025–26): zero volts on the house side of an isolator meant an open circuit or a house negative not tied to the chassis.
- **#132866 "Solar array calculations"** (2024): panels in series should match; a small battery bank won't run a 12 V AC; cool only the sleeping area.
- **#68359 "Copper bus bars between close components"** (2018): a 1 × ¼″ copper bar carries about 190–400 A depending on allowed heat; flattened copper pipe works.
- **#115368 "Drilling through a rear tie-down"** (2022–23): use the Sprinter's booted floor hole under the driver's seat; a small inverter off the van can feed an AC charger at the rear instead of heavy DC cable.
- **#75760 "Wiring a MaxxAir fan"** (2019): run new fused wire rather than tapping a lighter socket; fuse near the source.

**Water and propane**
- **#76363 "Mounting copper propane tubing"** (2019): rubber-lined P-clamps, insulation where it passes cabinets, a shutoff at the tank and one per appliance; UK requires a stainless pigtail between bottle and regulator.

**Structure and interior**
- **#102527 "L-track flooring"** (2021–22): L-track for seats needs through-bolts with big washers or a backing plate, not rivnuts; rivnuts held cargo track for tens of thousands of dirt miles.
- **#67532 "Platform panel bed feedback"** (2018): 11-gauge steel rails on five 5/16″ PlusNuts per side carried two adults over a child's bed below.
  - **For this build:** the upstairs bed's own fixings belong to CCV; ask what load their bed is rated for.
- **#89710 "Steps to climb into a platform bed"** (2020): fold-down marine steps or a slide-out step on drawer slides.
- **#125911 "Fridge location"** (2023): a fridge by the slider is easy to reach from inside and out.
- **#119637 "Peel-and-stick flooring"** (2023): the adhesive fails in van heat; test a piece at 120 °F first; one-piece sheet holds better than tiles.
- **#122473 "Silencing the awning crank"** (2023): use the maker's crank clips; foam or a sock stops the rattle.
- **#111174 "Diesel heater under the passenger seat"** (2022): four different Sprinter seat-base shapes.
- **#67878 "Cutting the exhaust for under-van space"** (2018): rerouted exhausts need shielding from tanks and debris; side exits are illegal in some places.

## Round 76 (2026-12-02, 2:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 389–392. Vehicle-specific Sprinter details are marked.

**Child safety**
- **#108844 "Bizarre Sprinter baby car seat"** (2022): a YouTuber's baby seat on a box between the front seats; owners were unanimous that a child seat belongs only on a certified vehicle seat, installed correctly.
  - **For this build:** matches the car-seat note (v76): your son's seat stays on the factory bench.
- **#94044 "Plastic molding to avoid sharp corners"** (2021): adhesive plastic corner guards (McMaster 1103A83, Outwater) soften the corners of cabinets where three surfaces meet.
  - **For this build:** see the new backlog item.

**Ventilation and condensation**
- **#133644 "Strange MaxxAir behavior"** (2024–26): an exhausting fan feels like little airflow underneath but moves plenty; if it gets quieter when you open the slider, it needs more inlet area; two fans in the same direction don't add much.
- **#138654 "Fresh-air intake side vent"** (2025): put intakes low, near the bed, on the line to the exhaust fan; one owner planned an HRV.
- **#101338 "Separate air intake for the MaxxFan"** (2021): ASHRAE suggests about 7.5 cfm per person overnight; horse-trailer vents for rear doors; don't put a floor intake near heater exhaust.
  - **For this build:** your slider floor vents are away from the heater exhaust at the rear corner, but check the wind direction at camp.
- **#52175 "Window insulation"** (2016): Low-E sewn into fabric makes good shades; carriage-bolt "buttons" above windows hold cotton-and-Reflectix curtains.
- **#141450 "More insulation questions"** (2025): for a work van, a 2–4 kW diesel heater warms far more than insulation; partition the cab.

**Electrical**
- **#146770 "Free electrical sizing tool"** (2026): vanpowercalc.com sizes battery, solar, wire and fuses; voltage-drop % is end to end (both conductors), the ABYC convention.
  - **For this build:** matches the v126 branch-circuit note.
- **#145862 "Lithium house batteries"** (2026): Battle Born no longer recommended after a safety thread; check cell balance in the app as an early warning; buy from a maker likely to honor the warranty.
- **#114048 "Battery temperature in the Cerbo GX"** (2022): external temperature sensors on a terminal read 5–7 °F warm; batteries run 3–4 °C above van air; one owner set charging cutoff to 4 °C.
- **#98950 "Electromagnetic drawer locks"** (2021): magnetic locks powered only while driving hold drawers shut on hard stops; about 100 mA each.
  - **For this build:** an alternative to the slam latches (v66) if they prove fiddly.
- **#109698 "Routing solar panel cables"** (2022): run cables in the air gap under the panel with UV-rated cable mounts; one double gland for several panels.
- **#72612 "Bench-powering a DC fridge"** (2019): a laptop power supply runs a DC fridge in the shop.

**Water, propane, body**
- **#80189 "White stuff on water lines in the tank"** (2019): white film on tubing was limescale or assembly residue, not growth; use potable-rated tubing below the waterline.
- **#32269 "Propane system corrosion"** (2014): the under-van propane hose ends rotted from road salt; inspect fittings yearly.
- **#82809 "Side moulding clips leak"** (2020): Sprinter trim clips let water in; newer clips have rubber seals (Sprinter part 910-991-00-00).
  - **For this build:** check the Transit's side-trim clips during a hose test.
- **#139690 "Hiding factory wires"** (2025): most leave the OEM harness alone and run panels under it; label wires if you must reroute.
- **#77460 "Slider door tent"** (2019): awning side walls make a room off the slider.

## Round 77 (2026-12-02, 3:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 393–396. Vehicle-specific Sprinter details are marked.

**Crash safety**
- **#110188 "Is there a safe fridge slide?"** (2022): fridge slides hold the fridge by its handles on small bolts, which could rip out at 10–20 g; a rated strap over the body, or a plate riveted to fridge and slide; a 4 g static test roughly stands in for a crash on tough metal structures.
  - **For this build:** see the new backlog item for the BF65 in its bay.
- **#54398 "Sleeping four in a low-top 144"** (2017): E-track deck beds; a kid on the front bench; a 14″ roof vent is the minimum for four people.

**Heat**
- **#107152 "Diesel heater fuel pump location"** (2022): put the pump close to the heater to keep the suction line short and avoid bubbles; pumps are sensitive to mounting angle; follow the manual's line lengths.
- **#70437 "Noisy Espar fuel pump"** (2018): a thick rubber mount, not over-tightened, a 90° bend in the hoses near the pump, and Thinsulate in nearby cavities cut the ticking.
  - **For this build:** matches the v94 noise note for the Hcalory's pump.

**Electrical**
- **#135333 "B2B charging"** (2024–26): Mercedes allows about 80 A of extra alternator draw on a 250 A alternator; the Orion's smart-alternator mode works well with a Sprinter; a trickle output from a MultiPlus can trigger an Orion's voltage auto-detect.
  - **For this build:** your 50 A Orion on Engine Run stays within Ford's guidance (v73).
- **#81746 "Dielectric grease on connections"** (2019): a thin film on tinned lugs keeps corrosion out; it's squeezed out of the contact itself.
- **#142015 "EcoFlow LFP limits"** (2025): batteries in parallel report SOC that drifts a few percent apart; normal.

**Water**
- **#123576 "Potential water system"** (2023): too many filters become maintenance items; removing chlorine with carbon invites growth; carry spare filters and O-rings; a bad fill once left a petroleum smell.
  - **For this build:** your simple jug system avoids most of this.
- **#97422 "Pocket water hose"** (2021): expandable hoses are low-flow and puncture easily; ½″ white drinking-water hose with brass ends lasts.
- **#99988 "Passing a ½″ hose over the wheel well"** (2021): a tank vent should rise 8–10″ above the tank so it doesn't slosh out (Sprinter frame holes).

**Insulation and condensation**
- **#114932 "Fully covering windows in a passenger van"** (2022): loose window covers leave a still air gap where condensation forms; glue foam in close or cover with a panel.
  - **For this build:** used in v129's insulation note.
- **#107227 "Closed-cell foam on the ceiling against condensation"** (2022): condensation inside walls is rarely a real problem; a continuous Low-E layer under the roof, which is thinner than the walls.
- **#126480 "Re-using factory floor trim after insulation"** (2023–24): the OEM step trim can rise ¼–½″; cork layers under the factory floor; heating film under the top layer for shore-power winter trips.
- **#53763 "Keeping the floor removable"** (2017): one owner regretted designing for a removable floor; L-track that must hold in a crash goes through the steel with Unistrut backing.

**Interior**
- **#126162 "Wood or metal for a bed frame?"** (2023): ½″ Baltic birch is enough for most cabinets; joints fail before panels do.
- **#120559 "Stretchy window screens"** (2023): sock-style screens over the front doors with a strap round the mirror; rain guards let the windows stay half open in rain.
  - **For this build:** matches the front door screens (v86).
- **#105062 "Dometic stove nightmares"** (2021): some stoves aren't rated above 4,500 ft; check altitude limits before buying.
- **#66484 "PlusNut/RivNut"** (2018): 1/4-20 PlusNuts push into many factory holes (Sprinter).

## Round 78 (2026-12-02, 3:55 PM PT): 18 threads
Source: forum 5 sorted by views, pages 397–400. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#109242 "Chassis ground placement"** (2022): the chassis ground goes on the load side of the shunt, never the battery post, or chassis-grounded loads go uncounted.
  - **For this build:** matches v110 and v117's notes.
- **#124969 "Battery dropping to 10 V when connected"** (2023): a lithium BMS can trip when an inverter's capacitors charge at switch-on; pre-charge the inverter or use its remote off rather than the battery switch; test each battery alone.
- **#104687 "A well-thought-out electrical system"** (2021): a relay switching an inverter's supply can weld shut from the inrush; switch the inverter off by its own control instead.
  - **For this build:** turn the 2,000 W inverter off at its switch before the battery switch.
- **#143167 "How hot should a 12 V plug get?"** (2025): lighter-style sockets are good for about 6 A continuous (9 A with a good locking Blue Sea one); a plug hot enough to burn means poor contact; use Anderson PowerPoles.
  - **For this build:** matches the fridge-circuit note (v83).
- **#86176 "12 V power port comparison"** (2020): USB adapters in a lighter socket can overheat and make RF noise; hard-wire a USB-C outlet.
  - **For this build:** matches v87's hard-wired USB-C.
- **#81654 "Renogy 12–12 DC-DC 40 A"** (2019–20): match the charger's absorb and float to the battery maker's figures.
- **#129301 "Rocker switch and relay for a water pump"** (2024): a relay coil can draw up to 1 A all the time; a 15 A rocker can switch a pump directly.
  - **For this build:** your lit pump switch handles the Shurflo directly.
- **#115825 "LED lights for the slider and rear doors"** (2022–23): the van's body module turns door lights off after about 15 minutes; wire to the door circuit, not the "on" side.
- **#149088 "Show us your control center"** (2026): panels held by magnets for access; a battery-combiner switch for jump-starting from the house bank; Starlink on a schedule.

**Heat**
- **#90969 "Espar heater exhaust"** (2020): keep the exhaust under about 6–6½ ft (the kit's 2 m), sloped down, with a drain hole at any low point, since condensation can freeze and clog it.
  - **For this build:** see the new backlog item for the Hcalory's exhaust extension.

**Roof and body**
- **#105265 "Shoveling off the roof rack"** (2021): a foot of snow on a big roof is ~750 lb; clear it before driving so it doesn't fly off; don't sweep a cold glass hatch.
  - **For this build:** clear snow off the pop-top cap before driving, and never raise the top with snow on it.
- **#94832 "Gap under the fan frame"** (2021): shim between roof and frame so screwing down the fan doesn't dish the roof.
- **#59700 "Roof penetration device"** (2017): add cord grips to a solar gland for extra cables.
- **#72969 "Fan wind noise while driving"** (2019): a non-original cover hissed at 20–30 mph; check it seals and doesn't rattle.

**Interior and kids**
- **#89517 "Foldable seats for kids"** (2020): crash-tested L-track floors and seats (AMF-Bruns, Van Evolve, Transit seats).
- **#142291 "Upper cabinets: inside lip?"** (2025): everything shifts when driving; a lip or notched drawers that lift to open.
- **#114379 "Bed leveling ideas"** (2022–23): leveling bolts at each corner set with a Level Mate app; sleep head-high across a crowned street.
- **#115487 "Ceiling panel attachment points"** (2022–23): rubber washers between ply and ribs; run walls up past the ceiling edge so the seam hides; a Transit ceiling in twin-wall polycarbonate on four bolts (Orton).

## Round 79 (2026-12-02, 4:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 401–404. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#114892 "Where to add a 12 V fuse panel"** (2022): treat bus bars as extensions of the battery terminals; run the inverter's big cables as short and direct as possible; never stack lugs on a terminal.
- **#116079 "General electric question"** (2022): close positive and negative bus bars are fine at 12 V if every bare positive is booted; one owner measured 20–30 W lost across a Blue Sea switch at 1,500 W and found a brand-new 350 A switch running hot.
  - **For this build:** the v116 load-and-feel check catches a hot switch.
- **#127946 "Review my main electrical system"** (2024): a solar breaker must be DC-rated above the panels' open-circuit voltage; 10 AWG is too small for 40 A from a controller (4–6 AWG for 60 A by ampacity); 30 A is small for a 400 Ah bank.
  - **For this build:** v118's 8 AWG on a 40 A fuse for the Rover 30 A matches; check the solar breaker's DC voltage rating.
- **#140674 "Two LiFePO4 banks in series and parallel"** (2025): series-parallel needs identical batteries; a balancer keeps 24 V strings even.
- **#75815 "Victron controller temperature compensation"** (2019): lithium doesn't need temperature compensation; Victron gear shares temperature over Bluetooth VE.Smart networking.
- **#77704 "Wiring run placement"** (2019): fuse as close to the source as possible, at both ends where there's a source at each end.
- **#52524 "Airtronic D2 off the starter battery"** (2016): a D2 draws under 2 A running; a well-charged house battery matters more.
- **#71619 "600 W solar install"** (2018): at least four tabs per panel, two front and two back, on Hein's 80/20 rack.
- **#66161 "12 V LED dimmers"** (2018): wireless remote dimmers that pair several switches to one receiver.

**Heat and winter**
- **#51760 "Cold-weather prep: water and diesel"** (2016): water fills are often shut off in winter; carry 3 gal jugs; winter diesel has anti-gel, but summer fuel carried into cold can gel.
  - **For this build:** matches v111 (anti-gel at fill-up).
- **#83929 "Espar S2 harness damage"** (2020): the fuel-pump plug is a Hirschmann connector; the pump wire can be shortened, but not the CAN-bus line.

**Water**
- **#127600 "Two plumbing systems or one?"** (2023): jugs for drinking water, a separate tank and pump for an outdoor shower; jugs fill anywhere.
  - **For this build:** your single jug system suits weekend trips.
- **#75689 "Glass water jugs?"** (2019): don't use glass in a van; stainless Corny kegs are an alternative.
- **#107794 "Water flow count"** (2022): flow meters or lid sensors to track keg water.

**Interior and body**
- **#142474 "Removing the B-pillar foam"** (2025): Mercedes says the foam blocks above the B-pillars help prevent roof collapse in a rollover; only remove them if a bulkhead replaces them (Sprinter).
  - **For this build:** check what's above your Transit's B-pillars before removing any foam or bracing.
- **#88693 "Treat all wood?"** (2020–21): seal all plywood and MDF against condensation and leaks; formaldehyde-free sheet goods for interiors.
- **#126679 "Bulk alternative to 3M 90"** (2023): Thinsulate needs very little adhesive; spray both sides and let it tack.
- **#98956 "Wood ceiling with gaps"** (2021–22): cedar slats on rivnuts with black tape behind the gaps.

## Round 80 (2026-12-02, 5:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 405–408. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#107108 "Battery monitor screen for a Renogy battery"** (2022): Renogy's Bluetooth batteries have no wired port for a display; owners use Renogy's shunt-based monitor (~$85) or an inexpensive tablet running the app as a wall display.
  - **For this build:** see the new backlog item.
- **#101868 "Electrical system review"** (2021): leave fuses out and power up one circuit at a time when commissioning; MRBF fuses on the battery posts plus main and branch fuses.
- **#108881 "Electrical system redesign"** (2022): a temperature sensor and relay to stop all charging below freezing; fuses on both sides of a Cyrix relay; an inverter pre-charge circuit.
  - **For this build:** the Renogy's self-heating handles the cold-charge cutoff (v121).
- **#139971 "Black 80/20"** (2025): black anodized extrusion holds up inside; buy samples first.
- **#48773 "Drilling 80/20 for anchor fasteners"** (2016): clamp aluminum firmly (drills grab it), use cutting fluid; a stepped bit drills the 21 mm anchor hole cleanly.

**Heat**
- **#111965 "H12 factory heater at altitude"** (2022): Sprinter's H12 is an engine pre-heater that runs 45 minutes at a time, not a camping heater; Espar's B2 petrol heater is rated to 18,000 ft.

**Fridge and water**
- **#115809 "Fridge insulation and venting"** (2022): more insulation on one side gives diminishing returns; venting matters most; a fan pulling air over the condenser; keep the fridge full.
  - **For this build:** matches v71's bay fan and v101's foam.
- **#72599 "Broken water tank"** (2019): a cheap 30 gal tank cracked sitting on a lift's sharp edges when full; spread the load on plywood.
- **#27094 "Water tank vents"** (2013): marine clamshell vents (Perko) for tank vents.

**Insulation and condensation**
- **#49429 "Insulate over weep holes?"** (2016): Thinsulate over weep holes still lets water through; never add a second vapor barrier inside the metal shell, or you trap moisture.
  - **For this build:** matches v129's note to keep drain holes clear.
- **#136397 "Insulating wheel wells"** (2024): Thinsulate or XPS plus carpet over the wells; Low-E needs an air gap to work.
- **#105297 "Reflectix on wall panels?"** (2021): Reflectix against metal conducts; it only works with an air gap; stuff cavities with Thinsulate instead.
- **#79694 "Degreaser before insulating"** (2019): citrus degreaser, then let the metal dry fully before adhesive.
- **#108373 "Water under the floor"** (2022–23): light rust around Sprinter tie-down recesses from mopping water seeping under the floor; test leaks in real rain.
  - **For this build:** don't wet-mop the cargo floor until its edges are sealed (v89).
- **#143605 "MaxxFan Dome under solar panels"** (2025): dome fans leak in rain; a low-profile Lemans vent fits under panels; put a window or vent by your head for cross-ventilation.
- **#132643 "Laptop cooling"** (2024): laptops throttle before they're damaged; clean the fan paths.

**Interior**
- **#137941 "Self-latching counter cover"** (2025): spring catches let go over bumps above the rear axle; use positive-engagement latches such as toolbox latches.
  - **For this build:** matches the slam latches and counter lock (v66).
- **#55816 "Floor penetrations"** (2017): paint cut edges, grommet or split tubing, then seal.

## Round 81 (2026-12-02, 6:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 409–412. Vehicle-specific Sprinter details are marked.

**Heat**
- **#108491 "Espar S2 not working below 5 °C"** (2022): two heaters on the same fuel line both failed with fuel-supply errors when the outside temperature fell; cold fuel lines and tanks (gelling, water in the fuel) were the likely cause, worse overnight.
  - **For this build:** see the new backlog item: your Hcalory's own small tank sits outside.
- **#87814 "Espar fuel pump mounted at under 15°"** (2020): the dosing pump must slope 15–35° (outlet up) or air bubbles starve it, giving smoke and poor burning; run kerosene through to burn off carbon.
- **#139349 "Canadian diesel heater (PHP)"** (2025): an owner logged 15,000 hours on a D2 with two blower replacements (rated about 5,000 h each).
  - **For this build:** v124 put blower wear at 1,000–3,000 h; this owner saw closer to 5,000.
- **#72471 "Planar heaters adjusted for altitude"** (2019–20): Planar's high-altitude models self-adjust to about 8,500 ft.
- **#149194 "Espar heater demystified (CAN bus)"** (2026): an ESPHome controller decodes Espar's CAN bus for Home Assistant.

**Electrical**
- **#112331 "Inverter alarm"** (2022): an inverter that only starts with solar connected pointed to its capacitors tripping the BMS, a battery discharge limit too low for the inverter, or a loose, thin connection (0.02 Ω drops 2 V at 100 A).
  - **For this build:** used in v133's switching-order note.
- **#99508 "Electrical help!"** (2021): an inverter that turns on and straight off: run it directly from the battery, not through a fuse panel, and look for a voltage dip at switch-on.
- **#80203 "Adding another battery"** (2019): induction cooktops draw near their rating on an inverter; 1,450 W on max from two 100 Ah LiFePO4 worked.
- **#87856 "Overwhelmed with wiring research"** (2020): split it into shore power, DC-DC, solar, battery, and DC loads, each with its own protection.
- **#64215 "Auxiliary battery cooling"** (2018): batteries under the hood hit 120 °F in southwest summers; inside or under the van is cooler.
  - **For this build:** your Renogy inside on the wheel well is better placed.
- **#125161 "Wiring through the floor without drilling"** (2023): the boot under the Sprinter driver's seat takes more wires with a new zip tie; existing grommets behind the wheel wells.
  - **For this build:** check what pass-throughs the Transit's floor already has (v98).
- **#69571 "Damaged solar panel"** (2018): a drill nick into a cell: test Voc and Isc against a good panel; disconnect and cover it if it heats.
- **#52154 "Fantastic Fan issues"** (2016): test with a real load, not an LED; some fans won't run until damp dries out.

**Insulation and interior**
- **#80390 "Spray foam insulation"** (2019–20): don't spray-foam the sills, which have drain holes, or behind leaky body moulding (Sprinter).
- **#109408 "Ceiling panel and upper cabinet mounting"** (2022): spread upper-cabinet loads with longitudinal rails between ribs; pad cabinet corners at head height.
- **#46872 "Leatherette for wall panels"** (2016): vinyl or Tolex wipes clean.
- **#94763 "Fold-down wall seats"** (2021): crash-rated foldaway seats with belts (Freedman, Suburban Seats).
- **#105352 "Dog shelf"** (2021): a kennel on a cushioned bed; a roof vent matters for a pet in back.

## Round 82 (2026-12-02, 7:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 413–416. Vehicle-specific Sprinter details are marked.

**Electrical and solar**
- **#145045 "Simple solar setup"** (2025): one owner's 200 W of panels rarely make more than about 100 W; solar can produce almost nothing for days in bad weather or shade; work out daily loads first, then size; a DC-DC charger covers the gaps.
  - **For this build:** see the new backlog item for the solar note's expectations.
- **#84220 "Electrical diagram critique"** (2020): a 2,000 W inverter pulls about 200 A, so 2/0 and a 300 A fuse; feeders from a 250 A main fuse each need their own smaller fuse.
- **#115686 "MultiPlus 12/2000 humming"** (2022): a loud hum with no load may be the mounting panel amplifying it, a loose part, or a faulty unit.
- **#85980 "House battery charging issue"** (2020): an isolator solenoid that stops charging; check its D+ signal, then its output.
- **#75041 "Adding lithium batteries later"** (2019): batteries of different ages share load unevenly; add the second one while the first is still young.
- **#45245 "Shunt wire length"** (2016): the shunt's sense wires can be shortened; shorter is more accurate.
- **#104264 "MaxxFan installed in the wrong position"** (2021): a fan frame over a roof rib bends; use an adapter or aluminum flat-bar shims, not butyl as a shim (Sprinter roof).
  - **For this build:** CCV handles the cap fan's mounting.
- **#67920 "Two fans or one?"** (2018): a floor inlet is cheaper than a second fan and saves roof space for solar.

**Heat**
- **#62805 "Espar ducting through rain-gutter downspout"** (2018): aluminum or galvanized downspout under cabinets; never PVC, which melts.
- **#120079 "Floor heating"** (2023): hydronic floor loops via an Isotemp add thermal mass; complex for a van.

**Water and tanks**
- **#73558 "How low can a water tank hang?"** (2019): no lower than anything factory, such as the fuel tank, and not where it hurts the approach angle.
- **#66934 "Propane tank and detector"** (2018): vent the locker to the outside from the bottom; put the detector low in the living space, outside the locker.

**Structure and interior**
- **#116390 "Attaching a galley cabinet to the wall"** (2023): PlusNuts in the wall and the base bolted to the D-ring points; a backer plate and through-bolt where reachable; a crash video showed why.
- **#107710 "Building with extruded aluminum"** (2022): a diagram of Sprinter floor tie-down positions; brackets at the D-ring points and PlusNuts at the walls.
  - **For this build:** matches your anchor method (v62), still waiting on your measurements.
- **#92551 "Canvas for paneling?"** (2020): only one vapor barrier; plywood and latex paint breathe, oil paint and vinyl don't.
- **#100247 "SikaFlex vs fibreglass for roof gutters"** (2021): flexible adhesive sealant or Eternabond tape, not rigid fibreglass.
- **#85373 "Roof awning on a low-roof Sprinter"** (2020–24): Fiamma's roof-mount awnings don't sit right on low roofs without a rack.
- **#63321 "Space above the slider glass"** (2018): light storage for headlamps, gloves and leashes; keep weight off the door.

## Round 83 (2026-12-02, 7:55 PM PT): 18 threads
Source: forum 5 sorted by views, pages 417–420. Vehicle-specific Sprinter details are marked.

**Water**
- **#96069 "House water pump noise"** (2021): a pump cycling every few seconds with taps off after de-winterizing: a leak, cracked fittings from a freeze, a holed diaphragm or a leaking check valve; an accumulator smooths it.
  - **For this build:** matches v127's pulsing-pump note.
- **#84263 "Grey water tank advice"** (2020–21): small rotomolded tanks between axle and spare; plastic welding to modify; where to dump an electric-valve grey tank.

**Heat**
- **#127277 "Espar muffler orientation"** (2023): mount the muffler inline with its drain dimple down; drill a pinhole at any low point for condensation.
  - **For this build:** matches v132's exhaust note.
- **#72524 "Glow plug for an Espar D2"** (2019): genuine glow pins only; Espar warns non-brand plugs can damage the controller.

**Electrical**
- **#137420 "Stacking 12 V lithium batteries"** (2025): LiFePO4 needs no active cooling; the rack must hold the batteries in a crash and survive vibration; nothing conductive near the terminals.
  - **For this build:** see the new backlog item for the Renogy's hold-down.
- **#137720 "Orion-Tr 30 A non-isolated"** (2025): the Orion-Tr runs hot and gives about 25 A; its engine-detect mode can be fooled by a battery charger; the newer Orion XS is better.
  - **For this build:** your XS on Engine Run avoids both problems (v73).
- **#92609 "Wire sizing and ground for alternator charging"** (2020): with a chassis-grounded system, only the positive run counts for voltage drop; the chassis carries the return.
- **#125360 "A decent small inverter"** (2023): small pure-sine units with external fuses; a mini fridge needs well under 800 W.
- **#69067 "Solar, house batteries, lithium concerns"** (2018): lithium needs a proper charge profile and no charging below freezing; use a DC-DC rather than charging straight off the alternator.
- **#72226 "Inverter with no transfer switch"** (2018): run shore power and inverter outlets separately; a 15 A breaker after the inverter; GFCI first in the string.
- **#88991 "Battery life"** (2020): a relay alone never fully charges a battery; a 3-stage charger does.
- **#48839 "Multiple battery connections"** (2016): MRBF fuses on 2-fuse buses; carry spare fuses; support heavy cables so they don't bounce on terminals.
- **#123622 "10K AC vs two MaxxFans"** (2023): fans only get a couple of degrees below outside; in Arizona summer they're nearly useless; prewire for AC if you might add it.
- **#64518 "12 V fan recommendations"** (2018): Caframo Sirocco and Hella clip fans draw ~0.5 A for night air circulation.
  - **For this build:** a small clip fan upstairs helps on warm nights.

**Body and interior**
- **#74894 "Roof leak, 2017 NCV3"** (2019): a factory roof plug lost its seal after adding solar weight; lap sealant or 3M 4412N tape over it (Sprinter roof).
- **#99938 "Windows on a bed-liner-painted van"** (2021): adhesive won't bond to polyurethane bed liner; cut it back to paint at the flange.
- **#74273 "Vinyl planks for walls?"** (2019): vinyl plank is heavy (60 lb per 40 sq ft) and sags off vertical surfaces; thin tongue-and-groove wood is lighter.
- **#66366 "Preventive conversion checklist"** (2018): seal any wood behind panels, especially around roof vents.

## Round 84 (2026-12-02, 8:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 421–424. Vehicle-specific Sprinter details are marked.

**Heat**
- **#105024 "Espar S2 D2L always restarting"** (2021–22): the controller reset every time heat was requested; the cause was a portable power station that couldn't supply the glow plug's start-up current despite its 25 A rating; on a real battery it ran fine at 0 °F.
  - **For this build:** see the new backlog item: the Hcalory's start-up draw needs a solid feed.
- **#73609 "D2 with high-altitude pump: three starts every time"** (2019): white smoke and failed starts until the glow screen and its small air hole were cleaned (7 mm tap to pull the screen, torch to burn it clean).
  - **For this build:** matches v124's service note.

**Electrical**
- **#137073 "MaxxFan parasitic draw"** (2024): a MaxxFan draws about 0.1 A on standby to listen for its remote; small, but worth switching off for storage.
  - **For this build:** v121's storage note says to switch loads off at the fuse block.
- **#107070 "Strange solar/inverter issue"** (2022): after moving a shelf, the inverter faulted; inspect the inverter's terminals for stress damage after moving gear.
- **#123416 "Chargers keep tripping breakers"** (2023): screw terminals without ferrules heat up and trip cheap breakers early; a DC-DC draws more input current when input voltage sags; Stinger breakers fail; use Blue Sea or Bussmann.
  - **For this build:** matches v85's note on fuses over cheap breakers at CCP2.
- **#85943 "BMV-700 settings with solar and alternator"** (2020): trust the shunt monitor over a charger's display; set charged voltage 0.2–0.3 V below float; it resyncs at full.
- **#104324 "Victron multi-fuse holder"** (2021): poor reviews; MEGA/ANL interrupt ratings are low; MRBF for big circuits, Blue Sea SafetyHub for mixed loads.
- **#133015 "Solar advice"** (2024): flexible panels degraded quickly for several owners; rigid panels last longer.
  - **For this build:** your rigid 200 W panel is the durable choice.
- **#87632 "Lithium charging considerations"** (2020): a lithium bank on a Sprinter alternator needs a DC-DC; Sprinter's guidance limits added draw.
- **#66915 "Charging the starter battery from the house"** (2018): a combiner's momentary switch gives a short emergency jump from the house bank.

**Water**
- **#80872 "Two water pumps?"** (2019): two pumps can share a tank outlet; add a check valve on a hand pump so it doesn't let air in.
- **#127340 "Insulating outside tanks"** (2023): a tank-heater pad's thermostat failed and ran it hot on a nearly empty tank; add a second, well-placed thermostat.
- **#115011 "Water system help"** (2022): an indoor propane locker must be airtight with two vents to outside; vent-free water heaters add moisture and CO2.

**Interior**
- **#130731 "Fan install"** (2024): through-bolted roof fan with a backing frame; sheet-metal screws make it removable later.
- **#75186 "80/20 question"** (2019): tap 1503-LS end holes with a hand drill and tapping fluid.
- **#61781 "Window insulation"** (2017): Low-E or Thinsulate sewn into fabric.
- **#97179 "Bed leveling ideas"** (2021): park level with a LevelMate Pro and chocks; head on the high end.
  - **For this build:** matches v99's leveling note.
- **#106940 "Industrial felt for floor insulation"** (2022): felt absorbs water and molds after a spill; closed-cell polyethylene foam or neoprene instead.

## Round 85 (2026-12-02, 9:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 425–428. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#131929 "Victron inverter warning lights"** (2024): low-battery and overload warnings under a 1,300–1,800 W load; capacitor inrush only matters in the first seconds after connecting, so under load look for voltage drop in connections or the BMS limit.
- **#104923 "Is a BMS really needed?"** (2021): yes for LiFePO4; at minimum, low and high cell-voltage cutoffs and temperature cutoffs.
- **#122266 "Ground connection for the inverter on the bench"** (2023): an inverter/charger's chassis ground matters most when it can connect to shore power; bolt it to a frame grounded to the chassis.
- **#111664 "DC-DC charger wiring"** (2022): the chassis is fine as the negative return for a 20–40 A DC-DC input if the ground point is clean metal.
- **#72166 "An inverter to shrink alternator wire?"** (2018): a vehicle-powered inverter feeding a shore charger lets a long run use small wire, at an efficiency cost.
- **#128091 "SmartBMS as an alternator current limiter"** (2024): Victron's CL 12/100 limits alternator current by its fuse size; one owner returned it for the Orion XS because of its heat sinks.
- **#74759 "Paralleling cables"** (2019): two cables in parallel are fine if both land on the same fuse; don't fuse each leg separately.
- **#68305 / #76884 "Solar cable through the roof"** (2018–19): serviceable cable glands over glued boxes; seal with Dicor or VHB.
  - **For this build:** your CCV cap's prewire and gland questions go to CCV (v63).
- **#112594 "Southco vs RV Labs latches"** (2022): hidden latches hold drawers when fully engaged; RV Labs finger-pull latches judged nicer.
  - **For this build:** matches v66's slam latches.

**Water and propane**
- **#115640 "Water filler cap leaks"** (2022): a filler cap leaked while driving with a full tank; a valve after the filler or a better-sealing inlet; keep the vent separate.
- **#96466 "Propane solenoid valve"** (2021): a relay on D+ closes a propane solenoid while driving.

**Floor, structure, insulation**
- **#144693 "Drilling through the floor"** (2025): measure from the D-ring bolts, which show underneath; drill a small pilot first; avoid crushing box sections by drilling through two walls; the upfitter guide shows no-drill zones.
  - **For this build:** see the new backlog item.
- **#121910 "Regular plywood vs Baltic birch for the floor"** (2023): painted regular ply works for floors; Baltic birch for cabinets.
- **#98218 "Fastening 80/20 to factory bolt holes"** (2021): countersunk flat-head bolts through the slot, or bolts from below; VHB under the extrusion.
  - **For this build:** matches your U-bracket anchors (v62).
- **#74816 "Would this foam work?"** (2019): polyethylene foam is acceptable insulation; polyiso is best per inch.
- **#49125 "Insulation and sound-deadening order"** (2016): skin, a little deadener, Thinsulate, then Reflectix only over the inner panel openings.
- **#84753 "Galley opinions"** (2020): ready-made aluminum galleys or 80/20 design services.

## Round 86 (2026-12-02, 10:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 429–432. Vehicle-specific Sprinter details are marked.

**Fridge**
- **#105729 "Fridge wiring question"** (2021): a 12 V fridge that only ran when the battery was full, but ran fine on the inverter: voltage drop on the 12 V run; measure at the fridge with the compressor running; going from 12 to 8 AWG and a shorter run raised it from 11 to 13 V.
  - **For this build:** see the new backlog item.
- **#113246 "Fridge clearance requirements"** (2022): makers ask for about 3″ behind for convection when the compressor is off; with less, add a fan or ducting; one owner cut clearance to 1″ and added a 200 mm exhaust fan.
  - **For this build:** matches v71's bay fan with your ⅞″ gap.

**Heat**
- **#107496 "Espar M2 (D4L) white smoke at start-up"** (2022): fuel smoke for two minutes at start; two kerosene runs cleared it; check and replace the glow-pin screen and clean its vent.

**Electrical**
- **#92260 "Light switch blowing the fuse"** (2020): the switch goes only in the positive wire, between the fuse block and the first light; wiring it across positive and negative is a short.
- **#114847 "Magnum inverter with a small constant draw"** (2022): about 0.3 A when "off" came from search mode or a connected remote; check the manual's standby draw.
  - **For this build:** v133 says to leave the inverter off when not needed.
- **#77002 "Order of connecting the solar controller"** (2019): connect the battery first so the controller detects 12 V, then the panels; heat is the concern if it's left without a battery.
  - **For this build:** matches v118's service order.
- **#104627 "AC distribution panel"** (2021): Blue Sea says its AC breakers are single-direction; don't back-feed through a branch breaker.
- **#91995 "Lithium battery setup"** (2020): parallel batteries with separate BMSs share current unevenly; plan on 70–80% of the combined rating.
- **#64045 "Additional DC panel"** (2018): tap a house panel at the aux relay with a 70 A fuse; a battery selector switch picks the source.
- **#125927 "Resistive tank sensor stuck"** (2023): set a custom resistance range in the monitor; sensors gum up.
- **#95791 "300 W pure sine inverter"** (2021): follow the maker's grounding instructions so its protection works.

**Water, floor and roof**
- **#145098 "Routing fresh water"** (2026): a channel between two floor sections, covered by an aluminum strip, keeps PEX inside the warm envelope.
- **#119605 "Two water tanks"** (2023): drill a 1/8″ pilot through the floor first, then enlarge once it lands right; a heater turret plate as a single sealed pass-through.
  - **For this build:** supports the floor-drilling backlog item.
- **#64847 "Insulating a floor"** (2018): put rigid spacers wherever bolts or point loads go so foam doesn't crush; many find floor insulation matters less than walls and roof.
- **#101922 "Floor build"** (2021): road salt is the bigger rust risk than floor moisture; seal every underside hole.
- **#90843 "Fantastic Fan leaking after 3 years"** (2020): reseal the flange with Dicor lap sealant, not silicone, which stops later sealants bonding.
- **#99592 "Bedding"** (2021): sheets sewn into a sleeve over a topper, plus a duvet, roll up for travel.
  - **For this build:** handy for the crosswise bed and the upstairs bed.
- **#103175 "RVs with elevated rear beds"** (2021): few factory vans have a raised rear bed; most owners build their own.

## Round 87 (2026-12-02, 11:10 PM PT): 18 threads
Source: forum 5 sorted by views, pages 433–436. Vehicle-specific Sprinter details are marked.

**Bed and cabinets**
- **#87204 "Cheap tube-frame platform bed"** (2020): a metal bed frame works only while parked; strap it to the walls, and IMMI bunk restraints exist for sleeping while moving. Sleeping in a moving van is discouraged.
  - **For this build:** nobody should ride in either bed while driving; the slide-and-flip bed is already bolted to the 80/20.
- **#66853 "Counter-to-window gap"** (2018): run the counter into the window recess for depth (Graphite Dave did 3½″ on a Transit), or leave the gap with a 1″ backsplash; T-vent windows need that gap for airflow.

**Electrical**
- **#137534 "Shore charger only, no inverter"** (2025): above ~75 A an inverter-charger costs about the same as a charger alone; a 20 A charger barely helps a big bank or a DC air conditioner.
- **#114260 "Shutting off a DC-DC charger in the cold"** (2022): a manual breaker is easy to forget; a battery monitor's temperature relay (Victron BMV-712 with probe) can cut charging automatically. A breaker on the DC-DC input lets you switch it off.
  - **For this build:** check whether your battery has its own low-temperature charge cutoff; if not, plan on the relay.
- **#95189 "Shore breaker or AC main panel"** (2021): a double-pole shore breaker protects against a reversed neutral; ground the inverter chassis to a body ground point.
- **#85171 "Small 100 Ah system, no inverter"** (2020): match fuse and wire to each load's instructions (a fridge asking for a 10 A fuse and 12 AWG); a pure sine inverter if one is added later.
- **#117216 "Ground bolts under the driver seat"** (Sprinter, 2023): the builder guide says not to use safety-system grounds; a second post hides under components.
  - **On the Transit:** follow the Ford BEMM for approved ground studs; don't share an airbag or seat-belt ground.
- **#76769 "Charge relay and solar"** (2019): put a fuse as close as possible to each current source (aux battery, controller output).
- **#112627 "Why the solar negative isn't grounded"** (2022): many cheap PWM controllers switch on the negative side, so panel negative mustn't be tied to battery negative; check whether yours is common-negative.
  - **For this build:** check the solar controller manual for whether it is common-negative before tying any negatives together.
- **#68889 "Clean electrical wiring"** (2018): flexible ENT conduit with a pull string left inside, extra runs beyond what you need, and clear heat-shrink labels on any wire whose ends you can't both see.
  - **For this build:** matches v126's labels.

**Heat and insulation**
- **#137111 "Espar AS3 D2L undervoltage error"** (2024): fan-only worked but heat wouldn't start; switching to 10 AWG fixed it. The glow pin pulls 11 A+ at start and these heaters are sensitive to voltage drop.
  - **For this build:** matches v138's start-up current note.
- **#102172 "Heated floor as cabin heat"** (2021–22): warms feet, not the van; a forced-air heater is still needed. Espar diesel and gasoline units share most parts.
- **#114809 "Quick cab floor and firewall insulation"** (2022): mats over the cab floor and firewall, soft foam behind door panels, and batting behind the step-well covers (not on the bottom). A good window cover set helps most.
  - **On the Transit:** the cab-curtain note in v122 already covers the divider.
- **#70687 "Preparing sheet metal for adhesive"** (Sprinter, 2018): wipe with isopropyl, warm the sound-deadening mat before applying, 25% coverage is enough; leave the waxy rust-proofing in the lower rockers alone.
  - **On the Transit:** Ford also uses cavity wax low in the body; same advice.
- **#60568 "Thermal window for the cargo door"** (Sprinter, 2018): custom dual-pane RV windows need a flat wall, and the body curves.

**Water, fan and floor**
- **#53686 "Sink draining slowly"** (2017): 3/4″ tubing over 8′ with little drop air-locks; upsize, shorten, keep a steady slope, and vent near the sink.
  - **For this build:** the drain runs to a jug; keep it short and falling.
- **#143969 "MaxxFan wind noise"** (2025): mounted near the front edge, highway wind hits the cover's gap; a spoiler or fairing helps.
  - **For this build:** the fan sits in the CCV cap; check its position against the windshield airflow.
- **#47548 "Sealing holes in the floor"** (Sprinter, 2016): factory floor holes are sealed with gray foam and undercoat; seal any bolt holes for L-track.
  - **For this build:** see v139's floor-drilling note.

## Round 88 (2026-12-02, 11:58 PM PT): 18 threads
Source: forum 5 sorted by views, pages 437–440. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#136755 "Victron Orion DC-DC in a 2016 Sprinter"** (2024–25): DC-DC chargers derate when hot (Victron: 3% per °C above 40 °C); under a seat or in a closed box they need a fan; one owner's Sterling dropped to half power until he added a blower. D+ is Sprinter-specific.
  - **For this build:** the Orion XS sits in the cubby; check it has airflow and isn't in the inverter's exhaust. New backlog item.
- **#95672 "Compressor fridge drops other 12 V loads"** (2021): each compressor start made the lights blink and the diesel heater cut out; a worn, undercharged AGM and thin cables were suspected.
  - **For this build:** v140's fridge check now mentions this symptom.
- **#57310 "Aux battery under the seat?"** (Sprinter, 2017): lead-acid needs venting to outside; sealed batteries are fine inside in a box.
  - **For this build:** the LiFePO4 doesn't vent, but keep it in its restrained cradle (v137).
- **#110355 "Lighting wiring"** (2022): puck lights draw about 0.25 A each, so many can share one 10 A fuse on suitable wire; fuse blocks can cascade from a fused feed.
- **#130850 "EcoFlow 800 W alternator charger"** (2024): make sure any alternator charger stops when the engine stops, so it can't flatten the starting battery.
  - **On the Transit:** CCP2 with the engine-run enable already covers this.
- **#122842 "Laptop charging port"** (2023): USB-C PD adapters often quote combined output and reach full wattage only at 24 V input; keep a lighter socket under 7–8 A.
  - **For this build:** matches v87's 60 W-at-12 V outlet advice.

**Heat and insulation**
- **#81612 "Diesel heater intake routing"** (2019): under-van intakes get road spray; shield them, angle the end down, a coarse screen, and drain holes at low points (more important on the exhaust).
  - **For this build:** the Hcalory runs outside the van; keep its intake off the ground and out of splash.
- **#116909 "Espar glow pin removal"** (2023): the supplied sheet-metal socket can spread and slip; use a slotted deep socket or a 12 mm wrench with the burner open.
- **#128204 "Minicell on walls and ceiling"** (2024): ¼″ minicell is about R-1; fine as a thermal break with Thinsulate in the cavities, but some prefer a non-compressible break (fiberglass, hard EPDM).
  - **For this build:** v65's hard pads under anchors already follow this.

**Water**
- **#69036 "Water management"** (2018): carbon filters strip chlorine, so stored water can grow bacteria; drink from refilled city-water jugs or test chlorine; sanitize filters in storage.
  - **For this build:** matches v120's jug hygiene note.
- **#102044 "Gray tank: one port as inlet and outlet"** (2021): drains vapor-lock without a vent; an air admittance valve helps.

**Bed, cabinets and floor**
- **#55676 "Warping van body"** (Sprinter, 2017): allow a little movement where panels and furniture fix to the body; ¼″ ply on rivnuts has held fine.
  - **For this build:** v103's rib mounting with slotted holes covers this.
- **#129334 "Decked drawers with two bench rows"** (2019 Sprinter passenger, 2024–25): about 60″ from the bench frame to the rear trim on a 144; Gen 1 Decked fit after trimming.
  - **On the Transit:** measure your own space behind the bench.
- **#116341 "Finishing the rear floor edge"** (2023): aluminum angle with rounded corners, oak or Schluter trim at the raised floor's rear edge; leave access to the factory floor bolts at the sill.
  - **For this build:** matches v89's floor-edge note.
- **#119611 "Detachable 80/20 panel"** (2023): lift-off hinges, or a two-hole economy T-nut with a set screw in one hole so the threaded hole stays put.
- **#87474 "Bed for four"** (2020): two platform beds as bunks in a high roof; a fixed upper bunk with crawl room for kids.
  - **For this build:** your son sleeps upstairs with your wife; no change.
- **#129568 "Paint for plywood panels"** (2024): oil-based Kilz primer under an oil-based enamel has held up well on counters and panels.
- **#56611 "Electric awning hitting the slider"** (Sprinter, 2017): the awning arm brushed the open sliding door; check arm bolts, shim the mounts.
  - **On the Transit:** if you add an awning, check its clearance over the slider and the CCV top.

## Round 89 (2026-12-03, 12:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 441–444. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#127979 "Dual alternator: where to fuse?"** (2024): Nations says fuse only at the battery end of the 4/0, not at the alternator; a blown alternator-end fuse can wreck the alternator.
  - **For this build:** no second alternator; the CCP2 run is fused at both ends because both ends are batteries (v85).
- **#134393 "Shunt location"** (2024–25): the shunt goes on the house battery negative with nothing else between; every other negative goes on its load side.
  - **For this build:** matches v110's first-day monitor check.
- **#138559 "Redarc install advice"** (Sprinter, 2025): MB recommends drawing no more than 80 A from the alternator feed; fuse 20–25% above continuous current; a rated master switch.
  - **On the Transit:** CCP2's limit is Ford's (up to 175 A); your v85 breaker is 70–80 A.
- **#77121 "Electrical bay ventilation"** (2019): fuses, bus bars and switches don't need venting (an enclosure shouldn't be insulated), but an inverter does; a 600 W inverter in a closed box tripped on a 100 °F day; a breaker you can feel warm is faulty or overloaded.
  - **For this build:** supports the DC-DC cooling backlog item and v85's bay fan.
- **#72807 "Which sockets run off the aux battery"** (Sprinter, 2019): rear and pedestal sockets on aux-battery vans; check by disconnecting one battery.
  - **On the Transit:** check which of your sockets are on the second battery the same way.
- **#53563 "Solar charging the starting battery"** (2017): a Trik-L-Start or a two-way combiner tops up the starting battery once the house battery is full.
  - **For this build:** worth considering for long parked spells (v121 suggests a tender).
- **#63428 "Parallel wiring"** (2018): light negatives can return to the negative bus; most LED dimmers switch the negative side, so plan for it.
  - **For this build:** matches v70's dimmer-ground note.
- **#111530 "Renogy Rover with a 24 V lithium"** (2022): the Rover's lithium settings were limited; panel Vmp should be at least 5 V above the highest charge voltage.
  - **For this build:** 12 V system; check the Rover's lithium profile matches the Renogy battery's charge voltage (v97).
- **#96041 "Renogy battery monitor"** (2021): works, but shows volts to one decimal place, not very useful for LiFePO4.
- **#147970 "AC outlets on shore power only"** (2026): an inverter that isn't an inverter-charger should feed only the circuits meant for it, not the panel's main hot bus.

**Heat**
- **#92270 "Espar on a base plate"** (2020): mount straight to the floor with the supplied gasket as template; a raised wooden base makes the exhaust hole hard to seal. Use the seat bolt as a reference visible from below.
  - **For this build:** supports v139's drilling note; your heater runs outside.

**Water**
- **#92648 "Polyethylene tank taste"** (2020–21): taste comes mostly from cheap hose; drain often, bleach, PEX over vinyl.
  - **For this build:** matches v84's potable hose and v120's hygiene note.
- **#99293 "Ball valve on the fill hose"** (2021): RV gravity fills leak; a marine deck fill with a sealed cap; vent the tank separately.

**Floor, seats and roof**
- **#104077 "Raising solar panels"** (2021): a front ramp cuts wind noise; leave airflow under the panel.
- **#92005 "Cork flooring"** (2020–21): glue cork straight to the factory ply; minicell is too soft under a glued floor.
- **#80712 "Rivnut locations"** (2019): reuse existing holes in roof beams, drill out and paint; avoid new floor holes.
- **#49579 "Single seat on bench mounts"** (Sprinter, 2016): an adapter plate using two of the factory seat trays.
  - **On the Transit:** your floor anchors use the seat-mount points the same way.
- **#48700 "Pop-up conversions"** (2016): CCV regarded as the best pop-top installer.

## Round 90 (2026-12-03, 1:35 AM PT): 18 threads
Source: forum 5 sorted by views, pages 445–448. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#99915 "Renogy 2,000 W inverter oddity"** (2021): a laptop charging from the inverter made a wired USB keyboard drop out; a ferrite core on the charging cable or a wireless keyboard fixed it.
  - **For this build:** same inverter class; worth knowing if anything misbehaves on inverter power.
- **#102792 "Battery lugs are full"** (2021): no more than about four lugs per post; take short heavy cable to Blue Sea studs or a bus bar and distribute from there; equal-length cables in parallel banks.
  - **For this build:** matches v116's one-or-two-lugs-per-post advice.
- **#105560 "Disconnecting a battery with solar attached"** (2021): solar off first; take off negatives before positives so a slipped wrench can't short; cap loose cable ends; some cheap controllers are common-positive.
  - **For this build:** matches v118's service order; caps for loose ends are a good addition.
- **#81372 "Off-season battery storage"** (2019): (AGM) keep lead at 100%; small loads and an inverter in standby still drain it.
  - **For this build:** your LiFePO4 storage advice is different (v121: 60–80%).
- **#129477 "Battery in low-voltage protection"** (2024): with the BMS shut off, solar and isolators also shut down; a brief jumper from the starting battery wakes an LFP battery, then solar takes over.
  - **For this build:** new backlog item; check whether the Renogy has a wake button and the Orion XS a wake function.
- **#119364 "B2B charger with an ACR"** (2023): keep a manual combiner switch alongside a B2B to jump the starting battery from the house bank; fuse the cable at each battery.
  - **On the Transit:** don't tie CCP1 and CCP2 together; a jump pack (v93) is simpler.

**Heat**
- **#138417 "Heaters at altitude"** (2025): newer Espar and Webasto models compensate for altitude automatically and keep all speeds; output drops about 15% at 10,000 ft. Some Chinese heaters lock to high above 7,500 ft.
  - **For this build:** check what the Hcalory does at altitude before mountain trips.
- **#124817 "Espar S2 pump code"** (2023): the fix was pushing the pump connector's wires fully home; check connectors before replacing parts.

**Water**
- **#131022 "Shower drain size"** (2024): 1–1½″ is enough in a van; venting and slope matter more; include a cleanout.
- **#95216 "Quieting a water pump"** (2021): the noise is the pump itself; mount it on rubber in a closed cabinet, or switch it off at night.
  - **For this build:** matches v84's flexible hose and rubber feet.
- **#131217 "12 V sink drain valve"** (2024): a motorized ball valve under a small gray tank lasted 5 years.
- **#125270 "Drain pipe across the exhaust"** (2023): 6–10″ away with a shield ran only 10–15 °F over ambient; a suspended corrugated shield works.
  - **For this build:** matches v119's DC-DC route advice.

**Cabinets, seats and fridge**
- **#108528 "Southco latches"** (2022): M1 push-to-close latches hold heavy drawers; ring latches are stronger (187 lb vs 60–70 lb); a latch should hold 10–20 times its drawer's contents.
  - **For this build:** v66 uses M1 latches; for the heaviest drawer, check the latch rating against 10–20 times its load.
- **#111868 "Separate fridge and freezer"** (2022): Vitrifrigo and Isotherm make drawer freezers.
- **#53000 "Child seating in a cargo van"** (Sprinter, 2017): buy a passenger or crew van, or a crash-tested seat professionally fitted.
  - **For this build:** your Transit is a passenger van with the factory bench (v76).
- **#72682 "MaxxAir flange too wide"** (Sprinter, 2019): Sprinter roof corrugations; an adapter flange or a trimmed flange with butyl.
  - **On the Transit:** your fan is in the CCV cap, so this doesn't apply.
- **#78575 "Panel edging"** (2019): iron-on wood edge tape, or joint compound or epoxy putty sanded and painted.
- **#85989 "Movable L-track hooks"** (2020): threaded L-track studs with knobs, or carabiners on ring fittings.

## Round 91 (2026-12-03, 2:20 AM PT): 18 threads
Source: forum 5 sorted by views, pages 449–452. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#114622 "New Sterling DC-DC chargers"** (2022): some models charge both ways (house to van battery when parked); a LiFePO4 bank at ~13.5 V can keep the van battery up; only one charge path at a time or power loops and is wasted. VS30 standby mode is Sprinter-specific.
  - **For this build:** used in v143's note.
- **#119413 "Battery terminal too close to 80/20"** (2023): cut the frame below the terminals, cover them, and keep an insulated wrench for that job; a wrench across a LiFePO4 can draw thousands of amps.
  - **For this build:** new backlog item; check the clearance from the battery's posts to the electrical bay's 1515 rails.
- **#105797 "Victron battery: charging disabled alert"** (2021): some batteries only signal low-temperature cutoff to an external BMS, which must then stop the chargers.
  - **For this build:** the Renogy's own BMS acts on it (v141); confirm in its manual.
- **#95333 "Battery losing charge"** (2021): find a parasitic drain with a clamp meter; a messy previous install with unlabeled wire fuses was the cause in one van.
- **#64481 "Running extra wires"** (2018): pull spare small conductors (Cat5 or multi-core) front to back for future switches and relays.
  - **For this build:** a spare pull string or small multi-core alongside the DC-DC run is cheap now.
- **#73831 "Battery vs solar balance"** (2019): size the battery from your daily use and solar from worst-case sun; fill the roof with what fits.
- **#66401 "E-bikes inside"** (2018): each charger drew about 180 W from the inverter while driving.

**Water**
- **#122713 "Shurflo pump stopped"** (2023): butt connectors near the pump and the pressure switch fail from vibration; actual pump failures are rare.
  - **For this build:** use crimped and heat-shrunk joints at the pump, clamped against vibration.
- **#114700 "Quiet water pump"** (2022): Shurflo 4008 head bolts loosen; a SeaFlo 42 variable-speed pump is about half as loud; Shurflo has adjustment screws for chatter.
- **#115291 "Where to drill a shower drain"** (Sprinter, 2022): look underneath and measure several times; the body builder guide gives no-drill zones; an aluminum plate stiffens the floor at the drain.
  - **For this build:** matches v139.
- **#97654 "Rear outdoor shower"** (2021): a USB shower and privacy tent with water heated on a stove is the simple route.
- **#64697 "Filling old floor holes"** (2018): de-rust, prime, then seal with epoxy, aluminum tape over shim, or hot glue under flooring.
  - **For this build:** matches v139's sealing advice.

**Cabinets, cooking and floor**
- **#88627 "Anchoring appliances to counters"** (2020): hold 10–20 times the weight; a slide-out drawer or bolting through the counter; carry heavy items in cabinets while driving.
  - **For this build:** the Roam case is strapped down when stowed; same rule for any coffee maker.
- **#89575 "Cooktop by the slider or the driver side"** (2020): a slider-side galley lets steam and fumes out the door and serves an outside table; a fan on intake with the door cracked also works.
  - **For this build:** your Roam kitchen at the slider follows this.
- **#119627 "80/20 cooker cabinet at the slider"** (2023): leave an aisle wide enough to load sheet goods through the slider.
- **#94034 "Splitting the OEM floor"** (Sprinter, 2021–26): the floor halves slide out of an aluminum H-section joint.
  - **On the Transit:** your floor is different; not applicable.
- **#88904 "Solar panel behind the fan"** (2020): a 100 W panel fits behind a rear-mounted fan on many roofs.
- **#109545 "Under-mount propane tanks"** (2022): Manchester tanks come and go in stock; must be ASME-certified.
  - **For this build:** relevant to your pending propane choice.

## Round 92 (2026-12-03, 3:10 AM PT): 18 threads
Source: forum 5 sorted by views, pages 453–456. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#144036 "2020 Sprinter DC diagram review"** (2025): an Orion XS 12/12-50 with a family on short trips; 6 AWG is enough under 5 m per the manual; the negative between the two banks carries little; avoid more than one negative link between house and chassis; bolt-on master ground lugs exist.
  - **For this build:** same charger; v82 already discusses the cable size.
- **#137208 "Battery heating"** (2025): cold cuts delivered capacity sharply; heating only pays with ¾″+ insulation round the battery; RV tank heat pads with a thermostat work.
  - **For this build:** your battery is inside and self-heating; no change.
- **#107276 "Lithium under the passenger seat"** (Sprinter, 2022): a 200 Ah battery is about 20″ long and won't fit a VS30 seat base.
  - **On the Transit:** your battery sits in the cabinet, not a seat base.
- **#124811 "Victron inverter mount failed"** (2023): a soft aluminum case cleat fatigued on a non-factory cleat; owners add a support ledge or legs under heavy inverters.
  - **For this build:** new backlog item; check the inverter's mounting and add a ledge.
- **#65452 "A/C start-up current"** (2018): a 9,000 BTU roof A/C drew about 120 A DC running; soft starters cut start-up current by up to 75%.
- **#130443 "1,000 W inverter on the seat terminal strip"** (Sprinter, 2024): 1,000 W is about 83 A, far beyond body-builder terminal strips; use a proper house system.
  - **On the Transit:** don't hang big loads on CCP1/CCP2 directly; the DC-DC is the right path.
- **#128798 "Starter battery choice"** (Sprinter, 2024): buy the type the van came with (check the build data).
  - **On the Transit:** match Ford's original battery type, since the battery monitoring system is set for it.

**Water and insulation**
- **#96749 "Basic sink water system"** (2021): small electric water heaters give lukewarm water at best from 12 V or a small inverter.
- **#97220 "Running water across the van"** (2021): avoid overhead water lines; use a recessed floor chase between the C-pillars.
  - **For this build:** matches #145098 in round 86.
- **#64743 "Insulating a black van"** (2018): a bare panel hit 129 °F at 72 °F outside; a white roof coating or panels over an air gap help.
  - **For this build:** the CCV cap and solar panel shade much of the roof.
- **#90749 "Reflectix with an air gap"** (2020): reflective foil only works facing an air gap; keep wall drain paths clear.
  - **For this build:** matches v129's cold-spots note.

**Floor, cabinets and bed**
- **#115980 "Max bed height"** (2022): one guideline: clearance above the mattress at least a fist on a straight arm when lying on your back; bunks at 17″ and 50″.
- **#85761 "Anchoring cabinets"** (2020): tie cabinets to the floor or walls with L-brackets that allow a little flex; the cabinet itself must be strong enough.
  - **For this build:** matches v62/v103.
- **#143870 "Covering a 6″ hole in the floor"** (2025–26): a marine deck plate, or a nested patch with marine adhesive and rivets; 3M 5200.
- **#49721 "Floor edge finish"** (2016) and **#132644 "Aluminum L molding"** (2024): aluminum angle or stair edging from a hardware store; keep lengths short to save shipping.
  - **For this build:** matches v89's floor-edge note.
- **#94491 "Rivnut gun pressure"** (2021): 100 psi was fine for most; some needed 120–130 psi to stop rivnuts spinning.
- **#127850 "Roof storage with two fans"** (2024): weight up high hurts stability; two fans (one in, one out) cool well.
  - **For this build:** the CCV cap carries the fan and panel; keep heavy storage off it.

## Round 93 (2026-12-03, 3:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 457–460. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#116319 "Cables coming loose"** (2023): no threadlocker on lug connections (it can foul the contact); strain-relieve heavy cables instead; copper bus bars between close components.
  - **For this build:** v145 adds this to the terminal clearance note.
- **#125760 "Securing a big inverter"** (2023): self-tapping metal screws into plywood aren't enough; through-bolt with nylocks or a metal plate; T-nuts resist shear but not pull-out.
  - **For this build:** supports the inverter mounting backlog item.
- **#142870 "House battery setup"** (2025): an older Orion laid flat in a closed box throttles to roughly 250–300 W; mount it upright and add a fan.
  - **For this build:** matches v142.
- **#146006 "Victron cabinet grounds"** (2026): chassis-ground the case lugs on Victron controllers and inverters; GFCI outlets don't need a ground to work.
- **#115781 "120 V ground to 12 V bus"** (2022): follow the inverter maker's grounding; shore ground usually bonds at the inlet.
- **#66640 "12 V bus bars"** (2018): Blue Sea-quality bars with covers and ring terminals; size for current and the number of taps.
- **#114052 "Shortening a heater's power cable"** (2022): fine to rebuild the loom to a fuse block; heaters pull about 9 A for a few minutes at start.
  - **For this build:** matches v138.
- **#121960 "AGM vs LiFePO4"** (2023): LiFePO4 is now the default for vans; choose BMS features (self-heating) to suit.

**Fans and heat**
- **#103388 "One MaxxAir plus a cheap exhaust fan"** (2021): one fan is enough with an inlet as large as the fan's opening; without makeup air a fan just makes noise.
  - **For this build:** matches v75's floor vents and the pop-top's zip windows.
- **#58904 "MaxxFan hum"** (2017): some motors hum at part speed; Airxcel suggests a 24–48 h break-in at full speed.
- **#97139 "Webasto fan noise"** (2021): sudden scraping from a new heater was internal; a warranty matter.

**Water**
- **#129411 "Fixed tank vs jerry cans"** (2024): jugs inside never freeze and can be carried out; a fixed tank is less work. Strap jugs to L-track.
  - **For this build:** your jug system follows the inside approach (v104 straps).
- **#69589 "Fresh tank drain valve"** (2018): a one-way flap on an under-floor drain keeps bugs and dirt out.

**Roof, walls and bed**
- **#97542 "Sealing solar roof screws"** (2021): VHB tape under the brackets, screws through the tape, Dicor over everything.
  - **For this build:** the panel is on the CCV cap; ask CCV what to bond to its fiberglass.
- **#140935 "Foldaway shelves near the roof"** (2025): van walls curve, so brackets need angled spacers and rivnut backing plates.
- **#119250 "Rivnuts in factory holes"** (Sprinter, 2023): measure factory holes with calipers; 10-32 fits many.
  - **On the Transit:** measure your own holes; sizes differ.
- **#58381 "Wall-mounted items"** (2017): solid tongue-and-groove walls on Plusnuts spread loads for rails and cabinets.
- **#115732 "Lift bed safety pins"** (2022): pins or seat-belt buckles hold a raised bed; commercial lifts cut the motor while the belt is fastened.

## Round 94 (2026-12-03, 4:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 461–464. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#110137 "Lithium battery box"** (2022): an aluminum angle frame bolted down on rivnuts with straps through slots, minicell under the batteries; rods and a top bracket preferred by some.
  - **For this build:** matches v137's cradle and rods.
- **#117195 "Isolated DC-DC to maintain the start battery"** (2023): a small fixed-voltage Orion-Tr set to about 13.2 V floats the chassis battery from the house bank; the Smart version has battery profiles and Bluetooth.
  - **For this build:** another option for v143's van-battery top-up; check the Transit's battery-monitoring rules first.
- **#99846 "Shore charger with the inverter on"** (2021): a charger still charges with the inverter running a fridge, just slower; hot storage (120 °F) derates controllers and trips breakers.
- **#105483 "Switching loads between batteries with relays"** (2021): changeover automotive relays are about 30–40 A; power on an unused relay contact is fine.
- **#55722 "Phone chargers damaged"** (2017): check polarity of added 12 V sockets with a meter, not a bulb; cheap plug-in chargers often lack a fuse.
  - **For this build:** check polarity on every new outlet before plugging in devices.
- **#49417 "Moving 12 V accessories to the house battery"** (Sprinter RV, 2016): a hidden changeover switch under the driver seat; trace wiring back to its battery.

**Heat and ventilation**
- **#108945 "Factory heater vs aftermarket"** (Sprinter, 2022): Mercedes' factory heater runs from the starting battery and is aimed at the cab; aftermarket heaters run from the house battery for long camping use.
  - **On the Transit:** your outside Hcalory is a separate system from Ford's heating.
- **#69926 "Diesel heater altitude and fuel"** (2018): Espar recommends the altitude kit above about 4,600 ft for regular high camping; #1 diesel or kerosene in winter is fine.
  - **For this build:** matches v135; check the Hcalory's altitude setting.
- **#116303 "Sunroofs and fans"** (2023) and **#86498 "Roof A/C vs MaxxAir"** (2020): an exhaust fan needs openable inlets for cross-flow; A/C fans only recirculate hot air when the compressor is off.
  - **For this build:** supports the cap-fan makeup-air backlog item.

**Water and propane**
- **#119590 "Outside propane quick-connect"** (2023): a quick-connect at the van's lower edge for outdoor appliances, with braided steel hose run high under the floor.
  - **For this build:** relevant to your pending propane choice.
- **#75082 "Water jugs under the sink"** (2019): gravity fill with a float, a powered drain; wipe greasy pans before washing so the gray jug stays clean; vent the gray jug.
- **#60854 "Water from the tank vent"** (Winnebago Sprinter, 2017): loop the vent above the tank so it doesn't spill when driving.

**Bed, floor and roof**
- **#136202 "Bed cushion seams"** (2024): firm square-cut foam pressed tight under a fitted pad or one-piece topper hides the seams; seams across the body are less noticeable than lengthwise.
  - **For this build:** applies to the crosswise bed's cushions; a one-piece topper helps.
- **#83106 "Locking a sliding bed"** (2020): pins dropping into holes at set positions, or a T-nut slot with a bolt for any position.
  - **For this build:** the slide-out counter already has index plungers (v66).
- **#90797 "Floor height vs rear heater vent"** (Sprinter, 2020): thin floor insulation (¼″ minicell) keeps the factory vent usable; a rug helps comfort more than thick floor insulation.
  - **On the Transit:** check any factory rear heat outlets against your floor height.
- **#61358 "Taping panels to the roof"** (2017): VHB tape plus at least one screw at the front brackets; seal with marine sealant or lap sealant.
- **#57345 "Fold-down benches into a bed"** (2017): crash-tested folding benches with belts exist (RIB seats), mostly outside the US.

## Round 95 (2026-12-03, 5:35 AM PT): 18 threads
Source: forum 5 sorted by views, pages 465–468. Vehicle-specific Sprinter details are marked.

**Ventilation**
- **#113870 "Fresh air with heating or A/C"** (2022): breathing alone needs very little airflow; vans leak air through vents and door seals; an open rain-hooded fan cooled one parked van about 20 °F.
  - **For this build:** used in v147's fan note.

**Electrical**
- **#91660 "D-ring bolt as a ground"** (Sprinter, 2020): owners have used D-ring mounts for small negative bonds; for the main battery negative use a factory ground point from the body builder guide.
  - **On the Transit:** the DC-DC note already suggests a chassis point per the charger's manual; check the BEMM's listed ground studs.
- **#94646 "USB and switch wiring"** (Sprinter, 2021): a small dash switch can overheat on a real load; use a relay. Hardwired USB-A ports without PD charge slowly.
- **#81258 "12 AWG in a Blue Sea fuse block"** (2019): crimp ring terminals (or ferrules on screw clamps) on stranded wire; never wrap bare wire under a screw.
- **#61393 "Several loads on one wire"** (2017): fuse for the smallest wire in the run; sharing a fuse means one fault darkens both loads.
  - **For this build:** matches v126's branch sizing.
- **#105707 "CTEK charger cutting out"** (2021): a 20 A charger on a big bank is slow; cut-outs point to voltage or heat limits.
- **#108328 "5 V device off 12 V"** (2022): run a baby monitor from USB with a USB-to-barrel cable of the right polarity instead of the inverter; tape the joint.
  - **For this build:** useful for your son's monitor; checking polarity is in the outlet backlog item.
- **#113010 "Remote switch and tank panel"** (2022): a Victron Cerbo or Venus OS on a Raspberry Pi can show tank levels and power on one screen.

**Water**
- **#91952 "Foot pump tastes of plastic"** (2020): "freshwater" isn't "potable"; buy pumps and hose rated for drinking water; cheap tubing can smell for weeks.
  - **For this build:** matches v84's potable hose advice; check the pump's rating too.
- **#107512 "Recirculating water pump"** (2022): a small return line with a solenoid sends cold water back to the tank until hot arrives.
- **#63749 "Water through trim clip holes"** (Sprinter, 2018): a known Sprinter leak at exterior trim pins; seal the clips.
  - **On the Transit:** after insulating, check the lower walls after heavy rain for wet insulation.

**Insulation, cabinets and 80/20**
- **#67808 "Marine foam in hollows"** (2018): expanding foam can bow panels and block drain holes; low-expansion foam only, ventilate.
  - **For this build:** matches v129's advice to avoid expanding foam.
- **#92101 "Cabinets and body flex"** (2020): most owners see no trouble; avoid tall-and-wide rigid boxes tied to floor, wall and ceiling; a thin foam layer stops squeaks.
  - **For this build:** matches v117.
- **#112338 "Joining 80/20 end to end"** (2022): 80/20 butt fasteners or a bolted splice bar.
- **#99103 "OEM floor vs plywood"** (Sprinter, 2021): adding floor thickness affects the bench seat trays; vinyl tile moved with temperature.
  - **On the Transit:** check your bench mounts if you add flooring.
- **#147681 "Tri-fold mattress as couch and bed"** (2026): a topper hides the seams; custom-cut mattresses (Tochta) for odd shapes.
- **#96683 "Roof fan sealant tape"** (2021): 3M 4411N extreme sealing tape or Eternabond.
- **#91759 "Painting pilot holes under the van"** (2020): dip screws in wet paint as they go in; support heater exhaust every 12–18″ or it cracks.

## Round 96 (2026-12-03, 6:20 AM PT): 18 threads
Source: forum 5 sorted by views, pages 469–472. Vehicle-specific Sprinter details are marked.

**Transit-specific**
- **#98895 "Adapters for Transit seat legs to use Unwin seat lockers"** (Transit, 2021–22): Freedman makes brackets to fit its seats to the Transit's OEM seat legs; nobody had a bolt-on leg to go straight into L-track. Some owners bolt the OEM floor tracks onto an L-track system.
  - **For this build:** if you ever move or remove the factory bench, check Freedman's Transit brackets before improvising.

**Electrical**
- **#111819 "Wire size for a 2,000 W inverter"** (2022): the Renogy 2,000 W ships with paired 4 AWG leads; owners recommend a single 1/0 or larger (2/0–4/0), each run fused once.
  - **For this build:** the model uses 2/0; new backlog item to say so in the inverter note.
- **#132830 "Am I on the right track?"** (2024): branch wires sized for <3% drop (16 AWG for fans and lights, 10 AWG for heater and fridge, 6 AWG to the fuse hub); follow the DC-DC maker's wire and fuse table; some makers want a direct negative rather than chassis.
  - **For this build:** matches v126; check the Orion XS manual for its negative routing.
- **#120702 "Mixing lithium batteries"** (2023): different-size LiFePO4 batteries in parallel work if wiring is equal and each is fused; one works a little harder.
- **#141986 "MaxxAir circuit board"** (2025): an older board misbehaved after a lithium upgrade; MaxxAir support may replace critical parts; a conformal coating helps.
  - **For this build:** if the cap fan acts up, check its board revision with MaxxAir.
- **#96634 "Bare-bones electrical"** (2021): modified sine inverters are hard on electronics; a 30 A DC-DC and pure sine inverter for a CPAP.
- **#96468 "Powered coolers and portable power"** (2021): Peltier coolers draw ~3.6 A continuously and are noisy; compressor fridges are far better.

**Heat, CO and ventilation**
- **#82691 "CO alarm and Espar start-up smoke"** (2020): light white smoke for the first starts is normal and clears; battery CO alarms are disposable since sensors expire.
  - **For this build:** matches v107's end-of-life dates.
- **#53565 "Heater from a plastic fuel can"** (2017): fine with clean fuel; draw from about a quarter up, not the bottom; kerosene runs cleaner.
  - **For this build:** your Hcalory runs from its own tank; draw-height advice applies to any spare can.
- **#85440 "Windows and roof fans"** (2020): a fan over the bed blowing in plus one forward exhausting gives a breeze over the sleepers.

**Water**
- **#134279 "Kitchen faucet and water pressure"** (2024): some home faucets need 1.4+ gpm; an accumulator evens the flow.
  - **For this build:** matches v80.
- **#127783 "Clean and gray tanks"** (2024): keep the water heater relief line short and separate; a pipe path that dips then rises acts as a trap.

**Insulation, walls and bed**
- **#91621 "Polyiso for floor insulation"** (2020): high-compression XPS (Foamular 250) or glass-faced polyiso under ply; weight and compression matter.
- **#92802 "Fixed roof window and cargo door insulation"** (2020): removable covers with sewn-in magnets.
  - **For this build:** matches v74.
- **#95606 "Upholstered wall panels"** (2021–23): wrap whole panels; keep them removable.
- **#112549 "B-pillar seat belt anchors"** (Sprinter, 2022): with swivel bases, the belt anchors to the B-pillar, not the seat; needs the correct OEM bolt and spacers.
  - **On the Transit:** if you add swivels, check Ford's belt-anchor rules for your seats.
- **#116228 "Roof rails for a single panel"** (2022): T-track through-bolted with wood backing; sealed with Dicor.
- **#108924 "Bed system"** (2022): Adventure Wagon MOAB rails with gas-strut panels.

## Round 97 (2026-12-03, 7:10 AM PT): 18 threads
Source: forum 5 sorted by views, pages 473–476. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#141239 "I think I fried my solar charger"** (2025): the battery breaker was turned off with the panels still connected; the controller went dead. Resetting it (both breakers off, battery on first, then panels) brought it back. With no battery, a controller can mistake a 12 V system for 24 V.
  - **For this build:** v118 has the service order; new backlog item adds this recovery step.
- **#122373 "Battery won't reach 100%"** (2023): shunt monitors drift and need a sync to 100% now and then; check the charged-voltage and tail-current settings; resting voltage is a good cross-check.
  - **For this build:** new backlog item for the v110 monitor note.
- **#112056 "D+ for a fridge"** (Sprinter RV, 2022): add-a-circuit fuse taps can loosen the fuse box grips; use the body-builder terminal strip instead.
  - **On the Transit:** use an upfitter or CCP circuit per the BEMM, not a fuse tap.
- **#102765 "Two controllers off one panel"** (2021): a small DC-DC MPPT (Renogy DCC class) can charge the house battery from solar and top up the van battery when full.
  - **For this build:** another route for v143's van-battery top-up.
- **#88538 "House battery replacement"** (Sprinter, 2020): engine-bay batteries suffer heat; LiFePO4 charges near full from 14 V; don't parallel lithium with lead acid.
  - **For this build:** your battery is inside, away from engine heat.
- **#96037 "Routing 12 V from the driver pedestal to behind the slider"** (Sprinter, 2021): up the B-pillar, along the roof harness and down inside the wall, one grommeted hole.
  - **On the Transit:** your DC-DC run follows a similar question; v119 covers the routes.
- **#84651 "Conduit rattling"** (2020): ENT rattles against metal; wrap with Thinsulate strips or foam pipe insulation, or use SO cord instead.
  - **For this build:** matches v117; pad any conduit against the body.
- **#93642 "Rooftop solar quick-disconnect"** (2020): leave the MC4 leads under the panel and bring them into a gland box, so the panel can be unplugged for roof work.
  - **For this build:** ask CCV about a gland or entry plate on the cap, with slack for the lift.

**Heat**
- **#71333 "D2 exhaust at the slider"** (Sprinter, 2018): the stock exhaust ended mid-slider and fumes came in; stock mufflers leak at the seams; marine mufflers are sealed; drill a drain hole at any low point.
  - **For this build:** your heater is outside; keep its exhaust pointed away from the slider (v132).
- **#55724 "Dosing pump noise"** (2017): a rubber-mounting mod gave little improvement.
- **#98007 "Espar D5 servicing"** (2021): keep heater coolant loops separate from engine coolant.

**Fridge and water**
- **#130529 "Best large fridges"** (2024): big fridges need 22–25″ depth; two-compressor units handle fridge and freezer in hot and cold weather better.
- **#129785 "Pump size for a jug system"** (2024): a 1.2 gpm pump stretches a 5-gallon jug further than a 3 gpm pump; mounting on thin ply amplifies pump noise.
  - **For this build:** your Shurflo-class pump is 3 gpm; a smaller pump is an option if water runs short.

**Floor and roof**
- **#121145 "Aluminum plate bonded to the floor for seats"** (Sprinter, 2023): ½″ plate bonded with Sika and tied to the factory cargo points; heavy (≈300 lb); seat-rated L-track tied to the frame is lighter.
- **#110497 "Insulating below-floor wall cavities"** (2022): leave the lowest cavities empty where water gets in; keep exit vents open.
  - **For this build:** matches v129.
- **#95582 "Eternabond over roof sealant"** (2021) and **#135357 "Leaking skylight"** (2024): Eternabond over Dicor for long-term protection; adapters exist for skylights.
- **#131906 "Solar panels to fit the roof"** (Sprinter, 2024): panels sized to the factory rails (51.9″ on a Sprinter).

## Round 98 (2026-12-03, 7:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 477–480. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#115826 "Espar D2 makes LED lights flicker"** (2022–23): the heater's fuel pump pulses put noise on the 12 V lines, so PWM-dimmed lights flicker; a heavy, dedicated ground for the heater cured it almost completely.
  - **For this build:** new backlog item for the heater power note (your lights are on dimmers, v70).
- **#120203 "Charging parallel batteries"** (2023): an AC charger can charge parallel lithium batteries in place; a full charge is needed before resyncing a monitor to 100%.
  - **For this build:** supports the monitor-drift backlog item.
- **#110385 "Troubleshooting roof panels"** (2022): intermittent MC4 connections; measure open-circuit voltage and short-circuit current at the controller end, since broken strands can show voltage but not current.
- **#106410 "600 W microwave trips a 2,000 W inverter"** (2022): 600 W is cooking output; the draw is about 900–1,000 W.
- **#87279 "Inverter parasitic draw"** (2020): switching an inverter fully off (not standby) at its remote removes most of the draw.
  - **For this build:** matches v133 and v148.
- **#123365 "Cutting the plug off a DC adapter"** (2023): most small electronics accept 8–20 V internally but not all; a small DC-DC converter is the safe route for expensive devices.
- **#104202 "Battery selection switch"** (2021): don't use an AFD battery switch unless the alternator setup needs it; tying the negatives of two banks is fine.
- **#108963 "Electrical cabinet placement"** (2022): put it where access and ventilation are best; line the cabinet with something non-flammable; fuse each battery; don't block a pass-through.
  - **For this build:** the electrical bay is beside the wheel well with its own fan (v85).
- **#103008 "SOK battery review"** (2021): a well-reviewed budget LiFePO4.

**Heat**
- **#97283 "Bed over an Espar"** (2021): fine if it isn't boxed in; one owner's shroud made it overheat and shut down; the noise is mostly at the inlet and outlet.
- **#94644 "Espar codes 13, 14, 57"** (2021): Butler Technik and Eberspächer publish fault code charts.
- **#107636 "Espar D2 rebuild"** (2022): a smell inside was the seal between blower and heat exchanger; replaced with new seals and screen.

**Water**
- **#104493 "Shurflo 4008 above the tank"** (2021): it primes from several feet below the pump.
  - **For this build:** your pump sits just above the jug; fine.
- **#115486 "Simple jug plumbing"** (2022): drill the jug cap to the hose size and push the hose to the bottom; a separate vent hole.
  - **For this build:** matches v51's dip-tube cap.
- **#133747 "Spare-tire tank plus outdoor water heater"** (2024–26): winter use from an inside jug, summer from the outside tank.
- **#92777 "Routing water across the van"** (2020): a recessed floor chase in front of the wheel wells; avoid under-floor lines in freezing climates.

**Floor and roof**
- **#103234 "Floor insulation"** (Sprinter, 2021): rubber coatings peel; epoxy or polyurea bond better; some floors are riveted, some bolted.
  - **On the Transit:** check how your floor is fixed before lifting it.
- **#112401 "Solar panel trailing edge"** (2022): edge treatments make no measurable difference on a van.

## Round 99 (2026-12-03, 8:45 AM PT): 18 threads
Source: forum 5 sorted by views, pages 481–484. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#126740 "MIDI fuses and holders"** (2023): buy name brands (Littelfuse, Bussmann, Blue Sea) with published specs; cheap holders use plastics that break down; Mouser and Grainger sell the real ones for less.
  - **For this build:** applies to the MIDI and ANL fuses on the CCP2 run and fuse block feed.
- **#94210 "Fused distribution blocks"** (2021): set-screw terminals can cut strands and loosen as copper compresses; crimp a sleeve or ferrule first, and re-check tightness.
- **#68877 "Improving an existing system"** (2018): use the inverter maker's fuse size; MIDI inline or MRBF on the terminal; hydraulic crimpers; don't solder lugs.
- **#143886 "Solar and electrical plan feedback"** (2025): solar and DC-DC can both feed the bus without a switch; know your inverter's idle draw (many exceed 40 W) if it runs a fridge 24/7.
  - **For this build:** your fridge is on 12 V; leave the inverter off when not needed (v133).
- **#86221 "B2B hookup location"** (Sprinter, 2020): don't take the B2B negative straight to the starter battery post on a Sprinter (the quick-release negative can be bypassed); use the PDC or build guide points.
  - **On the Transit:** CCP2 and Ford's ground studs per the BEMM.
- **#115440 "Temporary 12 V during the build"** (2022): a fuse block fed from an existing seat terminal for testing fans and lights before the house system is in.
- **#109119 "Rigid vs flexible solar"** (2022): flexible panels fail sooner in strong sun; rigid panels on rails are preferred.
  - **For this build:** your 200 W panel is rigid.
- **#126703 "Rear roof expansion plug for cables"** (Sprinter, 2023): the plug above the rear doors can take a cable with an entry puck; signal boosters only help when mounted high outside.

**Fridge and cooling**
- **#145062 "Budget fridge-freezer chest"** (2026): two separate compressor coolers (one as freezer) can cost less than one dual-zone unit and give redundancy; ice chests are a nuisance.
- **#111347 "Isotherm drawer fridge mounting"** (2022): drawer fridges mount with L-brackets or an installation frame.
- **#135807 "A/C in the fan opening"** (2024): a 14″ roof A/C needs solid framing and usually shore power; it won't replace the fan for airflow.
- **#47516 "Floor portal on a 100 °F day"** (2016): the area under the van stays near ambient while the body heats; passive floor vents help a little; insulation only slows heat transfer.
  - **For this build:** matches v75's floor vents.
- **#138326 "Windowed van insulation"** (2025): insulate wall cavities anyway; for hot climates you need a powered roof vent and lots of screened inlet (about a square meter).
  - **For this build:** matches v147.

**Other**
- **#145204 "Top 10 upgrades"** (2026): owners rate rear door shocks (wind blows the barn doors shut and they can hit you), a diesel heater blowing across the floor, a big battery, and a fan over the bed.
  - **For this build:** new backlog item on the rear doors in wind.
- **#58669 "Fluid near the propane fill"** (2017): an oily residue at propane fittings can mean a leak or a failing regulator; soap-bubble test the fittings.
  - **For this build:** new backlog item for a leak test on the Roam stove hose.
- **#122051 "Ceiling trim over the rear doors"** (2023): reroute the ground wire, use a wire chase strip, thin ply for corners.
- **#122480 "Thinsulate kit"** (2023): SM600L (one scrim) lofts more and damps panels better; cut pieces generously.
- **#96834 "Floor D-rings and cups"** (Sprinter, 2021): sources for replacement tie-down cups.

## Round 100 (2026-12-03, 9:35 AM PT): 18 threads
Source: forum 5 sorted by views, pages 485–488. Vehicle-specific Sprinter details are marked.

**Transit-specific**
- **#108721 "Power cabinet"** (2022): a wheel-well electrical cabinet built for a 148″ Transit that also serves as the base of a crosswise bed; others prefer heavy items between the axles.
  - **For this build:** close to your layout: your electrical bay sits beside the wheel well under the slide-out.

**Electrical**
- **#143687 "Ferrules"** (2025): ferrules on fine-strand wire in clamp terminals make installs easier and more vibration-proof; ring terminals where the device allows; the right crimper for each.
  - **For this build:** matches v126; ferrules on the Rover's and fuse block's clamp terminals.
- **#73402 "Fuse rating"** (2019): fuse to protect the wire, not the load.
  - **For this build:** matches v126.
- **#98978 "Inverter output reads 95 V"** (2021): cheap meters misread modified-sine output; a DC clamp meter is the most useful van tool.
  - **For this build:** new backlog item to add a clamp meter to the tool kit.
- **#111867 "Expanding array, partial shading"** (2022): shaded panels in parallel don't drag the others down if they have bypass and blocking diodes; separate controllers do slightly better.
- **#134404 "DC-DC on existing RV wiring"** (2024): factory RV charge wiring is often too small for a DC-DC; check before reusing.
- **#73140 "LED bulbs glow dimly in stock lights"** (Sprinter, 2019): the van leaves a tiny current on the circuit; a resistor across one bulb stops the glow.
  - **On the Transit:** the same can happen with LED dome-light swaps; harmless.

**Heat**
- **#105047 "Badly installed Espar"** (2021): an exhaust with sharp bends resting on a step and taped; Heatso: keep it straight, routed away from the direction of travel, clear of the slider; owner has a baby.
  - **For this build:** matches v132; check the Hcalory's exhaust extension has no kinks.
- **#130214 "Heat shield for an Espar compartment"** (2024): follow the maker's clearances; keep wires off the hot outlet.
- **#100534 "Do I need a roof fan?"** (2021): a 120 V box fan through an inverter draws ~20 A; a MaxxFan below half speed draws under 2 A; every fan needs a make-up air path.
  - **For this build:** matches v147.

**Water and propane**
- **#82594 "Winterizing a pump for weekend use"** (2020): disconnect both sides and run it briefly to empty; remove the clear strainer cap, which cracks; blow out low spots.
  - **For this build:** matches v115.
- **#59394 "Propane pressure testing"** (2017): the standard check is working pressure (about 11″ WC) and a leak-down with a tank gauge over a few hours, plus soap on the joints.
  - **For this build:** used in v152's leak-check note.

**Cabinets and doors**
- **#138935 "Overlay drawer faces on 80/20"** (2025): stick-on silicone bumpers behind the faces and adjust the latch catch for light preload; plastic slam latches break, metal ones last.
  - **For this build:** new backlog item for the drawer fronts.
- **#96118 "Counter against the window"** (2021): leave about ½″ to the glass; tie the counter to a ply backer screwed to the wall structure.
- **#124173 "Bugwall install"** (2023): let the screen sweep the floor with a little slack so the magnets close; magnets can grab the door latch.
  - **For this build:** matches v81's slider screen.
- **#106042 "Door insulation"** (2022): leave the factory water barrier in the doors; add Thinsulate behind the trim panel.
- **#74065 "Solar summer vs winter"** (2019): two 160 W panels near Vancouver made far less in winter than summer; the B2B carried winter.
  - **For this build:** matches v136.

## Round 101 (2026-12-03, 10:20 AM PT): 18 threads
Source: forum 5 sorted by views, pages 489–492. Vehicle-specific Sprinter details are marked.

**Transit-specific**
- **#104649 "31″ Ford Transit seat with batteries under it"** (Transit seat, 2021–23): measured clearance under a 31″ Transit seat: about 10″ high to the limiting bracket, 14″ inside width at the rear attachment, roughly 17–21″ deep.
  - **For this build:** your battery is in the cabinet; if you ever want space under the factory bench, measure your own seat first, since the bracket limits height.

**Electrical**
- **#115977 "House battery dead"** (2022): a marine lead-acid house battery venting acid (overcharge) and a combiner switch left on flattened the starter too.
  - **For this build:** CCP2 with engine-run enable keeps the batteries separate; nothing to change.
- **#65656 "Combiner box with per-panel fuses"** (2018): fuses per string are needed only when three or more strings are paralleled; MC4 inline fuse holders save space; put them where you can reach them.
  - **For this build:** single panel; no combiner fuse needed.
- **#56203 "Electrical system review"** (2017): size the alternator charge run for 1–2% drop; fuse within the wire's limit.
- **#138588 "Dimmer gives partial brightness"** (2025): puck lights on low-side switching; a wrong dimmer connection left them at half brightness.
  - **For this build:** label dimmer wires before removing a dimmer (v126's labels).
- **#91355 "Electrical system design"** (2020): a 1 kW kettle through an inverter is about 90 A; cheap batteries can't sustain it; most owners went back to propane for cooking.
  - **For this build:** matches your propane Roam kitchen.
- **#67955 "WiFi-controlled ventilation"** (2018): MaxxFan has IR remote control and a thermostat mode; WiFi relays can switch anything.
- **#82179 "Fridge draining in the cold"** (2020): portable fridges don't heat; drain in cold was really a charging deficit and lower battery capacity in the cold.
  - **For this build:** matches v128.

**Heat**
- **#149390 "Dual-fuel air and water heater"** (2026): repeated board failures on one brand; an Elwell Timberline diesel/electric worked after a controller update.

**Cabinets, walls and floor**
- **#121115 "Hiding the driver-side harness"** (Sprinter, 2023): reroute it through the wall with a 1½″ hole in the C-pillar, or cover it with split loom or a stick-on wire chase (used in a Transit build).
  - **On the Transit:** check where your harness runs before finishing the ceiling corners.
- **#105122 "Cabinets on a plywood backer"** (2021): a ¾″ ply panel on the ribs gives a rail somewhere to fix; use plenty of fasteners.
- **#102641 "Flexible L-track for curved walls"** (2021): Mac's L-track bends to the wall curve; aluminum angle brackets join 80/20 to L-track.
- **#128480 "Surface-mounted Unistrut or L-track"** (2024): steel Unistrut is heavy; aluminum versions exist.
- **#93149 "Side wall hooks"** (2020): rivnuts hold best in shear; spread loads along L-track on several fasteners rather than one hook.
- **#114507 "Subfloor over foam"** (2022): glue across the field, screws at edges; staples and nails pull up in moving vehicles.
- **#111797 "Bed level"** (2022): most build the bed level with the floor and park nose-high or level side to side; side-to-side tilt is what people notice most.
  - **For this build:** matches v99.
- **#108501 "Slider panel hits flares"** (2022): a finished panel on the sliding door rubbed added body flares.
  - **For this build:** no flares; but check any panel or cover on the slider clears its track (v102).
- **#104936 "Insulated front door covers"** (2021): XPLR covers recommended.
  - **For this build:** matches v78.

## Round 102 (2026-12-03, 11:05 AM PT): 18 threads
Source: forum 5 sorted by views, pages 493–496. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#144854 "Quick disconnects for house wires"** (2025): for 120 V use NEMA plugs and listed parts in an enclosure, never automotive connectors; for 12 V, Wago 221s or sealed multi-pin connectors with strain relief.
- **#102929 "Victron Orion questions"** (2021): the non-isolated Orion needs only a positive input; the isolated one needs its own input negative.
  - **For this build:** check the Orion XS manual for its negative wiring (it's non-isolated).
- **#113570 "Battery tender on the starter battery"** (2022): a tender wouldn't charge until the house battery switch was off; a Noco tender powered from the house side keeps the starter topped up.
  - **For this build:** another option for v143.
- **#127539 "Coach battery draining while driving"** (Sprinter RV, 2023): a full lithium can sit above the alternator's running voltage, so current flows the wrong way through a simple isolator; a clamp meter finds it.
  - **For this build:** your DC-DC prevents back-flow; supports the clamp-meter backlog item.
- **#125761 "Several solar inputs on one controller"** (2023): strings of different voltage on one controller input drag each other down; each string needs matching voltage or its own controller.
  - **For this build:** if you add a portable panel later, give it its own controller (v118).
- **#53469 "Adding shore charging"** (2017): a converter charger can sit in parallel with solar; fuse or breaker the shore feed to the outlet.
- **#90057 "Explaining a used system"** (2020): every component needs its own fuse and isolation; a thin wire on the controller may be a temperature or voltage-sense lead.

**Heat and propane**
- **#135961 "Heater fuel use"** (2024): about 7 oz/hour on a 0 °F night, roughly a gallon in 10 hours.
  - **For this build:** size the Hcalory's tank for your coldest nights.
- **#105156 "Carrying propane safely"** (2021): a gas-tight locker with low and high vents to outside, per NFPA 1192/1194.
  - **For this build:** relevant to your pending propane decision.

**Fridge, fans and water**
- **#126450 "Fridge install"** (2023): give the fridge its maker's floor gap and a top vent; side-only vents perform badly.
  - **For this build:** matches v71's bay fan.
- **#69542 "Can you feel the MaxxAir?"** (2018): with no open window it barely moves air; a small clip-on 12 V fan helps on hot nights.
  - **For this build:** matches v147.
- **#74631 "Low shower pressure"** (2019): check valves and clogged low-flow heads.

**Cabinets, floor and slider**
- **#120053 "Remounting overhead cabinets"** (2023): bolts into rivnuts with fender washers and low-strength threadlocker; aluminum angle spanning the ribs.
  - **For this build:** supports the wall-load backlog item.
- **#105048 "Floor transition at the cab"** (2021–22): a raised floor leaves a step at the cab; Thinsulate or minicell under the cab mat reduces it; aluminum angle with rounded corners on the edge.
  - **For this build:** new backlog item (a toe-stubbing edge for your son).
- **#104074 "Finishing inside the slider door"** (2021): use the factory panel as a template; build the door panel before cabinets block access.
- **#138434 "L-track in the sliding door opening"** (2025): bed it in urethane (not butyl) with wet-set fasteners.
- **#139632 "Solar panel broke at its bolts"** (2025): an overhanging front edge caught the wind and fatigue-cracked the frame; add a fairing and more attachment points.
  - **For this build:** matches v123; keep the panel back from the cap's nose.
- **#141102 "Stainless shower build"** (2025): a cut-down syrup pan as a shower base.

## Round 103 (2026-12-03, 11:55 AM PT): 18 threads
Source: forum 5 sorted by views, pages 497–500. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#135325 "Victron monitor percentage drifting"** (2024): the inverter-charger's lithium profile stopped at about 95%, so the monitor never reset; set the monitor to reset at 0.05–0.1 V below absorb; for a bank with constant loads on solar, absorb 13.8–14.2 V for an hour and float about 13.3 V.
  - **For this build:** matches v151.
- **#108081 "Will DC-DC heat damage nearby electrics?"** (2022): Orions get hot; mount on a vertical metal surface with airflow; keep it close to the battery it charges so it senses voltage accurately.
  - **For this build:** matches v142; the Orion XS sits in the cubby near the battery.
- **#144570 "Power stations and the van's 12 V"** (2025): a 12 V socket charges a power station slowly; for more than about 6 A, add a fused circuit with Anderson connectors.
- **#127443 "Ferrules in a MultiPlus"** (2023): solid wire is a poor choice in a vibrating van; stranded with ferrules or lugs as the terminals require.
- **#122422 "Quality heat shrink"** (2023): 3:1 adhesive-lined heat shrink (3M, Temco) seals better than cheap 2:1.
  - **For this build:** use adhesive-lined heat shrink on every lug.
- **#93566 "Battery separator clicks three times"** (2020): a voltage-sensing relay can chatter as alternator voltage dips; pitted contacts run hot.
  - **For this build:** your DC-DC replaces a separator; not applicable.
- **#129035 "Small stand-alone battery for cabinet lights"** (2024): jump packs often hide tiny capacity; a small LiFePO4 with its own charger is safer than LiPo.
- **#52443 "Checking new LiFePO4 charge"** (2016): voltage is a poor SOC guide on flat lithium curves; a shunt monitor is needed.

**Heat and propane**
- **#115218 "Espar S2 flame-out codes"** (2022): the fault was the aux fuel-port fitting and a bodged hose reducer; proper reducers and band clamps fixed it.
  - **For this build:** your Hcalory has its own tank; check its line and clamps if it flames out.
- **#115275 "Chinese heater won't ignite"** (2022): no factory support; a Facebook group helps; sometimes replacement is cheapest.
  - **For this build:** carry spares for the Hcalory (v111).
- **#121326 "Propane locker design"** (2023): lockers need a floor vent; tank must be upright, strapped for crash loads; vapor draw depends on tank size.
  - **For this build:** relevant to your pending propane choice.

**Water**
- **#114668 "Crossing plumbing in a four-season van"** (2022): use the floor recess behind the slider step with ½″ foam; single unspliced PEX runs; no fittings where you can't reach.
  - **For this build:** your water stays on one side; nothing to cross.

**Cabinets, floor and slider**
- **#135145 "Screws for ¼″ paneling"** (2024): wafer-head piercing screws (not self-drilling) hold better; harden the ply hole with CA glue; re-tighten every few months.
  - **For this build:** new backlog item.
- **#98225 "Galley in front of the slider"** (2021): build a break point so the cabinet section in the doorway can come off for door repairs.
  - **For this build:** the slide-out counter already moves; check you can reach the slider's inner panel.
- **#142248 "Floor first or framing first?"** (2025): most insulate and lay the full subfloor, then build on top.
- **#98594 "Which pillar for the solar cable?"** (2021): a gland near the driver-side roof rail down the C-pillar; pillar cavities fill up quickly.
  - **For this build:** the panel's on the CCV cap; ask CCV where it enters.
- **#136457 "Quick-release seat on L-track"** (2024): crash-tested removable seats (MobiFrame, Scheel-Mann) exist.
- **#70588 "Cabinet pulls"** (2018): Southco M1 in stainless or black; cheap push-button latches don't hold heavy drawers in a hard turn.
  - **For this build:** matches v66.

## Round 104 (2026-12-03, 12:45 PM PT): 18 threads
Source: forum 5 sorted by views, pages 501–504. Vehicle-specific Sprinter details are marked.

**CCV pop top and Transit**
- **#131198 "Critique my 460 Ah system"** (Sprinter with a CCV pop top, 2024): lists the CCV pop-top's 12 V lift among the loads; suggestions: a Victron DC-DC set to a current limit, a trickle charger for the starter battery, insulate a self-heating battery rather than add pads.
  - **For this build:** matches v96 (pop-top motor on its own fused circuit) and v143.
- **#108208 "Indel B fridge"** (2022): one owner runs the Truckfridge version (made by Indel) in a Transit; happy with it, a little sensitive to voltage drop.
  - **For this build:** matches v140's voltage-drop check.

**Electrical**
- **#137271 "Battery voltage drop"** (2025): connecting a "cold" inverter trips the BMS through capacitor inrush; to find drop, put the meter's negative on the battery negative with a long lead and probe along each path.
  - **For this build:** matches v133; new backlog item for the probing method.
- **#96091 "Grounding to chassis points"** (2021): factory ground points are fine for small loads; clean all terminals on the stud; no more than three lugs per stud; run a negative for anything over ~30 A.
  - **On the Transit:** use BEMM-listed ground studs.
- **#61282 "Wiring concerns"** (2017): use stranded marine wire, not solid residential cable; support runs across roof bows and protect against sharp edges.
- **#110126 "LiFePO4 charger"** (2022): Victron Blue Smart AC chargers have lithium profiles; check the battery maker's voltages.
- **#63854 "Espar from a 12 V socket"** (2018): start-up draw is far higher than running draw; wire straight to the battery with a good ground.
  - **For this build:** matches v138.
- **#124675 "Electrician and terminations"** (2023): buy heavy cables pre-terminated, or use a hydraulic crimper with black-oxide dies.
- **#140850 "Inverter on a small AGM"** (2025): a 3,000 W inverter on a 98 Ah AGM is a mismatch.
- **#145080 "Overhead switch panel"** (Sprinter VS30, 2026): a 3D-printed mount in the sunglasses holder for CAN switches.
- **#66961 "Shore power basics"** (2018): shore power needs a charger (converter) to reach the batteries.

**Heat, insulation and windows**
- **#106557 "Keeping a lithium battery warm while parked"** (2022): a thermostat pad and insulation; a monitor's temperature relay; or let it sit cold and warm before charging.
  - **For this build:** your Renogy self-heats (v141).
- **#138861 "Temporary window covers"** (2025): Reflectix cut to fit with magnets and moving blankets work for a weekend.
- **#77653 "Decoupling XPS floor insulation"** (2019): little benefit; thin Thinsulate or minicell stops squeaks.

**Floor, walls and solar**
- **#99504 "Flooring choices"** (2021): Lonseal or Altro over a smooth underlayment; factory floor seams telegraph through Marmoleum; some Lonseal scratches easily.
- **#141096 "Wall panel kits"** (2025): Serg Supply and Routed Wild recommended.
- **#92827 "Cabinets to floor and wall?"** (2020): some builders attach to one or the other to allow body flex; others use both.
  - **For this build:** v117's foam isolation covers flex.
- **#138376 "800 W of solar"** (2025): air dams on the leading edge; a small fuel-economy hit.

## Round 105 (2026-12-03, 1:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 505–508. Vehicle-specific Sprinter details are marked.

**CCV pop top**
- **#149455 "CCV pop top: adding a rooftop A/C"** (Sprinter with a CCV top, Nov 2026): the CCV cap is a foam-core laminate with a small glassed-in wood cross-brace; its outer edges are stout but the top panel is "pretty flimsy"; the owner's MaxxAir is in the cap at the centre of the roof opening. Replies: 95 lb bouncing on a pop top is a bad idea; consider an under-bench or under-mount A/C instead; mind the total height.
  - **For this build:** directly relevant: your cap carries the 200 W panel and the fan. New backlog item: ask CCV for the cap's load limits and where the panel feet should land (the stout edges or a reinforced area), and keep heavy items off it.

**Electrical**
- **#134391 "Battery isolator disconnected"** (2024): reconnected, it drew 102 A against Mercedes' ~75 A recommendation, so the owner fitted a 30 A DC-DC instead; have a second-hand conversion's electrics inspected.
  - **For this build:** matches the CCP2 limit check in v73/v85.
- **#69955 "Which battery meter?"** (2018): a shunt monitor (BMV-712, Trimetric) for state of charge, a clamp meter for everything else.
  - **For this build:** matches v155.
- **#69945 "Battery usage: TV vs monitor"** (2018): a 35 W TV for 3 hours is about 9 Ah; a small AGM bank with a fridge ran out in 1.5 days.
- **#142922 "Two fuse blocks with a battery protect"** (2025): a Victron Smart BatteryProtect cuts loads at low voltage; feed two fuse blocks, one per side.
- **#90285 "USB ports show 'accessory not supported'"** (2020): charge-only USB ports need their data pins bridged; a bad batch can lack it; test a new port on the bench before installing.
  - **For this build:** another reason for v148's outlet check.
- **#85724 "12 V on the MaxxAir's negative"** (2020): the fan's board stays powered for the remote, so the negative shows voltage when disconnected; harmless.

**Heat**
- **#73028 "Quieting an under-seat D2"** (2019): most noise is the cabin-air intake; line the pedestal with Thinsulate AU4002 (good to 250 °F) and leave an opening for heat.
- **#84342 "Two heaters off one fuel port"** (2020): a Bundy fuel tee splits the line for two heaters.

**Water, propane and windows**
- **#105162 "Water tank additives"** (2021): about 4 ppm chlorine is the safe maximum; a drop of unscented bleach per ~10 gallons for well water; flush with bleach once or twice a year.
  - **For this build:** matches v120.
- **#81791 "Propane tank won't fill"** (Sprinter RV, 2019): a stuck 80% stop-fill valve; a certified propane shop replaces it.
- **#101617 "Arctic Tern slider window"** (2021–22): pick the frame thickness to suit the door wall; one window brushed the body when opened.
- **#65415 "Custom under-chassis tanks"** (2018): rotomolders make tanks to fit with fittings where you need them.

**Floor, walls and routing**
- **#134090 "Under-body lines and wiring"** (2024): stainless-lined clamps, split loom or conduit, heat shields with air gaps near the exhaust, aluminized wrap.
  - **For this build:** matches v119.
- **#121698 "Felt underlayment"** (2023): felt can hold moisture; closed-cell foam is safer under a floor.
- **#138583 "Covering upper cargo-door window spaces"** (2025): thin ply with foam backing and stretch carpet, cut to shape.
- **#111528 "L-track threaded quick-adjust"** (2022): threaded single studs with knobs exist; or cut threaded rod into a ring fitting.
- **#87504 "Power station vs battery"** (2020): power stations are tidy but expensive per watt-hour.

## Round 106 (2026-12-03, 2:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 509–512. Vehicle-specific Sprinter details are marked.

**Pop tops**
- **#97958 "Awning mount with an SCA pop top"** (Sprinter, 2021–23): the pop top occupies the factory roof rails, so an awning needs custom wall brackets.
  - **For this build:** if you add an awning, the CCV top will likely rule out roof-rail mounts too; ask CCV.

**Propane**
- **#119365 "Propane quick connects inside"** (2023): the LP/CO alarm went off at night with the system left pressurized through a hose and quick-connect; flexible hoses let small amounts of gas migrate; a micro-leak detector found leaks soap missed.
  - **For this build:** new backlog item: close the cylinder valve after every use, not just the stove knob.
- **#62333 "Damaged propane hose"** (2018): a rubber hose inside a stove's case had melted to 10% of its wall; the line should be metal until it leaves the case.
  - **For this build:** check the Roam stove's internal hose when you inspect it.

**Electrical**
- **#87276 "Hidden electrical work"** (2020): ventilate the cabinet with a large, slow 12 V fan on a thermostat (85–90 °F); chargers derate over 100 °F.
  - **For this build:** matches v85 and v142.
- **#85446 "Shore charger with an ACR"** (2020): a dual-sensing ACR can close when a charger raises one side, linking the van battery.
  - **For this build:** no ACR; not applicable.
- **#98582 "Extending solar wire"** (2021): 10 AWG is fine for 200 W; crimped, heat-shrunk butt splices inside the van are OK.
- **#128627 "Pumps on lithium voltage"** (2024): Shurflo and SeaFlo 12 V pumps run fine straight off a lithium bus.
- **#49193 "Battery temperature sensor"** (2016): any terminal works; the posts conduct cell temperature.
- **#143039 "Single seat replacing a bench"** (Sprinter, 2025): removing a bench with a side airbag triggers an airbag fault; dealers won't defeat safety devices.
  - **On the Transit:** check whether your bench has airbag or seat-belt sensors before ever removing it.

**Heat**
- **#113710 "Espar sensor reading high"** (2022): sun on the remote sensor gives false highs; keep it shaded.
  - **For this build:** if the Hcalory has a remote sensor, keep it out of sun.
- **#121252 "Keeping a fridge warm in winter"** (2023): a small heat source on a thermostat keeps a fridge above freezing.
  - **For this build:** matches v128.

**Fans, water and misc.**
- **#95655 "Fan over the cockpit"** (2021): a 6″ MaxxAir exhaust fan in the cab roof on a curved section.
- **#139929 "Low-point drains"** (2025): ball valves after the tank and pump teed to one drain through the floor; or blow the lines out with air.
  - **For this build:** matches v115.
- **#69271 "What's on your L-track?"** (2018): secure heavy items with metal brackets, not stretchy straps, since they become projectiles.
- **#55063 "Seat belts"** (2017): legal seating varies; use factory seats with belts for passengers.
- **#94775 "Stuck seat bolts"** (Sprinter, 2021): factory seat bolts thread into nuts welded inside the frame rails; penetrating oil, heat and patience.
  - **On the Transit:** your floor anchors use these seat-mount points; don't cross-thread them.
- **#70589 "Emergency exit window"** (2018): an aftermarket RV window fits the cutout.
- **#64531 "Heavy-duty water drawer"** (2018): a slide-out drawer for water jugs saves lifting full containers.

## Round 107 (2026-12-03, 3:05 PM PT): 18 threads
Source: forum 5 sorted by views, pages 513–516. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#148799 "House electrical causing ESP/ABS warning"** (Sprinter, 2026): a warning appeared right after a new house install; replies: rear wheel sensors fail often (buy genuine), but some DC-DC chargers and inverters emit interference, so enable them one at a time and check grounds.
  - **For this build:** new backlog item for the first drive after the install.
- **#123738 "Non-isolated DC-DC and grounding"** (2023): with a non-isolated charger whose negatives are bonded inside, a house negative also tied to chassis gave a parallel path, so the shunt read 10 A while the charger showed 50 A; all negatives must reach the battery through the shunt.
  - **For this build:** the Orion XS is non-isolated; route its house-side negative to the shunt's load side (v110).
- **#127556 "Fuse block feeder size"** (2023): size a long feeder for about 1% drop; an upfitter's undersized wiring caused flickering lights when the pump ran and a bed motor tripping.
  - **For this build:** matches v96's feeder check.
- **#132256 "Breaker or fuse before the fuse box"** (2024): size the feeder for the realistic total load plus 20%, then fuse to protect that wire; a breaker doubles as a service switch.
- **#99096 "2021 gas alternator charging"** (Sprinter, 2021): the 2021 VS30 body builder guide allows 80 A of auxiliary draw.
  - **On the Transit:** your CCP2 limit is in Ford's BEMM (v73).
- **#93351 "Solar trickle to the jump terminal"** (Sprinter, 2020): a Trik-L-Charger lead to the remote jump post keeps the van battery up.
  - **For this build:** another option for v143; check Ford's jump post and the BMS sensor rule.
- **#120298 "Electrical cabinet fan"** (2023): AC Infinity or 200 mm PC fans on a thermostat; one inverter shut down from heat before a fan was added.
  - **For this build:** matches v85.
- **#116026 "Solar cell frost pattern"** (2022): uneven defrosting between cells is probably shade variation; repeat to check.

**Heat**
- **#145766 "Diesel heater best practice"** (2026): run steady on a fixed low-to-mid setting rather than cycling; run on high for an hour periodically to burn off carbon; a roof fan exhausting moist air keeps the heater from cycling.
  - **For this build:** matches v124 and v147.

**Water**
- **#134408 "Foot valve for the tank"** (2024): NSF-rated foot valves are hard to find; most pumps have their own check valve.
- **#137799 "Water filters"** (2025): Pentek 10″ housings with sediment then carbon block.

**Insulation, seats and storage**
- **#135459 "Small amounts of Thinsulate"** (2024): DIYvan sells 3 ft lengths; cold air came in through an empty pillar by the slider.
  - **For this build:** matches v129; check the Transit's slider pillar.
- **#92579 "Bench seat rattle"** (Sprinter passenger van, 2020): a J-bolt across the seat bracket stops a removable bench rattling.
  - **On the Transit:** your bench uses Ford's own mounts; if it rattles, check its latches and bushings.
- **#90110 "Bed comfort"** (2020): a fiber topper on a fold-down sofa rolls up for storage.
  - **For this build:** matches v149.
- **#58748 "Bed for a growing child"** (2017): kids grow fast; plan for a full-length bed or a tent for someone.
- **#145872 "Duffels as cabinets"** (2026) and **#148084 "Soft wall totes"** (2026): Mule-style soft overhead bags on L-track; soft storage up high doesn't hurt when you hit your head.
  - **For this build:** worth considering for overhead storage near your son.
- **#94542 "Spinning PlusNut"** (2021): Astro Tool replaces broken mandrels; hold the nut with vise grips.

## Round 108 (2026-12-03, 3:50 PM PT): 18 threads
Source: forum 5 sorted by views, pages 517–520. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#142751 "Hot van and the electrical system"** (2025): a closed van in sun worried an owner about his battery and inverter; others: insulation, a windshield cover and the roof fan on auto keep the inside within about 10 °F of outside; a floor vent pulls shaded air in; LiFePO4 kept 98% capacity after five Phoenix summers.
  - **For this build:** new backlog item for leaving the van parked in summer.
- **#74435 "Critique my wiring diagram"** (2019): fuse every source (an inverter-charger is a source too), within 7″; match fuse to wire (2 AWG for 100 A); UL489 breakers on AC.
  - **For this build:** matches v53 and v126.
- **#138554 "Second alternator plus DC-DC"** (2025): both can feed the bank; keep total charge under 80% of the batteries' combined limit; a Nations 280 A gave about 195 A at highway speed.
- **#138445 "Maximizing solar layout"** (2025): match panel current for series strings, voltage for parallel; several controllers for shaded arrays; under-mount A/C frees roof space.
- **#127603 "Mixing 100 W and 175 W panels"** (2023): mismatched panels belong in parallel or on separate controllers; shading one cell string kills a series chain.
- **#69992 "Lithium UV/OV contactors"** (2018): wire battery protects with "battery" and "load" sides as labeled.
- **#101834 "Electrical layout ideas"** (2021): keep lithium inside the conditioned space for hot and cold trips.
  - **For this build:** your battery is inside.

**Heat**
- **#116976 "Battery and Espar in the pedestal"** (Sprinter, 2023): both fit only with repositioning; an install in front of the rear wheel well was simpler, with a short exhaust away from the slider.
- **#71019 "Webasto intake vs external sensor"** (2018): sensing at the intake made the heater stop short of the setpoint; an external sensor fixed it; know which side is intake before drilling.
  - **For this build:** if the Hcalory has a remote sensor, mount it in the living area, out of sun (#113710).

**Propane and water**
- **#143724 "Something rolling inside a new Manchester tank"** (2025–26): weld slag inside a new tank; Manchester warranty work goes through a certified propane dealer.
  - **For this build:** relevant if you choose an under-mount tank.
- **#146772 "Portable recirculating shower"** (2026): recirculated water needs reheating and is hard to filter; a pulsing handheld head or a bidet sprayer saves water.
- **#108626 "Two gray tanks"** (2022): put the dump valve on the driver side (US) for dump stations.

**Bed, seats and floor**
- **#106943 "Sofa beds for two kids"** (2022): check whether a sofa bed is crash-tested before using it as seating.
  - **For this build:** your son rides in the car seat on the factory bench (v76).
- **#146421 "Bed across the front seats"** (2026): a folding foam bed over swivelled front seats for a child; straps from the child-seat anchors keep a mattress from slipping.
- **#141649 "Reusing the factory floor"** (Sprinter, 2025): many keep the OEM ply, insulate under it and lay vinyl on top.
  - **On the Transit:** check whether your passenger van's floor can come up without disturbing the bench mounts.
- **#105360 "Installing custom panels"** (2021): rivnuts hold ¼″ ply better than factory clips.
  - **For this build:** matches v159.
- **#115481 "Roof platform"** (2022): cedar or aluminum slats on a rack.
  - **For this build:** not on the CCV cap (v158).
- **#94161 "Opening a locked cabinet"** (2021): a quarter-turn latch opened from an adjacent panel.

## Round 109 (2026-12-03, 4:40 PM PT): 18 threads
Source: forum 5 sorted by views, pages 521–524. Vehicle-specific Sprinter details are marked.

**Fridge**
- **#149264 "Fridge ices up fast"** (2026): van fridges have no defrost cycle; ice builds from humid air each time it's opened; open it less, get everything in one go, keep the seal clean (a thin film of silicone), dry items before they go in, and run the roof fan to lower humidity.
  - **For this build:** new backlog item for the BF65.
- **#105908 "Fridge smell after a spill"** (2022): lemon juice, a baking soda and peroxide paste left overnight, or OdoBan.
- **#126699 "Fridge compressor grinding"** (2023): intermittent grinding from a Danfoss BD35; check the controller's LED error codes.

**Electrical**
- **#139378 "Emergency chassis battery charge from the house bank"** (2025): a small switched circuit (8 AWG, 30 A breaker) from house to van battery for flat-battery emergencies, used only with the alternator charging off; a DC-DC is the cleaner answer.
  - **For this build:** another variant for v143; a jump pack (v93) is simpler.
- **#121032 "LED lights weak unless the ACR is on"** (2023): the fuse panel was getting only 8 V while USB ports nearby read 14 V, pointing to a bad feed between battery and panel.
  - **For this build:** exactly what v160's voltage-drop probing finds.
- **#96520 "Victron solar temperature compensation"** (2021): turn temperature compensation off for lithium; the BMS handles cold.
  - **For this build:** check the Rover's lithium profile has compensation off.
- **#76811 "Parallel battery wiring"** (2019): take positive from one end of a parallel bank and negative from the other to balance cable losses.
- **#143816 "Distributing power to roof lights"** (2025): a heavy positive feed with each light switched on its negative through a relay.
- **#146417 "Re-using commercial electrics"** (Sprinter, 2026): don't tie a lithium battery directly to lead-acid; use the DC-DC as the only link.
- **#129455 "8 AWG in a push-in distribution panel"** (2024–25): too big for the terminals; ferrules or a short pigtail.

**Propane**
- **#103100 "Custom-length propane hose"** (2021): propane or hydraulic hose shops make them to length; support rigid lines often or they fatigue.
  - **For this build:** relevant to your pending propane choice.

**Insulation, windows and water**
- **#84584 "FLIR insulation check"** (2020): an uninsulated panel at 97 °F vs 63 °F insulated; reflective surfaces fool thermal cameras (tape them); loose mineral wool can shed fibers in a vehicle.
- **#122546 "Puffy window covers"** (2023): XPLR covers measured 160 °F on the glass vs 100 °F on the fabric in summer.
  - **For this build:** matches v74.
- **#110437 "Cheap slider insect screen"** (2022): a magnetic garage-door screen cut to size works well for years; make it slightly tight so the magnets close.
  - **For this build:** matches v81.
- **#92434 "Thinsulate adhesive"** (2020): 3M 90 spray; check hardware stores.
- **#65016 "Tank breather routing"** (2018): loop the vent above the tank or up into a cabinet so it doesn't pump water out in traffic.

**Storage and under-floor**
- **#112833 "L-track under the bed platform"** (2022): hanging loads under a bed are fine; screw pre-drilled track with glue, or bolt through.
- **#129270 "Under-mount battery box behind the axle"** (Sprinter, 2024): allow for axle travel and lateral movement; exhaust there measured under 120 °F.
  - **For this build:** your battery stays inside.

## Round 110 (2026-12-03, 5:30 PM PT): 18 threads
Source: forum 5 sorted by views, pages 525–528. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#149229 "Cheap Amazon fuses and mounting directly to wood"** (Oct 2026): a remediated system had a riveted no-name ANL fuse in a clear plastic holder that overheated and scorched the wood behind it; buy name-brand fuses from the maker's own store; mount fuse holders, breakers and inverter-chargers on a non-flammable surface (FR4, PVC, phenolic, or a sheet of 0.025″ aluminum under them); UL-listed breakers.
  - **For this build:** new backlog item for the electrical bay's backer.
- **#134497 "Non-isolated DC-DC negative to chassis"** (2024): on a non-isolated charger the ground wire carries only the difference between input and output current, so a factory ground point is fine.
  - **For this build:** used in v162's note.
- **#92175 "Screws vs T-nuts on a backer board"** (2020): #10 screws hold 10–12 lb components fine; T-nuts let you remove parts without reaching behind; expanded PVC holds screws better than ply and doesn't mind damp.
- **#146241 "Breaker for a single panel"** (2026): you want a way to disconnect the panel; an Anderson connector breaks both poles at once and can be unplugged under load.
  - **For this build:** v53's 2-pole solar breaker covers this.
- **#146915 "Portable solar cable through a door"** (2026): rear door seals take a cord without damage for years; a flat white cable shows wear; don't run it through the slider.
- **#107813 "Victron solar stops charging"** (2022): it showed volts but no amps; a low-temperature limit or settings after a firmware update; the app shows why it isn't charging.
  - **For this build:** check the Rover's app for its stop reason before assuming a fault.
- **#97113 "Mismatched battery cable sizes"** (2021): an RV maker's 2 AWG negative against a 1/0 positive; size the negative the same, MRBF fuse on the terminal.
- **#109624 "Primary vs duplex wire"** (2022): SOOW cords route easily outside walls; both work.
- **#133643 "Shore breaker"** (2024): a Blue Sea 30 A main with stranded wire and ring terminals; avoid solid Romex.
- **#127792 "Adding to a lead-acid bank"** (2024): match type and age; load-test used batteries first.

**Heat**
- **#138939 "Heater duct material"** (2025): Espar ducts are much stronger than Chinese-heater foil ducts; high-temp silicone hose for intakes; ABS softens near 220 °F, too close to outlet temperatures.
  - **For this build:** your duct runs inside the D-pillar (v61); use the heater maker's duct there.
- **#115479 "Webasto at 7,000 ft"** (2022): reduced output at altitude; run on high for a couple of hours after returning low to clear soot.

**Floor, walls and storage**
- **#113153 "Is the factory subfloor too thin?"** (2022): bolt anything heavy through the metal floor with fender washers or backing plates; restrain for 10–20× weight; use the D-ring holes.
  - **For this build:** matches v62's floor anchors and v137.
- **#142773 "Countersunk PlusNuts"** (2025): for wood strips, T-nuts in the wood; PlusNuts belong in the metal.
- **#100952 "Spacers behind panels"** (2021): high-density neoprene strips or doubled ACM to bring panels flush with L-track.
- **#138219 "Insulating an awkward cavity"** (2025): stuff Thinsulate in with a stick.
- **#121716 "Reusing Thinsulate"** (2023): it can be reused; don't compress it.
- **#144364 "Gray tank and side steps"** (Sprinter VS30, 2025): some side steps clash with under-body tanks; a parent preferred a wide, straight-out step so a child doesn't slip.
  - **On the Transit:** your passenger van has a factory slider step.

## Round 111 (2026-12-03, 6:20 PM PT): 18 threads
Source: forum 5 sorted by views, pages 529–532. Vehicle-specific Sprinter details are marked.

**Electrical**
- **#111661 "Smoked Sterling B2B"** (2022): the DC-DC's input terminal block burned with no fuse blowing; a loose or contaminated wire end heated up over time; use ferrules or fine-strand tinned wire, never copper-clad aluminum, and re-check terminal tightness.
  - **For this build:** used in v163.
- **#87391 "AGMs not taking charge"** (2020): the house battery had no proper negative back to the chassis; a fuse protects wire, it isn't a current limiter; use a DC-DC to limit current.
- **#95943 "Mysterious draw, ACR clicking"** (2021): a simple ACR closes when either side rises above ~13.2 V, so solar can link the van battery; one battery dived to 10.8 V under an 11 A heater start.
- **#100025 "Renogy Rover vs battery monitor"** (2021): the Rover judges state from voltage; trust the shunt monitor for state of charge.
  - **For this build:** matches v110/v151.
- **#132155 "Running power to the heater cabinet"** (2024): one 8–10 AWG feed to a small fused block near the loads instead of several long runs.
  - **For this build:** matches v126.
- **#85972 "Electrical 101"** (2020): do a power budget first; LiFePO4 charges fine at 13.9–14.2 V.
- **#79391 "Battery switch positions while driving"** (2019): unanswered.
- **#128118 "8020 T-Matic internal fastener"** (2024): a new 15/40-series internal connector that needs no tapping.

**Fridge and water**
- **#80506 "DC fridge below freezing"** (2019): the fridge isn't harmed, but contents freeze and cans burst near 10 °F; snow on panels can let the battery run flat over a week.
  - **For this build:** matches v128.
- **#147261 "Dip tube for the pump feed"** (2026): a dip tube from the top keeps fittings above the water line; a check valve on its end keeps it primed; diaphragm pumps lift ~20″ from a jug.
  - **For this build:** matches v51's dip-tube jug cap.
- **#140348 "Wheel-well water tank balance"** (2025): about 275 lb on one side is fine if the build is otherwise balanced; secure it properly; a half-full tank sloshes.
  - **For this build:** your jug is small and low by the slider.

**Propane and stove**
- **#139107 "Dometic 2-burner stove burner"** (2025): a weak flame was a clogged orifice from boil-over, cleaned with alcohol and a cotton swab; a thermocouple doesn't affect flow.
  - **For this build:** new backlog item for the Roam stove.

**Floor, walls and windows**
- **#141937 "Floor trim"** (2025): RB Components rear-door trim for ¾″ floors, or hardware-store aluminum angle, or wood edging.
  - **For this build:** matches v89 and v157.
- **#103519 "Floor-to-wall spill containment"** (2021): commercial vinyl turned up the walls or polyurea; caulk a perimeter gap.
- **#94192 "Removable floor fasteners"** (2021–22): T-nuts in the ply for light items; anything heavy goes through the metal floor.
  - **For this build:** matches v62 and v156.
- **#141028 "Side window leaking"** (2025): a bonded window leaked because the Sikaflex bead was too small; a shop re-set it for $200.
- **#68291 "Roof care"** (2018): wax the roof; some coat it with Line-X.
- **#69496 "Covering seat-base cutouts"** (Sprinter, 2018): PVC foam board or a storage box behind the pedestal.

## Round 112 (2026-12-04, pages 533–536, 18 threads)
- **#67103 "Pop-top roof insulation"** (2019): polyiso board is the best value for a fibreglass cap, with a fabric or thin-ply liner so it survives knocks.
  - **For this build:** the CCV cap is foam-core already; any added insulation must stay inside the cap load limits (v158).
- **#94761 "MaxxFan sealant upkeep"** (2020): Dicor around the flange cracks after a few years; clean off loose bits and recoat with Dicor or Flexseal, never silicone over old Dicor.
  - **For this build:** the CCV cap fan gets the same yearly look.
- **#148575 "Drawer boxes: epoxy or Titebond III"** (2025): Titebond III plus pocket screws or dados is plenty for drawer boxes; epoxy only where joints are gappy.
- **#116796 "Gas vent distance from a door"** (2022): keep heater exhaust and propane locker vents well clear of the slider and any opening window (the installers quoted 12″ or more).
  - **For this build:** matches the heater exhaust guidance (driver side, away from the slider).
- **#93478 "Securing roof solar wires"** (2020): clip the wires every few inches with UV-rated clips; flapping wires chafe through in a season.
- **#114527 "MaxxFan chirping"** (2022): a chirp at some speeds is usually the motor bearing or a loose blade screw; tighten first, then MaxxAir support replaces the motor.
- **#104864 "DC-DC size, 2021 gas Sprinter"** (Sprinter-specific, 2021): the poster stuck to 80 A or less from the Sprinter's alternator.
  - **For the Transit:** the dual-alternator/dual-battery Transit takes power from CCP1/CCP2 within Ford's ratings instead (v143).
- **#125821 "Off-centre roof cutouts"** (2023): DIYvan and similar adapters let a fan sit between ribs; measure ribs before cutting.
  - **For this build:** the fan is in the CCV cap, so this doesn't apply to the van roof.
- **#106232 "1-2-BOTH battery switch"** (2021): fine for isolating banks but don't leave it on BOTH with mismatched chemistries.
- **#133087 "Fridge fuse"** (2024): fuse the fridge lead near the bus at its wire rating, typically 10–15 A.
- **#105867 "Curtain fabric"** (2021): blackout-lined polyester or Thinsulate-backed fabric; magnets or track at the top.
- **#85456 "Inverter outlet"** (2020): a GFCI outlet wired from the inverter output, with the inverter's ground bonded to chassis.
- **#90630 "PowerAssist"** (Victron, 2020): shore-power assist only matters for small shore circuits.
- **#108415 "Stacked solar panels"** (2022): partial shading of one panel drags a series string down; parallel copes better with shade.
- **#110531 "Combo cooktop"** (2022): a two-burner propane hob plus induction covers most cooking.
- **#104249 "Tank sensor"** (2022): external capacitive strips read reliably through poly tanks.
- **#102156 "Plumbing diagram"** (2021): a simple tank → strainer → pump → faucet layout, with a winterising tee.
- **#133748 "Induction or butane"** (2024): induction is clean but heavy on the battery; a portable butane stove is the cheap backup.

## Round 113 (2026-12-04, pages 537–540, 18 threads)
- **#121805 "Propane locker with 80/20?"** (2023): an 80/20-framed locker needs every panel joint sealed (silicone) to stay gas-tight; one owner ran a ply locker with two floor vents and two alarms for five years without issue.
  - **For this build:** relevant if the user picks the sealed-locker option for the cylinder (waiting item).
- **#106392 "Severed battery monitor connection"** (Renogy 500 A monitor, 2022): wires broke at the connector pins from flexing; strain-relieve the monitor cable and solder or re-pin carefully.
  - **For this build:** clamp the shunt-to-display cable near both ends (v110, v134).
- **#144211 "Heat recovery ventilation"** (2025): HRV isn't worth the space and holes in a van; a small heater plus fan ventilation handles condensation.
- **#113543 "Solar controller and monitoring"** (2022): a Bluetooth shunt gives the battery data that matters; a temperature sensor can block cold charging.
- **#79657 "Should solar be switchable?"** (2019): panels → fuse → switch → controller → breaker → battery; connect the battery side first and let the controller settle before the panels (matches v150).
- **#86216 "Light switches by the slider"** (Sprinter B-pillar, 2020): the seat belt mechanism is inside the B-pillar, so check before drilling.
  - **For the Transit:** the Transit's B-pillar also holds the belt retractor; mount switches on the cabinet end or C-pillar trim instead.
- **#114746 "Wire sizing for solar charging"** (2022): size for under 2% drop at about 80% of panel rating; don't fit an AGM temperature sensor to a lithium setup on controllers with a lead-acid compensation curve.
- **#146781 "MaxxFan controller vs remote"** (2026): wired keypads can be paralleled with RJ45 cable; a reed switch on the lid gives open/closed feedback.
  - **For this build:** a lid reed switch could feed the v95 pop-top-up warning.
- **#110645 "Will my bench close when parked uneven?"** (2022): a 15-series frame barely flexes; ⅛–¼″ clearance on lids and drawers is enough.
- **#119670 "AC distribution panel"** (2023): breaker each AC circuit and size the feed wire for the inverter's full output.
- **#109905 "120 V ground"** (2022): the shore earth usually goes to the inverter's case; check the inverter manual for its neutral-ground bonding.
- **#135737 "Wiring diagram critique"** (2025 Sprinter, 2024): batteries in parallel need equal-length cables to a common point; a double-pole disconnect between panel and MPPT; separate MPPTs for mismatched panels.
- **#147763 "Roof rack bolts after insulation"** (Sprinter, 2026): plan roof fasteners before closing the ceiling; seal every bolt.
  - **For this build:** the CCV cap covers the roof, so this applies only to the cap's own fixings.
- **#86509 "Fridge noise"** (2020): the condenser fan is the usual noise; check the vibration mounts; enclosed fridges are quieter but need airflow (v71).
- **#121724 "Exterior water fill"** (2023): buy brand-name fills (Valterra) from RV suppliers.
- **#108519 "Water tank position"** (T1N, 2022): fresh tank between the wheel wells inside, grey under the van, sized about the same.
- **#76678 "Propane line from an undermount tank"** (2019): either through the floor with a grommet or use an inside locker so there's only one hole.
- **#141630 "Fan position"** (2025): put the fan away from the air inlet for cross-ventilation; near the kitchen if cooking inside.

## Round 114 (2026-12-04, pages 541–544, 18 threads)
- **#149751 "Why carrying 1 lb propane cans inside is a bad idea"** (2026): in a Kingman RV fire, 1 lb cylinders inside ruptured while the exterior tanks survived. marklg: cylinders start venting near 120 °F, and in a small closed space that vented gas can exceed the lower explosive limit (it happened to him in Phoenix). Store small cans upright so the relief valve vents vapor, outside or in a vented locker, and check the valve for a slow leak with soapy water after removing the stove.
  - **For this build:** applies to any 1 lb cans or butane canisters carried for the Roam stove, especially with the van parked hot.
- **#104338 "Dual charger hookup and a warm cable"** (T1N, 2021): a warm cable means a bad crimp; measure the drop across it under load; never solder inside a crimp (it cracks); rebuild with a hydraulic crimper.
- **#149454 "When does an aux battery make sense?"** (Sprinter, 2026): pointless with a large lithium house bank.
  - **For the Transit:** the dual-battery Transit's second battery is part of Ford's system; leave it and take power from CCP2 (v73).
- **#84260 "Fridge on 12 V or 120 V"** (2020): a compressor fridge runs more efficiently straight on 12 V than through the inverter (10%+ saved).
- **#90146 "80/20 rail slides"** (2020): McMaster rail slides let two extrusions telescope, used for a pull-out bench/bed.
- **#68371 "Making inverters LiFePO4 friendly"** (2018): built-in low-voltage cutoffs protect the device, not the battery; use an adjustable LVD or the remote-enable input set around 12.1 V.
- **#147977 "MaxxFan with a factory headliner"** (Sprinter crew, 2026): contoured framing behind the headliner gives the trim ring something to screw into.
  - **For this build:** the CCV cap fan uses CCV's own framing, so this doesn't apply.
- **#136777 "L-track sizes"** (2024): L-track and fittings vary by maker; buy track and accessories from one reputable source.
- **#109419 "Quality crimp lugs"** (2022): Burndy, Panduit, Ancor, T&B, Ilsco, Molex, with the matching die.
- **#119358 "Simple wiring diagram"** (2023): fuse to protect the wire (a 100 A fuse can't sit on 6 AWG); size the main fuse to real loads plus 25%; fridges and heaters hate voltage drop.
- **#149027 "Orion XS wiring"** (2025 Sprinter, 2026): Sprinter-specific: the MIDI fuse block under the driver seat with an MB busbar (9075454100).
  - **For the Transit:** use CCP2 under the driver seat per Ford's BEMM (v73).
- **#92343 "Fan not working"** (2020): check polarity at the nearest splice; MaxxFan wire colours are unexpected, so read the manual.
- **#69027 "Fan seems weak"** (2018): weak airflow is usually no open inlet or the lid not fully up; two 4″ floor deck vents near the rear made it "like AC" (matches v75, v147).
- **#128022 "Pressure when closing doors"** (Sprinter, 2024): a sealed cab bulkhead flexes when doors slam; the factory body vents must stay unblocked.
  - **For this build:** the cab curtain isn't airtight, so no issue, but find where the Transit's body pressure-relief vents are and don't seal over them when insulating.
- **#123697 "2nd fan or boat hatch skylight"** (2023–24): a boat hatch leaked because its rubber lip was too short; use a van-roof-rated skylight.
- **#77193 "L-track over wall panelling"** (passenger Sprinter, 2019): E-track over the factory plastic panels worked fine; angled track spreads load.
  - **For this build:** the Transit passenger van's factory panels can take light L-track if it's fastened into ribs behind (v156).
- **#149675 "Roomygami fold-out bedroom"** (2026): a rear-door replacement slide-out; replies note soft walls trade security and stealth for space.
- **#146384 "Espar vent mode"** (2026): don't mix outside air into a combustion heater's inlet; keep ventilation separate (roof exhaust fan plus windows).

## Round 115 (2026-12-04, pages 545–548, 18 threads)
- **#128540 "Fridge indecision"** (Sprinter 170, family of four, 2024): a 130 L-class upright plus a removable portable fridge as overflow on long trips; uprights save kneeling.
  - **For this build:** the BF65 chest fridge suits the 148″; a second portable for long trips is an option.
- **#120971 "Two chargers on one battery"** (2023): a DC-DC and a solar controller charge together without conflict; if the BMS trips open with no load, controllers can fault or spike, so keep a small load on while charging (marklg).
- **#136241 "Espar D2 low voltage"** (2024): a five-year-old AGM at a shunt-reported 71% couldn't start the heater; the shunt hadn't been synced, and start-up draw sags voltage. Size for winter.
  - **For this build:** matches v138 (heater start current) and v151 (monitor drift); LiFePO4 holds voltage far better.
- **#106506 "Reflectix on the roof"** (2022): Reflectix in gaps does little; fill cavities with Thinsulate or wool.
- **#49618 "Front seat bed for a child"** (2016): a 60 × 24 × 2″ mat on ply across the cab seats (no replies).
- **#69241 "1000 W inverter install"** (2018): tie into an existing properly fused feed; ground to a factory stud nearby; use DC-DC adapters rather than the inverter for DC devices.
- **#137877 "Fan and solar layout"** (2025): roof rack panels and extra crossbars add weight high up; leave out what you don't need.
- **#144359 "DC-DC straight to the starter battery"** (2024 Sprinter, 2025): Sprinter-specific: MB's 80 A tap limit; the poster set the charger to draw only above 12.8 V.
  - **For the Transit:** stay with CCP2 and Ford's ratings (v73); an input voltage threshold on the Orion is a good extra safeguard.
- **#105457 "Bed rail material"** (2021): 2 × 2 × ⅛–3/16″ aluminum angle is plenty for bed rails bolted into rivnuts.
- **#110932 "Southco latches for ¾″ doors"** (2022): Southco M1 latches come in several panel thicknesses; order the one for your panel (Orton used M1-63 with ½″ ply).
  - **For this build:** check the M1 variant against the panel thickness (v66).
- **#113535 "Scary electrical build quality"** (2022): a shop list of faults: many lugs on one post, no fuses on big cables, solid-core wire, uncovered terminals near stored metal. A good checklist against the v79/v116/v137/v163 notes.
- **#97625 "Sliding doors on 80/20"** (2021): 80/20 sliding door rails can rattle and let in dust; hinged doors or open baskets instead.
- **#121445 "MaxxFan remote lost connection"** (2023): remotes aren't paired; check batteries and line of sight to the IR receiver; conformal-coat the control board against moisture.
- **#94309 "Charging a parallel bank with a small charger"** (2021): charge parallel batteries together at the bus bar; loads during charging are fine.
- **#104073 "Bogart SC-2030 as a DC-DC"** (2021): a solar controller fed from the alternator often gets too little input voltage; use a proper DC-DC.
- **#86840 "Inverter/charger shore limits"** (2020): check the real transfer limit, not the spec sheet; reviewers found 24 A cutoffs on a "30 A" unit.
- **#66379 "Threaded battery terminals"** (2018): use ring terminals on threaded posts; no adapters needed.
  - **For this build:** the Renogy has threaded posts, as drawn.
- **#115124 "Voltage rises when the heater runs"** (2022): the load kicks the solar controller back into bulk, or a bad ground skews the reading; check grounds and test with solar off.

## Round 116 (2026-12-04, pages 549–552, 18 threads)
- **#69154 "House system to the van battery"** (T1N, 2018): under-seat terminals on the T1N are only for 10–20 A; run cable to the battery in conduit, 5″+ from the exhaust. Based on Orton's Transit schematic.
  - **For the Transit:** CCP2 is rated for far more (v73); keep the 5″ exhaust clearance (v119).
- **#85057 "Longer seat-mount bolts after raising the floor"** (NV3, 2020): stock seat bolts there are M12 × 1.5 × 35 class 10.9 flange-head; owners used 50 mm class 10.9 and hardwood or metal spacers, not soft ply.
  - **For this build:** matches the v62 anchor note (M12 × 1.5 class 10.9); measure the Transit's thread depth before choosing length.
- **#117644 "Carrying a 5 lb propane tank"** (2023): in Australia and Canada, propane inside the vehicle must be in a sealed compartment vented low to outside.
  - **For this build:** supports the waiting propane-location decision.
- **#72882 "Insulating coolant lines"** (2019): neoprene refrigeration-line insulation wrapped in cloth-reinforced foil tape lasts years under the van.
- **#92720 "Pre-cut Thinsulate"** (2020): cut-pattern threads exist; most cut it themselves.
- **#104565 "Electrical feedback"** (2021): MRBF fuses on each battery post (higher interrupt rating than ANL); a 2-pole disconnect between panels and controller.
- **#85021 "Fan reversed on the roof"** (2020): don't mount a MaxxFan with its lid opening forward; it can lift at speed.
  - **For this build:** check the CCV cap fan's lid hinges at the front (opening toward the rear).
- **#62526 "CCV top and a ladder"** (Sprinter, 2018, no replies): CCV said it needs the whole gutter, so a gutter-clamped ladder had to be modified.
  - **For this build:** any future ladder or rack has to clear CCV's gutter flange; ask CCV first.
- **#67101 "Roof cover"** (2015 Sprinter, 2018/2025): paint loss on seams; few full covers for high roofs.
- **#70236 "Espar stopped overnight"** (2018): the fridge plus heater start (up to ~17 A for a few seconds) overloaded a Victron controller's load port; power the heater from the fuse block or bus.
  - **For this build:** the heater and fridge are on the fuse block (v96), not a controller load port.
- **#78053 "Thinsulate in crossmembers"** (2019): stuffing channels does little against thermal bridging; aim for a continuous layer between metal and the living space.
- **#115595 "Angled 80/20 bracing"** (2022): 45°/135° connectors exist for triangular end braces.
- **#132598 "Exterior fridge vent"** (RoadTrek, 2024): absorption-fridge vent grilles; not relevant to a compressor BF65.
- **#139716 "Cabinet to floor: rubber mat?"** (2025): mount rigidly; a thin closed-cell foam or neoprene layer only stops wood-on-metal squeaks (matches v117).
- **#134968 "Undermount tank near a muffler"** (2019 Sprinter gas, 2024): an ASME tank ½″ from a muffler reached 170 °F at the surface; keep ~1½–2″ plus a heat shield, and mount where the exhaust is cooler (toward the rear).
  - **For the Transit:** if an under-mount tank is chosen, check the gas Transit's exhaust route before picking the spot.
- **#108947 "Water fill fittings"** (2022): McMaster and US Plastics for awkward sizes; flex couplings for tight bends.
- **#58479 "Relay vs alternator size"** (2012 Sprinter, 2017): a voltage-sensing relay doesn't depend on alternator size. Sprinter-specific option codes.
- **#88194 "Bench seat to bed"** (2020): Travois benches fold into beds; aftermarket benches are rarely crash-tested.

## Round 117 (2026-12-04, pages 553–556, 18 threads)
- **#147579 "Ventilation with LFP batteries"** (2026): after a shed battery fire video, owners agree on ventilation for any chemistry, a good BMS and gas detectors; one notes CO alarms also react to hydrogen, and an overcharged flooded battery set one off in a closed van in the sun.
  - **For this build:** the electrical bay is vented (v85) and has CO alarms nearby (v77); LiFePO4 doesn't gas in normal use.
- **#56757 "Sink over the battery"** (2017): fine with a plastic drip baffle; never a metal shield that could drop onto terminals.
- **#69548 "Covering passenger-van windows"** (2018): curtains plus magnetic covers; heat loss handled by the heater.
  - **For this build:** matches v74 (your van is a passenger Transit with all its windows).
- **#94703 "Missing inverter ground"** (2021): cheap outlet testers mislead on inverters; a 1,500 W cooktop on a 2,000 W inverter faulted from voltage sag or surge.
- **#133788 "Insulation with a FLIR camera"** (2024): insulated walls kept a dark van ~10 °C cooler inside; absorption fridges on AC are very inefficient.
- **#98601 "Duplex wire at the fuse block"** (2021): strip a few inches of outer sheath and split red/black to fuse and negative bus; label both ends.
- **#136568 "DC-DC instead of a battery separator"** (Sprinter, 2024): LFP needs a DC-DC; fuse near the chassis battery and on the output; one Sterling 60 A nearly failed catastrophically; the Victron Orion XS 50 A is well liked.
  - **For this build:** matches v73.
- **#77470 "LEDs flicker with the water pump"** (2019): pump brush noise on a shared feed; a capacitor (1,000 µF plus a small one in parallel) at the dimmer fixed it, as did moving the pump to its own feed.
- **#92466 "Pump runs but sucks air"** (Shurflo 2088, 2020): a slightly loose inlet nut or filter bowl lets air in; tighten every suction-side joint.
- **#100559 "Insulating the floor"** (2021): minicell under the floor; rugs on top.
- **#129042 "Transit seats in a Sprinter"** (2024): 31″ and 36″ rear Transit seats fit; on the 1+2+1 version the belts mount outside the seat and stick into the aisle.
  - **For the Transit:** your van has the factory bench; the 31″ seat note (#104649) already covers clearance.
- **#98102 "Bolt latch on the rear doors"** (2021): fix the factory locks instead; a cane bolt isn't secure.
- **#106530 "Rear bench location"** (2022): bench and mounts must take 10–20 g × (seat + occupants); only crash-tested setups are certain.
  - **For this build:** the factory Transit bench stays (v76).
- **#72263 "Parallel bank wiring"** (2019): take charge and load from diagonally opposite corners or a common bus with equal cables.
- **#95545 "LED control panels"** (2021): wireless switch panels save wiring.
- **#139869 "Solar battery went flat"** (Renogy 40 A, 2025): charging power stations at sunset flattened the bank; it recovered when the sun came up; read the controller's error codes.
- **#68062 "Panel bolts"** (2018): 80/20 flanged button heads or McMaster bolts through black grommets so panel holes don't wear.
- **#94305 "Heater exhaust bends"** (2021–22): limit total bends (~270°), slope downhill, silencer near the outlet.
  - **For this build:** matches v132.

## Round 118 (2026-12-04, pages 557–560, 18 threads)
- **#134658 "Battery heating strategy"** (2024): for batteries without built-in heat, pads on an aluminum plate under a separate thermostat (Inkbird-type, relay above 10 A); don't over-insulate the enclosure, since batteries make heat when charging hard.
  - **For this build:** the Renogy is self-heating (v141), so no pads needed.
- **#139445 "80/20 T and L joints by tapping the end"** (2025): end-tapped through-bolt joints work but are hard to get square; proper end fasteners use 80/20's 2° deformation to resist loosening.
- **#119422 "Faucet connection"** (2023): most faucets are ⅜″ compression or ½″ NPT; brass compression tees from supply houses.
- **#57112 "Spray foam warping panels"** (2017): closed-cell spray foam can warp thin outer panels; a decoupling layer was proposed.
- **#141662 "Charging a second LiFePO4 from the house battery"** (2025): a small 1–5 A DC supply or a small DC-DC tops it up without the inverter; a direct relay gives large inrush.
- **#142705 "Gluing solar brackets to the roof"** (2025): bond area matters; Sika can peel the paint off; add bolts; Loctite 243 or nylocks, not split washers.
  - **For this build:** the panel is on the CCV cap, so ask CCV (v158); matches v123.
- **#145167 "Shop left the batteries flat"** (Winnebago View, 2026): low house-battery voltage can set off a propane alarm; tell shops which disconnect to use.
  - **For this build:** label the house battery switch and tell any shop how the systems are isolated.
- **#149291 "Flexible panels taped to roof ribs"** (2026): taping only to ribs won't hold at speed; use rigid panels on proper mounts.
- **#64976 "Panels in series or parallel"** (2018): check the controller manual's recommended string voltage.
- **#86490 "Filling floor corrugations"** (VS30, 2020): leave the corrugation ends open so spills and leaks can drain and dry; sealed floors are the ones that rust.
  - **For the Transit:** the same applies to the Transit's ribbed floor under the factory floor covering.
- **#99425 "Fridge lid prop"** (2021): a strap or child latch keeps an idle fridge open a crack without swinging open while driving.
- **#105469 "Quieting the heater fuel pump"** (Webasto, 2021): a fuel loop before the pump, an elbow after, and a rubber sandwich mount on a chassis rail, not the floor pan.
  - **For this build:** the Hcalory's pump is in its box outside (v94).
- **#109262 "Re-sealing a solar roof plug"** (2022): clean old sealant off completely; new sealant doesn't stick to old, dirty sealant; avoid no-name glands.
- **#95874 "Condensation inside the MaxxFan"** (2021): droplets inside a closed fan after heavy rain (no replies).
- **#144502 "Floor heat"** (2025–26): 12 V seat-heater pads under a rug, or 120 V heating film when plugged in; keeps feet warm, doesn't heat the van.
- **#119911 "Under-seat taps"** (2023 Sprinter AWD): Sprinter-specific F150 fuse block positions.
  - **For the Transit:** use CCP1/CCP2 per Ford's BEMM.
- **#64884 "Space around a 12 V cooler"** (2018): only the vent areas need open air (intake and outlet); the rest can be boxed in.
  - **For this build:** matches the rear-bay fan (v71).
- **#141453 "Under-van battery box"** (Sprinter, 2025): costly boxes in the spare-wheel well make connections hard to inspect.

## Round 119 (2026-12-04, pages 561–564, 18 threads)
- **#92066 "Propane installer"** (BC, 2020): for motorhome insurance status in BC, the whole propane install must be certified by an approved gas inspector.
  - **For this build:** check your insurer's rules before any fixed propane install (part of the waiting propane decision).
- **#124799 "Trim for wall and ceiling gaps"** (2023): Outwater Plastics for trim profiles; flexible trim or upholstered backer rod for uneven edges.
- **#133331 "Wire size for a 130 L fridge"** (2024): 18 ft of 10 AWG is good to about 20 A at 3% drop (Blue Sea Circuit Wizard).
  - **For this build:** matches v83/v126.
- **#141557 "Seat bolts after raising the floor"** (2025): use metal crush sleeves or laser-cut aluminum spacer stacks, and replace foam with dense ply around each bolt so nothing compresses.
  - **For this build:** matches v65 (hard pads, wood blocks under through-bolts).
- **#100728 "How many LEDs in parallel"** (2021): no limit beyond wire and fuse; twelve 1.2 W lights draw 1.2 A.
- **#115148 "1 lb grill on a low-pressure system"** (2022): a grill's own regulator may starve on an 11″ WC supply.
- **#124724 "Roof weight"** (Sprinter, 2023): roof crossbeams only carry the skin, snow and a vent; heavy loads go to the roof-rail region.
  - **For this build:** the CCV cap carries the panel and fan; ask CCV (v158).
- **#143894 "Heater under a passenger-van seat base"** (Sprinter passenger, 2025): passenger seat bases leave less room; a 2 kW heater fits at an angle.
  - **For the Transit:** not needed (heater runs outside), but note the passenger Transit's seat bases differ from cargo vans if one is ever fitted.
- **#108940 "Ceiling boards cupping"** (2022): dry, straight boards sealed both sides are fine; ~70 lb of wood on the ceiling is a lot of weight up high.
- **#111494 "Coax near power wiring"** (2022): snap-on ferrites for radio-frequency noise.
- **#120377 "Bed over wheel-well cabinets"** (2023): 80/20 framing, not ply alone, carries the bed.
- **#72317 "Tapping cabin light wiring"** (2013 Sprinter): Sprinter-specific wiring diagrams.
- **#146072 "Planning under-bed cabinets"** (2026): build a cardboard or cheap-ply mock-up and use it on a trip before cutting good material.
- **#135071 "Starter battery low from an electric door"** (VS30, 2024): a small DC-DC (Orion-Tr 18 A, Xantrex Echo-Charge) or an inverter/charger's trickle output keeps the chassis battery up.
  - **For this build:** matches v143.
- **#99440 "Body panel adhesive"** (2021): the flexible seam sealer between outer and inner panels often lets go; it's normal.
- **#120338 "Stovetops"** (2023): see one in person; one model's glass-lid hinges were broken on show units.
- **#69600 "Pop tops on high roofs"** (2018): CCV fits pop tops to low and high roof vans; insulation is the trade-off.
- **#64732 "Adding a back seat for a baby"** (2018): shops are reluctant for liability reasons.
  - **For this build:** the factory Transit bench is the right place for your son's car seat (v76).

## Round 120 (2026-12-04, pages 565–568, 18 threads)
- **#95916 "Crosswise rear bed"** (NCV3 passenger, 2021): the Sprinter is about 69–70″ wide at the floor and narrower higher up; crosswise only works for shorter sleepers or on a diagonal. Graphite Dave (Transit) switched from crosswise to lengthwise.
  - **For the Transit:** measure your crosswise bed's real length between the finished walls at mattress height; the model's bed check covers this.
- **#141054 "Fuse between panels and controller"** (2025): with one string and properly sized wire, panels can't overload the cable, so a 2-pole disconnect is used rather than a fuse; fuse the controller-to-battery side.
  - **For this build:** matches v118.
- **#85183 "Drop-down cabinet hinges"** (2020): institutional hinges allow a 180° drop on overlay doors.
- **#105038 "Shore power inlet"** (Sprinter passenger, 2021): a 20 A inlet is usually enough; an auto-eject plug on the lower sill. Orton's Transit site cited.
- **#99849 "Keeping the starter battery up"** (2021): Trik-L-Start-type devices charge the starter battery when the house side is above ~13.2 V; or pull the dome-light ground when parked.
  - **For this build:** matches v143.
- **#103434 "Removable table on 80/20"** (2021): French cleat into the slot, or slide-in plastic connectors locked with a T-nut.
- **#132221 "Dented rear door from a gear panel"** (Sprinter, 2024): heavy rear-door racks need reinforcement and gentle closing.
  - **For this build:** nothing hangs on the Transit's rear doors in this design.
- **#95347 "Upper cabinet organisation"** (2021): felt bins, wire baskets or friction-fit cardboard dividers stop rattles.
- **#147979 "Pump short-cycling every second"** (2026): with no visible leak, it's grit on the pump's internal check valve; clean the valves. An accumulator only lengthens the cycle.
  - **For this build:** matches v127.
- **#97871 "MaxxFan wire colours"** (2021): on a MaxxFan the tagged black wire is positive.
- **#104180 "Storage under the panels"** (2021): raised decks cost a little fuel; mount far back.
- **#96540 "Rear door window covers"** (2021): ½″ foil-faced foam boards cut to the glass, held by the rubber trim.
  - **For this build:** matches v74.
- **#140666 "Seat-base wiring"** (Sprinter, 2025): taped vinyl caps on butt splices slid off in heat; adhesive heat shrink instead.
- **#104035 "Wrench across the battery"** (2021): disconnect negative first; sleeve wrenches; a fuse at the battery.
  - **For this build:** matches v145.
- **#130432 "Stainless in aluminum"** (2024): Tef-Gel or Loctite 8023 marine anti-seize prevents galvanic corrosion of stainless fasteners in aluminum outdoors.
- **#123979 "Exterior propane quick-connect"** (2023): a panel-mount bulkhead with a quick-connect; protect it from road debris; leak-test.
- **#90440 "Windows that open"** (2020): top-hinged windows from Tern Overland and others.
- **#73015 "Switching chargers between lithium and AGM"** (2019): don't charge mixed chemistries together; separate banks.

## Round 121 (2026-12-04, pages 569–572, 18 threads)
- **#140720 "Should LiFePO4 stop short of 100%?"** (2025): in theory a little longer life, in practice LiFePO4 lasts 10+ years either way; one owner sets the storage charger lower than the trip chargers.
  - **For this build:** matches the v121 storage advice (60–80% for months).
- **#100959 "Do I need a shore charger?"** (2021): only as a backup if solar keeps up; a DC boost converter charges an e-bike more efficiently than an inverter.
- **#132771 "DC-DC heat"** (2024): the Victron Orion XS 50 A wastes only ~14 W at full output and runs much cooler than older units; mount it vertically with airflow; avoid older Sterling units.
  - **For this build:** matches v142.
- **#92861 "Gap between fan and panels"** (2020): 2–3″ ahead of the fan and 6″+ behind worked without shading trouble.
  - **For this build:** the model keeps 4″ (v63).
- **#103890 "Blue Sea AC main breaker"** (2021): neutrals pass through the bus bar; hots go through separate breakers.
- **#115419 "Stepping down wire after a breaker"** (2022): size to the charger's input draw (20–30% over its output); avoid ANL fuses with push-in wire clamps; use name-brand MRBF/MIDI/Maxi fuses.
- **#88461 "Electrical critique"** (2007 Sprinter, 2020): a 50 A DC-DC usually wants about a 75 A fuse at the source (check its manual).
  - **For this build:** matches v85 (70–80 A at CCP2).
- **#103487 "Cargo box over a centre fan"** (2021): taller crossbars let the fan open under a box.
  - **For this build:** nothing goes over the CCV cap fan.
- **#107401 "Where to carry propane"** (2022): don't put a cylinder on the rear door, as it's the first thing hit in a rear-end crash; under-mount RV tanks go ahead of a body member; NFPA 1192.
  - **For this build:** adds to the waiting propane-location decision (rules out a rear-door carrier).
- **#111244 "Panels on racks or direct"** (2022): DIYvan towers or 80/20 crossbars; Orton's direct-mount method on his Transit is quieter and simpler.
- **#116799 "Stand-alone door alarm"** (T1N, 2023): wireless home-alarm sirens with magnet door sensors, run from 12 V, need no van wiring.
- **#142436 "LED strips in new cabinets"** (2025): dense RGBW strips were too bright even at 1–3% dim; use lower-density strips for background lighting.
- **#125510 "Adding floor tie-downs"** (2023 Sprinter): look underneath first; backing plates under the floor.
  - **For this build:** matches v139.
- **#123425 "50 A breaker tripping on the DC-DC"** (2023): thermal breakers need ~250% of continuous load; a 50 A charger can draw 70 A+; use an 80–100 A fuse instead.
  - **For this build:** matches v85 and v105.
- **#139186 "Battery smell and a shock from the frame"** (2025): a sulfur smell is overcharging and a shock from the body on shore power is a dangerous ground fault; stop and get a marine electrician.
- **#76716 "Monitor charged-voltage setting"** (2019): set just below absorb.
  - **For this build:** matches v151.
- **#130439 "Two alternators into one bank"** (2024): any number of chargers is fine if each is set for the battery; don't tie straight into the van alternator without a DC-DC.
- **#86642 "Laundry tub as a sink"** (2020): a small stainless bowl is better in a van.

## Round 122 (2026-12-04, pages 573–576, 18 threads)
- **#143468 "Replacement ASME tank: Manchester or Flame King"** (Winnebago ERA, 2025): a Flame King 16 gal ASME tank costs about a third of the Manchester; ask a propane dealer about quality.
- **#113242 "Light L-track hooks"** (2022): plastic L-track hooks for bags and pouches.
- **#104038 "Panel bed rattle"** (2021): neoprene or EPDM strip, rubber grip pads or doormat strips on the rails stop rattles.
  - **For this build:** matches v117 (foam tape on rails and stops).
- **#145861 "UV filter: whole system or drinking tap"** (2026): a whole-system UV/filter cut flow badly; a separate drinking tap keeps pressure elsewhere.
- **#134462 "Alternator charging shows negative"** (T1N, 2024): turned out to be a known BMS app bug; a real shunt settles it.
  - **For this build:** matches v110.
- **#146640 "Havelock wool adds polyester"** (2026): Havelock's van batts are now 10% polyester binder; Thinsulate as the alternative.
- **#107326 "Condensation on an inside water tank"** (2022): owners don't see it in practice.
- **#140472 "Battery faults when the inverter is connected"** (2025): a big inverter's capacitors draw hundreds of amps at first connection and trip the BMS; precharge through a resistor or a 100 W bulb for a few seconds, or power the inverter/charger from shore first.
  - **For this build:** extends v133 (switching order).
- **#114922 "Diagram check"** (2022): Class T for the inverter, MRBF on each battery post, no ANL on big circuits; fuses sized to the wire with headroom over motor start current (fridge 10 A, pump 15 A).
- **#65397 "Pull-out bed slats"** (2018): ¾″ ply is much stiffer than ½″ for a 30″ span.
- **#99594 "Cabinet and fridge locks"** (2021): marine slam latches retrofit onto most cabinets.
  - **For this build:** matches v66.
- **#105033 "Running wire past body bulkheads"** (2021): small grommeted holes in the vertical body stiffeners are fine; or route behind cabinets where wires stay reachable.
- **#111026 "Stainless bolts in aluminum roof track"** (2022): Loctite 243 or 8023 marine anti-seize with stainless in aluminum; Tef-Gel; VHB tape under the track as a seal.
  - **For this build:** built into v174.
- **#111366 "Diesel heater fuel line quality"** (2022): the rubber joiners on a no-name heater's fuel line rotted in six months and let air in; the nylon line was fine. Use fuel-rated hose for the joins.
  - **For this build:** check the Hcalory's fuel-line joiners each season.
- **#71700 "Diesel leak at an aftermarket sending unit"** (2017 Sprinter, 2018): use fuel-tank sealant and check the factory unit's seal.
- **#125711 "Pump and tee placement"** (2023): every tap must be on the pump's outlet side; flexible connections and a loop reduce pump noise.
- **#82766 "Heater run hours"** (2020): Espar's EDiTH software reads total hours.
- **#86219 "Rotary roof vents"** (2020): passive turbine or Flettner vents for parked ventilation; check rain and bug proofing.

## Round 123 (2026-12-04, pages 577–580, 18 threads)
- **#143978 "Topping up a starter battery from solar"** (2022 Sprinter, 2025): House2Start-type chargers (successor to the Trik-L-Start) keep the starter battery up from the house bank; they need a common ground.
  - **For this build:** matches v143.
- **#119685 "Tape vs 3M 90 for Thinsulate"** (2023): the adhesive only needs to hold until the panels go up.
- **#106433 "Finding a plumbing leak"** (2022): a pump that restarts every few minutes with taps closed shows a leak; run the pump to pressurize and check fittings.
- **#145533 "Making sense of a shop-built system"** (2019 Sprinter, 2026): ask the builder for a schematic; label everything.
- **#69248 "Bike under the bed"** (2018): 36–37″ clear fits most bikes with the front wheel off.
- **#146030 "Partition wall behind seats"** (Sprinter 15-passenger, 2026): plywood alone won't hold cargo in a crash; posts clamped to the floor structure and roof ribs.
- **#139664 "Wiring diagram"** (UK, 2025): size inverter cables for 1% drop (Blue Sea calculator).
  - **For this build:** matches v53 (2/0).
- **#89321 "LiFePO4 voltage swings"** (2020): 14.4 to 13.4 V is a small change in charge; a re-bulk after a small load is normal.
- **#104374 "Starter battery over winter"** (2019 Sprinter chassis, 2021): Sprinter-specific disconnects (foot-well plug, aux battery fuse).
  - **For the Transit:** see v121/v143 for storage and top-up.
- **#130224 "Bugs trapped between the screen and the door"** (2024): lights draw insects onto the door and mesh; turn the lights off for a while, run the roof fan blowing in, and knock the mesh from inside before closing; LEDs attract fewer than fluorescents.
- **#144731 "Solar on a pop-top"** (GTRV pop-top, 2025): flexible panels on a twinwall polycarbonate or similar backer bolted down are replaceable; flex panels bonded flat overheat and fail; seal the leading edge.
  - **For this build:** the rigid panel on the CCV cap is the better choice; ask CCV (v158).
- **#102509 "Floor plan with seat rails"** (Metris rails, 2021): fiberglass furring strips may not hold rivnuts for furniture; seat rails through-bolted with backing plates.
- **#113913 "Countertop materials"** (2022): ½″ Corian on a ply support bolted to 80/20; butcher block; birch ply.
- **#122389 "Pump won't prime after winter"** (2023): check for open drain/winterizing valves; open a tap and run until water comes.
  - **For this build:** matches v115.
- **#144140 "Sideways fridge slide"** (2025): DFG Offroad and others make sideways slides; or Accuride locking slides on 1010 extrusion.
- **#116629 "Diesel heater tank"** (gas Sprinter, 2023): a diesel-rated plastic tank is fine away from the exhaust; the cap needs a vent hole or the tank collapses.
- **#141434 "Tidy electrical installs"** (2025): tidy installs often skip the maker's spacing; leave airflow and service room.
- **#114943 "Slider latch bending"** (T1N, 2022–25): Sprinter-specific door mechanism.

## Round 124 (2026-12-04, pages 581–584, 18 threads)
- **#93907 "Reusing the factory floor"** (Sprinter passenger, 2021): the composite floor is worth reusing; the passenger van's plastic floor less so.
  - **For the Transit:** check what's under your passenger Transit's floor covering before deciding.
- **#137186 "Small solar with a power station"** (Sprinter passenger daily driver, 2025): battery capacity beats solar for weekend use; power stations give only ~10 A of 12 V and lose a lot on inverter standby.
- **#148823 "Heat-shrink label printers"** (2026): Brady and Epson LW-PX700 print on heat-shrink up to 9/16″.
  - **For this build:** matches v126 (labels).
- **#139431 "80/20 plans"** (2025): no generic plans; inspiration from forum builds.
- **#130995 "Routing wires through pillars"** (2024 Sprinter, 2024): a fiberglass rod, borescope and fish tape find paths through pillars without drilling.
  - **For this build:** matches v129.
- **#75646 "Parallel batteries with unequal cables"** (2019): balance cable resistance, or rotate batteries yearly.
- **#127206 "Under-bed door"** (2023): hinge at the top so gravity closes it, with magnetic catches.
- **#74429 "Bottom-up window shades"** (passenger Sprinter, 2019): top-down/bottom-up pleated shades exist but cost a lot.
- **#138275 "Solar wire in loom"** (2025): real PV wire is UV-rated, so loom is optional; UV-stable paint over glands.
- **#136783 "Starter battery low after two weeks"** (2024 Sprinter crew): look for parasitic draws (a security camera), or set the Orion to stop at 12.2 V.
  - **For this build:** matches v143.
- **#147036 "Adding an opening to a poly tank"** (2026): polyethylene can't be glued; spin-weld fittings or a bolted deck plate with O-rings.
- **#78816 "Evaluating a conversion's insulation"** (2019): Thinsulate and closed-cell foam don't hold water; let the walls breathe rather than seal them tight.
  - **For this build:** matches v172.
- **#130746 "Cab curtain for a T1N"** (2024): a short header with a blackout curtain on a rod and twist-lock fasteners.
  - **For this build:** matches v122.
- **#144206 "House2Start blinking red/blue"** (2025): needs a solid ground and a real battery feed, not an inverter's 4 A trickle output; Wago connectors caused trouble.
- **#102145 "Removing a raised passenger floor"** (Sprinter passenger, 2021): the factory subfloor is durable; keep it and patch seat holes.
- **#106417 "Fold-down seat on factory mounts"** (2022): mounts vary by year.
- **#91723 "LiFePO4 under the hood"** (2020): under-hood temperatures reach 200 °F idling; not suitable for LiFePO4.
- **#108500 "Budget fridge"** (2022): Alpicool fridges get reasonable reports.

## Round 125 (2026-12-04, pages 585–588, 18 threads)
- **#101755 "Spacers under the OEM floor"** (2020 Sprinter, 2021): with minicell under the floor, remove the factory wood spacers and Velcro (DIYvan).
- **#126775 "Galley fridge reachable from outside"** (2023): left-hinged upright fridges open from inside and through the slider.
- **#138579 "Insulated window cover brands"** (2025): Living in a Bubble vs XPLR (no replies).
- **#106525 "Diesel heater E-08 code"** (2022): a split rubber fuel joiner with no clamp starved the pump overnight at 6 °F; two proper clamps on every joint, spare parts carried.
  - **For this build:** backs the heater fuel-line item.
- **#123450 "Minivan seats for teens"** (2023): fabricated brackets for Sienna seats; little commercial support.
- **#96933 "Gravity fill for an under-van tank"** (2021): fill in the door post or inside the slider.
- **#148901 "Starter battery isolation for storage"** (2025 VS30): map every chassis-battery feed; a DC-DC input tied to the starter battery can bypass a disconnect; or just lift the negative lead.
  - **For the Transit:** check CCP2 and the DC-DC input before relying on any isolation.
- **#146990 "Thinsulate HT1000C"** (2026): 2¼″, R-7.5 in one layer; needs furring on roof ribs.
- **#85095 "Chassis battery drained by the stereo"** (2020): a hidden switch fed the stereo from the starter battery.
- **#148984 "Fix an old Espar or buy cheap"** (2026): burn out a coked burner; check the intake silencer, whose paper insides can disintegrate and block air.
  - **For this build:** the Hcalory's intake silencer was already swapped for a paper filter (v94); check it each season.
- **#90748 "Insulating doors"** (2020): Thinsulate's scrim sheds water; a hanging plastic liner inside the door below the handle keeps water off the insulation (as carmakers do).
- **#108585 "Lining the doors"** (2022): indoor/outdoor carpet on thin luan panels, with Velcro for attachments.
- **#147914 "Leaking water heater fitting"** (2026): match pipe dope to the materials; seal is in the threads; all-stainless clamps.
- **#146721 "Starlink fuse"** (2026): Starlink Mini is ~60 W peak, ~6.6 A at 12 V; a 10 A fuse on 14 AWG.
- **#126282 "MaxxFan gearbox failure"** (2023): play in the gearbox lets the lid bounce at speed, then it breaks; fully closed when driving (MaxxAir).
  - **For this build:** matches v125.
- **#92401 "20-series 80/20 for upper cabinets"** (2020): 20 mm extrusion takes 35 mm concealed hinges into roll-in nuts.
- **#95322 "Routing through factory body plugs"** (2021): cables through existing body plugs avoid new floor holes.
  - **For this build:** matches v98 (use the Transit's own pass-throughs first).
- **#73291 "ESP light and dead battery"** (2016 Sprinter): Sprinter-specific; intermittent drains need an auto electrician.

## Round 126 (2026-12-04, pages 589–592, 18 threads)
- **#99676 "Unknown tie-down rail"** (2021): a riveted, proprietary rail isn't worth trusting for cabinets; L-track is the standard.
- **#122192 "Inverter overload on a Keurig"** (2023): a loose connection or a dropped-out battery in a parallel bank shows as overloads; a monitor and a clamp meter find it.
  - **For this build:** matches v155/v160.
- **#87781 "Adding rear seats to a plain van"** (UK Sprinter, 2020): plain vans lack welded seat nuts; spreader plates under the floor; watch the fuel tank when drilling.
  - **For the Transit:** your passenger Transit already has the factory seat mounts (v62).
- **#106333 "Which roof fan"** (2022): 10-speed reversible with remote is worth it; smoke lids last better than white ones in UV.
- **#97859 "Bed on vertical wall track"** (2021): fold-up stressed-skin ply bunks.
- **#133959 "Latching frameless drawers"** (2024): turn the slam latch 90° and catch on the cabinet side, or roller catches at the back.
  - **For this build:** matches v66.
- **#85958 "Tire marks on wood"** (2020): ABS lower panels instead of wood where bikes go.
- **#89524 "Van electrician"** (2020): advert.
- **#104897 "Clone diesel heaters at altitude"** (2021): results vary unit to unit; one ran at Pikes Peak.
  - **For this build:** matches the altitude advice in v60.
- **#144356 "Espar gasket material"** (2025): spare gaskets can be cut to replace small heat pads.
- **#95543 "What's behind the wall panel"** (2019 Sprinter): factory push-pin holes aren't threaded; the thin vertical braces are weak alone.
  - **For this build:** matches v156.
- **#102676 "Sealing Lonseal floor"** (2021): Lonmarine needs a sealer; Loncontrail has a permanent topcoat.
- **#96266 "Salvaged fridge slides"** (2021): heavy-duty slides from scrapped household fridges.
- **#102990 "Humidity fan under the bed"** (2021): a fan only removes humidity if it exhausts outside.
- **#123695 "Adding a seat over a finished floor"** (2008 Sprinter): cut windows in the finished floor down to the van floor and mount there; certify where required.
- **#97320 "Covering rear floor vents"** (Sprinter passenger, 2021): blocking a centrifugal blower's outlet just unloads the fan; they're heater vents.
  - **For the Transit:** check what your passenger Transit's rear floor/side vents feed before covering them.
- **#78590 "Lowering pump pressure"** (2019): the Shurflo 4008-type pressure switch is adjustable.
- **#144982 "Shore input wiring"** (2025): 10 AWG suits 30 A; no Romex in a van (it chafes); stranded wire in conduit with ferrules.

## Round 127 (2026-12-04, pages 593–596, 18 threads)
- **#132414 "Does wool insulation settle?"** (2024): every insulation shifts unless glued (3M 90 holds up to heat); large cavities need retaining.
- **#145579 "Dometic FA95 roof fan"** (2026): new brushless Fantastic Fan with built-in glands and light; early reviews mixed.
- **#102487 "Flooded battery inside temporarily"** (2021): unsealed lead-acid vents hydrogen and can spill acid; keep it out of the living space.
- **#145751 "Securing a water tank"** (2026): a bolted tray plus one or two 16-gauge × 1″ steel straps over the tank; framed cabinets that can deform absorb crash loads.
  - **For this build:** matches v104 (jug straps).
- **#141194 "Fiberglass in the rear doors"** (2025): fiberglass loses R-value compressed and sheds fibres with vibration; PE foam plank or Thinsulate instead.
- **#135153 "Voltage drop with two circuits on one fuse"** (2024): size each run for its own drop; fuse for the smallest wire.
  - **For this build:** matches v126.
- **#112209 "Lower-profile fan"** (2022): the MaxxFan gearbox can be limited to half-open; lower fans exist.
- **#122600 "Thermal bridges at the roof curve"** (2023): trim packages cover the exposed body sections.
- **#96786 "Interconnecting a battery bank"** (2021): treat series pairs as one battery, then balance the parallel connections.
- **#90435 "Hitting your head on open vent glass"** (2020): T-vent windows' open glass catches people at forehead height; tape the edges or replace.
- **#106919 "Using factory holes under the van"** (NCV3, 2022): the pre-punched holes take M8 rivnuts.
  - **For the Transit:** check the Transit's hole sizes before buying rivnuts.
- **#121868 "Drain past the exhaust"** (2023): simple sheet-metal heat shields between pipe and exhaust.
- **#102167 "Heater on a wooden subfloor"** (Webasto, 2021): check the manual for clearances; a thin aluminum sheet as a heat spreader under it.
- **#105488 "Shunt and DC-DC negatives"** (2021): only the shunt connects to the house battery negative; everything else goes to the load side.
  - **For this build:** matches v110.
- **#130156 "Cab partition or open plan"** (2024): most prefer the cab open as part of the living space.
- **#89098 "AC chargers"** (2020): Victron Blue Smart IP67 charger is efficient (~90%) with Bluetooth.
- **#98367 "Fuse at the alternator?"** (2021): the battery is the big fault source, so fuse at the battery end.
  - **For this build:** matches v85 (fuse at each battery end of the DC-DC cable).
- **#146109 "DC-DC to the starter battery"** (2021 Sprinter 4×4, 2026): Sprinter-specific PDC tap; the Orion XS is non-isolated, so most current returns through the chassis; take its negative to the chassis side of any battery disconnect.
  - **For the Transit:** CCP2 per Ford's BEMM (v73).

## Round 128 (2026-12-04, pages 597–600, 18 threads)
- **#122544 "Expanding foam at floor edges"** (2023): Great Stuff is hard to undo; flexible marine sealant over masking, or foam backer rod.
  - **For this build:** matches v89.
- **#137408 "Replacing XPS insulation"** (2025): 1.5″ XPS is about R-7.5; adding more gains little; conduction through the metal body is the real loss; leave drainage paths.
- **#119600 "Running wires over the slider"** (2023): the space above the slider connects past ribs, but drilling B/C pillars risks leaks; run inside a small cabinet instead.
- **#93977 "Golf-cart battery life"** (2021): 3 to 12+ years depending on care.
- **#110639 "Bed panels rattle"** (2022): bolt or wing-nut the panels (a crash hazard if loose) plus foam tape.
  - **For this build:** matches v117.
- **#125151 "Shower drain hose bend"** (2023): support bends so the hose doesn't kink; 1½″ drains rarely clog.
- **#126616 "Hot exposed pillars"** (T1N passenger, 2023): exposed metal acts as a heat sink; wood or phenolic washers as thermal breaks under metal cabinets.
  - **For this build:** matches v65.
- **#143820 "Exterior light switch panel on the house battery"** (2025–26): moved to the house bank with a lit dash switch.
- **#99230 "Cabinet screw loose"** (2021): check what the screw goes into before adding one.
- **#89515 "Solar design check"** (2020): a cheap 500 A relay failed at 100 A; a 7 W pad kept a battery warm through a NH winter.
- **#144159 "MaxxFan lids rising at highway speed"** (2025): the gearboxes were broken into pieces; new gearboxes fixed it; motorized units have more friction.
- **#136574 "Sealed exterior access panel"** (2024): marine lockers and access hatches; keep water and power separate.
- **#81118 "Controller reads 0 V after a wire swap"** (2019): disconnect loads, then panels, then battery; reconnect battery first.
  - **For this build:** matches v118/v150.
- **#95184 "Is insulating between ribs worth it?"** (2021): heat goes through the ribs, so a continuous layer over them matters most; spray foam has pros and cons.
- **#147430 "Roof load rating"** (passenger Sprinter, 2026): the 330 lb rating fills quickly with rack, awning and AC; top-heavy vans roll and pitch badly.
  - **For this build:** the CCV cap carries only the fan and panel (v158).
- **#102182 "DC-DC not charging"** (Sterling, 2021): check the ignition-sense wire and common ground.
  - **For this build:** matches v73 (Engine Run signal).
- **#116526 "Small charger on shore power"** (2023): a 10 A charger works for light use.
- **#129656 "Stiff seat swivel"** (2024): swivels are meant to be tight so they don't rattle.

## Round 129 (2026-12-04, pages 601–604, 18 threads)
- **#96884 "More than rated watts from panels"** (2021): panels can exceed rating in cold, bright sun; output depends on temperature and load.
- **#147512 "MultiPlus trickle charger"** (2026): a constant few-watt trickle to the starter battery; some add a switch.
- **#89097 "Battery temp reading differs"** (2020): use the monitor's own sensor on the battery positive.
- **#120608 "Fixed cab blinds"** (2023): Reimo blinds stay up permanently; reflective layers help in sun, Thinsulate in cold.
- **#98231 "Where the shunt goes"** (2021): only the shunt on the battery negative; everything else on its system side.
  - **For this build:** matches v110.
- **#95271 "Broken headliner bolts"** (2021): drill out and re-thread or rivnut; an upholstery shop did it.
- **#139356 "Condensation inside the rear door frame"** (2025): fill the tubular D-pillar/door-top members with Thinsulate pulled through on a string, and check that the drains and vent flaps at the bottom of the D-pillars are clear.
  - **For the Transit:** the heater duct runs up your passenger D-pillar (v61); the driver-side pillar and the header over the rear doors can be filled; find where the Transit's body pressure vents are before blocking anything.
- **#86056 "Factory floor tie-down holes"** (2020): the tie-down bolts go into the frame and make strong cabinet anchors.
  - **For this build:** matches v62.
- **#140579 "Cabinet engineering and safety"** (2025): the cabinets usually hold; it's the loose heavy items (cast iron, tools) that become projectiles.
- **#148891 "Battery hold-down bolts"** (2026): 20 g in any direction; a tray or block at floor level so the battery can't slide and bend the rods; C-channel under the floor for through-bolts.
  - **For this build:** adds to v137 (battery restraint).
- **#91842 "Fuse for a 12 V socket"** (2020): 10–15 A on wire rated for it.
- **#98412 "Floor insert spinning"** (2021): the welded nut under the floor broke loose; rivnuts in new holes instead.
- **#89715 "Roof rack on roof sheet metal"** (2020): crossbeams aren't load supports; use the roof-rail locations.
- **#111966 "Spacers under seat trays after insulating"** (2021 Crew): aluminum bars matching the minicell thickness under the trays.
- **#135848 "Espar install effort"** (2024): the hardest part is under the van; filter the return-air intake (vans are dusty).
- **#139031 "Hydronic floor heat layout"** (2025): a thermostatic valve on the floor loop keeps the floor from getting too hot.
- **#125277 "80/20 at the rear tail-light columns"** (2023): keep frames square and cantilever the ply top to the odd shape.
- **#113664 "Inverter feeding the shore outlets"** (2022): an inverter/charger with transfer switch, or a plug-swap pigtail.

## Round 130 (2026-12-04, pages 605–608, 18 threads)
- **#131699 "Solar not charging new batteries"** (2024): new lithium needs new charge settings; check the controller supports the bank voltage.
- **#126000 "80/20 against the curved wall"** (2023): Orton (Transit) kept 15-series frames square instead of following the curve.
  - **For the Transit:** matches the build's square frames with standoffs (v65, v103).
- **#87389 "Inverter overload with no load"** (2020): voltage sag from thin cable or poor connections makes inverters report overload.
- **#87703 "Seam sealer between inner and outer panels"** (2020): leave it in; sound deadening there adds little.
- **#132549 "Hit a rib drilling for a PlusNut"** (2024): check the body builder's guide for ribs and no-drill zones first.
  - **For this build:** matches v139.
- **#116306 "Insulating above the rear doors"** (T1N, 2023): the third brake light gives little access and risks leaks.
- **#121304 "Slider door added weight"** (Sprinter BEG, 2023): Mercedes lists a limit for weight added to the slider (in kg).
  - **For the Transit:** check Ford's BEMM before adding anything heavy to the slider.
- **#97440 "Compressing a foam mattress"** (2021): foam won't go back in its packaging; self-inflating pads roll up.
- **#133349 "Shunt reads negative while driving"** (2024): a chassis ground on the battery side of the shunt let current bypass it; move it to the load side.
  - **For this build:** matches v110/v162.
- **#69394 "Reinforcing factory panels for fixtures"** (passenger Sprinter, 2018): bond ⅛–¼″ ply behind the panel around switches and outlets with 3M 90.
- **#130244 "Clips for the square holes in the body"** (2024): McMaster sells push-in clips with zip-tie mounts.
- **#85345 "Protecting the floor from water"** (2020): don't seal the floor to the body; bond a vinyl sheet around the floor edges turned up the wall a little so runoff can't get under, but air still circulates.
  - **For this build:** matches v172.
- **#131030 "Slider step"** (2024): Thule 12 V slide-out step with a brush strip; or running boards.
- **#106230 "Fastening around rear door windows"** (2022): screws into the window-surround border avoid the lock wiring.
- **#108181 "Lithium combiner with AGM"** (2022): fuse both ends of a Cyrix combiner.
- **#125778 "Battery over winter"** (2023): lithium doesn't self-discharge; disconnected, it can stay in the cold.
  - **For this build:** matches v121.
- **#138215 "Fuel warmers"** (2025): anti-gel is simpler than electric heaters.
  - **For this build:** matches v135.
- **#80534 "Door latch squeak"** (2019): a turned copper sleeve over the striker stops it.

## Round 131 (2026-12-04, pages 609–612, 18 threads)
- **#125423 "Do I need drain lines?"** (2023): many skip low-point drains and blow the lines out with air instead.
  - **For this build:** matches v115.
- **#126251 "Surface rust under floor spacers"** (2023): sand and cold-galvanize the spots.
- **#114136 "Pre-routing for a future heater"** (2022): run conduit with pull strings while the walls are open.
- **#132231 "Tank won't fill from city water"** (2024): look for a tank-fill/normal diverter valve or a gravity fill.
- **#121074 "Heating pads on a metal tank"** (2023): pads need protection from shorting on metal.
- **#137332 "Tank drain fittings"** (2025): plastic fittings tolerate freezing better than brass; gravity pressure is negligible.
- **#95343 "Sealing old roof screw holes"** (2021): Dicor lap sealant or Flex Seal; Eternabond tape over.
- **#110622 "Exposed metal at the front of the slider"** (2022): custom trim for the B-pillar curve.
- **#138905 "Loose rear panels rattling"** (2025): blobs of Sikaflex 252 or urethane panel adhesive where the outer skin has let go.
  - **For this build:** matches v117.
- **#140812 "Sloppy soldering on new panels"** (2025): test each panel's short-circuit current and open voltage in full sun before mounting; within ~10% of the label.
- **#92940 "Winter solar"** (2020): output drops sharply in winter; tilting gains only a few percent.
  - **For this build:** matches v136.
- **#109098 "Storing with a propane tank"** (2022): level doesn't matter; close the tank valve, since regulators can fail.
  - **For this build:** matches v161.
- **#98265 "City water inlet won't fill the tank"** (2021): tank-fill lever or a sticky one-way valve.
- **#129765 "Relocated seat belt anchor"** (Itasca, 2024): upfitters move belt anchors for swivels; if it looks wrong, check the paperwork.
- **#131991 "Auxiliary battery message"** (VS30): Sprinter-specific emergency battery under the driver seat.
- **#95926 "Propane line under the van"** (2021): NFPA 1192 calls for 4½″ from the exhaust.
  - **For this build:** relevant to the waiting propane decision.
- **#133253 "Moving a swivel seat"** (2024): the pegs carry crash loads; don't remove them.
- **#141046 "Floor plan for a subfloor"** (2025): wood blocks (2 sq in+) under every through-floor fastener and at walked edges; XPS elsewhere.
  - **For this build:** matches v65.

## Round 132 (2026-12-04, pages 613–616, 18 threads)
- **#121799 "Warped OEM floor"** (2023): check under it for corrosion; replace the warped section.
- **#88345 "Simplest alternator charging"** (2020): an automatic charging relay for lead-acid (lithium needs a DC-DC).
- **#98123 "Vertical L-track in the window pocket"** (Crew, 2021–23): a rolled steel brace with rivnuts to match the wall curve.
- **#101499 "Baby rail on an elevated bed"** (2021): a 9-month-old on a raised bed; a pickup-bed cargo net tied at four corners was suggested.
  - **For this build:** the pop-top bed has a suggested mesh barrier (v67); a cargo net is a quick interim guard.
- **#111110 "Espar fires up on high regardless of temperature"** (2022): the controller's long-press starts heating immediately; short-press respects the thermostat.
- **#144507 "House battery at 9.8 V"** (2025): fully discharged; the BMS may block charging until reset or woken.
  - **For this build:** matches v144.
- **#88839 "Removable table bracket"** (2020): sliding table supports; cap the sharp corners.
- **#102966 "DC-DC to a battery terminal stud"** (NCV3, 2021): an MRBF fuse at the terminal.
- **#98886 "Excess butyl around a fan"** (2021): layers of butyl to match rib height, then Dicor and Eternabond.
- **#104469 "DC-DC won't power on"** (2012 Sprinter, 2021): voltage-drop test the ground; try the enable wire straight to battery positive.
- **#122915 "Plumbing diagram"** (2023): a thermostatic mixing valve and check valve stop scalding swings in the shower.
- **#56808 "Removable kids' seats"** (2017): no replies.
- **#96821 "Front double seat in the back"** (2021): the front base isn't flat; shim it.
- **#139443 "Monitor mount on 80/20"** (2025): Lagun-style table arms.
- **#92866 "Solar beside a roof AC"** (2020): narrow panels either side.
- **#135314 "DIYvan fan adapter"** (2024): adapter offsets are measured from the van centreline.
- **#138740 "Coolant-fed water heater"** (2025): extra coolant volume under a gallon is fine for the stock overflow tank.
- **#91054 "Hot shower in winter"** (2020): circulate the heater back into the tank to warm it first.

## Round 133 (2026-12-04, pages 617–620, 18 threads)
- **#141890 "MultiPlus not charging on shore power"** (2021 Sprinter RV, 2025): a swollen AGM and unclear wiring; get a qualified tech.
- **#136428 "Diesel heater exhaust at the rear"** (2024): through the rear floor is easy; slush built up over the pipe and froze overnight.
  - **For this build:** matches v132 (outlet clear of snow).
- **#95128 "Red/white dimmable LED lights"** (2021): Hella marine lamps offer red and white modes.
  - **For this build:** matches the night-check light idea (v70).
- **#145374 "Scanstrut Ventura exterior sockets"** (2026): check 120 V sockets carry a UL/ETL listing.
- **#112495 "Propane water column at altitude"** (2022): no adjustment needed in practice to ~4,500 ft.
- **#130984 "Engel fridge noise"** (2024): a rubber pad under the fridge and not stressing the case reduce hum.
  - **For this build:** the BF65 sits on the bay floor; a rubber mat helps.
- **#143913 "Push-button cabinet latches"** (2025): round Southco-style push latches.
- **#116307 "Missing fuses in a published diagram"** (2023): a fuse on each battery, a Class T for the inverter, and each charger fused individually.
- **#86405 "LEDs flash when off; fan errors"** (2020): electronic dimmers leak a little current so LEDs blink; low voltage under load trips the fan.
- **#104014 "Heater fan surging"** (2021): the blower motor's brushes are wearing; replace before it fails (one failed at ~4,000 h).
- **#147459 "Espar service"** (2026): run the heater on high ~15 minutes once a month in the off season to keep the pump and blower bearings free; a stuck pump can be freed with a few taps.
- **#93578 "Ceiling planks"** (2020): buy 30% extra; much big-box stock is warped.
- **#116702 "Framed blinds for passenger windows"** (2023): Dometic roller blinds for framed or unframed windows.
- **#123050 "Moving a bed up"** (2023): risers on existing supports rather than new wall fixings.
- **#102312 "Small vent in the rear doors"** (2021): a low-profile pop-up vent moves air.
- **#141612 "Water tank size"** (2025): 100–144 L reported.
- **#125090 "Cerbo GX as a tank display"** (2023): it stays on the chosen page.
- **#119739 "Mattress for a drop-down bed"** (2023): no replies.

## Round 134 (2026-12-04, pages 621–624, 18 threads)
- **#128458 "Choosing a Victron inverter/charger"** (2021 Sprinter, family, 2024): the 120 V MultiPlus suits a van; pick charger output above any big DC load.
- **#93262 "3M 5200 for a fan"** (2020): permanent marine adhesive; hard to remove later.
- **#132055 "Wire in the channels above the ribs"** (2024): fine with edge protection; a dab of Sika stops rattles.
- **#133587 "Cheap shunt without a holder"** (2024): mount it in a lidded plastic junction box; avoid unlisted cheap shunts for hundreds of amps.
- **#135094 "Cable through a roof-rail hole"** (NCV3, 2024): Sprinter-specific; the factory rail holes were an easy, clear path with a grommet and 5200.
  - **For this build:** roof entries go through the CCV cap or its existing pass-through.
- **#132634 "Fastmount panel clips"** (2024): low-profile clips rated 11 lb per pair for removable wall panels.
- **#86304 "Insulating inside water lines"** (2020): insulating lines inside cuts them off from cabin heat; route them in heated space instead.
- **#117475 "Factory felt under the floor"** (T1N, 2023): leave it; XPS burns with toxic smoke.
- **#129448 "Glue for G-Floor"** (2024): 3M spray fails in heat; use a vinyl flooring adhesive.
- **#149096 "Inverter drawing 150 A with nothing plugged in"** (2026): an AC breaker left on fed an electric water-heater element; switch AC breakers on one at a time to find it.
- **#130293 "Heater near minicell"** (2024): only the exhaust port gets very hot; keep foam back several inches.
- **#135828 "Extending a platform bed"** (2024): Overland Sprinters panels.
- **#89990 "Seat bolts too short"** (2020): call the seat-base maker rather than adding coupling nuts.
- **#143510 "Isolator or DC-DC"** (2025): a DC-DC gives the right charge profile and makes up for cable drop.
- **#102987 "Filling tank and water heater"** (2021): fill and bleed the heater side fully.
- **#130854 "Drying wet ski gear"** (2024): moving air dries gear faster than a small 12 V heater, which would use about 240 Ah a day at 150 W; a fan into a closet vented by the roof fan.
- **#108244 "Bench over the plywood floor"** (2022): bolt through steel plates under the van; the ply may crush in a crash.
- **#132592 "Solar cable entry in a Roadtrek"** (2024): route behind the panel cabinets.

## Round 135 (2026-12-04, pages 625–628, 18 threads)
- **#110047 "FlexTech LP fitting recall"** (2022): cracked, porous propane fittings in 2021–22 RVs from eight makers.
  - **For this build:** check any propane hose or fitting you buy against current recalls, and soap-test it (v152).
- **#136594 "Two DC-DC chargers in parallel"** (VS30, 2024): Sprinter-specific 80 A tap.
  - **For the Transit:** CCP2 sets the limit (v73).
- **#122524 "Under-mount propane tank height"** (T1N, 2023): check NFPA (or local rules) on tank height relative to the axle; get an inspection.
  - **For this build:** relevant to the waiting propane decision.
- **#93572 "Roof fan maintenance"** (2020): add Dicor over weak areas after cleaning; 303 UV protectant on the dome; butyl caulk leaked into the controls after three years.
  - **For this build:** matches v168.
- **#143699 "Slider window covering"** (2025): pull-down RV curtains; XPLR made-to-fit covers.
- **#102152 "PSA: electrical loads"** (2021): joke post.
- **#147714 "Fresh tank plumbing check"** (2026): a large-diameter fill, a clean-out hatch, drainage for shower splash; plumbing moves a lot over bumps.
- **#122278 "DC panel shows 8 V on some circuits"** (2023): backfeed through devices with two supplies, or a bad ground.
- **#149732 "Trouble codes after a solar install"** (T1N, 2026): Sprinters throw many codes from low system voltage; disconnect add-ons and check battery voltage resting, cranking and running.
- **#125361 "Electrical layout review"** (2023): mount bus bars inside a riser box; label everything.
- **#102171 "Battery interconnect lugs"** (2021): lugs sized to the post with tinned copper; Blue Sea PowerPosts for extra connections.
- **#125928 "Floor flexes underfoot"** (2023): 12 mm ply on battens at 400 mm flexes; thicker ply or closer battens.
- **#127930 "Slider step trim"** (VS30 Crew, 2024): cargo versions use a different trim piece.
- **#134489 "Flooring up the slider step riser"** (2024): contact adhesive; test-fit carefully.
- **#120685 "Where not to drill under the floor"** (UK Sprinter, 2023): check the body builder guide; avoid spring hangers.
  - **For the Transit:** Ford's BEMM no-drill zones (v139).
- **#146670 "Slider striker pin fell out"** (2024 Sprinter): the nut plate behind it is loose inside the pillar.
- **#92801 "More panels near the AC"** (2020): shading from roof units cuts a whole string.
- **#134207 "Renogy inverter can't be bonded"** (2024): some inverters have no neutral-ground bond; GFCI adapters helped.

## Round 136 (2026-12-04, pages 629–632, 18 threads)
- **#88859 "Wiring in the cargo area"** (2020): leave the rear-door harness where it is and fit walls around it; cargo lights pop out with spade connectors.
- **#149014 "Raising L-track seat bases"** (2026): don't stack spacers under a seat base unless the maker approves; height changes belt geometry and crash loads.
  - **For this build:** the factory Transit bench stays as built (v76).
- **#125835 "Cutting a bench down"** (2021 Sprinter, BC, 2023): shops do it; Transit seats are an alternative.
- **#97898 "Choosing an inverter"** (2021): quality pure-sine units handle start-up surges and make cleaner power for audio and computers.
- **#146183 "Insulating above the slider"** (2026): don't drill the B-pillar (crash structure); part of that area is open to the slider track; push Thinsulate in where possible.
  - **For the Transit:** the same caution applies above your slider.
- **#100329 "Seat belt buckle length"** (2021): one owner swapped add-on belts for a real factory seat.
- **#85713 "Switch on the pillar behind the slider"** (2020): the pillar is hollow but hard to reach for wiring; route horizontally from behind the panel.
- **#89877 "Drawer fridge hard to open"** (2020): strong magnetic seals ease over time.
- **#146137 "Enclosing a wheel-well water tank"** (2026): a full 30 gal tank bulged ~½–¾″; firm straps in the tank's grooves and a frame against the wall.
- **#98448 "MaxxFan clip nuts"** (2021): the plastic clip nuts strip easily; go gently.
- **#146038 "Fridge stopped getting cold"** (Isotherm, 2026): check eco mode, a clean condenser and fan, and that the thermostat probe isn't touching the evaporator; one probe failed.
- **#87540 "Big inverter tripping shore breaker"** (2020): lower the charger current setting for the shore circuit.
- **#99036 "Heater intake filter"** (2021): a printed intake muffler cuts the whine.
  - **For this build:** matches v94.
- **#107965 "Heater muffler orientation"** (2022): factory mufflers drain; a 1/16″ hole at low spots.
- **#106591 "Espar after 6,000 hours"** (2022): annual pre-winter service (gaskets, glow-pin screen, fuel filter) and an occasional high run kept it going.
- **#140154 "Bedliner on the steps"** (2025): no replies.
- **#89493 "Battery charger as shore supply"** (2020): pick a lithium-capable charger for the future.
- **#101237 "Fan at the very back of a 144"** (2021): cutting the last rib base is fine with an adapter (DIYvan).

## Round 137 (2026-12-04, pages 633–636, 18 threads)
- **#89017 "Sleeping platform over passenger seats"** (Sprinter passenger, 2020): an air mattress across the seat backs, with supports in the headrest holes.
- **#93528 "Black tank valve leak"** (2014 Navion): replace the gate valve.
- **#95054 "Small 24 V vent fan"** (2021): a small DC-DC lets any 12 V fan run on 24 V; marine fans for small openings.
- **#88220 "MaxxFan over the cab"** (2019 Sprinter with a Sportsmobile pop top, 2020): a fan in the cab sunroof outline is workable; leaks over the seat-base electronics are the worry.
  - **For this build:** the fan stays in the CCV cap.
- **#87930 "Solar and a shore charger together"** (2020): multiple chargers are fine; a panel disconnect before the controller if needed.
- **#134022 "Shallow shelf over the bed"** (2024): a three-board shelf for a phone and small things.
- **#141680 "Equal discharge wiring"** (2025): diagonal connections balance parallel batteries.
- **#133584 "Cables under the factory floor"** (2017 Sprinter, 2024): B-pillar trim removal video; secure cables along the floor edge.
- **#97350 "Cut roof holes before or after the adapter"** (2021): either way; tape a box underneath to catch shavings; tape cut edges as you go.
- **#144951 "Fridge frosting up"** (Webasto Cruise 130, 2025): the dollar-bill test along the door seal found a weak spot.
  - **For this build:** the same test works on the BF65's lid seal (v165).
- **#105570 "Which fan and how to power it"** (2021): never from the engine battery.
- **#85886 "Window install and ribs"** (2020): windows need a bonded spacer frame around the cut-out.
- **#90210 "T1N ceiling"** (2020): a tongue-and-groove ceiling squeaked; ⅛″ rubber between panels and supports as a noise and thermal break.
  - **For this build:** matches v117.
- **#108370 "Family of four with two under two in a pop-top 144"** (2022): a rented Sportsmobile's rear bench had poor belts; they plan a stock seat row for the kids and a pop-up for sleeping.
  - **For this build:** matches the factory bench for your son's car seat (v76) and the pop-top bed (v67).
- **#124536 "Bed structure to the floor"** (VS30, 2023): tying wall-mounted and floor-mounted structure together can fight body flex.
- **#121518 "Stuffing offcuts"** (2023): no replies.
- **#117291 "Seats for teens"** (T1N, 2023): no replies.
- **#114219 "Bed panel clamps"** (2022): no replies.

## Round 138 (2026-12-04, pages 637–640, 18 threads)
- **#135097 "Check your Victron fuse holders"** (2024): the inline blade fuse holder on a Blue Smart charger's lead melted shut after four years of constant charging; the charger then failed to hold float.
  - **For this build:** inspect every inline fuse holder on a constantly running circuit (chargers, fridge) for browning or softening.
- **#107433 "Battery under a Transit seat"** (2022): a Transit 15-passenger rear centre seat fitted in a Sprinter; tight space under it.
- **#131996 "Skid plates for plumbing"** (4×4 Sprinter, 2024): custom skids needed.
- **#135223 "Thermostatic valve on a heating loop"** (2024): calorifier heating loops need tempering.
- **#121504 "Mystery inverter"** (2011 conversion, 2023): untraceable wiring and a parasitic drain; document your own system.
- **#133784 "Tie-downs in the roof track"** (2007 Sprinter): Sprinter-specific; elevator bolts or magnetic hooks.
- **#87760 "Charging a power station from the starter battery"** (2020): typically 95–100 Ah; don't run it down.
- **#132276 "Finding floor tie-downs under a glued floor"** (2021 Crew): measurements in an old thread.
- **#147223 "Exhaust fan beside a roof AC"** (2026): MaxxAir dome or a Lemans vent beside the AC.
- **#126323 "Insulation before wiring?"** (2023): run conduit before insulating.
- **#96562 "Lock for a fridge slide"** (2021): a foot bolt.
- **#122820 "Lift-up cabinet door stays"** (2023): friction stays plus marine push-button catches; Ikea Utrusta hinges.
- **#134964 "KUS tank sensor ghost readings"** (2024): one owner's KUS floats were reliable for 3½ years.
- **#85074 "Roof rib spacing"** (2020): find ribs through the headliner with a strong magnet.
- **#140312 "House battery upgrade"** (2025): golf-cart batteries or LiFePO4.
- **#86817 "Family-of-four layout"** (2017 Sprinter, kids 3 and 5, 2020): PEX for long runs; a dinette that converts to a kids' bed and a stowable upper bunk.
- **#93854 "Tankless water heater in a box"** (2021): needs proper venting outside and a CO alarm.
- **#111799 "SCA pop-top review"** (2022): no replies.

## Round 139 (2026-12-05, pages 641–644, 18 threads)
- **#90335 "Battery box: driver or passenger side?"** (2020 Sprinter, 2020): put often-used things on the slider side; watch heavy weight behind the rear wheels.
- **#95083 "MaxxFan powered up on its own"** (2021): pulling the fuse to power-cycle it cleared the glitch; condensation in the control is suspected.
- **#131973 "Cabinet into a furring strip with threaded inserts"** (2024): fine if the strip is well fixed to the ribs and enough inserts are used.
- **#136495 "Bed behind a rear seat in a 118″"** (2006 Sprinter, 2024): a flip-up or dining-table-style extension over the seat.
- **#130302 "Drawer fridge drags on the floor"** (2024): low-friction tape under the drawer.
- **#93130 "Removing the factory aux battery"** (2017 Sprinter, 2020): Sprinter-specific connection strap under the seat.
  - **For the Transit:** leave the dual-battery system as Ford designed it (v73).
- **#144644 "Split fresh/grey tank over the wheel well"** (2025): under-floor tanks keep weight low.
- **#94412 "Roof fan reinstall with bubbles in the sealant"** (2021): too much butyl lifted the flange; aluminum flat bar over the flange spreads the screw clamp.
- **#148903 "Fan and AC placement"** (2026): put the exhaust fan far from the open windows so air crosses the van; a fan right over the bed moves little air past the sleepers.
  - **For this build:** matches v147.
- **#87272 "Certifying a used seat-bed"** (2020): the anchoring matters most; mobility upfitters can certify.
- **#85174 "Factory roof rail hole positions"** (2014 Sprinter): use one rail as a template.
- **#88189 "Fresh tank siphons out the overflow"** (2020): a trapped air bubble or a looped vent; run the vent straight.
- **#148413 "Battery blew its top"** (2005 LTV, 2026): trace whether a battery is house or chassis; don't parallel mismatched batteries; check charge voltage before replacing.
- **#96034 "12 V died at 2 a.m. on shore power"** (2010 RV): the converter wasn't charging and the furnace ran the battery flat; monitor house voltage.
- **#134712 "Locking full-extension slides"** (2024): no replies.
- **#138926 "Lock lever handle for slides"** (2025): no replies.
- **#92896 "Hard-wiring a 120 V gauge to 12 V"** (2020): use a regulated DC-DC so charging voltage doesn't damage it.
- **#90147 "Generator charging the engine battery"** (2006 LTV, 2018): shore and generator usually charge only the house battery.

## Round 140 (2026-12-05, pages 645–648, 18 threads)
- **#144100 "Adding a non-isolated DC-DC to a floating house system"** (2025): tying the house negative to the body is fine, but on Sprinters it bypasses the battery disconnect by the pedal; label it for anyone servicing the van.
  - **For the Transit:** the house negative is already tied to the chassis once (v162); put a label at the van battery saying the house system is connected and how to isolate it.
- **#148502 "Boxio sink"** (2026): a compact portable sink; no durability reports yet.
- **#146138 "MaxxFan rebuild leftover part"** (2026): a deep clean after six years; the spare bushing belongs to the manual-lift knob.
- **#90601 "Bigger propane tank"** (Airstream T1N, 2020): a replacement larger under-mount tank thread.
- **#142577 "Ratcheting sofa-bed supports"** (2025): ratcheting gas struts or electric actuators.
- **#94376 "Underseat heater service access"** (2021): slide the seat forward and work from behind; plan service access.
  - **For this build:** the Hcalory sits outside, so service is easy.
- **#144696 "Heating pads on tanks"** (2025): good for short cold snaps only.
- **#132920 "Pop-top porthole noise"** (2024): an insulated, fabric-wrapped cover with Velcro over the pop-top opening cuts noise and heat loss.
  - **For this build:** a padded cover for the CCV opening when the top is down could help in cold weather.
- **#86334 "Exterior light penetrations"** (2020): non-sag Dicor under the gasket plus a bead around the perimeter.
- **#86633 "No 12 V on battery"** (2006 Great West, 2020): a tripped breaker between disconnect and inverter.
- **#99682 "Factory rear heater for ventilation"** (2017 Sprinter passenger, 2021): no fresh-air intake; don't use it for venting.
  - **For the Transit:** if your passenger Transit has factory rear heat or AC, it recirculates cabin air and isn't a substitute for the fan.
- **#145262 "Diesel heater remote won't pair"** (2026): common with budget remotes.
- **#146806 "Vent and Molle mount for VS30"** (2026): Sprinter-specific accessory.
- **#90507 "Swivel for a front double seat"** (2015 Sprinter): Sprinter-specific; UK makers.
- **#141059 "24 V server rack batteries"** (2025): define heating, comms and terminal needs first.
- **#145216 "Calorifier or electric tank"** (2026): marine water heaters with a heat-exchanger coil are cheaper.
- **#129242 "Buying an Espar kit"** (2024): Heatso is a known seller.
- **#121667 "Heater dead after a shore surge"** (2023): an unprotected shore surge took out the inverter, batteries and heater; use a surge protector.

## Round 141 (2026-12-05, pages 649–652, 18 threads)
- **#146514 "Seat memory via Home Assistant"** (VS30, 2026): Sprinter-specific PSM documentation.
- **#148935 "Nautilus shower door mounting"** (2026): owner happy with it; mounting details pending.
- **#147923 "Garmin PowerSwitch on the roof"** (2026): IPX7, but mount terminals facing down and protect them; an enclosure is better.
- **#136244 "Webasto room temperature sensor"** (2024): a remote sensor is optional for the dial controller.
- **#95080 "Finding a fan installer"** (2021): independent RV shops can do it.
- **#147597 "Planning a bulkhead wall"** (2009 Sprinter, 2026): add wood mounting blocks before insulating; keep high-current parts close together; plan for more battery than 100 Ah.
- **#149747 "Upgrading to lithium"** (2026): measure the space first; self-heating if used in cold; the old DC-DC may need a lithium profile.
  - **For this build:** matches v55/v141.
- **#147899 "12 V water heater element wiring"** (2026): the 12 V element's thermostat only switches a signal; it needs an external heavy-duty relay.
- **#149698 "Heater fault code 31 after sitting"** (Airtronic, 750 h, 2026): a blower that sat unused may have sticky brushes; spin it by hand both ways (power off) or with a vacuum on the outlet before buying a new motor; run it monthly.
  - **For this build:** backs the monthly off-season run (v189).
- **#133553 "Older fridge losing its cool fixed"** (2024): a DIY fix to a Norcold (details truncated).
- **#124602 "Fuses video"** (2023): no replies.
- **#141031 "Mounting without drilling"** (2025): no replies.
- **#131388 "12 V HEPA filter for dust"** (2024): no replies.
- **#140976 "BugWall with a power slider"** (2025): the screen stopped an electric slider closing.
  - **For the Transit:** if your slider is powered, test any screen's fit before a trip.
- **#135755 "Butyl gap under a fan"** (T1N, 2024): too much butyl leaves a gap lap sealant can't bridge.
- **#145328 "Platform pop-up tents"** (2026): no replies.
- **#125612 "Roof rack screw specs"** (2023): no replies.
- **#127664 "Rerouting a water line for a heater"** (Roadtrek, 2023): no replies.

## Round 142 (2026-12-05, page 653, the last page, 9 threads)
The listing ran out at page 653 (11 uncited threads, 2 skipped as irrelevant), so this round read 9 threads and the Sprinter-Source Conversions board is now read end to end.
- **#149792 "DC-DC on a 2025 AWD Sprinter, explained"** (2026): Sprinter-specific; Mercedes' BEG forbids extra connections to the chassis battery, especially the negative; EK1 is limited to 25 A; the fused positive goes to the under-seat fuse block.
  - **For the Transit:** the equivalent rule is to use CCP2 as Ford's BEMM describes (v73), not the battery terminals.
- **#147944 "Replacing a roof AC that also controlled the furnace"** (2026): a relay can keep the thermostat's furnace call when the old unit is removed.
- **#147733 "Panel templates"** (2026): the van's own factory plastic panels make good templates.
  - **For this build:** your passenger Transit's factory panels can serve as templates if you ever make wood ones.
- **#146411 "Inverter low-battery cutouts and a dead fan"** (NCV3, 2026): two failures at once point to a shared supply or ground; check the DC-DC and common grounds first.
- **#148282 "Plumbing installer wanted"** (2026): no replies.
- **#147547 "Class C lithium conversion"** (2026): a showcase post.
- **#86245 "Gas strut for a chest fridge lid"** (2020): no replies.
  - **For this build:** a stay or strap keeps the BF65 lid up while loading.
- **#146964 "Battery cutoff in a Regency"** (2026): find room for a Class T and switch near the battery.
- **#147382 "Thule awning brackets"** (2026): Sprinter-specific rail brackets.
