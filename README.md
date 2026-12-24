# Sindhu: Rise of Mohenjo-daro

A **real-time 3D WebGL** Indus Valley Civilization (c. 2500 BCE) farming, crafting, urban trade, and romance RPG set in ancient Mohenjo-daro — playable **online in Web browsers**, on **Windows PC (`Play_Sindhu_PC.bat`)**, and on **Android (`Sindhu-Mohenjo-daro-v1.0.0.apk`)**.

- 🌐 **Play Live Online (Web 3D — PC & Mobile):** `https://jhahimanshu748-crypto.github.io/sindhu-mohenjo-daro/`
- 📱 **Download Android APK (`v1.0.0`):** `https://github.com/jhahimanshu748-crypto/sindhu-mohenjo-daro/releases/latest`

## Features

1. **Walkable 3D Mohenjo-daro Architecture (Three.js PBR):**
   - Procedural 4:2:1 kiln-baked bricks, saline-weathered masonry, lime-gypsum plaster, herringbone paving, chiseled limestone street drains, carved deodar cedar double doors & balconies, glowing oil-lamp niches, shuttered *jaali* screens, Ajrak indigo/cream cotton textiles, red-slip painted Harappan pottery, and carved steatite unicorn seals.
   - **Walk inside** multi-story courtyard houses (*Sindhu's Homestead*, *Ira's Courtyard Mansion*, and the *Grand Courtyard Estate*) including ground bathing rooms (*Snanagar*), brick wells (*Kuan*), horseshoe hearth kitchens (*Rasoi*), brick staircases (*Seedhi*), upper master chambers (*Charpai*), and rooftop shade pergolas.
2. **Authentic 3-Tier Harappan Geography:**
   - **Tier 1 — Lower Plain:** Flowing Indus River & fishing dock, 6 dynamic crop plots (Wheat, Barley, Cotton), animated 3D Zebu cattle & woolly sheep pens, Ghee churn yard, Riverfront trade stall, and the Village Pipal Shrine.
   - **Tier 2 — Mid Mound:** 90-degree perpendicular grid-planned streets, covered drains, Pottery Kilns, Bead & Textile Workshop, Bronze Smithy, Cartwright Yard, Guild Hall, and Guild Shrine.
   - **Tier 3 — Higher Mound (Citadel):** Monumental Citadel Ramp & Gatehouse, corner watchtower bastions, pillared **Great Bath**, ventilated **Great Granary**, **Grand Citadel Temple** (*Pashupati* & *Mother Goddess Prithvi*), **Grand Bazaar**, and Estate District.
3. **Complete Economy, Story & Live World:**
   - 21 working NPCs with daily schedules, branching dialogues, and 4-expression portraits; 5-chapter storyline culminating in purchasing the Grand Courtyard House and marrying Ira; seasonal **Fertile Silt** flood bonus; procedural Web Audio Indus flute/drum soundscape.

## Controls

### Desktop / PC
- **Walk:** `W A S D` or `Arrow Keys` (`Shift` to sprint)
- **Look Around:** Click **`🎯 FPS`** (or press `F`) for mouse-look, or click & drag
- **Interact:** `E`, `Space`, or Left-Click
- **World Toggles:** `O` (Open/Close House Doors) · `T` (Morning / Golden / Dusk Sun) · `V` (`1st` / `3rd` Person View)
- **Menus:** `M` (Map) · `B` / `I` (Bag) · `J` (Journal) · `Esc` (Menu)

### Local PC Launch
```bat
Play_Sindhu_PC.bat
```
Or serve `game/` with Python:
```bash
python launch_pc.py
```

## Verification
```bash
node tests/game_logic_test.mjs
python sync_to_android.py --verify
```
