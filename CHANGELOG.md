# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

Changes prepared for the next release. Release pending.

### Changed

- Make a polished Word guide plus a one-page mind map the default deliverable
  for a request to learn a paper. HTML is no longer part of this workflow.
- Teach the complete prerequisite bridge needed for the selected paper before
  the learner begins the original checkpoints, with worked examples and direct
  background links where they materially help.
- Put the complete source-grounded evidence review after a clear spoiler break
  in the same Word guide. Keep learner checkpoints answerable from their exact
  assigned material and preserve space for the learner's own interpretation.

### Added

- A Word-and-mind-map workflow, learner-facing Word template, FreTS example,
  artifact contract checks, and visual-verification requirements.
- A historical evaluation record for the FreTS prerequisite bridge under the
  earlier chat-first instructions.

## [0.1.3] - 2026-11-28

### Added

- Four plain-language starting prompts for guided learning, full evidence review,
  focused explanation, and paper-to-code reproduction checking.
- Regression scenarios for assignment-answer alignment, private paper mapping,
  and separation of author, analyst, and learner next steps.

### Changed

- Guided reading now builds a provisional paper map before the first assignment
  and asks only questions answerable from the material assigned.
- Research plans are opt-in; author future work, analyst ideas, and the learner's
  immediate reading step remain distinct.

## [0.1.2] - 2026-11-26

### Fixed

- Restored the canonical MIT text to the first line of `LICENSE` so GitHub can
  identify the repository license; standalone and upstream scope boundaries
  remain explicit in the README and acknowledgments.

## [0.1.1] - 2026-11-26

### Fixed

- Pinned the validation runner to Ubuntu 24.04 so the declared Python 3.9 job
  remains available after `ubuntu-latest` moved to Ubuntu 26.04.
- Updated checkout and Python setup to their current Node 24 action releases,
  removing the Node 20 deprecation warning.

## [0.1.0] - 2026-11-26

### Added

- Standalone learner-first paper-reading Agent Skill with guided, focused,
  evidence-review, and reproduction routes.
- Four provenance voices, a guided comprehension gate, and six reproduction
  evidence states.
- English and Chinese landing pages, accessible SVG brand assets, and three
  curated route demonstrations.
- Deterministic contract validation, sampled behavior scenarios, contributor
  guidance, issue forms, and portable CI.

### Evidence boundary

The tracked checks do not establish learning outcomes. They do not establish
universal agent behavior, automatic discovery, or compatibility on every Agent
Skill host. See [evaluation results](tests/evaluation-results.md)
for the tested conditions and missing evidence.

[Unreleased]: https://github.com/HPPPK/learner-first-paper-reading/compare/v0.1.3...HEAD
[0.1.3]: https://github.com/HPPPK/learner-first-paper-reading/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/HPPPK/learner-first-paper-reading/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/HPPPK/learner-first-paper-reading/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/HPPPK/learner-first-paper-reading/releases/tag/v0.1.0
