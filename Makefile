# Die Hard: Nakatomi Plaza, built from source.
#
#   make retail   install the retail game from your disc image and the 1.04
#                 patch (once), and check it
#   make help     everything else
#
# Needs only docker on the host, the submodules (`git submodule update
# --init`): ext/toolchains/, the compilers (ext/toolchains/README.md);
# ext/tools/, the reconstruction tools -- and your own image of the disc
# and the 1.04 patch, in isos/ (or DIEHARDSRC_ISOS=<dir>), from which `make
# retail` installs the retail game (build/discs.py). Every step runs in a
# throwaway container of the image docker/Dockerfile describes, with this
# checkout mounted at /repo, as you.

IMAGE     ?= diehardsrc-build
CONTAINER ?= diehardsrc-build

# Your disc image and the patch, if they are not in isos/:
# DIEHARDSRC_ISOS=<directory> (mounted read-only). DIEHARDSRC_IMAGE_CHECK=0
# accepts an image that is not in isos/SHA256SUMS (every installed file is
# still checked).
DIEHARDSRC_ISOS ?=
ISO_MOUNT := $(if $(DIEHARDSRC_ISOS),-v $(abspath $(DIEHARDSRC_ISOS)):/isos:ro -e DIEHARDSRC_ISOS=/isos)

DOCKER_RUN = docker run --rm --init --name $(CONTAINER) \
	-u $(shell id -u):$(shell id -g) -e HOME=/tmp/home \
	$(if $(DIEHARDSRC_IMAGE_CHECK),-e DIEHARDSRC_IMAGE_CHECK=$(DIEHARDSRC_IMAGE_CHECK)) \
	$(if $(DIEHARDSRC_SKIP_RETAIL_CHECK),-e DIEHARDSRC_SKIP_RETAIL_CHECK=$(DIEHARDSRC_SKIP_RETAIL_CHECK)) \
	-v $(CURDIR):/repo -w /repo $(ISO_MOUNT) $(IMAGE)

.PHONY: all image retail retail-list reference progress progress-update progress-ci \
	check-tools shell clean distclean help

all: retail

help:
	@echo "make retail     install the retail game, Die Hard: Nakatomi Plaza with the 1.04 patch,"
	@echo "                from your disc image and the patch in isos/ into"
	@echo "                out/retail/diehard-usa-1.04/ (once; it is the game directory),"
	@echo "                and check it against build/retail-files.txt"
	@echo "make retail-list  write build/retail-files.txt again from the disc image and the patch"
	@echo "                (build/discs.py scan; only when what the install takes changes)"
	@echo "make reference  copy the retail binaries (with the game DLLs out of the .rez"
	@echo "                archives) and their function tables into out/reference/"
	@echo "make progress   score the build against the retail binaries; fails if a"
	@echo "                function recorded in progress/identical.txt stops matching"
	@echo "make progress-update  record the score in progress/ (the table in progress/README.md)"
	@echo "make progress-ci  the check without the retail game: the build against"
	@echo "                progress/hashes/ (finds no new matches)"
	@echo "make shell      a shell in the build container"
	@echo "make image      (re)build the docker image $(IMAGE)"
	@echo "make clean      remove out/ (and with it the installed retail game)"
	@echo "make distclean  clean, and remove the docker image too"
	@echo
	@echo "Variables: DIEHARDSRC_ISOS=<dir> (your disc image and patch, if not in isos/)"
	@echo "           DIEHARDSRC_IMAGE_CHECK=0 (accept images not in isos/SHA256SUMS)"
	@echo "           IMAGE_BUILD=0 (use the docker image as it is, as CI does)"

# IMAGE_BUILD=0: use $(IMAGE) as it is.
IMAGE_BUILD ?= 1
image:
ifeq ($(IMAGE_BUILD),0)
	@docker image inspect $(IMAGE) >/dev/null 2>&1 || \
	  { echo "error: IMAGE_BUILD=0, but there is no docker image $(IMAGE)" >&2; exit 1; }
else
	@docker build -q -t $(IMAGE) docker/ >/dev/null || \
	  { echo "error: could not build the docker image (docker/Dockerfile)" >&2; exit 1; }
endif
	@echo "== docker image $(IMAGE) ready"

# The retail game the build takes its data from (build/retail.sh): installed
# from your disc image and the patch (isos/, or DIEHARDSRC_ISOS) by
# build/discs.py the first time, checked against build/retail-files.txt
# every time.
retail: image
	@$(DOCKER_RUN) bash -c 'source build/retail.sh && retail_install && retail_verify'

retail-list: image
	$(DOCKER_RUN) python3 build/discs.py scan

reference: check-tools retail
	$(DOCKER_RUN) bash build/reference.sh

# The scoreboard (build/progress.sh, progress/README.md). COMPLETE=1,
# COVERED=1: the stricter checks; ACCEPT_LOSSES=1: record a run that lost
# functions.
# What ext/tools/evidence.py cannot ask git for in the container (the build
# image has no git): the revision, the count of modified files and the
# submodules' revisions, from the host.
EVIDENCE_ENV = EVIDENCE_REVISION=$(shell git rev-parse HEAD 2>/dev/null) \
	EVIDENCE_MODIFIED=$(shell git status --porcelain --untracked-files=no 2>/dev/null | wc -l) \
	EVIDENCE_SUBMODULES="$(shell git submodule status 2>/dev/null | sed 's/^ *//' | tr '\n' ';')"

progress: check-tools retail
	$(DOCKER_RUN) env COMPLETE=$(COMPLETE) COVERED=$(COVERED) $(EVIDENCE_ENV) bash build/progress.sh check

progress-update: check-tools retail
	$(DOCKER_RUN) env ACCEPT_LOSSES=$(ACCEPT_LOSSES) $(EVIDENCE_ENV) bash build/progress.sh update

progress-ci: check-tools image
	$(DOCKER_RUN) bash build/progress.sh ci

check-tools:
	@[ -f ext/tools/progress.py ] || { echo "error: ext/tools/ is empty -- run git submodule update --init" >&2; exit 1; }

shell: image
	docker run --rm -it --init -u $(shell id -u):$(shell id -g) -e HOME=/tmp/home \
	  -v $(CURDIR):/repo -w /repo $(ISO_MOUNT) $(IMAGE) bash

clean:
	rm -rf out/

distclean: clean
	-docker rmi $(IMAGE)
