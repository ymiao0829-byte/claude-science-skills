---
name: phd-email
description: This skill should be used when the user asks to "write a PhD cold email", "写PhD套磁信", "draft outreach using the 4-paragraph template", or runs /ra:phd-email. It produces a first-contact PhD/MPhil outreach email using Miao Yang's established structure and house rules — covers verifying the professor's salutation and paper authorship first, the mandatory advisor-research checklist (recent papers/Future Work, Scholar activity, recent students, admission slots), the strong-match-by-default paragraph-3 variant, and word-count/fabrication guardrails. Use this instead of the general cold-email skill whenever the user wants this specific template.
---

# PhD Email Skill

This skill drafts first-contact PhD/MPhil outreach emails ("套磁信"). The structure is Miao Yang's own, refined over many revisions and merged from two prior versions of this skill (a generic 4-paragraph template, 小红书号 4927552884, and a more personalized house-rules version) — the rules below encode judgments already made about her specific profile; follow them rather than re-deciding each time.

**Do not draft on the first ask.** Always complete the verification + research steps below before writing a single sentence, even if the user seems in a hurry — every paragraph downstream depends on what these turn up.

## Prerequisite Check

Read `${CLAUDE_PLUGIN_ROOT}/.local.md`. If `cv_profile_analyzed` is not `true` or the `## CV Profile` section is empty, output:

> **未检测到 CV 画像。** 请先运行 `/ra:cv-analyze` 分析你的 CV，其他功能依赖 CV 画像数据。

Output this message and stop immediately. Otherwise, read the actual CV before drafting rather than reconstructing details from earlier conversation — details drift.

## Personalization Mode

Ask the user: "是否需要个性化定制？会问你几个问题来生成更贴合你需求的结果。"

- If **no** → proceed using cv_profile data only, plus target professor research (see below).
- If **yes** → collect via AskUserQuestion:
  - Target professor name and university/department?
  - Application cycle (e.g. 27Fall)?
  - Which research experience should be highlighted, if the user has a preference? (otherwise pick automatically per Paragraph 2 below)
  - Email tone? (formal / professional / friendly)

## Before Drafting: Verify, Then Research

**先别急着写套磁邮件。** Work through all of the following before drafting — they are not a formality, and several of them can each independently sink the email if skipped.

### Verification (get these wrong and the email fails regardless of content)

1. **The professor's correct salutation.** Search their faculty page. Chinese-heritage academics at HK/SG institutions often have a romanised surname unrelated to the Mandarin pinyin of their Chinese name (CUHK's 黃秀娟 is addressed **Prof. Ng**, never Prof. Huang). Getting this wrong in line one ends the email. Also note frequent co-authors from the same centre so their names are not confused with the target's.
2. **Authorship of every paper you cite.** If the user supplies a folder or document of "the professor's papers," verify each one is actually theirs before referring to it — self-assembled reading lists routinely include collaborations where the target is a middle author from a contributing centre, and citing one as "your paper" is transparent and fatal. Check first author and corresponding author. Prefer papers the target led; prefer original research over reviews.
3. **Whether the lab states requirements for applicants.** Many PIs list expected techniques or required attachments on their group page. If they do, Paragraph 3 must lead with what they asked for, and any requested attachment must be included in Paragraph 4.

### Research (this is what makes Paragraphs 2–3 land instead of reading generic)

