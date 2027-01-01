ENGINE ?= docker
IMAGE ?= film-studio:dev
EPISODE ?= productions/tudor-dynasty/S01E01/episode.json
.PHONY: image voice test preview plan
image:
	$(ENGINE) build -f Containerfile --target studio -t $(IMAGE) .
voice:
	$(ENGINE) build -f Containerfile --target voice -t film-studio:voice .
test:
	$(ENGINE) run --rm --network none $(IMAGE) python -m unittest discover -s tests -v
plan:
	$(ENGINE) run --rm --network none $(IMAGE) python -m studio plan $(EPISODE)
preview:
	mkdir -p build
	$(ENGINE) run --rm --network none --user "$$(id -u):$$(id -g)" -e HOME=/tmp -v "$(CURDIR)/build:/out" $(IMAGE) python -m studio preview $(EPISODE) --out /out
