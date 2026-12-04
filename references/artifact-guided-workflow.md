# Reading with a Word guide and one-page mind map

In the first response, create both deliverables without a route-agreement pause:

- `paper-reading/<slug>/<slug>-learning-guide.docx`
- `paper-reading/<slug>/<slug>-mind-map.pdf`, with a PNG copy when useful for preview

The Word file is the main learning document. The one-page mind map is a visual
index of the same `question → method → evidence → boundary` structure. Give the
learner the actual locations and the first reading assignment. A promise to
create the files later is not a delivered artifact.

## Prepare the reading

Before creating the guide, privately inspect the available paper to build a
provisional question → method → evidence → boundary map. Verify identity and
version against the source. Inspect the original figures, equations, tables,
captions, and footnotes that bear on the route. Inspect official code when the
guide makes paper-to-code statements. Use this map to select a coherent route
through the whole paper and explain why the first passage comes next.

With only an abstract or excerpt, mark the guide `source_limited`. Work within
the supplied text, label its claims as reported, and identify missing material.
Do not invent full-paper structure, experiments, or code mappings.

Use the [learning-guide template](../assets/reading-note-template.md). Fill the
teaching, assignment, and evidence-review fields with paper-specific material in
the learner's language. Leave only learner-owned answers and notes blank.

## Stage 1 • Build the complete prerequisite bridge

Work backward from the selected full-paper route. Teach a complete prerequisite
bridge before the learner starts the assigned reading. Include every concept
whose absence would prevent the learner from following a load-bearing passage,
equation, figure, or experiment. Do not merely list or defer a load-bearing
concept to a later checkpoint. Defer only material that is genuinely unnecessary
for the stated reading goal, and explain that boundary in one sentence.

For each module, explain the problem it solves, trace the mechanism from input
to output, and work a tiny example with intermediate values. Give a precise
definition or tensor shape with named axes. Explain its role at an inspected
paper anchor, identify one limit or common misconception, link an authoritative
background source, and pose a self-check solvable from the lesson. Follow the
[explanation standard](explanation-standard.md).

For example, a complete FreTS bridge normally needs forecasting windows and
tensor axes, a real-valued MLP, DFT and rFFT, amplitude and phase, complex
multiplication, transforms along channel versus time axes, Parseval's identity,
the convolution theorem, and the reported error metrics. Actually teach these
ideas before the reading route. Make clear that a change of representation does
not add information, energy equality does not prove energy concentration, and
frequency-domain learning is not automatically noise removal.

## Stage 2 • Read the original

Give each checkpoint a stable ID, exact source locator in the checked version,
read now/skim/defer instruction, reason for its place, and space for notes. Each
checkpoint has one diagnostic question answerable entirely from the exact
assigned material. Check the answer against that material privately. If it
needs another passage, narrow the question or assign both locations.

The Word guide is the learner-facing canonical state. Read it before resuming,
answering a checkpoint question, or editing. Preserve learner-owned notes as
written. Append dated corrections and attributed responses. Use stable IDs to
retain the connection between the original answer, follow-up, and source. Keep
operational revision data outside the learner-facing prose.

For a detour, answer and log the question, then return to the same checkpoint
without advancing. Keep the learner's initial answer and later revision distinct.

## Stage 3 • Include the complete evidence review

The default Word guide includes a complete evidence review rather than an empty
placeholder. Put it after a page break headed “Finish your independent reading
before continuing” so the learner can avoid spoilers. If the learner explicitly
requests a spoiler-free guide, omit Stage 3 entirely and state that it was
intentionally withheld; do not insert an empty placeholder page.

Inspect the original sources and build a complete evidence review. Use the
[evidence and review standard](evidence-and-review.md) for claims, comparison
conditions, direct observations, support strength, and limitations. Supply the
source-grounded reconstruction even without a recorded teach-back. Mark missing
teach-back as **Unknown — learner understanding not recorded**. The guided
comprehension gate applies only to an explicitly live, chat-by-chat route.

Separate **Learner** (their recorded words), **Paper** (anchored claims and
observations), **Background** (linked explanatory sources), **Analyst** (your
inferences), and **Unknown** (open evidence or understanding gaps). Keep authors'
future work, analyst ideas, and the learner's immediate next step distinct. Do
not generate a research plan unless the learner requests one.

If Norman is available, its documented source extraction or figure inspection
may assist. It is optional and never replaces checking the original source.

## One-page mind map

Derive the map from the same inspected evidence as the Word guide. It must fit
on one page at normal zoom and include the research problem, motivation,
architecture or data flow, load-bearing mathematics, decisive experiments, and
valid conclusion boundary. Use short phrases, not paragraphs. The map is a
navigation aid; it never replaces the detailed teaching or evidence review.

## Save, resume, and verify

Keep the Word guide and map in the paper folder. Before updating an existing
Word file, inspect it for learner edits and save a timestamped backup. Preserve
learner-authored text verbatim and append corrections instead of overwriting it.
If two independently edited copies exist, keep both and ask which learner text
to preserve before merging.

Render the final DOCX and inspect every page for clipping, broken tables,
missing glyphs, awkward page breaks, and unreadable figures. Verify that the
mind-map PDF has exactly one page and that both PDF and PNG are legible at normal
zoom. If document writing is unavailable, return the structured guide in chat
and state that the files were not persisted.
