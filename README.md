<p align="center">
  <img src="assets/hero.svg" alt="Learner-First Paper Reading — AI scaffolds. You read. Evidence decides." width="100%">
</p>

<p align="center">
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="#start-in-one-sentence">Start in one sentence</a> ·
  <a href="tests/evaluation-results.md">Evaluation</a> ·
  <a href="ACKNOWLEDGMENTS.md">Acknowledgments</a>
</p>

<p align="center">
  <a href="https://github.com/HPPPK/learner-first-paper-reading/actions/workflows/validate.yml"><img alt="Validation" src="https://github.com/HPPPK/learner-first-paper-reading/actions/workflows/validate.yml/badge.svg"></a>
  <a href="https://github.com/HPPPK/learner-first-paper-reading/releases"><img alt="Release" src="https://img.shields.io/github/v/release/HPPPK/learner-first-paper-reading"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/HPPPK/learner-first-paper-reading"></a>
  <a href="SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-learner--first-42D3C5"></a>
</p>

# Learner-First Paper Reading

**AI scaffolds. You read. Evidence decides.**

An Agent Skill that helps you read a research paper and explain its problem,
method, evidence, and scope in your own words. Ask for help reading a paper and
the first response creates a workbook with a prerequisite lesson and reading
checkpoints. Return to the same workbook as you read.

## Why learner-first?

A summary-first assistant can make an unfamiliar paper feel clear while leaving
the reader unable to reconstruct it. This workflow changes who does the central
intellectual work.

| Summary-first interaction | Learner-first interaction |
| --- | --- |
| AI gives the complete interpretation | AI saves the reading route and teaches the prerequisites for the first checkpoint |
| The paper becomes optional | The learner reads a short, located passage or visual |
| Confidence substitutes for evidence | **Paper**, **Background**, **Analyst**, and **Unknown** stay separate |
| Criticism arrives before understanding | Reviewer-style criticism waits for a comprehension gate |
| “The code ran” becomes “reproduced” | Reproduction is recorded across six evidence states |

## Start in one sentence

You do not need to remember mode names. Say how you want to read, and the skill
will choose the route.

### Read a paper with a workbook

> Use $learner-first-paper-reading to help me read this paper.

Attach the paper or share a link. By default, this one request gives you a saved
Stage 1 lesson and Stage 2 checkpoints in the first response, with one checkpoint
to start. The workbook has a Stage 3 placeholder for later.

### Work through the paper live in chat

> Use $learner-first-paper-reading to guide me step by step in chat, without a workbook. Explain the route and wait for me to agree before we start.

### Let AI review the full paper first

> Use $learner-first-paper-reading to give me a complete evidence review of this paper now, covering the question, method, key experiments, and limitations. Skip research planning.

### Explain only this part

> Use $learner-first-paper-reading to explain only this formula, passage, or figure for a beginner.

### Check a reproduction

> Use $learner-first-paper-reading to compare the paper and code, identify the supported reproduction level, and show what evidence is missing.

## How it works

<p align="center">
  <img src="assets/workflow.svg" alt="After source inspection, the saved workbook starts with a prerequisite lesson and original-paper checkpoints. A final evidence review is added when you finish reading or request a full review." width="100%">
</p>

1. **Stage 1 — Learn the prerequisites.** The skill checks the source and records
   what it inspected. It teaches the concepts you need for the first checkpoint
   with a worked example, a connection to the paper, and a self-check.
2. **Stage 2 — Read the original.** Each checkpoint gives an exact source
   location, what to read and why, one question you can answer from that material,
   and space for your notes. Detours return you to the same checkpoint.
3. **Stage 3 — Review the evidence.** The placeholder opens only when you say
   “I've finished reading the paper” or ask “Add the full evidence review to my
   workbook.” The skill fills it in the same workbook, preserving your notes
   and linking claims to the original evidence and its limits.

Chat is the control channel for questions and requests. The saved workbook is
the canonical record of your notes and progress. When you return, the skill
reads it to pick up at your current checkpoint.

With Notemaker available, the preferred format is editable HTML with a launcher
that saves changes back to the workbook. If the renderer is unavailable or
fails, the skill saves a Markdown workbook with the same fields. If the host
cannot write files, it gives you the workbook in chat and states that it was
unsaved. Keep your latest copy to resume from it. PDF is for archiving after
Stage 3. Ask explicitly if you need DOCX.

### Four voices

