# Reading with a workbook

In the first response, create a workbook containing Stage 1 and Stage 2 without
a route-agreement pause. Give the learner its actual location, the first lesson
to work through, and the single active reading assignment. A promise to create
the file later leaves the learner without a workbook.

## Prepare the reading

Before creating the workbook, privately inspect the available paper to build a
provisional question → method → evidence → boundary map. Verify identity and
version against the source. Inspect the key passage and the original figures or
tables that bear on the planned assignments. Use the map to choose the first
passage and explain why it comes next. Save the full interpretation for review.

With only an abstract or excerpt, mark coverage `source_limited`. Work within
the supplied text, label its claims as reported, and identify missing material.
Assign a specific sentence or paragraph that the learner can read now. Defer
unsupported questions about method, comparison, and scope until their sources
are available. Record the actual inspected coverage even after more text arrives.

Use the [workbook template](../assets/reading-note-template.md) for every
format. Fill the teaching and assignment fields with paper-specific material in
the learner's language. Leave learner-owned answers for the learner.

## Stage 1 • Teach the prerequisite

Work backward from the active passage and its question. Teach each **must learn
now** prerequisite in full. For **open at checkpoint**, identify the later
checkpoint where the lesson becomes necessary and teach it when opened. Under
**defer**, record what can wait and why. Keep today's lesson short by narrowing
its scope.

For each module, explain the problem it solves, trace the mechanism from input
to output, and work a tiny example with intermediate values. Give a precise
definition or tensor shape with named axes. Explain its role at the inspected
paper anchor, identify one limit or common misconception, link an authoritative
background source, and pose a self-check solvable from the lesson. Follow the
[explanation standard](explanation-standard.md).

For example, if the first FreTS passage requires an unfamiliar MLP, actually
teach one: trace a small input through an affine layer, activation, and output
layer. Show how the activation affects the result, give dimensions, and connect
the toy operation to what the inspected passage says about MLPs. Mark details
of the toy network as illustrative. Apply all module fields, including the
self-check. Schedule Fourier or complex-valued operations only where needed.

## Stage 2 • Read the original

Give each checkpoint a stable ID, exact source locator in the checked version,
read now/skim/defer instruction, reason for its place, and space for notes.
Each active checkpoint has one diagnostic question answerable entirely from
the exact assigned material. Check the answer against that material privately.
If it needs another passage, narrow the question or assign both locations.
Deferred material without a verified locator stays in the waiting list until
it can form a real checkpoint.

The workbook is the canonical state. Read the saved workbook before resuming,
answering a checkpoint question, or editing. Preserve learner-owned notes as
written. Append dated corrections and attributed responses. Use stable IDs to
retain the connection between the original answer, follow-up, and source.

| Phase | When to record it |
| --- | --- |
| `prepared` | The lessons and route are ready, with one active checkpoint and no learner progress assumed. |
| `reading` | The learner begins an assignment or reports work. Complete checkpoints individually on evidence from the learner. |
| `review_ready` | The learner explicitly reports finishing the paper or requests the full review. Record which signal occurred. |
| `reviewed` | Stage 3 has been added and checked against the available source. Record outstanding source or comprehension gaps. |

Track `source_limited` independently of phase. At each update refresh the
paper card, coverage, current and completed checkpoint IDs, open questions,
learner notes and history, Stage 3 status, and last-updated timestamp as needed.
Accept a correct teach-back in the learner's own words and move on. For a
misconception, explain the specific gap and try a small application at the same
anchor before moving on. A learner's choice to skip an item records a skip.

For a detour, answer and log the question and explanation, then return to the
same checkpoint without advancing. End with its saved locator and question.
Keep the learner's initial answer and any subsequent revision distinct.

## Stage 3 • Add the review on the learner's signal

Stage 3 remains a placeholder until the learner explicitly reports finishing
reading or requests a full review. Finishing a single checkpoint leaves the
placeholder in place. On either qualifying signal, reopen the workbook, inspect
the original sources, and add the supported review to its Stage 3 section.
Use the [evidence and review standard](evidence-and-review.md) for claims,
comparison conditions, direct observations, support strength, and limitations.
On either trigger, supply the source-grounded reconstruction and complete the
review even without a recorded teach-back. Mark missing teach-back as
**Unknown — learner understanding not recorded**. The guided comprehension
check applies only before Stage 3.

Separate **Learner** (their recorded words), **Paper** (anchored claims and
observations), **Background** (linked explanatory sources), **Analyst** (your
inferences), and **Unknown** (open evidence or understanding gaps). Preserve
all earlier notes, unresolved questions, and detours. Keep authors' future
work, analyst ideas, and the learner's immediate next step distinct.

If Norman is available, its deep analysis may assist Stage 3. Instruct Norman
to suppress research planning unless explicitly requested. When Norman is
actually used for the completed review, retain its exact required bilingual
watermark once at the end of each required output, with the wording and line
break from its installed instructions. If Norman is unavailable, use the host's
source tools for the same evidence review. Omit Norman attribution on this path.

## Save and resume

Default to `paper-reading/<slug>/<slug>-workbook.html` under the user's
workspace, using a stable paper-specific slug. When Notemaker is available, use its documented JSON v2 builder
to render HTML and create its paired bound launcher. Use its installed schema
and scripts. Give the learner the launcher for Edit → Save to the same file.
Before updating HTML, extract the current embedded model from the saved HTML
with the documented builder's `--extract` option. Edit that model, preserving
learner-edited cells and IDs. Detect a newer file revision before replacement,
merge from the newer saved version, and verify the reopened content.

If Notemaker is unavailable or rendering fails, save the Markdown workbook at
the same location with the `.md` extension. Read back the actual file and check
the stages, active checkpoint, and learner text before reporting its path and
format. If writing is unavailable, return the completed structured workbook in
chat and say it was not persisted. Resume from the learner's latest copy in
that case. Browser localStorage is not a saved workbook file.

Keep one small pointer file, `canonical.json`, in the paper folder. Its
`canonical_path` names the active workbook relative to that folder,
`supersedes` names the previous format's file (initially null), and
`last_updated` dates the last verified workflow update. Mirror these three
fields in the active workbook. After verifying a save, atomically publish the
pointer. On a format change, retain the previous file and record its SHA-256
at handoff in the pointer as `superseded_sha256`. Before reusing an existing
destination, check it for edits using the same conflict rule as on resume.

On resume, open `canonical_path` from the manifest, regardless of extension or
mtime. Read learner edits in that file even if its timestamp field is stale.
Check the superseded file against its recorded digest. If it changed, compare
the notes and state in both copies. Preserve both files and record a conflict
in the manifest with both paths until merged. Tell the learner about the
divergence, merge independent edits, and ask which version to use for
incompatible changes. Clear the conflict only after verifying the merged
workbook and recording the new digest of the retained superseded copy.
If the pointer is missing or broken, adopt a sole matching workbook. With
multiple candidates, use the same conflict procedure before selecting one.

PDF is a final export after Stage 3. Create DOCX only when explicitly requested.
Keep the editable workbook as the source for later updates.
