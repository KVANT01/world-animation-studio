# Mixamo Animation Acquisition List — AYA and REEF

Status: requested motion shortlist; verify exact searchable clip names in the current Mixamo library before acquisition. Mixamo catalog labels can vary.

## 15 base motions

| # | Search label | Use |
|---:|---|---|
| 1 | Walking | Main forest walk |
| 2 | Walking With Arms | Expressive walk |
| 3 | Idle | Neutral breathing/standing |
| 4 | Talking | Dialogue base |
| 5 | Talking Gesture | Dialogue with hand gestures |
| 6 | Looking Around | Discovering the forest |
| 7 | Standing Greeting | Greeting |
| 8 | Standing 1H Gesture | One-hand emphasis |
| 9 | Surprised | Reaction to glowing crystal |
| 10 | Scared | Brief fear reaction |
| 11 | Pointing | Indicating symbol/path |
| 12 | Reaching | Touching the altar |
| 13 | Agreeing | Agreement |
| 14 | Running | Urgent movement |
| 15 | Jumping | Portal / excitement beat |

## Export conventions

- First character download: FBX Binary, With Skin.
- Additional clips for the same rig: FBX Binary, Without Skin, if the rig mapping is compatible.
- Use a consistent frame rate and naming convention, e.g. AYA_Walking.fbx, AYA_Surprised.fbx, REEF_Walking.fbx.
- Keep original downloaded files unchanged in an acquisition folder; retarget/clean copies in a separate processed folder.
- Verify root motion and in-place behavior. If Blender controls character translation, prefer in-place clips or remove root translation consistently.
- Verify scale, frame range, foot contact, looping and retargeting on each character.
- Do not assume one character's downloaded clip will retarget perfectly to the other.
- Mixamo is primarily a humanoid body-animation solution. REEF is intentionally bipedal, but ears, face and any tail need separate Blender controls.
- Add a facial rig and manually authored or audio-aligned visemes for dialogue. Mixamo does not provide production-quality facial performance or phoneme-accurate lip sync.

## Acceptance

For each character, test Idle, Walking, Talking Gesture, Surprised and Reaching before downloading/retargeting the full library. Reject clips that cause shoulder, wrist, finger, hip, knee or foot deformation. Keep a clip manifest with source name, character, export settings, file checksum and Blender test result.
