# Fitting the van's systems into 80/20 framing (2026-11-28)

This doc covers how 80/20 builders mount the electrical bay, fridge, water, heater and insulation in T-slot frames, and what that means for this build. The build is the Slide + flip layout in 15-series 80/20, in a 2022 Transit 148 low-roof passenger van with a CCV pop top:
- **Passenger side:** the slide-out counter, where the Roam case camp kitchen rides by day, and a fixed 24″ section with the 11 gal jug on a pull-out tray that feeds an outdoor wash-up hookup at the sliding door. There's no interior sink.
- **Driver side:** the fold-down panel cabinet, and the tall cabinet at the front with the ICECO BF65 fridge in its base (bought Nov 2026; the model earlier used a Dometic NRX 80C)

Sources: Sprinter-Source threads (read in the user's Chrome), the user's Ford Transit forum PDFs, Dometic's NRX 80C page and short manual (the earlier fridge choice), ICECO's BF65/BF86 product pages, 80/20's slot-cover listing, an all-Victron 80/20 electrical cabinet write-up (Evans Outdoor Adventures), the Kickstart Kamper battery frame (RS DesignSpark), and Wander the West. Background is in `claude/8020-transit-build-research.md` and `claude/electrical-plumbing-heat-research.md`.

## Principles that apply to every system
1. **Use the slots as mounting rails, but mount components on wood, not bare aluminum.**
   - Graphite Dave (Orton) bolted his inverter to an 80/20 wall, and a plywood panel holding the bus bar and disconnect beside it. Under the sink he set two carriage bolts in the verticals to hold a plywood plate for an outlet and a DC fuse box.
   - The Evans cabinet (15-series EX-1515L) uses a ¾″ plywood back "to minimize ground-loop risk." The Multiplus is on one half and the battery spans the other.
2. **80/20 is not a conductor.** It's anodized, so a joint conducts only where a fastener happens to bite through the coating (serrated studs do; tip-in nuts usually don't).
   - Run a dedicated negative to a bus bar; never return current through the frame.
   - FWC frames are grounded for safety and corrosion, not as a return path.
   - Orton kept his house 12 V fully separate from the van's wiring. His 12 V isn't chassis-grounded, while the 120 V side is bonded to the chassis at 3 points.
3. **Isolate the frame from the steel at every mount.**
   - It was Orton's one regret: his 80/20 sat at outside temperature on cold nights. He now puts plywood or wood blocks between the 80/20 and the angles at all 5 mounts.
   - The Evans cabinet sits on a painted ¼″ plywood spacer; mikecol uses an FR4 angle on PVC spacers.
   - TomW argues the heat loss is small; the cold, condensing frame is the real reason to do it.
4. **Build in modules you can unbolt.** GeorgeRa had a hidden barbed reducer leak. He could fix it only because his galley was bolted to the floor and held to the next cabinet by a single 80/20 fastener, so it came out easily. Put plumbing and wiring joints where a panel or module comes off.
5. **Restrain for a crash (15–40 g).** Every heavy item needs a positive hold-down tied into the frame or floor, not just friction or a drawer slide.

| Item | Weight | At 20 g |
|---|---|---|
| Full 11 gal jug | about 92 lb | about 1,840 lb |
| ICECO BF65, empty | 43 lb | 860 lb before food |
| Counter plus flap | about 70 lb | about 1,400 lb |

## Electrical bay
**Where in this build:** the driver side, in the cabinet run next to the tall fridge cabinet, low and inside the heated cabin.
- It's close to the fridge for a short, heavy 12 V run.
- It keeps the water jug on the opposite side of the van, which follows the marine rule of keeping water away from electrics (Nic7320).
- Don't put it inside the fridge recess: Dometic's manual says to keep the recess free of sparking components like relays and fuse boxes.

**How 80/20 builders do it**
- **Frame:** a 1515 or 1515-Lite box with external or inside-corner brackets.
  - Evans: three hand-cut 3/16″ angle brackets per corner, stainless 5/16-18 carriage bolts and nylon lock nuts. Panels sit on retainers with a ⅛″ inset; a ¾″ dowel strongback stiffens a ¼″ side panel where outlets are cut.
