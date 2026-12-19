**Deployables (probes, beacons, towers, combat drones, mine packs; shared by all factions; DRAFT 2026-12-19, needs Domingo's review).**

- What they are: objects a ship drops or deploys that then sit in space (sensor probes, rescue beacons, teleport
  probes, shield/plasma towers, turret drones, mine packs). Players fly close to them, so they get more detail
  than missiles, but the function must still read at a glance: sensor = dish/antenna array, beacon = mast with
  lights, tower/turret drone = armoured body with gun(s), mine pack = cargo canister.
- Look: realistic deployed hardware: deployment frame/legs or stabiliser fins as the native shape shows, antenna
  masts, sensor heads with `glass` lenses, armour plates, hatches, thruster nozzles for station keeping (small).
- Nav lights: every attached light record gets a `navlens` fixture (L2); the game draws the blink.
- Guns (`wepemt`/`wepmnt` points): a real gun or emitter whose muzzle sits at the point (D1).
- Colour: follow each native texture; keep accent colours and stripes. No faction emblems.
- Colour level [G4]: match the native texture's brightness and saturation (checker-enforced). Large single-colour
  areas get plate-to-plate shade variation and darker seams so they don't read flat and bright.
