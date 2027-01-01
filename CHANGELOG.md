# Changelog

This file records notable repository-level changes for `bijux-canon`.

It does not replace the release history for individual packages. Package
versions, package tags, and package-specific release notes stay with the owning
distribution.

The goal of this changelog is to explain repository changes that affect more
than one package or change the way contributors and maintainers work across the
whole workspace.

## Unreleased

### [#457](https://github.com/bijux/bijux-canon/pull/457) — UI source documentation publication

- Publish Canon documentation with the accepted UI v1 renderer and generated Pages caller.
- Qualify the production output without a write and preserve the Canon site URL.
- Scope the frozen renderer installation away from application-specific uv constraints; Std #436 tracks the shared follow-through.

### [#456](https://github.com/bijux/bijux-canon/pull/456) — dependency security baseline

- Limit Runtime's automatic environment exports to `.env` settings, avoiding
  unrelated version resolution during Make command startup.
- Preserve append-only trace guards while identifying unused variadic inputs.
- Adopt accepted GitHub Std `85c95e0f936d10bfec6962a1cc756dfcbcf99388`
  for both source pins, canonical governance, selected shared inventory, docs
  assets, checksums and the Python Make mirror; align OpenAPI tools to 2.45.0
  and Redocly to 2.99.0.

- Update Canon-owned documentation dependencies to Material 9.8.2 and pymdown
  13.1.2; retain the separately installed, source-admitted publication renderer
  without claiming its runtime parity.
- Select official hash-locked PyTorch CPU wheels for explicit Runtime
  `local-cpu` workspace installs on Linux AMD64/ARM64 and Python 3.11–3.14;
  retain other acquisition paths and optional GPU dependencies in the universal lock.
- Remove unused orjson requirements and refresh compatible Python and Node
  security dependencies and development tooling in one consolidated delivery.
- Qualify pypdf 7.4.2 against all 28 immutable PDF pages and preserve original
  independent review text, dates and complete previous extraction records while
  rebinding derived whitespace, hashes and offsets.
- Replace the unused Sphinx-only Agent documentation extra with the supported
  MkDocs tooling; retain separately installable Sphinx and patch docutils.
- Restore Index authorization and Reason verification CLI type resolution;
  preserve callback signatures while satisfying strict unused-argument checks.
- Remove unconfigured development imaging dependencies without removing the
  optional OCR profile or its disclosed Pillow advisory.
- Keep remaining compatibility and unpatched dependency advisories explicit;
  final current-head native validation remains required.

### Security

