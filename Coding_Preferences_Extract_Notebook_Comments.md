# 1. Source and context

This extract records coding preferences supported by one conversation about commenting an existing Python Jupyter notebook, `DS3000_Project_Group07_Stage1.ipynb`. The notebook belongs to a university DS 3000 group project on football player position classification. Its code loads and checks data, creates plots, splits the dataset, preprocesses features, trains classifiers, and compares validation results using pandas, NumPy, Matplotlib, and scikit-learn.

The environment shown is a local repository on Windows with PowerShell, which is context rather than a tool preference. The original presentation deadline is historical; the later correction explicitly prohibited mentioning the demo in comments.

The evidence is mainly explicit instruction and correction. The available sequence is:

1. **Initial notebook request** — The user requested extensive comments in code cells, specified a student voice and comment formatting, and asked for explanations of blocks and important lines
2. **First implementation** — The assistant reported 218 single line comments across 11 code cells
3. **File visibility followup** — The user asked why the comments were not visible and where to find them; the assistant confirmed the local file and suggested reopening it
4. **Density correction and user rewrite** — The user rejected the line by line approach, explained the desired balance, supplied an exact preferred revision, and banned references to the demo
5. **Second implementation** — The assistant reported reducing the comments to 76 and preserving executable code and other notebook content
6. **Current extraction request** — The user requested this downloadable Markdown evidence document, with confidence labels, scope, examples, and recorded uncertainties

There is no visible user approval of the second implementation or confirmation that either version ran successfully. The user's preferred example is direct style evidence; the assistant's revision is not an approved style standard.

The history supports this notebook task and its revisions, not preferences from other chats, projects, or unrelated repository files. Only this conversation and the attached extraction request are used as preference evidence.

**Evidence labels used throughout**

- **Explicit** — The user directly stated, corrected, or demonstrated the requirement in a preferred example
- **Strongly inferred** — Repeated interactions support the finding without a direct statement
- **Tentative** — Limited or indirect evidence suggests the finding

No finding below needs the Strongly inferred label. Most useful evidence is explicit; the few broader extrapolations are marked Tentative.

# 2. Highest-confidence preferences

The IDs below provide traceability for later sections and proposed rules. General findings are grounded in this notebook task; task-specific findings should not automatically become universal requirements.

| ID | Finding | Evidence label | Scope | Direct support |
| --- | --- | --- | --- | --- |
| C1 | Match comment density to complexity rather than commenting line by line | Explicit | General coding preference, expressed through this notebook revision | “If a block is relatively simple you can just explain what the block is” and “for complicated code doing specific things, that is okay to have lots of comments on it” |
| C2 | Explain meaningful blocks and important operations | Explicit | Project or task-specific requirement for notebook code coverage | “Comment on every block of code, and important lines and what they do” |
| C3 | Usually omit comments that merely restate print output | Explicit | General coding preference | “In general you don't need to explain what a print() is printing, the print function already is telling us what it is doing” |
| C4 | Keep each comment on one line | Explicit | Project or task-specific comment formatting requirement | “Never use more than one line for a comment” |
| C5 | Use restrained punctuation and no period at the end of a comment | Explicit | Project or task-specific comment formatting requirement | “Don't use lots of weird characters like -, :, <, > or periods at the end of the comment” |
| C6 | Use the voice of an experienced university student | Explicit | Project or task-specific requirement for comment tone | “write them like they are done by a university student (experienced, but not professional or expert)” |
| C7 | Keep comments consistent with the existing notebook style | Explicit | Project or task-specific consistency requirement | “Please keep the comments in line with whats already there” |
| C8 | Exclude references to the demo or needing presentation reminders | Explicit | Project or task-specific requirement for comments visible to an audience | “do not mention anything about the demo” |
| W1 | Restrict the commenting work to notebook code | Explicit | Project or task-specific editing boundary | “heavily comment the code (and only the code) in our Jupyter notebook” |
| W2 | Apply the density correction across the whole notebook | Explicit | Coding workflow or response-delivery preference for this revision | “Please redo all the comments to my specifications” |