| Voice | Meaning |
| --- | --- |
| **Paper** | What the inspected focal source states or shows, with a location. |
| **Background** | External knowledge used for teaching, linked when useful. |
| **Analyst** | The assistant's interpretation, synthesis, or recommendation. |
| **Unknown** | Evidence that is missing, inaccessible, or not yet inspected. |

## Modes

- **Workbook-guided learning** — the default when someone asks to learn a paper.
- **Interactive guidance** — opt in to chat-by-chat reading with a route-agreement pause.
- **Quick orientation** — source identity, prerequisite map, selective route, and
  first reading question.
- **Focused explanation** — explain one passage, formula, figure, or concept now,
  without forcing a guided session.
- **Deep evidence review** — claim, comparison, uncertainty, and limitation review,
  added at Stage 3 or delivered immediately when requested as a direct report.
- **Implementation/reproduction** — paper-to-code mapping and six distinct
  evidence states, from conceptual understanding to full reported coverage.

## Quick start

This repository root is the complete skill. Keep `SKILL.md`, `references/`,
`assets/`, and `agents/` together.

### Install with Codex

Ask the skill installer:

```text
Install the Agent Skill from https://github.com/HPPPK/learner-first-paper-reading
```

Or clone it into the personal skill directory documented by your Codex host:

```bash
git clone https://github.com/HPPPK/learner-first-paper-reading.git \
  ~/.agents/skills/learner-first-paper-reading
```

Some Codex installations use `~/.codex/skills/` instead of
`~/.agents/skills/`. Use the location documented by your client and install the
skill once to avoid duplicate names.

### Install with Claude Code

```bash
git clone https://github.com/HPPPK/learner-first-paper-reading.git \
  ~/.claude/skills/learner-first-paper-reading
```

Other Agent Skills hosts may use different locations and invocation syntax.
Compatibility is not a claim that every host has been tested.

### Start a paper

```text
Use $learner-first-paper-reading to help me read the attached paper.
```

In Claude Code, use `/learner-first-paper-reading` with the same request. For a
direct answer, explicitly ask for a focused explanation and provide the passage,
equation, or figure.

## See it in action

The [curated examples](examples/README.md) show four routes:

- a FreTS workbook with a worked MLP lesson, an exact reading checkpoint, and
  the review placeholder;
- an interactive DLinear opening that pauses for route agreement;
- a direct, worked explanation of `y = Wx + b`; and
- an evidence ledger that classifies a reported forward pass as state 3 only.

Each example shows how to handle an individual request and records what its
evidence can support.

## What is tested

- **40 core deterministic contract tests** check routing, explanation layers,
  source boundaries, evidence voices, figures, equations, reproduction states,
  attribution, and the skill package.
- **15 standalone project checks** cover bilingual parity, public links, examples,
  governance files, accessible SVGs, CI, and badges.
- **15 behavior scenarios** specify workbook, interactive reading, direct
  explanation, evidence, and reproduction behavior. Historical fresh-context
  samples cover eight cases (1–7 and 11) under earlier instructions. One
  [FreTS workbook evaluation](tests/evaluation-results.md#2026-12-03-frets-workbook-evaluation)
  records the fresh opening, saved edits, review, and Markdown fallback.

These checks do not establish universal agent behavior, automatic discovery
across clients, or improved learning outcomes. No completed controlled learning
study is claimed. See the [scenario rubric](tests/scenarios.md),
[baseline controls](tests/baseline-observations.md), and
[with-skill evaluation](tests/evaluation-results.md).

Run the deterministic suites from the repository root:

```bash
python3 tests/validate_contract.py
python3 tests/validate_standalone.py
```

## Optional Norman integration

[Norman Paper Reading](https://github.com/N-tongxue/norman-skill/tree/main/norman-paper-reading)
can optionally provide its documented PDF extraction, original-figure rendering,
and source-mapping workflow. This skill works without Norman and does not bundle
its instructions, tools, binaries, branding, or templates. See
[ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for provenance and license boundaries.

## Limits

This repository contains instructions, not a model or enforcement mechanism.
Source access, visual inspection, citations, and code execution depend on the
host and its permissions. Abstract-only material supports an abstract-only plan.
A successful forward pass or one matching metric does not establish full
reproduction.

## License

The original files in this standalone repository are available under the
[MIT License](LICENSE). Acknowledged upstream projects retain their own rights;
this repository does not relicense upstream projects or imply endorsement by them.
