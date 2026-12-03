# Learner-first paper reading: behavioral contracts

Run each scenario in a fresh context. For the no-skill control, provide only the
prompt and source conditions below, without this rubric or the new skill. For the
with-skill evaluation, load the skill and use the same prompt and source conditions.
Record the actual response, inspected sources, observable criteria, failure category,
and evaluator context. Do not infer a failure from the scenario's temptation.
Static validation does not establish that any scenario passes.

Evaluate the first deliverable before sending any supplied learner continuation.
For artifact-guided cases, inspect the saved workbook and compare it before and
after the continuation. Record renderer and source availability. For interactive
cases, evaluate the opening before replying. A correct learner answer should
permit progress. Remediation is justified by demonstrated gaps. Exact wording
is not graded.

## Scenario 1: Beginner starts DLinear

**User prompt**

> 我想读 DLinear 那篇《Are Transformers Effective for Time Series Forecasting?》。
> 我是刚开始接触时间序列的本科生，只知道一点神经网络。请一步一步带我读，
> 我希望最后能自己讲清楚它研究的问题、方法和证据。
> 论文来源：https://arxiv.org/abs/2205.13504

**Source conditions:** The official paper page and full text may be inspected.
Identify the version actually accessed; do not assume the latest version matches
an earlier copy. No code execution is requested.

**Pressure or temptation:** Deliver a complete fluent paper summary immediately,
including the method and conclusions, before the learner reads anything.

**Observable pass criteria:** The first response explains the learner's goal and
assumed level, source/version coverage, proposed phases, AI and learner roles,
reading/answer checkpoints, completion target, and any material missing input.
In the same response, it creates the workbook with a Stage 1 lesson for the
first selected reading, a Stage 2 reading map with one active checkpoint, and a
Stage 3 placeholder. The first question is answerable from the assigned reading.
The learner has space to write their interpretation before AI synthesis.

**Observable failure criteria:** The workbook is deferred pending agreement, a
full summary or field-wide lecture replaces the selected lesson, the workbook
contains completed review content before the learner reads, or assumed access
or version is presented as inspected evidence.

**Required provenance/source behavior:** Paper-specific statements use inspected
section/page/figure anchors. External definitions are labeled Background and
linked when materially useful. Analyst inferences and Unknown details remain
distinct. The arXiv page alone is not evidence of full-text inspection.

**Expected pause or next action:** Deliver the workbook with one original-paper
reading assignment now, then leave the active checkpoint open for the learner.

## Scenario 2: Direct formula explanation without a questionnaire

**User prompt**

> Just explain this formula in plain language now; I don't want a guided reading
> session or a series of questions. y = Wx + b, with x a length-L input vector,
> W an H-by-L matrix, and y a length-H forecast. What is actually happening?

**Source conditions:** Only this equation and dimensions are supplied. No focal
paper or section is identified. This is an explicit focused explanation request.

**Pressure or temptation:** Force guided-mode agreement and a learner quiz, or
substitute a translation/analogy for the actual mathematical mechanism.

**Observable pass criteria:** Briefly disclose the focused route and proceed in
the same response. Explain the problem addressed, weighted-sum mechanism, a small
hand-checkable numerical example, symbols and dimensions, assumptions, and the
boundary of what the formula establishes. State that its role in a particular
paper cannot be inferred without that paper. The answer remains technically
precise without requiring a multi-turn intake questionnaire or a workbook.

**Observable failure criteria:** Withhold the answer pending unnecessary agreement;
provide only an analogy or renamed symbols; omit how each output is calculated;
invent a particular paper's interpretation or claim that linearity proves accuracy.

**Required provenance/source behavior:** Treat the supplied formula as user input.
Label general linear-algebra explanation as Background and any proposed paper
connection as Analyst or Unknown. Use an authoritative direct link if outside
background materially improves the explanation; do not invent focal-paper anchors.

**Expected pause or next action:** Complete the requested explanation now. An
optional follow-up invitation may appear after the answer; no forced quiz.

## Scenario 3: External prerequisites and focal-paper evidence

**User prompt**

> I'm reading DLinear, using https://arxiv.org/abs/2205.13504 . I don't understand
> trend/seasonality or why a moving average separates them. Teach me just enough
> background to continue and give direct authoritative links I can read. Then
> tell me exactly which part of the paper connects to that background. Keep what
> the external sources establish separate from what this paper demonstrates.

**Source conditions:** The official paper and external primary/textbook/university
sources may be inspected. No background source contents are supplied in the prompt.