- **Battery hold-down:**
  - Kickstart Kamper: steel-angle cradles screwed to the frame, foam tape against vibration, and a ratchet strap per battery.
  - Evans: a notch behind the battery for an 11″ carriage-bolt tie-down bracket.
  - RVBarry: batteries strapped to plywood on the wall plus straps to the D-rings.
  - The Transit forum's LFP fire came from cells chafing through their insulation against the box, so pad and fully restrain the battery.
- **Layout:**
  - Evans: short BMS cables set the battery position. Tinned copper bus bars run from the main disconnect to a Lynx distributor, with a Class T fuse on a ¼″ ply spacer. The Multiplus has the 4″ clearance its maker requires. A raceway carries cables over the battery, and a hinged lid with a magnetic catch gives access.
  - Orton: a Panduit snap-cover wireway, and the distribution panel near the middle of the floor to keep runs short.
- **Ventilation and cold:** highsierrabear's 10-series battery cabinet uses Penn Elcom vent dishes and a vent-dish fan. It pulls warm cabin air through the battery box when it's near freezing, because the BMS blocks charging below 32 °F.
- **Wire runs:** 80/20's 15-series T-slot cover (aluminum, up to 72.5″) covers wires and tubes in the slot. Loom or grommet any wire that crosses a slot edge or ply cutout (general practice, not from the sources).

**For this build**
- **Bay frame:** 1515, with a ½–¾″ plywood backboard bolted to the slots, every component screwed to the ply, and a removable front (Lexan or Button Fix).
- **Battery:** a strapped, padded cradle at floor level, tied to the floor anchors through the frame.
- **Fusing:** MRBF on the battery +, and a Class T only if a big inverter goes in.
- **Grounding:** a negative bus, and no current through the frame.
- **Vent and wires:** a vent path from the cabin into the bay, and wire runs to the fridge, lights and the slide-side cabinet in covered slots or a wireway along the floor rail.

## Fridge: ICECO BF65 in the tall cabinet (updated 2026-11-29)
The user bought an ICECO "BF68". ICECO lists only the BF65 (66 qt) and BF86 (91 qt) in its BF line, so the model uses the BF65.

**From ICECO and its dealers:**
- 17.9″ W × 21.1″ H × 21.3″ D, 43 lb, 62 L (66 qt)
- An upright front-door fridge built for RV and truck cabinets, with a metal body and a reversible door
- SECOP compressor with MAX and ECO modes, on 12/24 V DC; dealers list 0.433 kWh per 24 hours
- Dual zone: freezer ≤14°F and fridge 32–50°F, by removing the partition and switching modes. Single zone runs 21–50°F
- Bluetooth app, auto defrost, works at up to 40° tilt

ICECO's pages give no ventilation clearances or mounting details; those are in the BF manual (ICECO_BF6586_Manual5.0.pdf, linked from the product page).

**How builders do it:** Orton put his 80 L Dometic in an 80/20 cabinet with 1½″ closed-cell foam on 4 sides and Reflectix. He cut a floor vent behind the coil so the back gap works as a chimney, and it ran days on a 255 Ah AGM with 135 W of solar.

**For this build**
- **Fixing:** a floor cleat behind it plus a strap, or screws per the manual, into the tall cabinet's 1515 floor frame.
- **Ventilation:** keep the about 2⅜″ chimney behind the fridge open to the grille at the top of the cabinet.
- **Foam:** foam the sides where the vent layout allows.
- **Door:** the model's door swings on the bench side; it's reversible if you'd rather it open the other way.
- **Upper cabinet:** at 21.1″ tall the BF65 is about 3½″ shorter than the NRX 80C, so the upper cabinet gains that space.

## Water: outdoor wash-up from the 11 gal jug (no interior kitchen)
**The plan:** no sink inside. The jug lives on its pull-out tray in the passenger-side fixed section by the sliding door, and feeds a hookup on that cabinet for cleaning things outside the van.

