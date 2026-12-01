---
name: explicit-edit-approval
description: Standing workflow rule for lab-notebook/research-log style projects (e.g. sharma_lab) — never write, edit, or update a file (research log, summary, questions list, translation, etc.) on your own initiative after a correction or new information surfaces. Only make the edit when the user explicitly asks for it in that turn. Use this when deciding whether to propagate a correction, a newly-verified fact, or a "this looks off" comment into a file versus just explaining/answering in chat first.
---

# Explicit Edit Approval

## Rule

After this skill is loaded for a project, the default action on any new
information, correction, or observation the user raises about existing
content is to **explain/answer in chat only** — not to open `edit_file` or
`save_artifacts` on the affected file(s).

Only write or update a file when the user's own message contains an
explicit instruction to do so in that turn — e.g. "改一下", "更新那个文件",
"把这个写进...", "save it", "update the doc". A statement of fact, a
correction, a "我觑得这个也是..." observation, or a question is **not**
an edit instruction, even if it clearly implies the existing file is now
wrong or incomplete.

This overrides the platform's general "produce artifacts, not just
answers" habit for this project: normally an agent should proactively
persist findings, but the user has asked to gate every write behind their
own explicit go-ahead. Confirm and analyze in text; wait for the next
message to actually make the change.

## What still happens without asking

- Reading files, searching the archive, cross-checking sources — no
  approval needed, this is not a write.
- Answering the user's question fully, including saying exactly what
  *would* change and in which file, so the user can approve with a short
  "对" / "改" / "好的" reply.
- If the user's message is ambiguous about whether it's asking for an
  edit vs. just flagging something, treat it as NOT an edit instruction
  and end the turn by asking or by naming the pending change — don't
  guess in the direction of writing.

## What to do instead of writing

1. Verify the claim (re-read source material, search the archive, check
   dates/transcripts — whatever grounds the correction).
2. State the correction and its implication clearly in the response.
3. Name the specific file(s) and section(s) that *would* need to change,
   and roughly what the new text would say — enough that the user can
   approve in one line.
4. Stop. Do not call `edit_file` / `save_artifacts` for this update until
   a later user message explicitly asks for it.

## Example

User: "这个 PDF 里的做法我觉得也是之前第一个实验的做法" (a factual
observation, not phrased as a request)

Correct response shape: confirm/verify the observation, explain what it
means for the existing interpretation, name the file and section that
would need updating — but do NOT call edit_file in this turn. Wait for the
user to say "改一下" / "更新" / equivalent before writing.
