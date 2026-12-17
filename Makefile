# KVB-Aufzug-Monitor – lokale Befehle. Alles läuft über uv.
.PHONY: help setup geo collect report update watch test social health commit clean

# Editable-Installationen werden unter macOS teils als "hidden" markiert und dann ignoriert;
# mit src im Pfad läuft das Paket unabhängig davon.
export PYTHONPATH := src
UV := uv run --frozen
INTERVAL ?= 900

help: ## Diese Hilfe
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-9s %s\n", $$1, $$2}'

setup: ## Abhängigkeiten installieren
	uv sync --frozen

geo: ## Stadtteil-Grenzen neu vom Geoportal Köln laden
	$(UV) kvb-aufzug geo

collect: ## Einen Abruf machen und die Historie fortschreiben
	$(UV) kvb-aufzug collect

report: ## Statistiken, Grafiken und README neu erzeugen
	$(UV) kvb-aufzug report

update: collect report ## Abruf und Bericht

watch: ## Alle INTERVAL Sekunden (Standard 900) abrufen, bis Strg+C
	@while true; do $(UV) kvb-aufzug collect || true; sleep $(INTERVAL); done

social: ## Social-Preview-Bild (docs/social.png) erzeugen
	$(UV) kvb-aufzug social

health: ## Prüfen, ob beim letzten Abruf beide Feeds brauchbar waren
	$(UV) kvb-aufzug health

test: ## Tests
	$(UV) pytest -q

commit: ## Daten, Grafiken und README committen
	git add data README.md
	git diff --cached --quiet || git commit -m "data: update $$(TZ=Europe/Berlin date '+%Y-%m-%d %H:%M')"

clean: ## Python-Caches löschen
	rm -rf .pytest_cache **/__pycache__
