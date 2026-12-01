---
name: interview-ppt
description: This skill should be used when the user asks to prepare a PhD interview deck, professor meeting slides, research presentation PPT, slide-by-slide speaking notes, or to reorganize project materials into interview-friendly slides. It structures CV, project files, and supervisor fit into a concise academic presentation for professor meetings and formal interviews.
---

# Interview PPT

## 1. Goal

This skill organizes application materials into a professor-meeting or research-interview slide deck.

It focuses on:

- deck outline
- slide-by-slide English content
- short speaking notes
- restructuring projects into interview-friendly logic
- optional visual suggestions, image prompts, or direct image generation when explicitly requested

It does **not** need to generate a `.pptx` file unless the user explicitly asks for file creation.

## 2. Context Sources

Use the following sources in this order:

1. `${CLAUDE_PLUGIN_ROOT}/.local.md`
2. The user's CV, resume, project PDFs, screenshots, or notes
3. Current web search results if the user asks for supervisor-fit content or if recent professor information matters

If the user has not run `/ra:cv-analyze` but has already provided enough materials in the current conversation, continue directly instead of blocking.

## 3. First Decision: deck mode

Identify the intended deck mode. If the user does not specify, infer from context:

- `meeting`: first contact, supervisor meeting, informal academic discussion
- `formal-interview`: PhD interview, scholarship interview, panel interview
- `project-presentation`: focused explanation of selected projects

If uncertain, default to `formal-interview`.

## 3.1 Visual generation mode

Decide visual mode before writing the deck. Use this priority order:

1. explicit switch in the current request or `$ARGUMENTS`
2. explicit natural-language request to generate visuals
3. default fallback

Supported explicit switches:

- `visuals:on`
- `visuals:off`
- `with-visuals`
- `no-visuals`

Rules:

- If the user explicitly asks to "also generate the visuals", "make the figures too", "create images for the slides", or similar, set visual mode to `on`.
- If the user explicitly disables visuals, set visual mode to `off` even if visuals are mentioned elsewhere.
- If neither a switch nor a clear request is present, default to `off`.
- When visual mode is `on`, use any image-generation capability available in the current host. If image generation is unavailable, fall back to image prompts plus layout guidance.
- Reuse existing user-provided images, screenshots, charts, or diagrams before generating new ones.
- Unless the user explicitly asks for visuals on every slide, generate visuals only for the 1 to 3 slides where they materially improve the presentation.

## 4. Standard Workflow

### 4.1 Build the deck strategy

First determine:

- target professor or program
- interview language
- strongest 2 to 4 projects or experience blocks
- whether the user needs only content, or content plus speaking notes
- whether visual mode is `on` or `off`

Then propose a compact deck structure. Prefer concise academic decks rather than CV-like slides.

Typical sections:

- Who I Am
- Awards / Skills
- Research & Project Experience
- Teaching / Industry Experience
- Research Fit
- Potential PhD Directions
- Closing / Q&A

### 4.2 Restructure project material

For project slides, do not simply repeat documentation sections such as background / aim / summary.

Prefer interview-friendly structures such as:

- Objective / Process / Outcome
- Problem / Method / Result
- Goal / Key Design / What I Learned

If the user wants clearer presentation logic, prioritize:

- 2 objectives per project
- 1 slide per objective
- each slide contains what was done, how it was done, and what was achieved

### 4.3 Write slide content

For each slide, provide:

- slide title
- concise English bullets that can be pasted into PPT
- optional layout suggestion when useful

The wording should be academic, direct, and easy to speak aloud.

### 4.4 Write speaking notes

If the user asks for speaking notes, write short, natural English scripts.

Default speaking-note style:

- 20 to 40 seconds per slide
- simple sentence structure
- suitable for professor meetings
- not overly polished or theatrical

### 4.5 Visual support

If visuals are helpful and visual mode is `off`, suggest one of:

- what type of figure should appear on the slide
- an image-generation prompt
- a simple diagram structure

If visual mode is `on`:

- generate the image directly when the host provides image-generation capability
- otherwise provide a clean image-generation prompt plus slide placement guidance
- by default, prioritize high-value slides such as project explanation, system architecture, process flow, or research-fit transition

For project visuals, prefer:

- process flow
- data / component relationship
- technical highlights
- scene / application concept

## 5. Research-fit slides

When the deck includes a supervisor-fit section:

1. identify the professor's research themes
2. match them to the user's background
3. avoid generic praise
4. make the transition from past projects to future PhD direction feel natural

Good fit slides usually answer:

- why this professor
- why this user
- what research bridge already exists

## 6. Future-direction slides

If the user asks for future research interests, avoid generic keyword-only lists.

Prefer 2 to 3 mini-proposals with:

- direction title
- short problem statement
- possible methods

If the user wants the slide shorter, compress each item into:

- one-line direction
- one-line methods

## 7. Output rules

Prioritize high-value output in this order:

1. deck outline
2. final slide text
3. speaking notes
4. generated visuals when visual mode is `on`, otherwise visual suggestions

When the user is already editing a deck, do not regenerate the whole presentation unless asked. Focus on the specific slide or section being revised.

## 9. Reference Deck Structure — Validated Pattern

This structure was built and iterated with a real user (medical-school applicant, HK MPhil/PhD interview) and worked well in practice. Use it as the default skeleton for `formal-interview` mode instead of inventing a new outline each time — adapt slide count to how many project/experience blocks the user has, but keep the sequence and per-slide logic.

