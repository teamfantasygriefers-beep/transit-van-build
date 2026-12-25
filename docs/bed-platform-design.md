# Bed platform: FINAL design (Slide + flip)

Status: final, chosen 2026-11-19; updated 2026-12-25 (framed ¾″ plank counter v203, 3-sided 80/20 v204; still being considered by the user against butcher block). Interactive model: https://claude.ai/artifact/KmzVZS8br3muYinfBWHiJQ (opens on the "Slide + flip" tab)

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

## Framed ¾″ plank counter (model v203, 2026-12-25)
The user's idea, now the model's default. "Counter build" under Your dimensions switches back to butcher block. Where this differs from the butcher block sections below, this section wins.
- **Counter:** a ¾″ plank on a 1515 rectangle (43 × 16″) with a lengthwise middle bar. About 0.05″ of sag with 200 lb kneeling mid-length, about the same as 1½″ block
- **Flat bars:** ¼″ × 3″ steel, 14¾″ long, one per end, joining the frame to the slide's moving half. Two hole rows 1½″ apart; the top row must be countersunk flat-heads because the slide's top edge is level with it
- **Rails:** aisle rail dropped ¾″ (top at 24¾″) and moved flush with the cabinet face on ¾″ spacers; ¾″ ply strips on the wall rail and cabinet ends (to 26¼″)
- **Travel:** 14″, the longest slide a 16½″ cabinet holds. The old 15½″ made the lip rail overlap the aisle rail by ¼″ when stowed
- **Flap:** plain ¾″ Baltic birch, 13⅞ × 47¾″, no frame, for feet only (the user's call)
- **Fold panel:** ¾″ plank on a 1515 frame, 22 × 44¾″, about 25 lb, 49″ tall when upright (2″ under the roof)
- **Fixed tops:** ¾″ plank on ¾″ ply packers with 1515 cross pieces; the fridge bay gets plank on full ply
- **Weight on the slides:** about 40 lb, down from about 60 lb
- **Boards:** the 16½″ counters need 20″ boards (16″ is too narrow); the fold panel needs a 24″ board. Check the true thickness
- **Battery:** the shelf drops 1¼″ to sit between the saddle rails, because the frame hangs ¾″ lower and the 2/0 cables would nearly touch it
- **Checked:** a swept interference check of every moving part against every fixed part found no clashes
- **Also corrected:** the water jug needs two 1,000 lb+ working-load ratchet straps (not 500 lb cam straps), and the two 60 W USB-C outlets need a 15 A fuse (not 10 A)

## 3-sided 80/20 (model v204, 2026-12-25)
The user asked for the cabinets in 3-sided 80/20. Read as profile 1503 / 1503-LS: 1.5 × 1.5″, three slots, one smooth side. "80/20 profile" under Your dimensions switches back to 1515.
- **Specs (80/20):** 1503-LS is 0.0827 lb/in, Ix 0.1859, Iy 0.1840 in⁴. Same fasteners and outside size as 1515
- **Rule:** the smooth side goes on the face nothing bolts to. Aisle posts, face rails, ledger and counter front bar: toward the aisle. Wall posts and rails: toward the wall. Floor rails, counter middle, back and end bars: down. Aisle rail and drawer-slide rails: up
- **Exceptions:** three hidden drawer-slide rails over the wheel wells use all four faces, so they stay 1515. The 1530 slide rails are unchanged
- **Already built:** the passenger frame is 4-slot 1515. Swap only the visible aisle bars, or add slot covers
- **Latch correction:** a Southco M1-64 grips 1.00″ from the front's outer face, but the slot edge behind a ¾″ overlay front is about 1.34″ back, so each drawer needs a small metal catch bolted into the slot. Test one first. Latches now sit about 1½″ from the rail above, or the post beside for lower drawers

## Slide-out side (passenger): 48" sliding counter with a flip-back flap
- Only the 48" bed section slides; the 24" section ahead of it is fixed, with its own butcher block top flush with the counter
- The 48" butcher block counter (1½") slides 15½" toward the aisle on 2 heavy-duty locking full-extension slides, 16" long and 3" tall × about ¾" thick, one on each end of the bed section
- Each slide bolts between a 1530 rail on the cabinet end (between the corner posts) and a 1530 cleat under the counter. The slides take the top 4½" under the counter at the ends, so the top drawers in the bed section start about 6¼" below the counter, under a lowered 1515 face rail
- A 1½" butcher block flap, piano-hinged to the counter's back top edge, lies on the counter by day. The counter is then 3" thick and 28½" high over the back 15½", with a 1½" step down at the front
- When slid out, the flap flips back 180° into the opening and rests on the wall rail and a set-back 1515 aisle rail placed under the hinge line (shortened to clear the cleats)
- A 1515 lip rail under the counter's aisle edge sticks out 1" and carries the fold panel and the draw-latch keepers
- The counter and flap weigh about 60 lb together on the slides until the panel latches; optional center legs
- **Latches (model v66):** Southco M1-64 flush-pull slam latches (black plastic, 2″ hole, for ¾″ fronts) on every drawer front and the tall cabinet's doors, hooking a small metal catch bolted into the slot (corrected in v204). Use plain full-extension slides, not soft-close, and pad the catch with rubber if one rattles.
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
- **Still undecided:** framed ¾″ planks or butcher block (see the framed counter section).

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
- **The van's batteries and CCPs (user, 2026-11-30):** the Transit has the factory dual-battery option, so it has both customer connection points on the outside of the driver's seat pedestal (Far Out Ride and Van Life Outfitters, citing Ford's BEMM):
  - **CCP1:** up to 60 A, always on.
  - **CCP2:** up to 175 A, switched by the van's computer. It can be load-shed when the alternator is working hard and times out up to 75 minutes after the engine stops (sooner if the batteries fall to about 40%), so it can't run the van's batteries flat.
  - Don't connect CCP1 and CCP2 together. Ford advises using no more than about half the 250 A alternator. Check the 2022 BEMM for your exact fuse values.
- **DC-DC charger (model v73):** a 50 A Victron Orion XS 12/12-50-class charger in the cubby beside the fridge, fed from CCP2 and enabled by the Engine Run signal from the upfitter interface connector. It draws about 63 A on its input and puts back about 150 Ah in 3 hours of driving. Run 2 AWG (4 AWG at least) about 13–15 ft from the pedestal to the cubby, crossing the floor once in a protected channel, with a breaker at CCP2 and a fuse at the house battery. The pedestal has no ground stud; take the negative to a chassis point such as a D-ring threaded hole, per the charger's manual.
