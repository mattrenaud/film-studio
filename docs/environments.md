# Rendering across environments

A production owns the story, cast and delivery requirements. Each worker advertises what it can render. A profile describes settings to try on a compatible worker. There is no preferred machine, operating system or location.

**Implementation status.** The current CLI renders symbolic stills in Blender and assembles a narrated timing preview. The [profile registry](../profiles/render.json) is a design contract for the proposed scheduler. The CLI does not read it yet. The existing CI image targets Linux AMD64. Automatic detection, ARM64 image testing, remote dispatch and digital actors are planned.

## Profiles side by side

| Setting | Apple M2 MacBook Air | NVIDIA workstation | Linux CPU worker |
|---|---|---|---|
| Profile ID | `apple_m2_air` | `nvidia_workstation` | `linux_cpu` |
| Target platform | macOS ARM64 | Windows AMD64 | Linux AMD64 |
| Blender execution | Native | Native | Native or container |
| Preview engine | EEVEE | EEVEE | Cycles, 6 samples |
| Preview size | 1280 × 720 | 1920 × 1080 | 960 × 540 |
| Final engine | Cycles | Cycles | Cycles |
| Cycles device | Metal | OptiX | CPU |
| Suggested final size | 1920 × 1080 | 3840 × 2160 | 1920 × 1080 |
| Final sample limit | 128 | 512 | 128 |
| Adaptive sampling / denoise | On / on | On / on | On / on |
| Preview and final frame rate | 24 fps | 24 fps | 24 fps |
| Initial simultaneous jobs | 1 | 1 | 1 |
| Main constraint | Shared memory and sustained heat | GPU memory and driver support | RAM and wall time |
| First optimization | Bake physics and instance geometry | Fit textures and geometry into VRAM | Render independent frame ranges |

These values are proposed starting points. They are neither benchmarks nor maximum resolutions. An approved 4K delivery remains 4K across workers. If an M2 can complete it within budget, it can take that job. If it cannot, report the limitation. Treat a 1080p master as a separate editorial decision.

## One production, many workers

```mermaid
flowchart TD
    A[OpenCode and hosted model] --> B[Versioned shot plan]
    B --> C[Validate performance and output]
    D[Worker capability reports] --> E[Match jobs to workers]
    C --> E
    E --> F[Local Blender]
    E --> G[Remote Blender]
    E --> H[Unreal adapter]
    E --> I[Blocked with reasons]
    F --> J[Review frames and audio]
    G --> J
    H --> J
```

OpenCode may run on a laptop, a desktop or a server. Preserve the same production path and shot IDs across all of them. Treat worker identity, local or remote access, and hardware profile as independent fields. Two workers can share a profile. The same workstation can advertise multiple validated backends.

For instance, an editor can plan a Tudor interview on a Mac, test a head turn locally, queue a final sequence on a Linux NVIDIA node and assemble the edit on a CPU worker. A Windows or Linux editor can submit the same shot. Hosted reasoning never implies permission to upload production assets to a remote renderer.

## Features and limits

| Requirement | What stays fixed | What may vary |
|---|---|---|
| Research and scripting | Sources, chronology, dialogue, shot IDs | OpenCode host and supported hosted provider |
| Digital actors | Identity, voice, face and body performance, timing | Validated rig adapter and render time |
| Historical scene | Wardrobe, props, lighting intent, camera blocking and physical contact | Instancing, cache placement and approved proxy detail |
| Preview | Requested action, duration, frame rate and sync | Resolution, samples and preview lighting fidelity |
| Master | Approved resolution, frame rate, color pipeline, sound and required effects | Compatible device, queue time and frame allocation |

Blender Metal, CUDA, OptiX and CPU have different capabilities. CUDA-only dependencies need a compatible NVIDIA environment. A Linux ARM64 container on a Mac does not expose native Blender Metal rendering. Check Unreal and MetaHuman features against the specific engine, OS, plugin versions and license. MPFB and MetaHuman rigs require explicit retargeting and visual approval. Switching engines can change appearance. Even equivalent Blender devices can produce small numerical differences.

## Proposed scheduling rules

1. **Freeze the shot.** Store a manifest with stable asset hashes, rig revision, animation curves, physics caches, voice track, frame range, color configuration and delivery spec. Keep machine paths and credentials outside it.
2. **Probe each worker.** Record OS, architecture, available memory, device, renderer version, plugins, disk, available assets and license constraints. Enumerate devices in the renderer and run a representative test frame. Do not infer GPU support from a model name.
3. **Select per job.** Apply production requirements first, then the requested preview or final preset. Filter incompatible or unauthorized workers. Rank the remainder by measured render time, queue, transfer and cost. Record the selected profile, worker and resolved settings. If no worker qualifies, return a blocked job with reasons.
4. **Preserve the performance.** Try instancing, baked simulation, lower concurrency or partitioning. Frame splitting helps throughput but cannot fix a single frame that exceeds memory. Use reviewed proxies for previews. Never replace a requested animated actor with a photograph, remove gestures, drop lip sync, change the approved delivery resolution or start paid rendering silently.
5. **Resume and verify.** Distribute independent frames only after baking motion-dependent effects. Keep a shot on one validated engine and color pipeline. Cache by manifest and resolved render settings. Retry missing frames, inspect seams and verify audio, frame count and duration before assembly.

## Adding a worker class

Add a sibling key to the registry for each tested combination, such as Linux ARM64 CPU, Linux AMD64 OptiX or a different Apple Silicon device. Give it the same fields and both quality tiers. Register individual workers separately. Add new engine adapters only when they can declare their capabilities and reject unsupported requests. Keep hostnames, credentials, budgets and provider endpoints out of the public registry.

Acceptance tests for the future scheduler should cover an absent GPU, an unsupported facial rig, insufficient memory, a disconnected remote worker and a mixed fleet with a 4K master. Reordering profiles must never change the creative output. A required performance with no suitable worker must remain blocked.