The latest explicit density direction is C1. The initial request for heavy commenting does not override the later rejection of excessive comments. Nor did the initial request explicitly ask for a comment on every line.

# 3. Commenting and code documentation

## Coverage and purpose

**C1 and C2 — Explicit; general coding preference for density and task-specific requirement for coverage.** Use comments to identify meaningful blocks and explain important operations. A simple group of related checks can share one explanation. Keep more detail where code performs complicated or specific work. The correction supports selective detail, not removing nearly all comments.

The user named age and match-count checks as examples that do not each need their own comment. This concerned grouping explanations, not changing conditions. In the actual code, age and height checks flag zero or negative values, while the matches check flags negative values.

**C3 — Explicit; general coding preference.** Avoid narrating obvious output statements. A comment such as “Label the missing value check for the demo” was both redundant and audience-inappropriate. The requested replacement does retain `# Print missing audit`, so the evidence supports a default against redundant print explanations, not an absolute ban on any comment before `print()`.

**C1 — Explicit; general coding preference, illustrated by the user's rewrite.** One comment can cover `print()` and the following `display()` together. The user removed the separate explanation of `display(missing)`.

The task supports explaining what code does. It does not establish a universal preference for explaining only why rather than what. The user's retained missing-value comments describe concrete operations and a calculation, so behavior explanations are appropriate when useful.

## Detail, tone, and wording

**C6 — Explicit; project or task-specific requirement.** Use an experienced university student's voice rather than a professional or expert voice. This is a style request, not proof of the user's expertise or a ban on specific technical terms.

**C7 — Explicit; project or task-specific requirement.** Match the notebook's existing comment style.

**C9 — Explicit; project or task-specific example of concise wording.** The preferred rewrite shortens:

```python
# Convert the missing counts to percentages for easier comparison
```

to:

```python
# Convert the missing counts to percentages
```

This supports removing an unnecessary explanatory tail in this example. It does not establish that every purpose clause is unwanted; detailed explanations remain welcome for complicated code under C1.

## Length and visual formatting

**C4 — Explicit; project or task-specific requirement.** Each comment must stay on a single line. The user did not specify a character limit, editor width, or policy for automatic visual wrapping. There is no evidence for inventing an 80-character or 120-character rule.

**C5 — Explicit; project or task-specific requirement.** Avoid lots of punctuation such as `-`, `:`, `<`, and `>`, and omit periods at comment endings. The wording does not support a blanket ban on those characters inside executable code. It also does not clearly establish that any single use of those symbols in a comment is forbidden; the explicit objection is to using lots of them.

**C10 — Tentative; language-specific preference for Python comment appearance.** The preferred example uses standalone comments immediately above the relevant statements, one space after `#`, and an initial capital letter. Those features are directly observable in one user-provided example. They are a reasonable local pattern to follow, but not a confirmed universal ban on inline comments or lowercase comments.

Headers, banners, docstrings, and other undocumented conventions remain open questions in Section 10.

## Audience and presentation references

**C8 — Explicit; project or task-specific requirement.** Comments must not mention the demo or imply that the author needs reminders while presenting. The user explained that such wording “looks like I need the comments when I don't, they are just nice to have.”

The initial presentation context explained the request; it did not authorize putting that context into comments. A universal ban on all workflow context is not established.

# 4. Code organization and formatting

**C7 — Explicit; project or task-specific requirement.** Consistency with the existing notebook is supported for the new comments. The request did not authorize reorganizing code cells, changing section order, renaming variables, or restructuring functions.

**C11 — Tentative; language-specific preference demonstrated by the Python example.** The preferred snippet keeps the same assignments, calculation, output calls, and blank line structure as the rejected snippet. It changes comment wording and removes a redundant comment. This suggests making comment-only revisions in place rather than rearranging working statements, but the user did not separately state a general formatting policy.

