# Publication uses Canon's public identity independently of local preview defaults.
DOCS_PUBLICATION_SITE_URL ?= $(if $(filter environment command line,$(origin DOCS_BUILD_SITE_URL)),$(DOCS_BUILD_SITE_URL),https://bijux.io/bijux-canon/)
DOCS_PUBLICATION_SITE_DIR ?= $(if $(filter environment command line,$(origin DOCS_SITE_DIR)),$(DOCS_SITE_DIR),artifacts/root/docs/build-site)

DOCS_PUBLICATION_PYTHON ?= $(abspath artifacts/docs/publication/python/bin/python)

.PHONY: gh-docs-install gh-docs-build gh-docs-verify

# Keep the frozen documentation lock independent of Canon application constraints.
# Upstream installer isolation is tracked in bijux/bijux-std#436.
gh-docs-install: ## Install the frozen documentation publication renderer
	@UV_NO_CONFIG=1 python3 .bijux/shared/bijux-docs/tooling/security/install_publication_renderer.py --recipe history-legacy --python python3

gh-docs-build: ## Build and qualify the exact Canon production documentation artifact
	@PYTHONDONTWRITEBYTECODE=1 $(CANON_DEV_PYTHON_ENV) "$(DOCS_PUBLICATION_PYTHON)" -m bijux_canon_dev.docs.publication build --site-url "$(DOCS_PUBLICATION_SITE_URL)" --site-dir "$(DOCS_PUBLICATION_SITE_DIR)"

gh-docs-verify: ## Recheck qualified publication bytes without rebuilding
	@PYTHONDONTWRITEBYTECODE=1 $(CANON_DEV_PYTHON_ENV) "$(DOCS_PUBLICATION_PYTHON)" -m bijux_canon_dev.docs.publication verify --site-url "$(DOCS_PUBLICATION_SITE_URL)" --site-dir "$(DOCS_PUBLICATION_SITE_DIR)"

.PHONY: gh-docs-qualify
gh-docs-qualify: ## Qualify the clean-checkout artifact and lock preservation without deployment
	@PYTHONDONTWRITEBYTECODE=1 $(CANON_DEV_PYTHON_ENV) "$(DOCS_PUBLICATION_PYTHON)" -m bijux_canon_dev.docs.qualification
