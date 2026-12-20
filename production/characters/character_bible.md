# Guardians of the Worlds — Character Bible v0.1

Status: proposed production canon; requires visual approval before final model lock.
Project: WORLD ANIMATION STUDIO
Episode prototype: S01E01 — "The Spark in the Ruins"
Target audience: 7–11
Visual target: premium stylized 3D animated feature quality; not photorealistic and not primitive procedural artwork.

## Global continuity rules

- AYA and REEF must use the same approved master meshes, materials, rigs and proportions in every shot.
- Do not regenerate or redesign a character per scene. Import the approved master .blend/FBX.
- Preserve silhouette, face, hair/fur, costume, palette, accessories and relative height.
- Character turnarounds must include front, side, back and 3/4 views, plus neutral front T-pose.
- T-pose requirements: symmetrical, arms horizontal, hands visible, fingers separated, feet apart, no props, neutral expression.
- Apply transforms, set consistent scale/origin, UV unwrap, use named materials, and save source project files.
- Keep body mesh suitable for Mixamo biped auto-rigging. Facial expression, eyes, ears and mouth require a separate facial rig in Blender.
- A generated model is only a candidate until inspected, cleaned, rigged and tested in Blender.

## AYA — master design

Role: curious, courageous young explorer; age 11.
Suggested height: 145 cm (canonical relative scale, not a real-world constraint).
Body: agile child proportions, approximately 4.5 heads tall; slim but healthy, natural child anatomy, clear elbows/knees and separated fingers.
Head/face: large expressive amber eyes; warm fair skin; soft youthful facial features; recognizable small nose and expressive brows.
Hair: dark chestnut, shoulder length; two distinctive loose strands framing the face; short tied-back section. Hair silhouette must remain recognizable from front and profile.
Costume: short turquoise hooded travel cloak; cream tunic; dark brown fitted trousers; practical brown leather boots; utility belt with small pouches.
Signature prop: small amber glowing crystal pendant on a leather cord. The pendant is a separate attachable object, not fused into the body mesh.
Personality read: curious, brave, decisive, occasionally impulsive; protects her friend.
Palette:
- cloak turquoise #27B8B0
- tunic cream #F2E6CB
- trousers/leather dark brown #49352D
- crystal amber #F2B84B
- hair dark chestnut (use a consistent authored material swatch)
Materials: stylized PBR; readable cloth weave at close range, restrained leather roughness, soft skin shader, crystal with controlled transmission/emission. Avoid excessive bloom that erases shape.

### AYA — English 3D generation prompt

Create a production-ready stylized 3D animated feature-film character named AYA, an 11-year-old fantasy world explorer girl. Full body, perfectly symmetrical neutral T-pose, arms extended horizontally, palms facing down, fingers slightly separated, feet shoulder-width apart, front view, clean neutral studio background. Child proportions, approximately 4.5 heads tall, slim agile body, large expressive amber eyes, warm fair skin, shoulder-length dark chestnut hair, two distinctive loose front strands and a short tied-back section. Outfit: short turquoise hooded travel cloak, cream tunic, dark brown fitted trousers, practical leather boots, utility belt with small pouches, small amber crystal pendant on a leather cord. Distinctive silhouette and recognizable facial features. Premium stylized 3D animation-film aesthetic, appealing shapes, detailed but clean geometry, polished PBR textures. Fully humanoid and suitable for Mixamo automatic biped rigging. Separate fingers, visible elbows and knees, no overlapping limbs, no props in hands. Single character, centered at origin, UV-unwrapped, no background, no text, no watermark. Include front, side, back and 3/4 turnaround views if the service supports multi-view generation.

Negative prompt: photorealistic adult, adult body proportions, extra fingers, missing fingers, extra limbs, fused arms, hidden hands, asymmetric pose, crossed legs, weapons, backpack covering shoulders, cropped feet, multiple characters, text, logo, watermark.

## REEF — master design

Role: AYA's companion; keeper of fragments of knowledge about ancient worlds.
Suggested height: 115 cm, approximately 80% of AYA's height.
Type: small fully bipedal humanoid fantasy creature; explicitly NOT a quadruped.
Body: compact childlike proportions, approximately 3.5 heads tall; two arms, two legs, clear shoulders/elbows/knees, five separated fingers per hand.
Head: large expressive teal-blue head; large golden eyes; small freckles on muzzle; short dark navy head tuft.
Ears: two tall expressive ears with warm orange inner surfaces; rig ears independently for emotion.
Surface: stylized short-fur appearance, achieved through sculpted forms/materials rather than expensive dense fur simulation in the first pilot.
Costume: bright orange scarf; dark navy sleeveless travel vest; small waist pouch; practical brown boots.
Signature details: subtle glowing cyan markings around both wrists.
Palette:
- body teal-blue #248DAB
- vest dark navy #21415B
- scarf orange #F28A43
- eyes/accents golden #F5C85B
Personality read: funny, observant, cautious, loyal; discovers courage under pressure.
Tail: optional only if designed as a short, clearly separated appendage that does not obscure legs or Mixamo joint placement. Do not let it cross or merge with the legs.

### REEF — English 3D generation prompt

Create a production-ready stylized 3D animated feature-film character named REEF, a small friendly bipedal fantasy creature and companion of a young girl explorer. Full body, symmetrical neutral T-pose, arms extended horizontally, palms down, fingers separated, feet apart, front view, clean neutral studio background. A fully bipedal humanoid fantasy creature, approximately 3.5 heads tall, about 80 percent of the girl's height. Large expressive head, compact torso, two arms, two legs, five clearly separated fingers on each hand. Smooth teal-blue stylized short-fur surface, large golden eyes, small freckles on the muzzle, two tall expressive ears with warm orange inner surfaces, short dark navy head tuft. Outfit: bright orange scarf, dark navy sleeveless travel vest, small waist pouch, practical brown boots. Subtle glowing cyan markings around both wrists. Appealing silhouette, charming facial expression, premium stylized family-animation-film quality, detailed clean geometry, PBR materials, readable facial features. Must remain fully bipedal and humanoid for Mixamo auto-rigging. No tail crossing the legs, no wings, no extra limbs, no props in hands. Single character, centered at origin, UV-unwrapped, front-facing neutral T-pose, no background, no text, no watermark. Include front, side, back and 3/4 turnaround views if supported.

Negative prompt: quadruped, four-legged animal, realistic fox, extra limbs, wings, extra fingers, fused fingers, hidden hands, crossed arms, asymmetrical pose, tail covering legs, clothing covering elbows, multiple characters, text, logo, watermark.

## Rigging and model acceptance

1. Generate candidate meshes; do not assume text-to-3D output is production-ready.
2. Inspect topology, scale, normals, UVs, material slots, hand/finger separation and face readability.
3. Apply transforms and establish consistent character origins and naming.
4. Test Mixamo auto-rig on a duplicate; preserve untouched source mesh.
5. Check shoulders, elbows, wrists, hips, knees, ankles and finger deformation in idle, walk and raised-arm poses.
6. Build Blender facial controls: eye aim, blink, brows, jaw, mouth shapes/visemes; add ear controls for REEF.
7. Save approved masters as AYA_MASTER.blend / REEF_MASTER.blend and export clean FBX versions.
8. Lock a version/hash for the pilot; changes require a documented revision and review.

Important: Mixamo supplies body motion, not complete facial acting or phoneme-accurate lip sync. The pilot needs separate facial animation and audio-driven/manual viseme timing.