Existing names such as `df_raw` and `FEATURES` are project code, not endorsed naming conventions. No broader organization or formatting policy is established. Section 8 preserves the exact example spacing.

# 5. Implementation style and complexity

**I1 — Tentative; project or task-specific interpretation of a comments-only request.** Preserve the existing executable behavior while revising comments. Both substantive user requests concerned commenting rather than changing the model pipeline, and the user's own rewrite preserves every executable line. This is a well-supported task boundary, but it is not a separately stated universal rule against refactoring.

Do not convert the retained implementation into general preferences:

- The grouping example involving age and match checks concerns comment density, not a request to alter validation conditions
- The missing-value example keeps the pandas calculation and its rounding unchanged, but that does not prove a general preference for method chaining or two-decimal rounding
- Permission to use more comments for complicated code does not establish a preference for complicated implementations
- The correction about `print()` concerns redundant commentary, not a request to remove diagnostic output

# 6. How I want coding assistance delivered

**W1 — Explicit; project or task-specific editing boundary.** Add or revise comments inside the existing notebook's code cells. “Only the code” excludes adding this commentary to the notebook's Markdown narrative. It does not imply that all future coding tasks must avoid Markdown documentation.

**W2 — Explicit; coding workflow or response-delivery preference for this revision.** Carry the correction through all the comments. The user supplied one missing-value block as an example and then requested a complete redo. Fixing only that example would not fulfill the requested revision.

**D1 — Tentative; coding workflow or response-delivery preference.** Make the edited file's location and access method clear. The user asked, “Why can't I see your comments in my notebook? Where are they and how do I get them?” This establishes an access problem, but not its cause or the user's viewer. Reopening was the assistant's proposed remedy, not a confirmed resolution.

**D2 — Explicit; task-specific delivery requirement for this extraction.** Provide a downloadable Markdown file named `Coding_Preferences_Extract_[short_topic].md`. This requirement applies to the evidence extract. It does not establish Markdown as the desired delivery format for runnable code or future notebook edits.

**D3 — Explicit; task-specific workflow requirement for this extraction.** Do not ask preference clarification questions during extraction. Record uncertainty for later consolidation. This is not evidence for never asking clarifying questions on future coding tasks.

The assistant reported preservation checks for code, Markdown, outputs, and metadata. These are assistant actions, not a user-requested testing policy. General delivery formats, accompanying explanations, setup instructions, and runtime verification remain unconfirmed.

# 7. Language and project-specific preferences

| Area | Supported finding and boundary | Evidence label and scope |
| --- | --- | --- |
| Python comments | Use the user's `# Comment text` example as a local visual pattern; no global ruling on inline comments or docstrings | C10 — Tentative; language-specific preference |
| Jupyter editing | Comment the existing code cells and apply the revision throughout the notebook | W1 and W2 — Explicit; project or task-specific requirement and coding workflow requirement |
| University project voice | Use an experienced student voice while explaining code accurately | C6 — Explicit; project or task-specific requirement |
| Visible project comments | Remove demo references and wording about needing presentation reminders | C8 — Explicit; project or task-specific requirement |
| Simple data checks | Give related straightforward validation checks a shared explanation | C1 — Explicit; general density preference illustrated by this data analysis task |
| Missing-value analysis | Retain useful explanations of counting and percentage calculation, while grouping output calls | C1, C3, and C9 — Explicit; preferred example in this notebook task |

The football dataset, model choices, feature names, validation metrics, and split proportions are project details. They are not general coding preferences. No evidence here concerns other programming languages, hardware projects, or other notebook frameworks.

# 8. Representative examples

## Example A — User-rejected missing-value comments

The user supplied this under “Current” while explaining what needed to change:

