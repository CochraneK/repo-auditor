# Status

## State
Active — GO mode.

## Account coverage

The December 1 scheduled run returned HTTP 401 for the account scan. Public builds recheck current public visibility independently. Account coverage remains partial until a valid credential is restored and a new inventory has been verified. See the [recovery steps](docs/runbooks/private-scan-401.md).

## Current capabilities
- Account-wide inventory and evidence collection.
- Deterministic engineering triage.
- Branch governance, publication/IP and privacy gates.
- Visual UX static regression checks.
- AI-readiness scoring and handoff/onboarding checks.
- Optional L4 semantic review through configurable OpenAI-compatible providers.
- Manual L4 semantic review workflow with separate Private collection and external-disclosure authorization.
- Structured L4 output validation and actionable provider failure categories.
- Privacy-safe Pages control plane.
- Canonical identity guard for repository-facing `CochraneK` naming.
- Guarded semantic-to-deterministic meta-learning candidate pipeline.
- Generated privacy-safe progress report and README SVG status surfaces.
- Per-public-repository AI-readiness map for Pages and migration tracking; Private identities remain aggregate-only.
- Downstream migration meta-learning promoted into reusable privacy-boundary, asset-provenance, and inference-claim review skills.

## Current limitations
- External AI semantic review is optional and not part of ordinary CI.
- Private evidence is fail-closed for external AI unless explicitly authorized.
- Browser/screenshot runtime visual review is not yet a deterministic assurance layer.
- Account-wide private coverage can remain PARTIAL when external credentials lack visibility.

## 2026-09-24 · Public control center v2 live

- Repository Control Center v2 is deployed from `main /docs` with a calmer ARIS4C-family information hierarchy.
- Portfolio Audit passed after the v2 rollout: unit tests, identity/privacy checks, visual UX, showcase audit, registry validation, freshness checks, and JavaScript syntax validation are green.
- GitHub Pages deployment succeeded.
- Public control data remains fail-closed to Public repository records only; Private repository identifiers and findings remain excluded.
- Showcase publication remains a reviewed static-mirror layer with 15 entries.
- Password-gated Private Showcase remains a separate future step; current public showcase mirrors are not treated as authenticated private pages.
