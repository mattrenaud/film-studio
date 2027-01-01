# Operations

## Choose an execution environment

See [rendering profiles](environments.md) for the proposed settings and limits. Use the following checks on each candidate host before assigning work.

| Environment | Checks |
|---|---|
| Apple Silicon macOS | Install native ARM64 Blender. Check available unified memory and test Metal in Blender Preferences → System → Cycles Render Devices. Select GPU Compute in the scene for a manual Cycles test. Keep Docker services separate. |
| Windows or Linux NVIDIA | Check driver visibility with `nvidia-smi`, then test the actual Blender OptiX or CUDA device. Validate the same plugins, fonts and color settings on every worker. |
| Linux CPU or container | Verify Blender background rendering, FFmpeg filters, fonts, writable output and available RAM. Use the CPU smoke test before adding GPU dependencies. |

For a native preview, make sure `blender`, `ffmpeg` and `ffprobe` are on PATH. On macOS with the standard Blender installation, run `export PATH="/Applications/Blender.app/Contents/MacOS:$PATH"` in the current shell. Check for the filters and encoder listed below. Run these commands from the checkout.

```sh
python3 -m studio preview productions/tudor-dynasty/S01E01/episode.json
python3 -m studio.verify build/preview.mp4
```

The preview script resets Blender settings and does not select Metal or OptiX. Test GPU rendering separately. The existing AMD64 image may run through emulation on ARM64. Validate a native Linux ARM64 build and the full offline preview before claiming multi-architecture image support.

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
