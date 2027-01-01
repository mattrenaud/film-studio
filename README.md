# Film Studio

An OpenCode workspace for producing historical documentaries with hosted language models, synthetic voices and locally rendered 3D sets. **The Tudor Dynasty** is the first active production. Its opening asks how Henry Tudor turned victory at Bosworth into a claim his heirs could inherit.

[Studio design](docs/design.md) · [Tudor production brief](productions/tudor-dynasty/README.md) · [Opening sequence](productions/tudor-dynasty/S01E01/episode.json) · [Operations](docs/operations.md)

## Rendering environments

[Compare the M2 Air, NVIDIA workstation and Linux CPU profiles side by side](docs/environments.md) · [Profile registry](profiles/render.json)

The design supports independent authoring and rendering hosts. Profiles are proposed presets. The current CLI builds a timing preview with fixed settings, and CI exports a Linux AMD64 image.

## Render the first cut

Use Linux containers on Docker Desktop or Docker Engine. From the repository root run these commands in Bash, PowerShell or a terminal with Docker available.

```sh
docker build -f Containerfile --target studio -t film-studio:dev .
docker run --rm --network none film-studio:dev
docker run --rm --network none --name film-test film-studio:dev python -m unittest discover -s tests -v
docker create --name tudor-cut --network none film-studio:dev python -m studio preview productions/tudor-dynasty/S01E01/episode.json
docker start -a tudor-cut
docker cp tudor-cut:/studio/build/preview.mp4 ./tudor-opening.mp4
docker rm tudor-cut
```

On Linux with Make, use `make image test preview` for the same build and a bind-mounted `build/preview.mp4`. Set `ENGINE=podman` for Podman. The image build needs network access. Rendering the draft needs no credentials or GPU.

The opening is a timing study with three static Blender renders, captions and temporary Flite speech. The historical leads need review. Run the hosted agent separately to plan revisions. Photorealistic presenters, character motion and Unreal integration are next-stage development.

## Work in OpenCode

Launch from the checkout. Keep the credential volume private. Review the mounted files before giving a hosted provider access.

```sh
docker run --rm -it -v "${PWD}:/studio" -v studio-auth:/home/node/.local/share/opencode film-studio:dev opencode
```

Use `/connect` to authorize a supported hosted provider, then `/models` to choose a model. Provider billing and supported sign-in methods vary. Use `/episode tudor-dynasty S01E01` to inspect the opening with the producer. The local MCP tool reads the mounted plan. Confirm edits explicitly. Rebuild after edits for the baked-in preview commands above. Do not mount your Docker socket.

The GitHub Actions workflow builds and tests the image and attaches a preview to each run. Each main branch build or manual **Studio image** run also exports a compressed Linux amd64 image. See [operations](docs/operations.md) for import and host setup.