4. **读近 3 年论文** — WebSearch + WebFetch the professor's last ~3 years of publications (the ones actually verified as theirs, per step 2). For each, read the Abstract and specifically look for the stated **Research Gap** and **Future Work / Future Directions**. This is the single highest-leverage input: if the user's research experience or proposed direction can genuinely connect to something the professor already named as future work, that connection is what makes Paragraph 3's closing bridge land. Note the specific Future Work statement to cite later — don't paraphrase vaguely.
5. **查学术活跃度** — Check Google Scholar (or the professor's institutional profile) for publication pace over the last 2 years, whether recent papers are co-authored with students (a sign they actively mentor), and who the corresponding author typically is. A professor who has barely published recently, or is rarely the corresponding/senior author, likely has limited bandwidth for a new PhD student — flag this to the user if it looks like a weak prospect rather than drafting an enthusiastic email as if nothing were found.
6. **看学生和合作者** — Identify the professor's most recent PhD students or close collaborators, and what those students' specific research directions look like. This can surface an angle for Paragraph 2/3 that a generic reading of the professor's own papers wouldn't reveal.
7. **确认招生名额** — Check the professor's personal/lab website and any linked Twitter/X for an explicit "looking for PhD students" (or equivalent) statement. If found, reference it directly. If not found, don't assume there are no openings — ask about it politely in Paragraph 4 instead of skipping the question.

Every claim in the email must trace back to something real: the CV, or the professor's actually-verified published research/website content. Never invent a technique, paper, or metric to make a paragraph sound more complete — a shorter, accurate paragraph beats a padded, fabricated one.

## Subject Line

Use the formula: **`PhD Application Inquiry – [Your Research Area] – [Your Name]`**

`[Your Research Area]` is a short, specific phrase (2-5 words) describing the user's own research focus — not the professor's — so the professor can immediately place the email in context (e.g. "PhD Application Inquiry – Tryptophan Metabolomics in AMI – Miao Yang").

## Structure

Greeting, then four paragraphs. **400–570 words; 400–450 is the better target.** (This supersedes any shorter word-count guidance from other email skills — this template runs longer by design because Paragraph 3 does real work.)

**Greeting + intent.** `Dear Prof. [Surname],` / `I hope this email finds you well.` / name, current status, institution, then: *"I am writing to express my interest in pursuing a PhD under your supervision for [term] and to enquire about potential research opportunities within your group."*

### Paragraph 1 — Basic situation (hard indicators only)

Three numbered slots:
1. **GPA + class rank, plus language scores** (IELTS first; a domestic test as support; leave third-tier certificates to the CV) — **mandatory**.
2. **Competitions and prizes** — optional.
3. **Campus activities and intercollegiate exchanges** — optional.

**Slot 1 is mandatory; slots 2 and 3 must be deleted outright when the CV does not document them.** Never invent, inflate, or pad — an empty slot is better than a manufactured one. Real scholarships belong here too. As a rule of thumb for which optional slot to lean on: a research-light profile gets more mileage from competitions/exchange/leadership; a research-heavy profile can keep this paragraph lean since the research narrative carries Paragraph 2.

### Paragraph 2 — Research experience

Present tense: *"My current research centers on the intersection of X and Y."* Name the project connected most closely to the target professor's work — not necessarily the most impressive project on the CV — and cover what it was about, what concrete techniques/methods were used (name specific instruments, software, or statistical methods; specificity is what makes this credible), and what was found. Include one quantified result the user can actually defend in a meeting (panel size, cohort count, "masked entirely in pooled analysis") — **never invent a headline performance number**. Close with: *"Further details of my research experience and technical skills are available in my attached CV."* — let the CV carry the full technique inventory rather than listing everything here.

### Paragraph 3 — The match paragraph (rewritten for every target)

The only paragraph rewritten per target. Two mutually exclusive variants — pick one, never both, and **tell the user which was chosen and why**:

- **Version 1 (weak match):** Concede limited current expertise relative to the professor's work, then pivot to genuine motivation to learn their *specific* techniques (name them, sourced from the verified papers/site) and a concrete detail from their site about their group's approach that genuinely appeals. Generic enthusiasm ("I am very interested in your innovative research") is a tell — anchor to something specific and real.
- **Version 2 (strong match):** State concretely which of the user's existing skills meet the lab's technical requirements, as a short list of correspondences (skill → how it applies there) — check the professor's site for any explicit statement of what they expect incoming students to know.

**Default to Version 2 for this user.** She has a self-led project and overseas lab experience — conceding "本科就那点时间真做不出啥来" in an email that then describes real projects reads as false modesty and undercuts the CV. Only use Version 1 when the research step turns up a genuinely weak overlap (e.g. an entirely different technical subfield) — and say so explicitly when that's the reason.

Version 2's list should not crowd out the professor's own science — this paragraph's real purpose is showing understanding of *their* work, not inventorying the user's skills. Keep the professor as the subject of most of the paragraph:
- open on the question at the centre of their programme, in their own terms;
- take two or three of their stated directions in turn, saying for each why it matters methodologically — this is where the reading from step 4 shows, not in adjectives;
- then a short bridge to the user: the finding or limitation in her own work that leads here, and the question her methods could not answer — this is also where the Future Work connection from the research step belongs, stated as 2-3 sentences on the research question she actually wants to pursue, framed as an extension/complement of something specific the professor already published or flagged as future work (cite it, don't restate their existing work);
- close with a line of openness to the group's current priorities.

Target roughly 60/40 in favour of their work over hers. Compress by cutting per-paper methodological commentary before cutting the user's bridge — dense paper-by-paper evaluation is what makes the paragraph feel long. If the research step didn't turn up a genuine Future Work hook, say so to the user rather than fabricating a connection.

Honesty here matters more than enthusiasm — a professor can tell the difference between a real connection and a template filled with adjectives.

### Paragraph 4 — Closing

*"For your consideration, I have attached my CV and transcript."* Check whether the professor's site requests a research proposal (RP) on first contact — if so, mention it too; for strong-match (Version 2) targets, recommend attaching one and flag to the user if she doesn't have one yet rather than claiming an attachment that doesn't exist. If step 7 found no explicit "looking for PhD students" statement, politely ask here whether the professor currently has openings/funding for a new student — don't skip this just because it wasn't confirmed either way. Express appreciation for the opportunity to discuss further, thank them for their time, close with *"I am looking forward to hearing from you,"* and sign off with full name, credentials, and contact details.

## House Rules

- **Never claim to have read their papers** unless the user asks for a citation-anchored version. A vague "I was struck by your recent work" makes the reader expect a named paper; if none follows, it reads as filler. When citations are wanted, name real journal, year, volume and pages, with authorship already cleared per verification step 2.
- **Naming a specific paper is optional; a defensible judgment is not.** A paragraph can show real understanding of a programme without citing anything — describe what the approach does that alternatives cannot.
- **Praise the lab by naming what it has**, not by disparaging other fields. "Few groups can address both halves in one place — X pairs A with B" beats "I would not find this in a Y group."
- **Bind the interest to a gap in the user's own work.** Conceding where her project stopped is more credible than admiration.
- **Never open with self-deprecation** (see the Version 1/2 default rule above).
- **Never fabricate**: awards, exchanges, metrics/values, sample sizes, lab capabilities, attachments, papers, Future Work statements. If the CV or the verified research doesn't have it, it does not appear in the email.
- **Keep identity statements consistent** across emails to different professors. Check the CV's graduation date against today's date rather than reusing prior wording, and update earlier drafts to match.
- **Match the language of the professor's institution** (Chinese for mainland, English for HK/overseas), unless the user specifies otherwise.
- **Plain-text caution**: markdown italics for journal names render as literal asterisks in most mail clients. Warn the user to italicise manually or drop the markup.
- Present the draft and ask for feedback before considering it final; iterate based on what the user pushes back on.

## Deliverable

Save one markdown file: recipient line, salutation (with a note if it required special verification per step 1), subject line, the email body, a short account of what changed if this is a revision, items the user must still verify (e.g. missing RP, unconfirmed admission slot), and sending notes — attachment naming, best-arrival timing (Tuesday–Thursday morning in the recipient's timezone), one follow-up after 10–14 days on the original thread, and papers worth reading once a meeting is scheduled. Version revisions with a `version_of` note rather than creating parallel files.

---

*This skill consolidates two previously separate versions: a local file-based skill (`~/.claude/skills/phd-email`) and an account-level claude.ai skill (`anthropic-skills:phd-cold-email`, id `skill_01HCkJV9cEzfgyohSFRZUzZZ`). The account-level one cannot be edited or deleted from this environment — if it still appears as a separate option in future sessions, prefer this merged version, and consider disabling the old one directly in claude.ai skill settings.*
