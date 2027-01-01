# Studio design

## What runs today

A producer and three specialist OpenCode agents share a hosted model and a read-only MCP tool. The CLI validates an episode, resolves three symbolic sets, invokes headless Blender Cycles and times each still to a locally synthesized voice. FFmpeg assembles the cut. FFprobe checks stream lengths and FFmpeg decodes the result. Editing the JSON and rerunning produces a new draft. No text-to-video model, local LLM or performance recording is involved.

## Rendering environments

Read the [side-by-side profiles and worker selection rules](environments.md) before implementing an adapter. Keep production specifications independent of hardware. Resolve a profile per job, with no global default. Separate the digital human rig from the renderer and validate both before queuing a shot.

## Target architecture

The following diagram includes planned components. Only the path described above is implemented.

```mermaid
flowchart TD
    P[Producer] --> O[OpenCode]
    O <--> H[Hosted reasoning and vision]
    O --> M[Local MCP tools]
    M --> E[Episode and evidence files]
    E --> C[Scene compiler]
    C --> A[Asset registry]
    C --> V[Voice and phoneme alignment]
    A --> J[Local job queue]
    V --> J
    J --> B[Blender worker]
    J --> U[Unreal host worker]
    B --> T[Timeline and mix]
    U --> T
    T --> Q[Technical and editorial review]
    Q -->|Revision notes| O
    Q -->|Approved| F[Delivery master]
```

OpenCode owns creative decisions. Python validates requests and limits them to typed operations. Renderers own transforms, physics, shading and image generation. Keep provider credentials in the interactive process. Workers should accept artifact identifiers and validated specifications, never arbitrary agent-supplied code.

## Departments and handoffs

| Current agent | Future specializations | Durable output |
|---|---|---|
| Producer | Executive producer, screenwriter, story editor, dialogue writer | Commission, dated script, scene order and budget |
| Researcher | Historical researcher, fact checker, continuity supervisor | Claim ledger, bibliography, competing interpretations and chronology |
| Director | Casting, costume, sets, lighting, camera, performance and animation | Asset manifest, shot list, performance curves and camera plan |
| Editor | Sound, picture, color and visual quality review | Timeline, defect list, mix stems and approval record |

Keep tasks narrow. An agent can ask for stronger evidence or a different shot. It cannot upgrade a disputed reading to documented fact by repetition. Link each quotation to an edition and locator. Track documented, inferred, disputed and dramatized material separately. Use original fictional presenters and disclose their synthesis. Label reconstructed scenes. Review asset, voice, model and recording rights individually before distribution.

## Data model

Create one directory under productions per subject, with a brief and SxxExx directories. Each episode file holds id, title, fps, claims and an ordered shots array. At 24 fps each shot needs a unique sNNN id, supported set, caption of 1–45 characters, line of 1–500 characters and claim key. Claims currently contain a lead and pending or reviewed status. A reviewed flag alone cannot authorize release. To introduce another period, add its own evidence, chronology and episode files. Add reusable set builders to studio/plate.py and the compiler allowlist with tests.

Extend the shot contract in stages. Resolve asset IDs to immutable versions before rendering. Record the renderer, lens, focus, lighting, seed, color transform and frame range alongside each result. The following proposed scene goes beyond the current CLI.

```yaml
id: s040
set: study.window.01
actor: presenter.01
wardrobe: academic.navy.01
camera: {sensor_mm: 36, lens_mm: 85, aperture: 2.8, movement: slow_push}
lighting: {key: soft_window, fill: low, practical: warm}
performance:
  posture: seated
  gaze: interviewer_left
  beats:
    - {seconds: 0.0, intention: reflective}
    - {seconds: 3.2, gesture: glance_down}
    - {seconds: 4.1, gesture: return_gaze}
```

## Digital performance

1. Give each fictional presenter a fixed rig, skin, hair, voice, pronunciation dictionary, wardrobe and habitual movement profile. Track age and costume revisions by story date.
2. Generate speech before setting shot lengths. For final speech evaluate Kokoro or Piper and align words and phonemes with Montreal Forced Aligner. Test proper names manually. Rhubarb can supply rough visemes.
3. Translate emotional beats to bounded curves. Layer posture, gaze, asymmetric blinks, breathing and restrained gestures over speech. Resolve hands, props, foot contacts and seated weight with inverse kinematics. Use procedural or authored skeletal motion for a fully synthetic workflow.
4. In Unreal use Sequencer, Control Rig, IK Rig, MetaHuman audio-driven animation where supported, Chaos Cloth, Cine Camera and Movie Render Queue. Keep editor automation separate from runtime rig evaluation. In Blender use MPFB, Rigify, facial shape keys, Geometry Nodes, cloth and Cycles. Test one rig before promising parity.
5. Preview a 30-second interview at eye level with an off-camera gaze, 85 mm equivalent lens and soft key. For dramatic inserts try 35–50 mm, practical light, 24 fps and a 180-degree shutter. Check lip closures, eye focus, intersections, hand contact, foot sliding and costume continuity at full speed.

## Jobs, review and editorial

Start with the CLI. Add a SQLite job ledger when individual shots become expensive. Use a hash of the normalized shot, assets, audio, dependencies and renderer settings as the cache key. Write outputs atomically. Lease jobs with expiry and resume only missing frames. Limit automatic revisions to two per shot before human review. Move to PostgreSQL and a worker queue for multiple hosts. Evaluate Flamenco for Blender or OpenCue for a mixed farm.

Add MCP operations incrementally for asset lookup, casting, speech, camera, lighting, performance, submit, status, cancel, inspect and timeline export. Keep project paths scoped. Use a local worker pulling manifests from a shared directory for Unreal. Do not expose an unauthenticated editor console on the network.

Use OpenTimelineIO for editorial decisions, OpenColorIO for consistent display transforms, OpenImageIO for frame inspection and FFmpeg for assembly. Retain scene-linear masters and 48 kHz stems. Review in Kdenlive or Resolve, mix in Ardour or Audacity. Check missing frames, clipping, captions and loudness against the distributor specification. Use hosted vision only on cleared samples. Inspect playback for timing and historian review for evidence.

A possible 45-minute edit allocates 13.5 minutes to interviews, 11.25 to dramatizations, 6.75 each to locations and documents, 4.5 to maps and 2.25 to titles and transitions. Benchmark before committing. At 24 fps a full 45 minutes is 64,800 frames. At 10 seconds per frame that is 180 GPU hours before retries.

## Delivery milestones

1. Current opening and offline draft checks.
2. Verify the first three claims. Build the study and a reusable synthetic presenter. Review a 30-second performance.
3. Add scene contracts, host worker and per-shot cache. Finish the three-minute Tudor pilot.
4. Add full-body motion, a second presenter, continuity tests, multitrack editing and release review.
5. Validate reuse on a second subject before scaling to full episodes.
