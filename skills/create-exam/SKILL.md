---
name: create-exam
description: Create a printable LaTeX practice exam that matches supplied past or sample papers, including solved copies.
---

# Create a practice exam

If no paper is available, invite the user to upload one. A solved copy is enough if it contains the questions. Course materials and scope notes are optional.

## Learn from the papers

Read the questions and inspect the rendered pages. Use the most comparable papers to judge what belongs on this exam, how it reads and how it looks. Follow the user’s instructions and current course guidance where they differ from past practice.

Compare what students actually have to do across papers. Use solutions to understand the reasoning expected. Count different copies of the same assessment once when judging how often something appears.

## Choose and adapt questions

Coverage comes first. Only impose a time, mark or question limit if the user requests one. A past paper’s length and duration describe that sitting. Leave the practice paper untimed by default.

Before drafting, privately list what students must be able to do across the stated scope. Use the papers to infer scope where needed. Prioritize recurring tasks and check that every distinct in-scope skill is actually exercised.

Keep the paper compact by sharing a setup across related parts and cutting redundant practice. Add a question when a gap remains. Before delivery, match each skill to the work a student must do to earn credit. Fill gaps and flag any that remain.

Unless the user asks for repeats, give students fresh work at a familiar level of difficulty. Let the examples guide how much to vary. Ask whether someone who remembers the old answer still has to think, and whether someone prepared for the original could reasonably solve the new question with what they learned.

Match the examiner’s language and level of detail. Read the paper from the student’s perspective. Is it clear what to do with the information provided? Does the question leave the intended reasoning to the student?

Work through the finished questions independently. Revise any that test something unintended, rely on missing context or give away the answer.

## Produce the paper

Use LaTeX. Follow the samples’ layout and keep additions minimal. The bundled [build helper](scripts/build.py) can obtain a compiler if needed.

Compare the rendered PDF with the samples at print size. Check that students can comfortably read and complete the paper, and that the questions, marks and solutions agree.

Deliver the practice PDF and editable source. Include separate, briefly justified solutions by default. Keep generated files separate from the originals.
