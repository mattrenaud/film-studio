# Operations

## Image and workstation

The default Linux image contains OpenCode, Python, MCP, Git LFS, SQLite, NumPy, SciPy, OpenCV, OpenTimelineIO, SoundFile, Blender, FFmpeg, FFprobe and fonts. The draft uses the FFmpeg Flite filter and its slt voice. It is a timing guide. On a native installation check for flite, drawtext, libx264 and Blender Cycles. Use Python 3.12 or newer and install requirements.txt in an isolated environment for MCP. The CLI preview itself uses the Python standard library.

Use `make voice` to try the optional Kokoro dependency target. It is experimental and separate from the draft renderer. Acquire weights and voice files under their own terms before offline use. The build does not include these files. Optional still-image development can use [ComfyUI](https://github.com/Comfy-Org/ComfyUI) with FLUX.1 schnell or SDXL in a separate GPU environment. Keep this optional for concept art and texture work.

On Windows 11 use Docker Desktop in Linux mode. Install [Unreal Engine](https://www.unrealengine.com/), [MetaHuman](https://www.metahuman.com/) and matching plugins on the workstation through Epic under your account. Enable Sequencer, Python Editor Script Plugin, Control Rig and Movie Render Queue as needed. These licensed editor tools and assets are outside the distributable image. The Unreal bridge remains to be built. For an open-source route install [Blender](https://www.blender.org/), MPFB and Rigify locally. Krita, Material Maker, MeshLab and Natron are optional desktop tools.

Start with a CPU for the preview. For human rendering target 64 GB RAM, a 24 GB NVIDIA GPU and 4 TB local NVMe, then resize using benchmarks. Archive large assets on a NAS. Track manifests in Git and use Git LFS or DVC for redistributable binaries. Keep private scans, generated caches, credentials and restricted marketplace assets outside the public checkout.

## Build and distribution

Run the Studio image workflow manually from the default branch for a downloadable archive. Extract the Actions zip, then run:

```sh
docker load -i film-studio.tar.gz
docker run --rm --network none film-studio:dev
```

CI uses read-only repository permissions and uploads artifacts. On a public repository treat previews and image contents as public. No registry push is configured. Do not add confidential production files to the image context. Review licenses and source distribution obligations before redistributing a bundled image. The base image and dependency ranges can change. Pin a tested digest and dependency lock before release. Override the OpenCode version with the OPENCODE_VERSION build argument.

For access and setup see [OpenCode agents](https://opencode.ai/docs/agents/), [providers](https://opencode.ai/docs/providers/) and [MCP](https://opencode.ai/docs/mcp-servers/). The local server offers episode_plan only. If it fails, run python -m unittest discover -s tests -v from the checkout with the same Python environment. If a bind mount is read-only to UID 1000, use a host checkout with appropriate ownership or work in the native virtual environment.

## Asset acquisition

Start with Poly Haven and ambientCG for materials and lighting. Search Smithsonian Open Access, The Met and Wikimedia Commons for objects and documents. For each asset record source URL, creator, license version, attribution, acquisition date, permitted uses and file hash. Review BlenderKit and Sketchfab items individually. No third-party historical assets are bundled.
