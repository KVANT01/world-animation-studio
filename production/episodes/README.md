# S01E01 — Искра в руинах / The Spark in the Ruins

**Package version:** 0.1  
**Format:** 3D CGI, Blender EEVEE  
**Audience:** 7–11  
**Pilot prototype duration:** 6 minutes  
**Scene plan:** 36 scenes × 10 seconds  
**Languages:** Russian and English  
**Status:** development package; character designs are proposed and not yet visually approved.

## Purpose

This is a short technical pilot to validate master character assets, rigging, facial acting, animation retargeting, environment assembly, bilingual dialogue, sound and EEVEE rendering. It does not replace the longer-form series target. Do not describe this 6-minute prototype as a completed 30-minute episode.

## Logline

When the crystals of an ancient forest begin to fade, young explorer AYA and her companion REEF follow a trail of light to a forgotten altar. The altar reveals a map of endangered worlds and marks the pair as their new guardians.

## Story beats

1. Discovery: the heroes notice the forest's crystals fading.
2. Invitation: a magical sign leads them through an ancient arch.
3. Trial: the altar awakens and tests their courage.
4. Revelation: a holographic map reveals many worlds and one in danger.
5. Commitment: the heroes choose to protect the worlds together.
6. Hook: a portal opens toward the next adventure.

## Character canon

See [Character Bible](../characters/character_bible.md). AYA is a young human explorer with a turquoise cloak and amber crystal pendant. REEF is a small fully bipedal teal fantasy companion with an orange scarf and expressive ears. These are proposed designs pending approval. Master meshes must remain identical across shots.

## Environment

See [Crystal Forest Environment Brief](../environments/crystal_forest.md). Use modular crystal trees, glowing plants, ruins, archway, altar, controlled fog and twilight lighting. All assets require recorded license provenance.

## Animation library

See [Mixamo Animation List](../animations/mixamo_library.md). Mixamo body animation is not a substitute for facial rigging or lip-sync. Build facial controls and visemes separately.

## Scene breakdown

The machine-readable 36-scene bilingual plan is in [episode_001.json](episode_001.json). Every scene is 10 seconds. Scene durations include action, pauses, reactions, atmosphere and dialogue; do not rush dialogue to fit a fixed clip. Adjust shot timing during animatic review while preserving the 360-second target.

## Production pipeline

1. Approve visual turnarounds and lock AYA/REEF designs.
2. Generate candidate 3D meshes from the prompts in the character bible.
3. Clean topology, UVs, materials, scale and naming in Blender.
4. Rig body with Mixamo where compatible; add facial controls, eye aim, blinks, brows, jaw, visemes and REEF ear controls in Blender.
5. Build the Crystal Forest from licensed modular assets and authored materials.
6. Create a low-cost animatic with temporary audio and camera blocking.
7. Test a 20–30 second hero scene with both characters: walk, talk, facial acting, reaching and crystal interaction.
8. Approve visual quality before producing the remaining scenes.
9. Record Russian and English voice tracks; align dialogue timing and facial visemes.
10. Assemble scenes, music and SFX; render EEVEE; inspect the full MP4 manually.

## Technical defaults

- Blender EEVEE; pin the exact Blender version in the production environment.
- 1920×1080, 30 fps for this pilot prototype.
- Use shot-specific camera framing and deliberate cuts; avoid static-image pans as a substitute for character animation.
- Keep character source .blend files, clean FBX exports, animation clips and material libraries versioned.
- Keep large binary assets and generated media out of ordinary Git history unless storage/licensing is approved. Use documented asset storage or Git LFS only after checking limits.
- Do not commit paid-service credentials, private tokens, user data or unlicensed assets.
- No GitHub Actions workflow is required for this package.

## Quality gate

Reject the pilot if any of the following is true:
- character appearance drifts between scenes;
- the result is a slideshow or static images with camera movement;
- body animation is missing, broken or visibly deformed;
- facial performance does not support dialogue;
- environment is only primitive placeholder geometry;
- audio clips, language tracks or transitions are missing;
- third-party assets have unclear or incompatible licenses.

A successful MP4 export proves only that rendering completed. It does not prove animation quality. Human review of the complete episode is mandatory.

## Deliverables expected from the first technical test

- AYA_MASTER.blend and REEF_MASTER.blend (approved only after review)
- clean FBX body meshes and tested animation clips
- one Crystal Forest environment scene
- a 20–30 second rendered test with real character animation, facial acting, bilingual dialogue timing and sound
- a technical render report and human visual-review notes
