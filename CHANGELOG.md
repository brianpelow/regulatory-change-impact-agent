# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- "Consumer loans are outside the scope of this rule" was read as limiting the rule to consumer loans.
- Markdown output lost text in square brackets and was wrapped at the terminal width.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.2.0] - 2026-12-13

### Added
- ScopeDetector reads exclusion sentences. A document that places generative or agentic AI outside its scope no longer binds systems marked `generative`. Modeled on the pattern SR 26-2 uses.
- `generative` attribute on inventory systems. Internal Document Search is marked generative and described as built on a large language model.
- Synthetic sample `model-risk-scope-exclusion.txt`: binds five AI systems and none that are generative. Tests show the same document reaches the generative system once the exclusion is removed.

### Notes
- The three existing samples produce identical assessments; only the new attribute and the new sample change anything.
- README Limitations now names a known gap: the third-party sample says "addresses" rather than a recognized scope phrase, so it binds every system.

## [0.1.0] - 2026-07-18

### Added
- ScopeDetector: reads a document's declared applicability before mapping impact
- ObligationExtractor: modal-verb extraction with topic classification
- ImpactMapper: matches obligations to in-scope systems
- GapAnalyzer: control diffing with shared-infrastructure pricing
- RemediationPlanner: 0-30 / 31-90 / 91-180 day sequencing with effort estimates
- Control taxonomy covering 10 regulatory domains
- YAML system inventory with validation
- CLI with terminal, markdown, file output, and --fail-on-immediate gate
- Nightly agent producing committed assessments
- Three illustrative sample documents, clearly labeled as synthetic
- 78 tests, all offline