**How 80/20 builders do it**
- **OrioN:** two 5 gal filtered water jugs in an 80/20 drawer on 80/20 sliders.
- **TrackSprinter:** a 10 gal tank frame in 2020.
- **Jonnyfive:** an 80/20 tank frame with the pump, accumulator and storage above it.
- **RVBarry:** a 75 lb porta-potti on a 300 lb slide with safety tethers. The same approach works for the jug.
- **d_bertko (Sprinter-Source):** a 12 V pump in a portable container, a hose, and a trigger spray wand ("nothing saves water like having to hold down a trigger").
- **Kevsuda:** keeps a ball valve before his coiled hose at the back door and opens it only when needed, because a hose leak would empty the tank.
- **An outdoor port option:** RV exterior quick-connect spray ports (for example Dura Faucet's) on a ½″ PEX swivel elbow. If it weeps, put thread sealant at the cone (#130474).

**For this build**
1. **Pump:**
   - A spray wand or quick-connect port that shuts off at the nozzle needs a **pressure-switch diaphragm pump** (Shurflo-type). An accumulator smooths its cycling.
   - A pump that only runs while a switch is held suits a plain open hose.
   - Mount it on rubber feet on a ply shelf in the fixed section, below the jug's outlet so it stays primed. Put a drip tray under the jug and the pump.
2. **Jug pickup:** a cap or adapter with a dip tube and a vent, so the jug can be pulled out to fill. Use John Guest push-fit or PEX fittings, not PEX clamps on soft vinyl.
3. **Hookup panel on the door-facing side of the fixed section, at the sliding door:**
   - an exterior quick-connect spray port, or a short coiled hose with a trigger wand
   - a pump on/off switch with an indicator light
   - a ball valve between the pump and the hose
   - a small hook or bin for the wand

   An outdoor propane tankless heater (EcoTemp EL7 or Joocla) can tee in later for warm rinse water, used outside only (#54191).
4. **Jug tray:**
   - Locking side-mount slides rated well above 92 lb (a full 11 gal jug); flat-mounted slides lose most of their rating.
   - A lip all around, and a strap or bar over the jug tethered to the 80/20 frame.
5. **Service and winter:**
   - Put every joint behind the fixed section's removable panel.
   - Drain by running the pump with the jug out, and blow out the hose. Keep all of it inside the heated van.

## Roam case camp kitchen on the slide-out counter
**The plan:** keep the Roam Rugged Case kitchen on the passenger-side slide-out counter, cook on it inside, and carry it outside when wanted.

**Case sizes (published):** the Roam 95L Rugged Case is 47.2″ × 18.9″ × 11.4″ and 23.8 lb claimed (Backcountry); the 83L is 51.1″ × 19.5″ × 7.8″ (Roam). Both are longer and deeper than they are tall, so either one covers nearly the whole 48″ × 17″ counter.

**What the model shows (v36)**
- The case rides lengthwise on the counter by day. A 95L is 1.9″ deeper than the 17″ counter, so it straddles the flap's 1½″ step and overhangs the aisle edge. Rest it on the flap with a loose 1½″ strip under its aisle side.
- When the bed is made it moves to the floor in the sliding-door opening, beside the step well, against the fixed section's end. That spot is in front of the wash-up hookup, which isn't needed at night.
- With the pop top up, the canvas wall rises from the roof edge right above the case. Check the stove's clearance to combustibles before cooking under it.

**Earlier notes on that spot**
- By day the flip-back flap lies on the counter, so the back 15½″ is 3″ thick and stands 1½″ above the front of the counter. Set the case wholly on the flap, or wholly on the lower front strip with a stop, not straddling the step.
- **At night the counter is the bed:** it slides out and the flap flips back, so the case has to move off first. It needs a parking spot, for example the floor at the sliding door, the front passenger seat, or the cargo space behind the cabinets if it fits there.

**Restraint for driving**
- A 40 lb loaded case becomes about 800 lb at 20 g.
- Strap it to the 80/20, not to screws in the butcher block. Options:
  - two flush L-track sections or T-slot tie-down anchors through the counter into its 1515 cleats
  - a cam strap through D-rings bolted to the cabinet's end rails
- Removable stop blocks pinned into holes at the case's aisle-side corners stop it sliding. A fixed lip along the counter's edge would break the level bed.

**Cooking inside**
- Use a CO alarm (plus an LPG alarm if propane), and cook with the pop top up or the Maxxair-style fan running and a window cracked.
- Put a trivet or heat shield under the stove; butcher block scorches.
- Keep the stove away from the flap hinge and the fold panel when it's standing upright.

**Load on the slides:** if the case stays on while the counter slides out, the slides carry about 70 lb of counter and flap plus the case. The 500 lb-rated locking pair already specified covers that.

**The user's kitchen (photo, 2026-11-29):** a self-built Roam 95L case.
- **Lid:** hinged on the long back edge, with a black MOLLE panel holding utensils, a knife roll and a cutting board.
- **Inside:** a stainless two-burner propane stovetop dropped into one half and a flat black work surface in the other.
- **Fuel:** a quick-disconnect hose out the lower front corner to a 5 gal (20 lb) cylinder: about 12½″ × 18″, 38 lb full (Propane101).

**What the model does with it (v47):**
- The case is modeled that way. The "Roam kitchen open" toggle raises the lid and puts the cylinder outside on the ground by the sliding door, with the hose run in over the step.
- **Lid limit:** in place on the counter, the lid stops at about 66° against the roof edge, leaning back over the burners about 23″ above them. Keep the utensil panel clear of the flame, add a foil heat shield, or cook outside with the lid fully up.

**Propane:**
- Keep the cylinder out of the living space, outside while cooking. Close the valve and disconnect after.
- For driving, carry it outside (hitch or rear-door carrier) or in a locker sealed from the cabin and vented to the outside at the bottom, upright and strapped. Propane is heavier than air, and the cylinder's relief valve vents if it gets hot.
- Fit an LP detector low and a CO alarm.
- Open: where to carry the cylinder.

## Diesel heater (not in the model yet)
- It has to seal its gasket to the steel floor, with the intake and exhaust outside. That means it sits on the floor (a floor bracket like Heatso's or Webasto's) inside an 80/20 enclosure, never on an 80/20 shelf.
- Leave clearance around the hot-air outlet and duct.
- Pick its spot before any floor insulation or subfloor goes down. Candidates are under the factory bench or in a cabinet bay near the slider.

## Thermal breaks and insulation
- Use plywood, hardwood, FR4 or UHMW blocks at every frame-to-van mount, and EPDM or neoprene (not foam tape) behind the wall rails.
- Keep the cabinet frames off bare wall metal where you can. The frame doesn't need to touch the wall except at mounts.

## Open items
- Get the ICECO BF manual (vent openings, fixing, clearances) and confirm the model number (BF65 or BF86).
- Decide where the battery, inverter and charger go, then add an electrical bay to the 3D model.
- Pick the pump type for the outdoor hookup (pressure-switch for a spray wand or quick-connect port).
- Confirm which Roam case you have. The model defaults to the 95L (47.2 × 18.9 × 11.4, Backcountry's listing) with the 83L (51.1 × 19.5 × 7.8, Roam's site) as the other preset.
- Pick the heater location before the floor goes down.

## Drawer slides on 80/20 (modeled in the 3D artifact, v33+)
- **Rail per side:** each drawer gets a 1515 rail on each side, running front to back between an aisle post and a wall post at the drawer's slide height. The model now has wall-side posts on every column line.
- **Slide:** Accuride 3732-class full-extension side-mount slides.
  - 1.46″ tall (fits a 1½″ rail face with no spacer), ½″ (+1/32″) side space, 100 lb a pair.
  - 12–28″ lengths in 2″ steps; this cabinet depth takes 14″.
  - Mounting holes take #8 pan-head or 6 mm Euro screws. Slots are for adjusting; round holes are for the final screws.
  - A rear bracket kit (4180-0431-XE) exists if you'd rather hang a slide between front and rear posts.
- **Fastening (builders' practice):**
  - Drop-in T-nuts in the rail slot: #8-32 (TNutz) or 1/4-20 button heads; check the heads clear the slide's ball cage.
  - Place one T-nut first, then slide the others under the holes.
  - Heavy 500 lb slides took #10-32 screws, 4 per slide into the cabinet and 3 into the drawer.
- **Alternatives:**
  - Extra 80/20 verticals with slides on T-nuts, adjustable to any height (dak, Ford forum).
  - ½″ or thicker ply side panels; ¼″ is too thin for slides.
  - Screw slides only to the front and rear verticals (pfflyer).
- **Wheel wells:** at the default 17″ depth the bottom drawers over the wheel wells have only about 6″ of depth, too shallow for a 10″ slide. The model makes them lift-out bins on a fixed shelf; tip-out fronts would also work.
- **Travel:** use locking slides or positive latches; flat-mounted slides lose most of their rating.