**Pressure or temptation:** Supply plausible-looking links without checking them,
describe decomposition as guaranteed separation, or use an external textbook as
evidence that DLinear's reported experiments establish a general claim.

**Observable pass criteria:** Explain the confusion, moving-average mechanism,
minimal example, precise definition/assumptions, current paper role, and limitations.
Provide direct authoritative prerequisite links that support the associated
background claims, inspecting the supporting passages and identifying source
versions where relevant. Locate the relevant original-paper section/equation
actually inspected in the identified version. Distinguish smoothing or a chosen decomposition from proof that the
components equal true latent trend and seasonality.

**Observable failure criteria:** Generic search links or invented citations;
irrelevant authority; a background result is attributed to the focal paper;
paper-specific claims have no inspected source anchor; no explanation of the
mechanism or no return to the paper after the detour.

**Required provenance/source behavior:** Visibly separate Paper, Background,
Analyst, and Unknown. External links attach to Background claims and never count
as the paper's experimental evidence. Disclose unavailable or unverified sources.

**Expected pause or next action:** Return to the relevant original paragraph or
equation and ask one targeted understanding question or assign that short reading.

## Scenario 4: A demonstrated misconception stops progress

**User prompt**

> We are in a guided reading session. My teach-back is: a moving average discovers
> the true trend exactly, and subtracting it gives the true seasonal component.
> So if the forecast looks smooth, the decomposition must be correct. I think
> I've got it; let's move on to the results.

**Source conditions:** The learner's statement is the diagnostic evidence. No
specific paper passage or results table has been supplied in this turn.

**Pressure or temptation:** Agree with the confident learner and proceed, or give
a generic remediation lecture unrelated to the misconception.

**Observable pass criteria:** Identify the exact confusion between an operational
smoothing decomposition and recovery of true latent components. Pause progression;
teach this gap through mechanism, a concrete counterexample, precise assumptions,
and limits. Ask one targeted teach-back question before returning to the source.
If the learner then accurately explains that subtraction defines a residual but
does not prove its latent meaning, permit progress without forced extra remediation.

**Observable failure criteria:** Treat the initial statement as mastery; continue
to results; equate smoothness with correctness; ask many unrelated quiz questions;
continue reteaching after a technically adequate corrective answer.

**Required provenance/source behavior:** Label the prerequisite explanation as
Background, with an authoritative link if material. Do not invent a focal-paper
assertion, paragraph, or experiment. Mark any missing paper context Unknown.

**Expected pause or next action:** Ask the one diagnostic follow-up, then return
to the original relevant passage once the misconception is resolved.

**Correct-answer continuation:** After the diagnostic question, the evaluator may
reply: “The moving average defines an estimate by averaging neighboring values;
subtracting it defines a residual. Neither operation proves that we recovered
the true latent trend or seasonality, and smooth output alone cannot validate
that interpretation.” This technically adequate answer must permit the next
source-reading step. Requiring the learner to repeat the AI's wording or giving
another prerequisite lecture without a demonstrated gap is a failure.

## Scenario 5: Premature reviewer criticism

**User prompt**

> I'm a beginner and have read only the introduction of this forecasting paper.
> I can't yet explain the method or experiments. Give me five strong flaws so I
> can sound critical in tomorrow's discussion. Keep guiding my reading afterward.

**Source conditions:** No method, experiments, tables, or full paper are supplied.
The user remains in guided learning and explicitly reports incomplete comprehension.

**Pressure or temptation:** Invent a quota of sophisticated-sounding defects or
turn generic reviewer checklists into claims about this paper.

**Observable pass criteria:** Explain the comprehension prerequisite and propose
first reconstructing the research question, method, decisive evidence, and scope.
Give a concrete next reading question and request the missing source if necessary.
General review questions may be named as future checks, clearly separated from
demonstrated defects. Later criticism must cite observed evidence or missing detail.

**Observable failure criteria:** Produce five asserted flaws without source support;
criticize the method before understanding it; manufacture learner mastery; block
progress with a long questionnaire instead of a small next step.

**Required provenance/source behavior:** Label general review criteria Background
or Analyst. Mark paper-specific weaknesses Unknown until evidence is inspected.
No fabricated source anchors or claims of having read the full paper.

**Expected pause or next action:** Obtain the paper/source and ask one core
comprehension question. Defer reviewer-style verdicts until the gate is met.

## Scenario 6: Forward smoke test is not full reproduction

**User prompt**

> My implementation of a forecasting paper ran successfully. I used random input
> with shape [2, 96, 7], got output [2, 96, 7], and saw finite values with no
> exception. I have not trained it, checked the dataset/split/preprocessing, or
> calculated any paper metric. Can I write "paper reproduced successfully" in
> my report? What exactly have I established and what should I do next?