- Require patched `basic-ftp` releases and lock OpenAPI tooling to 6.2.6 to
  prevent crashes on crafted FTP directory listings (GHSA-5pm8-86m8-9m6r)
  ([#384](https://github.com/bijux/bijux-canon/pull/384)).

### Changed

- Consolidate Python, PDF extraction, documentation and OpenAPI tooling dependency
  proposals. Qualify PyPDF 7 against the original reviewed characters and retain
  PyMdown 12.3 on Python 3.11.0–3.11.4 while newer interpreters use PyMdown 13
  with aligned documentation contracts and compatible boolean CLI help snapshots
  ([#383](https://github.com/bijux/bijux-canon/pull/383)).

- Use a virtual workspace root and build the twelve canonical and compatibility
  distributions from their owning packages, without an artificial repository wheel
  ([#383](https://github.com/bijux/bijux-canon/pull/383)).
- Regenerate the installed-family check and managed governance from the owning
  standards source while preserving the independent documentation source pin
  ([#383](https://github.com/bijux/bijux-canon/pull/383)).

- Qualify compatible build, test and documentation dependencies, adopt accepted workflow actions, and patch OpenAPI tooling transitives ([#368](https://github.com/bijux/bijux-canon/pull/368)).

- Patch Python, PDF/image-reader and OpenAPI tooling dependencies. Keep patched
  transitive dependencies above their security floors in the workspace lock.
- Requalify PDF locators with PyPDF 6.21.4 while preserving the original source,
  reviewed text, page hashes and character spans.
- Consume accepted shared documentation security and governance projections.

- Preserve OpenAPI 3.1 contracts using the supported FastAPI application property.

- Adopt accepted reader preference recovery, inert native search, truthful clipboard feedback, patched publication dependencies and authenticated workflow actions ([#317](https://github.com/bijux/bijux-canon/pull/317)).

- Bound manual documentation publication to the canonical 60-minute hosted budget and verify common governance independently from the retained documentation source ([#316](https://github.com/bijux/bijux-canon/pull/316)).

- Keep repository new-tab warnings compact and accessible, and align catalogue input identities with independent publication admission ([#315](https://github.com/bijux/bijux-canon/pull/315)).
- Bind documentation render dates to committed source, permit repository-owned workflow badge images, and batch publication custody checks ([#314](https://github.com/bijux/bijux-canon/pull/314)).
- Adopt trusted manual publication admission and accepted shared documentation policy ([#311](https://github.com/bijux/bijux-canon/pull/311)).
## [0.4.0] - Unreleased

### Changed

- Bind production documentation commands to the exact Canon URL and qualified artifact, with source-bound verification and resumable immutable standard caches.
- Hardened the canonical runtime, agent, ingestion, retrieval, and reasoning
  boundaries with deterministic lifecycle, provenance, evaluation, and
  installed-distribution verification.
- Bound canonical and compatibility distributions to one exact release-family
  version and a dependency-ordered publication plan.
- Added reproducible wheel, clean installation, extras capability, supported
  Python, and release-candidate identity checks to the maintained product
  tooling.
- Published the candidate-derived 0.4.0 distribution matrix, install profiles,
  migration and deprecation guidance, verification record, publication order,
  rollback triggers, and post-release checks.

### Security

- Added parser and archive bounds, untrusted-content handling, secret
  redaction, resource budgets, and artifact/database tamper detection.
- Bound wheels and source distributions to SBOMs, build environment, source,
  locks, legal and corpus records, strict vulnerability reports, and the
  tracked-source secret scan.

## 0.3.9 - 2026-07-04

### Changed

- Refreshed the synchronized `bijux-std` governance surfaces that drive release
  workflows, docs deployment, managed checks, and shared repository policy
  manifests.
- Canonical package metadata, generated badge surfaces, and release-readiness
  docs now advertise the numbered handbook routes that actually own each public
  package.
- Public release metadata now aligns on `0.3.9` across canonical,
  compatibility, and maintainer packages, including runtime dependency floors
  and source-checkout fallback versions.

### Fixed

- Root and package README surfaces, the docs landing page, and compatibility
  overviews no longer point readers at the non-existent short package handbook
  routes.
- Root environment checks now preserve existing local environment directories
  instead of trying to replace non-symlink paths during setup.

## 0.3.8 - 2026-06-28

### Changed

- Finalized the `v0.3.8` release line across the root handbook and package
  README release-readiness surfaces so publish intent, dates, and changelog
  ownership are consistent.
- Tightened repository handbook, maintainer docs, and runtime package guidance
  so preserved continuity names now describe the `bijux-canon` and
  `agentic-flows` runtime aliases as real parity surfaces rather than vague
  migration-only names.
- Clarified repository-level compatibility guidance around real alias packages:
  legacy names remain installable as direct canonical re-export distributions,
  not as decorative migration stubs.
- Added the shorter `bijux-canon` compatibility distribution as a real alias to
  `bijux-canon-runtime`, and aligned handbook navigation, release metadata, and
  package docs around that sixth compatibility surface.
- Runtime release metadata now requires the synchronized `0.3.8` canon package
  line, and maintainer tooling resolves the same fallback version from source
  checkouts.
- Normalized `hatchling` and `hatch-vcs` builder floors across the canonical,
  maintainer, and compatibility packages so the `0.3.8` release line builds on
  one consistent packaging baseline instead of package-by-package drift.

### Fixed

- Source-checkout release metadata for the maintainer tooling package no longer
  drifts to `0.1.0` while the repository prepares a `0.3.8` publish.
- Release-facing docs no longer point at the stale `0.3.6` line during final
  publish preparation.

## 0.3.7 - 2026-04-21

### Changed

- Synchronized repository governance outputs from `bijux-std`, including shared standards manifests and reusable CI pin references.
- Updated root and package README link text to readable markdown hyperlinks and aligned package docs URL contracts with canonical numbered handbook routes.
- Reworked compatibility migration guidance into an actionable runbook under `docs/08-compat-packages/migration/`.

### Fixed

- Verify badge rendering now tracks the `main` branch badge signal instead of branch-agnostic display noise.
- Repository docs and package metadata links now resolve canonical handbook paths without obsolete route references.

## 0.3.6 - 2026-04-20

### Changed

- Finalized repository-level `0.3.6` release notes and aligned maintainer-facing README release-readiness guidance with changelog ownership.
- Synced governed GitHub standards outputs from `bijux-std` to keep release and policy automation aligned.
- Finalized package-level `0.3.6` changelog entries across canonical and compatibility distributions.

### Fixed

- Removed stale release-readiness guidance from the root README so release intent is tracked only in changelogs and current automation documentation.

## 0.3.5 - 2026-04-19

### Changed

- Repository badge templates now publish dedicated workflow badges for
  `release-pypi.yml`, `release-ghcr.yml`, and `release-github.yml` across the
  README and docs landing surfaces.
- Release readiness and docs contracts were aligned with canonical package/API
  paths and current handbook routes.

### Fixed

- Shared standards manifests, workflow inventory references, and generated docs
  catalogs now consistently point at canonical `packages/bijux-canon-*` and
  `apis/bijux-canon-*` locations.
- Compatibility handbook links now resolve canonical package handbook URLs
  without stale numbered slug targets.

## 0.3.4 - 2026-04-11

### Changed

- Shared badge generation now treats `docs/badges.md` as the single source of
  truth for the root README, the docs landing page, and every public package
  README.
- Repository release notes now describe GHCR publication through exact package
  pages instead of a vague family placeholder path.

### Fixed

- GHCR badge targets now consistently use the user-scoped GitHub Packages
  summary page and exact package pages for canonical and compatibility
  distributions.
- Public package fallback versions, runtime dependency floors, and maintainer
  release checks now align with the synchronized `v0.3.4` release line.

## 0.3.3 - 2026-04-10

### Changed

- Public package fallback versions and runtime dependency floors now align with
  the synchronized `v0.3.3` canon release line.
- Source-checkout version fallbacks and repository release tests now target
  `0.3.3` as the current public release version.

## 0.3.2 - 2026-04-10

### Fixed

- Public package fallback versions now align with the `v0.3.2` release tag
  across canonical and compatibility distributions.
- Runtime package dependency floors now require the synchronized `0.3.2`
  canon package line.
- Source-checkout version fallbacks now report the intended release version
  when installed package metadata is unavailable.
- Developer release contracts now check the current public fallback version and
  package release-surface documentation.

## 0.3.0 - 2026-04-05

### Added

- Repository handbooks now cover workspace layout, package mapping, API schema
  governance, release/versioning rules, and documentation-system ownership in
  one maintainers-first navigation surface.
- Compatibility-package handbook pages now explain preserved legacy names,
  migration guidance, validation expectations, and retirement criteria.

### Changed

- Release guidance now states that every publishable package owns its own
  `CHANGELOG.md`, while this root file only records repository-wide work.
- Repository docs now describe commit messages as durable release history, so
  future maintainers can understand intent without diff-mining old changes.

## Changelog Scope

Use this file for changes such as:

- root governance and contributor policy
- shared automation under `makes/`
- shared configuration under `configs/`
- root handbook and repository navigation
- repository-level CI, publish, and release process changes
- shared API artifact conventions under `apis/`

Do not use this file for changes that only affect one package release stream
unless the repository-level workflow changed too.