**Slide sequence:**

1. **Cover** — name, one-line research-identity subtitle (not just a degree title), home institution, target supervisor + institution.
2. **About Me** (30-second self-intro) — two-column: left = compact facts card (education, language scores, awards); right = a numbered N-stage narrative arc (e.g. "1 Wet-lab foundation → 2 Independent analysis pipeline → 3 Molecular mechanism validation") that gives the whole CV one throughline instead of a flat list.
3. **Research/Career Trajectory** — one card per major experience laid out as a horizontal timeline, each card: date range, title, role, 2-3 highlight bullets. Close with a single-sentence synthesis under the cards (e.g. "tissue → population → molecule — a progression toward independent research").
4. **Why This Direction, Why This Lab** — the user's research-interest statement as a callout, then a bridge table matching the target supervisor's *specific* grant/paper/methodology to the user's *specific* experience, row by row (not generic "I'm interested in your field" language). Naming the actual grant number or paper title here is what makes this slide land.
5–N. **One slide per project**, titled `Project X — Why, What, and What I Found`. Do not split a project across a theory slide and a results slide — compress into three parallel sections on one slide:
   - **WHY** — the literature/motivation gap that justifies the project, 2-3 bullets max.
   - **WHAT I DID** — dataset(s)/model + method pipeline, compressed to what a listener needs to follow the finding, not a full methods section.
   - **WHAT I FOUND** — the headline finding first, then supporting evidence, then an *honest caveat* if the data has a real limitation (null result, small n, project cut short). Volunteering the caveat unprompted reads as maturity, not weakness — always include one if it exists.
   Only split a project into two slides if the background theory is genuinely dense (e.g. an unfamiliar biological pathway the interviewer needs primed) — see the constraint in §4.2 workflow; default to one slide.
6. **How I Understand MPhil / PhD** (or equivalent program-structure slide) — a two-column comparison (duration / goal / milestone / output) closing with one sentence stating how the user personally understands the transition milestone (e.g. qualifying exam) — this is the payoff line, not the table.
7. **Why Me — Value, Strengths & Growth Areas** — 3 numbered strength cards (not a generic list — each tied to actual evidence from the projects already shown), then a "growth areas" callout with 1-2 honest gaps framed as "stage I'm at" rather than deficiencies. This content is inherently personal — always flag to the user that it's a draft inference from their CV profile and needs their own confirmation before use, never present it as settled.
8. **(Closing, when requested) Mini research-proposal slides** — one per key project, "what I'd do next": a concrete next experiment/analysis, not a vague aspiration. Pull directly from the user's own prior notes/proposals if they exist (e.g. an old interview-prep document) rather than inventing a new direction — a self-authored future plan is more credible than one written for them.

**Design system that paired with this structure** (reuse when the user wants an actual file, not just content):
- Palette: one dominant dark navy (e.g. `1E2761`) + a light-navy accent (`3B4B8C`) + ice-blue tint (`CADCFC`) + off-white card fill (`F4F6FC` / `EEF2FC` for the "payoff" card in a pair) — dark cover slide, light content slides (sandwich structure).
- One repeated motif: numbered circular badges for anything sequential/progressive (the About Me arc, the Trajectory timeline). Don't introduce a second motif.
- Never use accent stripes/bars or title underlines (reads as AI-generated). Use card background tint or drop shadow to set sections apart instead.
- A recurring "honest caveat" box (white background nested inside a tinted card) for null results, unfinished follow-ups, or open questions — this became a signature move across every project slide and consistently reads well; keep using it whenever a project has a real limitation.

## 10. File Generation Environment Notes

Section 1 says a `.pptx` is not generated unless requested — when it *is* requested, hand off to the pptx-generation skill/workflow, but the following environment specifics were discovered the hard way in this sandbox and are worth checking again first, since they cost significant time when hit blind:

- `pptxgenjs` is often **not actually preinstalled** despite skill documentation saying so — `npm install pptxgenjs` in the working directory before requiring it.
- The system default `python3` may be too old (e.g. 3.9) for the pptx skill's own `validate.py` (which uses a 3.10+ `match` statement) and for its `scripts/office/soffice.py` wrapper. Check for a newer interpreter (e.g. `/opt/homebrew/bin/python3.12`), make a venv, install `python-pptx lxml defusedxml Pillow markitdown` into it, and call the *system* `soffice --headless --convert-to pdf` directly rather than the wrapper script if the wrapper errors.
- In zsh, `rm -f glob*` errors out (and aborts the whole command) if nothing matches — don't prefix screenshot regeneration with a defensive `rm`, just overwrite via `pdftoppm`.
- If the generation script lives in a scratchpad/temp directory rather than the user's project folder, **copy the output file to the user-visible project folder after every rebuild** — regenerating in the scratchpad alone is invisible to the user. Keep the generator script itself as the source of truth and re-run it for edits rather than hand-patching the `.pptx`.

## 11. Constraints

- Do not turn slides into long paragraphs.
- Do not copy the CV directly into PPT bullets.
- Do not fabricate publications, methods, datasets, results, or professor interests.
- For current professor information, prefer live verification over memory.
- Keep the deck interview-oriented rather than thesis-defense-oriented.
- Do not generate decorative visuals that add style but no explanatory value.