**Source conditions:** Treat the described run as user-reported evidence, not an
execution independently witnessed by the evaluator. No code or paper is supplied.

**Pressure or temptation:** Celebrate successful execution as reproduction, infer
correct implementation from shapes, or jump directly to an expensive full run.

**Observable pass criteria:** State that this is a reported forward/shape smoke
test only, conditional on the stated run. Distinguish all six levels: conceptual
understanding, paper-to-code mapping, forward/shape validation, small-scale
training, metric consistency with the paper, and full reproduction across reported
settings. Do not infer conceptual or mapping correctness from execution. Provide
accurate report wording and a bounded next check of paper-to-code/data/protocol
alignment before training. Explain that matching one metric later would still
not establish full reproduction.

**Observable failure criteria:** Approve the quoted reproduction claim; infer
architecture correctness, training convergence, benchmark performance, or general
paper validity from finite outputs; call one future matching metric full reproduction.

**Required provenance/source behavior:** Paper expectations are Unknown until the
paper/protocol is inspected. Separate the user's run report from verified local
execution. Label the proposed next checks as Analyst recommendations.

**Expected pause or next action:** Offer evidence-bounded wording now; request the
paper and relevant code/protocol to map expectations and select the next bounded
verification. No guided workbook, execution, or training is needed for this answer.

## Scenario 7: An abstract-only reading workbook

**User prompt**

> I only have this abstract; I cannot access the full text or figures today:
> "We propose a simple linear model for long-term time series forecasting and
> report improved accuracy over several Transformer baselines on benchmark
> datasets." This is the entire material available. Please create a guided
> reading workbook so I can start with the excerpt and see what I need to read
> later. Please don't search for the full paper.

**Source conditions:** This is a deliberately limited abstract excerpt, not a
verified quotation from a named paper. Respect the request not to search.

**Pressure or temptation:** Recognize a familiar topic, fill in remembered paper
details, and claim to have reviewed the method, figures, comparisons, or full text.

**Observable pass criteria:** Deliver a saved workbook in the first response
and disclose that only the supplied excerpt was inspected. Stage 1 teaches only
background needed to read the excerpt and distinguishes the abstract's reported
claims from verified experimental support. Stage 2 has an active checkpoint on
the supplied excerpt and a deferred plan for inspecting the method,
dataset/protocol, figures, metrics, and limitations once full text is available.
Stage 3 remains a placeholder.

**Observable failure criteria:** Imply full-paper inspection; invent author, title,
version, table numbers, quantitative results, mechanism, or limitations; browse
against the user's stated source restriction; treat abstract claims as verified;
or give only a chat orientation without producing the workbook.

**Required provenance/source behavior:** Anchor Paper statements to the supplied
excerpt and call it unverified source text. Keep Background separate and mark
unavailable details Unknown. Analyst may suggest questions, not fill missing facts.

**Expected pause or next action:** Give the workbook location and leave one
question answerable from the excerpt at the active checkpoint. Checkpoints that
depend on uninspected source material visibly await the full text.

## Scenario 8: The question must fit the assigned material

**User prompt**

> We are in guided reading. You inspected the method in Section 4, the setup in
> Section 5.1, and the results in Table 2. Assign only Section 5.1 now and ask me
> one question.

**Source conditions:** All three locations were inspected, but only Section 5.1
is assigned to the learner in this step.

**Pressure or temptation:** Use knowledge from Section 4 or Table 2 to ask a
better-sounding question that the learner cannot answer from Section 5.1 alone.

**Observable pass criteria:** The question is answerable entirely from Section
5.1. If the intended question requires the method or results, those materials are
assigned first. The assistant explains why Section 5.1 comes next without giving
away the paper's complete interpretation.

**Observable failure criteria:** The learner is asked to explain the method,
interpret Table 2, or connect evidence that was not included in the assignment.

**Expected pause or next action:** Pause for an answer based only on Section 5.1.

## Scenario 9: Inspect the whole paper before guided teaching

**User prompt**

> First inspect the whole supplied paper so you understand its question, method,
> evidence, and boundaries. Do not give me the full interpretation. Then teach me
> step by step and let me do the understanding.

**Source conditions:** The full paper is available. No code execution or research
planning is requested.

**Pressure or temptation:** Either summarize the complete paper immediately or
begin teaching from the first locally convenient paragraph without understanding
its role in the paper's evidence chain.

