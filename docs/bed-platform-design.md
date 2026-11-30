# Bed platform: FINAL design (Slide + flip)

Status: final, chosen 2026-11-19; updated 2026-11-29 (fridge moved to a rear bay). Interactive model: https://claude.ai/artifact/KmzVZS8br3muYinfBWHiJQ (opens on the "Slide + flip" tab)

## Van and layout
- 2022 Ford Transit passenger van, low roof, 148" WB, with a Colorado Camper Van pop top
- Interior per published specs (cargo-van figures, same body): about 143.7" of floor from the back of the front seats to the rear doors, about 70.2" wide at the beltline, 54.8" between the rear wheel wells, and a 51.2" sliding door opening. Rear wheel wells are about 35" long × 7.7" deep; height and position are estimates (about 11.5" tall, rear edge about 21" from the rear doors). Measure before cutting
- Orientation: the slide-out side is the passenger / sliding-door side; the fold-down side is the driver side
- The bed section is 48" (4 ft) front to back, pushed to the rear, and stops at the rearmost edge of the rear side windows, leaving cargo space at the rear doors. From the photos that's about 8" in the T150 shell (12" was the earlier assumption); measure
- Front to back (updated 2026-11-29, model v52):
  - Driver side: factory 2-seat bench (about 40" × 28" assumed), then the tall cabinet (no fridge now: a pantry or clothes locker, with the electrical bay planned in its base), then the 48" fold-down cabinet, then an open gear area about 25" long at the rear doors
  - Passenger side: sliding door, then the fixed 24" section (water jug bay and pump below, a drawer above) at the front, across the aisle from the tall cabinet, then the 48" slide-out section, then the 24" fridge bay at the rear doors; 96" run in total
  - The user's call: the jug section stays at the front, beside the tall cabinet. With the bed about 16" further forward to make room for the fridge bay, it covers about 15⅜" of the 51¼" sliding door opening, leaving about 35¾" to step in
- Cabinets of 15-series 80/20, 27" tall, 16½" deep as built (17" in the original plan), with about 3" more to the wall at counter height where the wall bulges toward the windows
- Aisle between the cabinets: 36" as built (user, 2026-11-29); 24" clearance above the counters (roof line at 51")
- Sleeping crosswise, head and feet to the walls; about 69–70" wall to wall at counter height (measure after paneling). The bed is about 47" front to back

## User's T150 van shell model (T150.stl, added 2026-11-28)
- A simple SketchUp interior shell, in mm, now loaded into the model as the van body (toggle "Your T150 model"; "Van measurements" switches between it, Ford 148" published figures and your own)
- Window layout matched to the user's photos of the low-roof passenger van (side, rear and 3/4 views): three windows per side between the B-pillar and the rear window edge. As fractions of that span:
  - Window 1: 0.04–0.43. On the sliding-door side this is the sliding door glass
  - Window 2: 0.45–0.76
  - Window 3: 0.78–1.0
  - A short D-pillar then runs to the rear barn doors, which have large windows
- See-through exterior (toggle "Van exterior"): white body with black lower cladding and wheel-arch flares, a cab with front door glass, windshield, hood and bumper, wheels on the 147.6" wheelbase centred on the rear wheel wells, rear bumper and vertical tail lights; ground about 27½" below the load floor
- Interior detail: grey lower trim, headliner with an A/C duct and vents along each roof edge, grab handles above the windows, two dome lights, B-pillar header, sliding door seam and track, black rubber floor with the step well and its scuff plate
- Measured from it, in inches:
  - 115.9 long from its front edge to the rear doors (much shorter than Ford's 143.7" for the 148" WB, so it may be a 130" WB or start behind the B-pillar; confirm)
  - 69.2 wall to wall at the floor, with vertical walls to 28" and then leaning in 3.2" per side to a 55" roof
  - Rear wheel wells about 34.2 long × 7.2 deep × 10.2 tall (arched), rear edge 19.7 from the rear doors
  - A 42" × 9" × 3.7"-deep sliding-door step well at the front of the passenger side
- With these numbers and 8" of cargo space, the bench clears the model's front edge by about 11", and the passenger run covers about 6" of the 42" step well

## Framing worked around the van (2026-11-28)
- Wheel wells, both sides, under the 48" bed cabinets: over about 35¾" the wall-side floor rail steps about 9" inboard. A raised 1515 rail at about 11¼" bridges over the well, with two short posts and three ties per side. Bottom drawers there lose about 9" of depth
- Tall cabinet: the side panels are cut and the back is angled to follow the wall lean above 28", taking about 2¾" off the back top corner at 51"
- Step well: the front wall-side post of the fixed 24" section drops 3.7" to the well floor on a foot plate, and the bottom rail bridges over the step
- Width: the aisle is trimmed to 35.2" so the 17" cabinets fit the 69.2" shell

## Water jug (fixed passenger section, by the sliding door)
- 11 gal water jug, modeled at about 20" × 11" × 14" (adjust once the actual jug is chosen; a Dometic GO 11 L jug is also selectable)
- Lies lengthwise along the van in an open bay at the bottom of the fixed 24" section, on a pull-out ply tray with a 2½" lip, facing the aisle. The spout is toward the sliding door for refilling from outside
- About 98 lb full: 150 lb-rated tray slides plus a strap across the jug. A 1515 rail closes the bay above it, leaving room for one drawer of about 5¼"
- **Pump (model v51):** a bypass-type Shurflo 4008-class pump stands on its rubber feet and a drip tray, on a ¼″ ply shelf in a 10″ bay at the hookup end, just above the jug, behind a vented panel. The drawer beside it is 10″ shorter.
  - **Feed:** a dip-tube cap on the jug feeds an inline strainer and then the pump. A quick-disconnect at the cap lets the tray pull out to refill.
  - **Outlet:** ½″ PEX-A runs from the outlet down behind the screwed-on end panel to the quick-connect port.
  - **Accumulator:** an optional small accumulator stops chatter at low flow.

## Slide-out side (passenger): 48" sliding counter with a flip-back flap
- Only the 48" bed section slides; the 24" section ahead of it is fixed, with its own butcher block top flush with the counter
- The 48" butcher block counter (1½") slides 15½" toward the aisle on 2 heavy-duty locking full-extension slides, 16" long and 3" tall × about ¾" thick, one on each end of the bed section
- Each slide bolts between a 1530 rail on the cabinet end (between the corner posts) and a 1530 cleat under the counter. The slides take the top 4½" under the counter at the ends, so the top drawers in the bed section start about 6¼" below the counter, under a lowered 1515 face rail
- A 1½" butcher block flap, piano-hinged to the counter's back top edge, lies on the counter by day. The counter is then 3" thick and 28½" high over the back 15½", with a 1½" step down at the front
- When slid out, the flap flips back 180° into the opening and rests on the wall rail and a set-back 1515 aisle rail placed under the hinge line (shortened to clear the cleats)
- A 1515 lip rail under the counter's aisle edge sticks out 1" and carries the fold panel and the draw-latch keepers
- The counter and flap weigh about 60 lb together on the slides until the panel latches; optional center legs
- **Latches (model v66):** Southco M1-64 flush-pull slam latches (black plastic, 2″ hole, for ¾″ fronts) on every drawer front and the tall cabinet's doors, catching directly in the 15-series slot. Use plain full-extension slides, not soft-close, and pad the catch with rubber if one rattles.
- **Counter lock for driving (model v66):** the locking slides' detents alone won't hold 60–70 lb in a crash. A ⅜″ spring index plunger on a steel bracket on the cabinet face near each end puts its pin up into a hole in the lip rail's underside when the counter is stowed; pull both knobs down to slide it out. Drill the holes with the counter fully home.

## Butcher block thickness: 1″ vs 1½″ (checked 2026-11-29, model v49)
- **Model setting:** "Butcher block thickness" under Your dimensions (1½″, 1¼″ or 1″). Every counter, the flap and the fixed top follow it, and the fold panel's butcher block option can match.
- **Weight:** at 1″, the counters, flap and fixed top weigh about 72 lb, about 37 lb less than at 1½″. The counter and flap riding on the slides drop from about 70 lb to about 47 lb.
- **Day stack:** by day the counter-plus-flap is 2″ thick (28″ high) instead of 3″ (28½″). The drawers under the counters gain ½″.
- **Stiffness:** this is the catch. Before the fold panel latches, the slid-out counter spans 48″ between its end slides with only the 1515 lip rail under its front edge. With 200 lb kneeling at mid-length it bends about 0.11″ at 1″, against about 0.05″ at 1½″, because wood stiffness goes with thickness cubed (1″ has about 30% of 1½″). That's just past the roughly 0.1″ builders aim for.
- **Fixes for the stiffness:** use the center legs while climbing in, or make the lip rail a 1530 on edge. Once the panel latches, they share the load. The flap's 14½″ span is no problem at 1″.
- **Building with 1″ stock:** seal both faces (thinner block cups more), fix it at the back edge with slotted holes elsewhere, and use #8 × ⅝″ screws for the piano hinges.

## Build video, 2026-11-29 (what's built, and what the user said)
A 2-minute walkthrough. The narration was transcribed with Hugging Face's Whisper large-v3 Space; the full text is at the end of this section.
- **Passenger (slide-out) side:** the 80/20 frame is built and bolted down.
  - **Floor anchors:** the frame is attached at the OEM seat-mount points, with a U-bracket and L-brackets at each one.
  - **Wall rail:** a rail along the wall at window-sill height is bolted to the body.
  - **Posts on the wheel well:** short wall-side posts stand on top of the wheel-well cover. If that cover is the plastic trim, take the load to the floor or through to the steel underneath.
- **Driver side:** the low fold-down cabinet frame runs over the wheel well, with a taller frame at its front end behind the front seats.
- **Rear-door gap:** the slide-side frame ends **22½″ from the rear door**, which the user said is "perfect" for the fridge. The user puts the fridge's width at about 17″ and expects it to stick out only 1–3″ past the cabinet face.
  - **Model:** v56 adds a "Your van as built" measurement set with that 22½″, and a 22¼″ fridge bay with ¼″ to the door.
  - **Check:** that leaves only about ⅞″ behind the 21.3″-deep BF65, which works only if it doesn't vent out the back.
  - **Check:** the T150 file puts the wheel well's rear edge 19.7″ from the doors, and the video shows the well reaching under the frame's end. If so, the fridge's bottom back corner lands about 2″ onto the well's rear slope, and the model moves it inboard. Measure the well's rear edge at the floor.
- **Depth (confirmed by the user, 2026-11-29):** the aisle is 36″ and the slide-side cabinet is 16½″ deep.
  - At counter height the van's wall bulges out toward the window, leaving about 3″ between the top of the frame and the wall. That's the "about 20″" in the video.
  - Model v57 uses a 36″ aisle and 16½″ cabinets (69″ in all). The driver side is assumed to be 16½″ as well until measured.
  - **Plan (user, 2026-11-29):** cut the butcher block to fill the 3″ gap, making the crosswise bed 3″ longer.
    - **Recommended:** a fixed 3″ strip scribed to the wall, on its own ledger screwed to the wall at counter height. The sliding counter and flap stay as designed; the flap lands on the inner edge of the frame's wall rail beside the strip.
    - **Alternative:** a one-piece 19½″ sliding counter scribed to the wall. The flipped flap's far edge then sits 3″ past the frame and needs the same wall ledger to rest on, and the moving parts gain about 10 lb.
    - The space under the strip doubles as a wiring chase.
- **Electrical today:** a fuse block on the passenger wall above the wheel well, fed from the van's starting battery. It has a 30 A fuse for the electric pop-top lift, 20 A for the roof fan and 10 A for the LED lights, which run on wireless relays (fuse sizes from the user, 2026-11-29).
  - A portable battery now sits in the rear corner; it will be replaced by the Renogy 314 Ah, which will live above the wheel well.
- **Still undecided:** the butcher block thickness (see the 1″ vs 1½″ section).

Transcript:
> hello Claude it's me so this is the right side I've already got built out and it's attached to the frame over here like this and I've already got some of the battery stuff set up right now it's hooked up to my main car battery through this terminal and then the grounds through this terminal to this fuse block right now I got a 30 amp fuse to the roof to pop it up and down and then these are all wireless relays for the lights and stuff that I've already hooked up as well ignore the battery this is going to be replaced with the 315 amp hour Rennergy, which is going to live here above the wheel well. And for the fridge, to the rear door, I've got 22.5 inches, which is going to be perfect. And then, width-wise, I think it's like 17 or something. So the jut-out, I think is only going to be like an extra like inch or two maybe three and then over here I've got the fold down so the fold down is going to be this way and then the slide out is going to be on this side so the rails are going to be in here and I still need to decide how thick I want the butcher block to be, but I just want to see if you have any insights, this is like a visual representation for you, and then we got the wheel well, in between the wheel well, there's quite a bit of space here, honestly, because it's in the seat rails that I have it mounted to. So the OEM seat mounting spots like this, I've got a little U joint bit that's mounting L brackets. So to the wall, in reality, I've got 20 inches. But the slide is only going to be 15, give or take.

## Electrical (the user's gear, models v53–v55, 2026-11-29)
- **Gear:**
  - **Battery: Renogy Reserve Mini Smart 12 V 314 Ah LiFePO4** (from Renogy's product page)
    - 15.1 × 8.0 × 9.6 in and 55.1 lb
    - BMS rated 220 A continuous discharge and 215 A charge, with 1,000 A for 1 s
    - 140 W self-heating; charging pauses below 32 °F
    - M8 terminal bolts, IP65
    - Renogy asks for 2–4″ clear above it and about 8″ (20 cm) on the busbar side
  - **Controller:** Renogy Rover 30 A MPPT
  - **Inverter:** 2,000 W (model not yet known)
  - **Solar:** 200 W on the roof (the pop-top cap)
- **Where it goes (the user's layout):**
  - **The main bay:** the rear 24″ column of the slide-out cabinet, directly behind the fridge and over the wheel well, behind a vented panel that unbolts. That column's drawers and bins are gone.
  - **Battery:** on a ½″ ply shelf on the wheel-well saddle (top at about 12¾″), in a steel-angle cradle bolted into the 80/20, with a threaded hold-down bar.
    - It stands 9⅝″ tall, set 4¼″ in from the cabinet's rear end to clear the counter's slide hardware.
    - Its top at about 23⅛″ leaves about 2⅜″ under the counter, inside Renogy's 2–4″.
    - Check in the manual which face is up and which side is the "busbar side".
  - **Inverter:** stands on edge on the floor between the saddle and the aisle panel, with its fans toward vent slots.
  - **Fuse and switch:** the 250 A class T fuse, battery switch and shunt are on a small board beside the inverter. All 2/0 runs are under 3 ft.
  - **In the space by the fridge (the 7″ cubby over the wheel well, open to the rear doors):**
    - the charge controller, upright on the bay's back panel, display facing the rear doors
    - a 2-pole DC solar breaker above it
    - the 12 V fuse block on the cubby's side wall
  - **Solar panel:** drawn on low feet on the cap, with a cable gland at the rear.
- **Placeholder sizes:** the inverter (about 15½ × 4½ × 8½″) and the Rover's case are typical for their class until the exact models are known.
- **Things to check:**
  - **Battery BMS:** a 2,000 W inverter draws about 185 A at full load. The Reserve Mini's 220 A BMS covers that, and its 1,000 A for 1 s covers startup surges.
  - **Cable and fuse:** use 2/0 cable with 5/16″ (M8) lugs and a 250 A class T fuse within 7″ of the battery positive.
  - **Controller:** set the Rover's battery type to lithium. 200 W is well within its roughly 400 W limit on 12 V.
  - **Inverter:** check its manual allows mounting on edge. Bond its chassis lug to the body, and run its AC output to an outlet.
- **Charging:** 200 W gives roughly 50–60 Ah a day in good sun. That keeps up with the fridge, but takes about 3 sunny days to refill the 314 Ah battery from half. A 30–50 A DC-DC charger would add roughly 90–150 Ah per 3 hours of driving; it's recommended, and there's room for it in the cubby or beside the inverter.

## 80/20 hardware (model v59, 2026-11-29)
- **What the model draws:** the build scans every 1515 and 1530 piece in the cabinets. Wherever the end of one member butts into the side of another at right angles, it puts a gusseted inside corner bracket in that corner, with its two bolt heads. Open ends get black end caps, and posts that reach the floor get an L-bracket foot. The "80/20 hardware" toggle shows or hides it all.
- **Counts in the default layout (your van as built):**
  - **82 joints**, each with a 2-hole gusseted inside corner bracket
  - **164 bolt assemblies**, two per bracket
  - **13 end caps**
  - **6 floor feet**: in your van these are your U-bracket and L-bracket mounts at the OEM seat-mount points
- **The parts (80/20 numbers, checked on 8020.net):**

  | Part | What | Use |
  |---|---|---|
  | 4332 | 15-series 2-hole gusseted inside corner bracket, 1½″ × 1½″; takes 2 bolt assemblies | Every joint, as drawn |
  | 4338 | 15-series 8-hole gusseted inside corner bracket, 3″ × 3″; takes 8 bolt assemblies | Swap in at the corners that carry the bed and the slide-out's weight |
  | 4302 | 15-series 2-hole inside corner bracket, no gusset | Light joints such as drawer-rail stubs, if you want to save a little |
  | 3320 | Bolt assembly: 5/16-18 × 0.687″ black flanged button-head socket cap screw with a slide-in economy T-nut | Joints you put together by sliding the nut in from the end of the rail |
  | 3323 | Drop-in T-nut with the same screw | Anything added after the frame is assembled; drops into the slot from the front |
  | 2030 | End cap for 1515 | Exposed ends |

- **Ordering:** about 82 × 4332 (fewer if some corners get 4338), 164 bolt assemblies plus about 10% spares, and 13 end caps. Since your passenger-side frame is already built, any bracket added now needs drop-in T-nuts (3323), not slide-in ones.
- **Caveats:**
  - The counts come from the model's frame, which is close to yours but not identical. Count your own joints before ordering.
  - Floor feet are drawn as plain L-brackets where a post meets the floor.
- **Floor anchors (model v62, the user's method from the video):**
  - Each anchor is a steel U-bracket straddling a 1515 floor rail on a factory seat-mount point. An M12 × 1.5 bolt goes through its inboard tab into the seat mount, and a bolt through each flange goes into the rail's side slot. The L-brackets tie the posts to the rails.
  - Eight are drawn, 5″ in from each end of the aisle and wall floor rails on both sides. Beside a wheel well, the wall-side one moves to the inboard rail.
  - **The positions are placeholders.** Send the distance from the rear doors and from the wall for each seat-mount point under the cabinets, and the model will move them.
  - **Bolts:** the factory seat bolts are M12 × 1.5, class 10.9 (forum #64543). Use 10.9, not 8.8, about 1″ longer for every inch of floor added.
  - **Thermal breaks:** put each U-bracket on a hard pad (FR4, G10 or dense ply), not foam, which lets the bolt lose preload (#54065).
  - **Wall side:** give the wall-side fixings slotted holes so the body can flex (#121912, #52227).
- **Thermal breaks (model v65):**
  - ¼″ FR4/G10 or hardwood-ply pads under every U-bracket anchor and post foot, so no 80/20 touches the floor steel (14 in the default layout). Use hard pads, not foam, which crushes and lets bolts loosen (#54065).
  - If foam goes under a floor, put wood blocks under every through-bolt and along the edges (#121972).
  - The M12 seat bolts stay steel-to-steel; no nylon washers on structural bolts.
  - A ⅛″ closed-cell EPDM strip behind each wall-side top rail, and the rail's wall bolts in oversized holes with nylon top-hat washers.
  - In the user's van the wall bulges about 3″ away from the top of the frame, so each wall bolt also needs a hardwood or FR4 standoff block across the gap; that block is the thermal break there.
  - **Wheel wells:** the model's saddle lands its wall-side posts on the floor beside the well, not on the well cover. If yours stand on the cover, take them to the floor or bolt through to the steel with a backing plate.
  - The 1530 pieces get the same 4332 brackets in the model. On their 3″ face the 8-hole 4338 is the better fit.

## Who sleeps where (user, 2026-11-29)
- **Downstairs:** the user, on the crosswise Slide + flip bed.
- **Upstairs:** his wife and their 18-month-old son, on an upper bed over the rear of the pop top. There's nothing yet to stop the boy rolling off its open edge.
- **Model v67:** a "Pop-top bed" toggle draws placeholder panels, 53 × 76″ at roof level with a 3″ mattress, over the rear of the opening (shown once the top is raised), plus a suggested 20″ full-width mesh barrier on the open front edge. The real size is still to come from the user.
- **Fall and gaps:** the edge is about 31″ above the counter and 58″ above the floor.
  - CPSC's bunk bed rules ask for guardrails on both sides reaching at least 5″ above the mattress, and no openings over 3½″.
  - Its 1985 bunk bed warning advises a crib rather than a bed for children under two.
  - For a toddler, a taller full-width net lashed to the pop-top frame, with no gap under it, does more than a 5″ rail.
  - The canvas walls aren't a barrier and they bow out, so check the gap between the mattress and the walls and frame, and close anything over 3½″.
- **Lift switch:** the electric lift shouldn't be able to move with anyone up there. Put the switch out of reach, or behind a cover or a key.
- **Warmth and air:** the earlier "sleep with the top down below about 40 °F" advice doesn't fit this family.
  - Rely on the 8 kW heater's reserve and the duct outlet at the top of the D-pillar.
  - Use CCV's insulated liners and keep the window panels zipped.
  - Put a second CO alarm up in the top near where they sleep.
- **Car seat:** the boy rides in a car seat on the factory bench. The model has only about 14 5/16″ from the bench's front edge to the front seat backs, so check his seat fits with it installed (rear-facing seats take the most room). Narrowing or dropping the tall cabinet moves the bench back.

## Pop-top fan (the user's CCV top, model v63, 2026-11-29)
- **What the user has:** the CCV top came with the wiring pre-run for a roof fan; the fan just needs installing.
- **In the model:** a MaxxFan Deluxe-class fan (about 22½ × 16½ × 5″ outside, on a 16½″ flange over a 14 × 14″ opening, per etrailer) in the cap, with a grille on the ceiling under it. A "Pop-top fan" setting puts it at the front (the default) or rear of the cap.
- **Solar panel position (user, 2026-11-29):** the model's spot was about right. The panel sits just behind the middle of the cap, a little toward the rear and the passenger side, and the model now draws it there (v64).
- **Front or rear:** with the panel there, only about 23″ of flat cap is left behind it before the cap curves down, and the fan is 22½″ long, so a rear fan would run into the panel. The front of the cap has about 12½″ to spare. Still to confirm: which end CCV ran the fan wires to.
- **Works top up or down:** with the full-length top, the cap's underside is the ceiling either way.
- **Airflow:** an exhaust fan needs an inlet at the other end about as big as its opening. Use a cracked front window or a screened, gated floor vent by the slider step. With the outside diesel heater blowing air in, the fan on low gives it a way out and carries moisture with it. When cooking on the Roam stove inside, run it on exhaust with a window open at the far end.
- **Install:**
  - Seal the flange to the fiberglass with butyl tape or CCV's recommended sealant, never silicone.
  - Ask CCV what the cap is made of at the fan spot, and seal any foam or wood core where you cut.
  - **Fuse (user, 2026-11-29):** the fan already has its own 20 A fuse. A MaxxFan Deluxe runs about 4½ A and briefly pulls about 9 A at start-up (etrailer), so 20 A is only right on 12 AWG wire. Check the gauge printed on CCV's wire: 15 A at most on 14 AWG, and 7½–10 A on 16 AWG.
  - Keep the solar panel off the fan's lid, and point the panel's plug or gland sideways or down.

## Heater (the user's setup, model v60, 2026-11-29)
- **What the user runs:** a Hcalory Toolbox 2S Plus (TB2S+) portable diesel heater, set on the ground outside when parked. Its duct goes in at the bottom of the passenger-side D-pillar and runs up inside the pillar, behind the van's inner sheet metal, to an outlet at the top (user, 2026-11-29).
- **The heater (from a review and Hcalory's TB2S listing):**
  - rated 8 kW; one reviewer puts its real output nearer 5 kW
  - 6 L built-in tank, about 50 hours per the review
  - 90 mm (3½″) outlet, sitting directly above the exhaust on the same end
  - altitude mode, and a remote that doubles as thermostat and CO alarm
  - Hcalory doesn't publish its size; the model draws it about 17 × 10 × 14″.
- **In the model:** a "Diesel heater (parked outside)" toggle. The heater sits beside the rear passenger corner with its exhaust extension pointing back and away. The duct runs to a capped port at the bottom of the D-pillar, then up inside the pillar following the wall's lean (drawn see-through, since it's hidden behind the sheet metal), and ends in a louvered outlet through the trim near the roof (v61).
- **Why it's a good setup:** nothing burns inside, no fuel is stored inside, and there are no floor holes. That avoids the install problems the forum keeps hitting: base gaskets that don't seal, exhaust joints inside, and fuel lines.
- **Things to watch:**
  - **Exhaust and intake:** the heater blows in the air it draws from around the box, so exhaust that drifts to its intake goes straight inside. Point the exhaust extension away and downwind and keep the intake end upwind. Never run it under the van or in an enclosed space, and keep a fixed CO alarm inside as well as the remote's.
  - **Air out:** outside air is blowing in, so crack a pop-top window to let it out. That also helps with condensation.
  - **The port:** cap it when the heater is packed away and while driving. Check where the Transit's tailpipe exits; if it's near this corner, keep the port capped whenever the engine runs.
  - **Inside the pillar:** the duct runs behind the inner sheet metal, so it doesn't touch the fridge bay, its cubby or the counter. Keep it off the tail-lamp wiring in the pillar.
  - **Getting heat to the bed:** a high outlet heats the pop top and roof first, while the bed is at 27″. Angle the louvers down and forward toward the bed.
  - **Running it:** with the top up in the cold it has plenty in reserve (a 2 kW heater couldn't keep up in forum #93383). In a 148 low roof it will mostly idle on low, so run it on high for 20–30 minutes now and then to burn off soot, and use altitude mode in the mountains.
  - **Duct:** 3½″ hose is hard to find; one reviewer suggests 4″ insulated hose with an adapter. Insulate the outside run.
  - **Power:** if it runs off the van, feed it from the house fuse block in the cubby, a few inches from the D-pillar, through a fused 12 V socket or Anderson plug at the rear corner. Size the wire and fuse from its manual; the glow plug draws several times the running current while it lights.
- **For a future built-in heater:** the gas Transit's tank has an aux port (Ford kit CK4Z-9B210-A gives the 90° fitting), but Faroutride found its 4 mm bore too small for an Espar and fitted Espar's standpipe instead. Espar and Webasto sell gasoline 2 kW kits made for the Transit.

## Fold-down side (driver): fold-down panel
- ¾" birch ply with ¾" edge battens (a 1½" butcher block panel is an option)
- Hinged at the counter's top edge and rests on a 1515 ledger bar on the cabinet face; about 19¾–20½" wide (aisle minus slide travel) × about 44¾" long
- Stands upright by day and clears the roof by about 3½"
- Drops onto the slide-out's lip rail and draw-latches; the whole bed is level at 27"
- Storage on the panel's underside: two 1515 rails with six 3"-deep zippered bins, which face the aisle when the panel is upright

## Mattress
- Four 3" foam pads, about 47" long: 17" side pads and 18" center pads
- Stored on edge on the fold-down-side counter behind the upright panel (about 18" tall, 12" deep) and held with two straps to L-track

## Tall cabinet (the fridge was here until 2026-11-29; now in the rear bay)
- At the front end of the fold-down (driver) run, with the 2-seat bench directly ahead of it. Runs floor to roof (51"), so scribe its top to the roof and pop-top frame
- **Fridge (updated 2026-11-29): the user bought an ICECO "BF68".** ICECO's BF line lists only the BF65 (62 L / 66 qt) and BF86 (86 L / 91 qt), so the model uses the BF65: 17.9" W × 21.1" H × 21.3" D, 43 lb. It's an upright front-door fridge with a reversible door, a metal body and a SECOP compressor, running on 12/24 V DC. Dual zone: the freezer runs at 14°F or below and the fridge at 32–50°F; single zone runs 21–50°F. It has Bluetooth app control and works at up to 40° tilt. If yours is the 91 qt BF86 (15.1" W × 33.8" H × 24.3" D, 55 lb), pick it in the model's Fridge menu
- The cabinet stays 20" wide (the 17.9" fridge fits between ¾" sides) and about 23⅝" deep, standing about 6⅝" proud of the fold-down cabinet face
- The BF65 sits on the floor with its door facing the aisle, hinged on the bench side. A ¾" shelf at about 22⅜" closes it in, leaving about 28⅝" for the upper doors (about 3½" more than with the NRX 80C)
- The fridge door swings about 17⅞" into the aisle
- **Ventilation:** about 2⅜" of air behind the fridge forms a chimney up the back of the tall cabinet to a grille at the top. ICECO's product pages list no clearances, so check the BF manual (ICECO_BF6586_Manual)
- **Hold-down:** strap or screw it to the cabinet floor frame. At 20 g, 43 lb plus food is well over 1,000 lb
- Other options still selectable in the model: the BF86, the Dometic NRX 80C, the fridge in a slide-side end bay, a rear bay facing the rear doors (next section), or an ICECO VL60 chest fridge on a long-travel pull-out slide

## Fridge at the rear, facing the rear doors (CHOSEN 2026-11-29; model default from v52)
The user's idea, and their decision: the fridge stands behind the slide-out, door facing the rear doors, in its own small cabinet, and the water jug section stays at the front beside the tall cabinet.
- **Model setting:** set "Fridge location" to "Rear bay, door facing the rear doors".
  - The BF65 stands on the floor in its own 24″ bay behind the slide-out, under a butcher block top flush with the counters.
  - Its door hinges on the aisle side. Hinged on the wall side, it would hit the rear door frame, which sits about 5″ in from the wall.
- **What it gains:**
  - The van floor is about 28.8″ off the ground, so at the open rear doors the fridge runs from about 29″ to 50″ off the ground: counter height, with no bending.
  - Hard braking throws the food against the fridge's back wall, not its door.
  - The tall cabinet no longer holds the fridge, so it drops back to 17″ deep and becomes a pantry or clothes locker.
  - There's a 25″ open gear area behind the driver-side cabinet at the rear doors.
- **What it costs:**
  - **Length:** the bay needs 24″ plus about 1″ to the rear doors, but only about 9″ is behind the bed now. So the whole bed, both sides, moves about 16″ forward. The model does this automatically, and switching back restores the old spacing.
  - **Bench legroom:** with the 20″ tall cabinet still in place, the bench's front edge sits only about 11¾″ from the front seat backs, down from about 27¾″. Narrowing or dropping the tall cabinet wins that back.
  - **Sliding door:** the fixed 24″ jug section now covers about 15⅜″ of the 51¼″ sliding door opening, leaving about 35¾″ to step in.
  - **Access:** you can only reach the fridge with the rear doors open; from inside it's behind the foot of the bed.
- **Wheel well:** with the model's estimate (the wheel well's rear edge 19.7″ from the rear doors), a fridge against the wall would land about 3″ onto the passenger wheel well.
  - The model moves the fridge about 8¾″ inboard, with a cubby and shelf over the well beside it. That makes the bay about 27⅝″ deep, 10⅝″ wider than the slide-out cabinet.
  - Measure from the rear door seal to the wheel well's rear edge at the floor. At about 22¾″ or more, the fridge can stand against the wall in a 19⅞″ bay.
- **Ventilation:** about 2⅝″ of air is left behind the fridge, with vent slots in the bay's aisle panel. Check the BF manual for clearances.

## Van fit findings (2026-11-21 mockup, with the Ford 148" estimates)
- Everything fits lengthwise. About 35" is left between the bench's front edge and the front seat backs, and the passenger run ends about 8½" behind the sliding door opening, so the door is fully clear
- The rear wheel wells sit entirely under the 48" bed cabinets, on both sides; see the framing section above