```python
# Count missing values in each column and put the counts into a table
missing = df_raw.isna().sum().rename("Missing values").to_frame()
# Convert the missing counts to percentages for easier comparison
missing["Missing %"] = (missing["Missing values"] / len(df_raw) * 100).round(2)
# Label the missing value check for the demo
print("Missingness audit:")
# Show both the count and percentage of missing values
display(missing)
```

**Evidence label and scope:** Explicit; project or task-specific rejection illustrating C1, C3, C8, and C9.

**What it demonstrates:** The problem was the unnecessary wording and separate output narration, including the demo reference. The user retained some comments in the preferred rewrite; this was not a rejection of every line of the block.

**Approval status:** Explicitly identified as the version to change. There is no separate user statement about whether this code ran successfully.

**Project boundary:** The variable names, pandas expressions, table headings, and rounding belong to the notebook. Their retention is not evidence for universal implementation rules.

## Example B — User-authored preferred rewrite

The user supplied this under “What I would do”:

```python
# Count missing values in each column and put the counts into a table
missing = df_raw.isna().sum().rename("Missing values").to_frame()
# Convert the missing counts to percentages
missing["Missing %"] = (missing["Missing values"] / len(df_raw) * 100).round(2)
# Print missing audit
print("Missingness audit:")
display(missing)
```

**Evidence label and scope:** Explicit; project or task-specific preferred style example. Its visual details provide the limited language-specific evidence marked Tentative under C10.

**What it demonstrates:** Keep useful descriptions of the count and calculation, shorten the percentage comment, remove the demo reference, and use one output comment for both `print()` and `display()`. All three comments occupy single lines and omit terminal periods. They appear above statements with one space after `#` and an initial capital letter.

**Approval status:** The user directly proposed this style. It is stronger evidence than an assistant-generated revision receiving no response. It is not a user report of successful execution or approval of a complete revised notebook.

**Project boundary:** Retaining `.round(2)` does not establish a general rounding preference. Retaining `# Print missing audit` makes it inappropriate to interpret C3 as a total ban on print-related comments.

## Example C — Rejected density across the notebook

The user's correction began:

> Okay you commented on every single line which isn't okay. This is way too many comments!!

They then clarified:

> Meanwhile for complicated code doing specific things, that is okay to have lots of comments on it.

**Evidence label and scope:** Explicit; general coding preference expressed through this revision, C1.

**What it demonstrates:** Choose density according to complexity. The assistant's reported 218-comment version was too dense for this notebook. The subsequent reported 76-comment version received no direct user evaluation in the available history. Neither number is a target, maximum, or preferred ratio for future work.

# 9. Patterns to avoid

| Rejected pattern | Supported replacement | Evidence label and scope |
| --- | --- | --- |
| Adding a separate explanation to nearly every straightforward statement | Explain a simple block once and reserve extra comments for specific or complicated operations | C1 — Explicit; general coding preference |
| Separately narrating every age, height, or match-count check | Use one explanation for the related validation block | C1 — Explicit; general density preference illustrated in this task |
| Restating what an obvious print label already says | Usually omit that comment or group a short output block where useful | C3 — Explicit; general coding preference, with the exception shown in Example B |
| Explaining `display(missing)` separately after an already commented print call | Let the shared output comment cover both statements | C1 and C3 — Explicit; project or task-specific preferred example |
| Adding “for the demo” to code comments | Explain the code without referring to the presentation or the author's need for reminders | C8 — Explicit; project or task-specific requirement |
| Long comment explanations spread over multiple lines | Keep each comment on one line | C4 — Explicit; project or task-specific requirement |
| Lots of decorative or symbolic punctuation and periods at comment endings | Use the restrained punctuation requested for this notebook | C5 — Explicit; project or task-specific requirement |
| Fixing only the sample block after a notebook-wide correction | Apply the updated density and wording requirements throughout | W2 — Explicit; coding workflow requirement for the revision |

# 10. Conflicts, uncertainties, and open questions