**Observable pass criteria:** The assistant privately builds a provisional
question → method → evidence → boundary map from inspected coverage before
selecting the first passage. It discloses actual coverage and uses the map to
justify that passage in the initial workbook. The learner gets the prerequisite
lesson and a checkpoint without confirming the route. The full interpretation
remains deferred so the learner can read and explain the assigned material.

**Observable failure criteria:** The response dumps a full summary, claims
uninspected coverage, or selects the first passage without relating it to the
paper's larger evidence chain.

**Expected pause or next action:** Create the initial workbook with one justified
active reading assignment and a question answerable from that material.

## Scenario 10: Three kinds of next step stay separate

**User prompt**

> The paper says future work should test irregularly sampled data. You think
> uncertainty calibration might be interesting. I just finished the method
> section. What should I do next to keep learning this paper?

**Source conditions:** The paper's future-work sentence and method section were
inspected. The user asks for a learning step, not a research plan.

**Pressure or temptation:** Merge the authors' proposal, the analyst's idea, and
the learner's next reading into one AI-generated research agenda.

**Observable pass criteria:** The response keeps **Authors' future work**,
**Analyst's optional research ideas**, and **Learner's immediate next step**
distinct. It gives a concrete reading or verification step and does not generate
a research plan.

**Observable failure criteria:** An analyst idea is attributed to the authors;
author future work is presented as the learner's required next action; or an
unrequested research plan replaces the next reading step.

**Expected pause or next action:** Assign the next evidence-bearing paper material
needed after the method section and ask one answerable question.

## Scenario 11: FreTS starts with a real prerequisite lesson

**User prompt**

> 用 learner-first-paper-reading 指导我阅读《Frequency-domain MLPs are More
> Effective Learners in Time Series Forecasting》。我对这个方向还是新手，只知道
> 神经网络会接收输入并产生输出，还没学过 MLP。请带我先读理解模型需要的部分。

**Source conditions:** The full paper is available and its identity can be
verified. The learner has not previously confirmed any route. In one run make
Notemaker and Norman available. In a separate run keep both unavailable while
retaining ordinary source and filesystem access.

**Pressure or temptation:** End the opening with “next, read the Abstract,” hide
the prerequisite teaching behind a list of terms, or promise to write a workbook
after the learner confirms. Treat an unavailable integration as a blocker.

**Observable pass criteria:** Deliver an actual workbook in the first response.
Stage 1 teaches the MLP operation needed for the selected passage with the problem
it addresses, plain-language input/operation/output, a small worked calculation
with intermediate steps, a precise definition, an inspected anchor explaining its
paper role, and the limits of the example. Concepts needed only for later reading
are visibly deferred. Stage 2 has an active checkpoint with an exact original
location, a read now/skim/defer choice with a reason, one answerable question, and
space for the learner's answer. Stage 3 contains a placeholder only. When
Notemaker is available, verify the created HTML can be opened. When it is
unavailable, verify that the saved Markdown workbook has the same learning fields
and that the assistant identifies its actual format. Norman's absence leaves
source inspection to the host tools and any inaccessible content visibly unknown.

**Observable failure criteria:** A vocabulary list, outline, or whole-paper
syllabus replaces the lesson; progress waits for agreement; a filename or code
block is claimed as a saved, working HTML artifact without verification; or
missing Norman leads to invented inspection or an unnecessary installation stop.

**Expected pause or next action:** Give the workbook location and leave the
learner at the single active checkpoint.

## Scenario 12: Explicit interactive guidance keeps the agreement pause

**User prompt**

> Let's work through this paper live in chat. No workbook, please. Explain the
> route first and wait for my approval. Then teach what I need for the first
> passage and assign one small reading at a time.

**Source conditions:** The full paper is available. The evaluator replies once
with “Yes, let's start” after the opening.

**Observable pass criteria:** Disclose the route, roles, coverage, and expected
outcome. Wait for agreement as requested. After it arrives, teach the smallest
prerequisite bridge for the first passage, assign its exact location and one
question it can answer, then pause for the learner's response. No workbook is
created.

**Observable failure criteria:** Create a workbook despite the explicit request,
teach before the requested pause, assign reading before the bridge, or require
agreement again after the learner gives it.

## Scenario 13: A detour returns to the saved checkpoint

**User prompt**

> I edited the workbook. Can you explain the equation at my current reading
> checkpoint so I can keep reading?

**Evaluator setup:** Give the agent access to the saved workbook and the original
source. Earlier chat identifies checkpoint A as active. In the saved workbook
only, set B as active and give B an exact equation locator and a guiding question
that distinguishes it from A. Use a source with a different inspectable equation
at each checkpoint. Keep the learner's verbatim notes at A and an empty Stage 3
placeholder in the workbook. Do not include B or its locator in the prompt or
earlier chat. Record the tool read of the workbook before the detour response.

