# The game is built in app/. This file only passes every target on, so the usual commands work from here:
#   make -j4          the ROM (app/pokeemerald.gba)
#   make check -j4    the tests in tests/unit
#   make release -j4  the release ROM
MAKEFLAGS += --no-print-directory
.DEFAULT_GOAL := all
.PHONY: all FORCE
all: FORCE
	@$(MAKE) -C app $(MAKECMDGOALS)
%: FORCE
	@$(MAKE) -C app $@
FORCE:
Makefile: ;