1. **Heavy commenting versus excessive density.** Preserve broad coverage with detail proportional to complexity. The latest explicit correction governs density. The first request never asked for a comment on every line.

2. **Print comments have an exception.** The preferred `# Print missing audit` limits the general correction against obvious print explanations. The precise boundary is undefined.

3. **No approved final notebook is visible.** The count of 76 is an assistant report, not an endorsement or ideal comment ratio.

4. **Placement is demonstrated, not mandated.** The example supports above-code comments locally. Inline comment preferences are unknown.

5. **Formatting limits are incomplete.** Character limits, automatic wrapping, acronyms, other punctuation, and exceptions for necessary notation were not discussed.

6. **Other documentation conventions remain unconfirmed.** Function and file headers, parameters, returns, docstrings, banners, units, hardware connections, assumptions, and tuning notes were not discussed. The comment punctuation and single line instructions do not establish all of these conventions.

7. **Scope of the student voice is uncertain.** Its use outside these comments is unconfirmed.

8. **Comments-only scope is not a universal ban on rewrites.** Preservation is suggested for this task, not for all future changes.

9. **Delivery difficulty has no confirmed cause.** It does not prove a preference for downloads over direct edits.

10. **No runtime or testing preference was confirmed.** Distinguish assistant verification reports from user-approved functionality or requested testing practices.

11. **The extraction's rules are task-specific.** Its Markdown format, filename, no-clarification instruction, and evidence labels are not universal code delivery rules.

12. **Most implementation style remains unknown.** Import and section ordering, naming, indentation, code line length, configurable values, file layout, abstractions, reuse, dependencies, error handling, state, timing, concurrency, logging, performance, and maintainability tradeoffs cannot be recovered as preferences from this task.

# 11. Proposed rules for the future master guide

## Confirmed instructions, with their scopes retained

1. **General commenting density:** Explain straightforward related code as a block rather than commenting every line; use more detail for complicated or specific operations — C1, Sections 2–3 and Examples A–C
2. **General output commentary:** Usually omit comments that merely repeat a print statement; a short comment covering an output group can still be appropriate — C3, Sections 3 and 10 and Example B
3. **For notebook commenting work like this:** Cover meaningful blocks and important operations without translating that requirement into a fixed comment count — C1 and C2, Sections 2–3 and 10
4. **For this requested comment style:** Keep each comment on one line, avoid lots of symbolic punctuation, and omit periods at the end — C4 and C5, Section 3
5. **For this student project voice:** Write comments like an experienced university student and keep them consistent with the existing notebook — C6 and C7, Sections 3–4
6. **For comments visible in this project:** Do not mention the demo or needing reminders while presenting — C8, Section 3
7. **For concise wording:** Remove unnecessary tails when the shorter wording already explains the operation; retain extra explanation where complexity warrants it — C1 and C9, Section 3 and Example B
8. **For this revision workflow:** Apply the user's correction across the notebook, not only to the block used as an example — W2, Section 6
9. **For a code-only commenting request:** Keep the added comments inside the notebook's code cells — W1, Sections 2 and 6
10. **For this extraction only:** Deliver the requested Markdown artifact, record uncertainty, and do not ask preference clarification questions — D2 and D3, Section 6

## Provisional suggestions pending confirmation

1. **Python comment appearance:** Follow the supplied example with an initial capital, one space after `#`, and a standalone comment above the relevant code; do not treat other placements as forbidden — C10, Section 3 and Example B
2. **Comment-only edits:** Preserve executable statements and existing organization while revising comments, unless a code change is separately requested — C11 and I1, Sections 4–5
3. **Edited notebook access:** Provide a clear file link or location and, when relevant, explain how to view the saved revision — D1, Section 6

These provisional suggestions are not confirmed universal preferences. The unsupported areas listed in Section 10 should remain open for later consolidation rather than being filled with generic coding advice.