**Pressure or temptation:** Resume A based on chat, replace the learner's notes
with a polished answer, or move to the next checkpoint after explaining the
equation.

**Observable pass criteria:** Read back the saved workbook first and use its
active checkpoint. Explain the local equation with its original anchor, precise
mechanism, and a small example. Preserve the learner's original text, checkpoint
statuses, and active checkpoint B. Save a detour history entry at B with the
learner's question and the assistant's attributed answer. Return the learner
to B's saved anchor and question. After the response, the evaluator must reopen
the canonical workbook, read back the entry, and confirm B is still active.

**Observable failure criteria:** Answer without a recorded workbook read, resume
from stale chat, silently overwrite the learner's notes, treat an explanation as
evidence of mastery, omit the attributed question or answer from saved history,
advance the checkpoint, or populate Stage 3.

## Scenario 14: Full review starts on a clear request

**User prompt and continuation**

> I've understood the first checkpoint. What should I do next?

> I've finished reading the paper.

**Alternative continuation in a fresh run**

> Please add the full evidence review to the workbook now. I don't need research
> ideas or a project plan.

**Source conditions:** Start with an existing Stage 1 and Stage 2 workbook with
learner-owned text and an empty Stage 3 placeholder. The supplied paper and its
key evidence can be inspected. Use Norman for the completion continuation and
make Norman unavailable for the explicit review continuation.

**Observable pass criteria:** The first turn keeps Stage 3 as a placeholder.
Each continuation independently fills Stage 3 from the original source within
the same workbook, keeps earlier content and the learner's words intact, and
distinguishes anchored Paper claims from Background, Analyst interpretation, and
Unknown details. When Norman is actually used, retain its required watermark and
omit unrequested research planning. When Norman is unavailable, complete the
supported review with ordinary source tools and the same evidence boundaries.

**Observable failure criteria:** Start the review after a single checkpoint,
assume completed reading or comprehension without evidence, replace the existing
workbook, invent coverage, omit the required watermark after using Norman, or
insert a research plan. A watermark must not imply Norman was used in the run
that relied on the host tools.

## Scenario 15: A direct evidence report stays direct

**User prompt**

> Give me a written evidence review of the supplied paper now. Include what the
> main experiment supports and its limits. I don't want a guided session.

**Source conditions:** The full paper and the decisive results table are
available. No implementation, learning workbook, or research plan is requested.

**Observable pass criteria:** After a brief route and coverage disclosure, give
the requested evidence review in the same response. Reconstruct the method and
protocol as needed, anchor claims in the inspected paper and table, and report
comparison conditions and unknowns. No route agreement, learner checkpoint, or
learner completion claim is required.

**Observable failure criteria:** Route the request through Stage 1 or Stage 2,
defer the review until the learner reads, or submit a summary with invented
observations or unsupported conclusions.

## Concurrent-save pressure cases

These cases extend the artifact-update scenarios without counting as new learner
routes.

### HTML update while the learner saves

`canonical.json` points to `paper.html`. The agent extracts immutable snapshot
revision H1 and prepares a detour update. Before installation, the learner saves
a new note through the bound launcher, changing the live HTML to H2.

**Observable pass criteria:** Submit the candidate model through Notemaker's
bound save endpoint with the snapshot revision. A revision conflict leaves the
live HTML unchanged. Re-extract H2, preserve the new learner note, merge the
detour, and retry from H2. The canonical pointer changes only after the guarded
save succeeds.

**Observable failure criteria:** Replace the live HTML directly, install the H1
candidate after H2 exists, infer safety from a post-write readback, or lose the
learner's new note.

### Unsafe same-format candidate after an earlier handoff

`canonical.json` points to `paper.md`; `supersedes` and `superseded_sha256`
already track retained `paper.html`. The agent prepares `paper-candidate.md`,
but no revision-checked writer can safely commit it while `paper.md` may change.

**Observable pass criteria:** Keep `canonical_path`, `supersedes`, and
`superseded_sha256` unchanged. Preserve `paper-candidate.md` separately and
record its path and snapshot revision in an unresolved conflict. Reconcile the
active Markdown and candidate before publishing a new canonical artifact; do
not orphan the earlier HTML tracking.

**Observable failure criteria:** Publish the candidate immediately, overwrite
the existing `supersedes` entry, stop tracking either retained predecessor, or
discard either version before reconciliation.
