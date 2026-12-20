# The Crystal Forest — Environment Asset Brief v0.1

Status: production brief; asset acquisition and visual approval pending.
Target: stylized premium 3D animated feature environment for Blender EEVEE.

## Art direction

An ancient twilight forest where enormous translucent crystal trees grow among layered stone formations. Glowing plants trace a path to an old stone arch and a central altar. The forest reacts to the heroes: crystal lights dim, then awaken when AYA touches the altar. The space must feel magical, readable and inviting rather than frightening for ages 7–11.

Palette: deep blue, teal, cyan, violet twilight, with restrained warm amber accents.
Lighting: cool soft world illumination, warm/cyan crystal emission, controlled volumetric rays, gentle mist, readable silhouettes. Avoid overexposed bloom and noisy darkness.
Composition: layered foreground crystals, clear midground walking path, recognizable arch/altar in background. Preserve screen direction and geography across shots.

## Modular asset list

- Crystal trees: 5–12 m tall, several silhouette variants; translucent cyan/teal crystal branches.
- Crystal clusters: small, medium and hero-scale; separate meshes for placement and animation.
- Ground: modular path, soil/stone tiles, roots and low rock formations.
- Vegetation: glowing ferns, small blue flowers, sparse grass; child-friendly shapes.
- Rocks: layered cliffs, boulders and small floating fragments.
- Ancient ruins: archway, broken columns, floor fragments, carved symbols.
- Hero altar: central stone pedestal with a socket for the amber crystal interaction.
- Atmosphere: twilight sky/world, low fog cards or EEVEE-compatible volumetric setup, animated dust particles.
- Lighting rigs: forest base, dimming-crystal state, altar-awakening state.

## English prompt for environment generation

Create a high-quality stylized 3D fantasy animated-film environment called THE CRYSTAL FOREST. A mysterious ancient forest filled with enormous translucent turquoise and cyan crystal trees, glowing blue plants, layered stone formations, floating small rock fragments and ancient ruined stone arches covered with subtle magical runes. A winding natural path leads toward a mysterious ancient crystal altar in the center of the forest. Beautiful magical twilight, soft volumetric light rays, gentle blue mist, floating glowing dust particles, subtle bioluminescence, cinematic depth and layered composition. Color palette: deep blue, teal, cyan, violet twilight, subtle warm amber accents. Create modular reusable environment assets: crystal trees, small crystal clusters, large crystal formations, rocks, ruins, ground vegetation, ancient archway and altar. Premium stylized animated feature-film quality, detailed but readable shapes, PBR materials, optimized topology, reusable modular assets, consistent scale, suitable for Blender EEVEE rendering. No characters, no text, no logos, no watermark.

## Search phrases for free/usable assets

- stylized crystal tree 3D
- fantasy crystal forest environment
- stylized fantasy ancient ruins
- low-poly stylized crystal rocks
- glowing fantasy plants
- fantasy stone archway
- magical altar 3D

Search Sketchfab and other asset libraries, but check each asset's license individually. Prefer CC0 or CC-BY where attribution requirements can be met. Do not assume that a downloadable model is free for commercial use. Record source URL, author, license, download date and modifications in an asset manifest. Do not upload third-party assets to the public repository unless their license permits redistribution. Keep large binaries out of Git unless approved; use Git LFS or documented external asset storage only after checking quotas and licensing.

## Blender EEVEE notes

- Use real meshes and authored materials; no primitive placeholder geometry in final shots.
- Use emission selectively for crystal cores, not as a substitute for lighting.
- Test transparency/refraction behavior in the target Blender version; use stylized layered materials if full transmission is too expensive or unstable.
- Use volumetrics sparingly and profile render cost.
- Create separate lighting states for normal forest, fading forest and awakened altar.
- Provide a graybox/blockout only as a temporary layout stage, never as the final visual deliverable.
