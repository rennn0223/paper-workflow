English | [繁體中文](README.zh-TW.md)

# paper-workflow

Let AI help with writing and reviewing a thesis or paper, while the author keeps the final say on research claims, design rationale and how the contribution is framed.

An academic writing and review workflow that preserves the author's intent, with reusable templates and decision records.

It is meant for authors writing a graduation thesis or conference paper who want to work with AI round by round. For example, if the draft says "may shorten waiting time", the AI can remove filler words; but changing it to "shortened", or deleting the inference altogether, requires the AI to state its reasons and wait for the author's decision. Rationale that has been clarified is saved alongside the manuscript, so the next revision round can pick up where the last one ended.

The workflow files, templates and demo manuscript are written in Traditional Chinese.

## Quick start

Open this directory in an AI editing tool that can read project files. Tools that support project instructions can start from [AGENTS.md](AGENTS.md); for other tools, tell them explicitly in your prompt to read [WORKFLOW.md](WORKFLOW.md) first. Reading, discussion and Markdown revisions need no packages. The formatting demo at the end needs Python 3.

1. **Try one review.** Paste the prompt below into a project chat. This exercise uses fictional data and can start straight from the existing files.

   > Start the paper workflow. Read WORKFLOW.md first, then practice reviewing with demo/draft.md. It is known that each of the two write methods completed ten records, with no timing. In the chat, give me a polished version that changes wording only, and list evidence questions separately. This round is content only; formatting is still to be verified.

2. **Simulate the author's reply.** Read the first round of edits and comments, then paste the text below. Compare with the [revised draft](demo/revised.md) and check whether "design rationale" and "measured results" are clearly separated.

   > I confirm the reason for using batch writes is to reduce the number of file opens. Shortening the waiting time is a research goal and has not been measured, so please keep "may". Revise accordingly, and list in the chat the decisions from this round that should be saved.

3. **Use it on your own manuscript.** Specify the manuscript version, scope of changes, research claims, where the evidence is, and either your school / department / degree / academic year or the conference / year / submission track. Provide the official template if you have one. Real manuscripts can live in your own working directory for the tool to read; each manuscript's decisions.md sits next to it. Next time you can say: "Continue from the last version, only shorten the methods section, and read this paper's decisions.md first."

## Writing and review rules

- **Apply the official template first.** Get the applicable version from the target school's or conference's author guidelines, and check submission stage, anonymity requirements, style, figures/tables and citations. When the version is unclear or rules conflict, note the open question; until the template is obtained and the output checked, formatting is marked as unverified.
- **Organize the argument before expanding.** Lead from the real problem, earlier attempts and their limits to the research goal; then explain the method and rationale, validation and results; and finally significance, contribution and limitations. Use the [outline template](templates/outline.md) to map each section's question, key message, evidence and transitions.
- **The author decides substantive changes.** Grammar, punctuation and filler words can be fixed directly. Anything touching stance, causality, strength, scope, interpretation of results, contribution framing or choices about core evidence keeps the original sentence, comes with a suggestion, and is applied only after the author confirms. This applies to weakening a claim too. Once the author explains their reasoning, the text is refined from their point of view and the decision is saved with the [decision template](templates/decision.md).
- **Clear wording, traceable evidence.** Explain what each term does the first time it appears, and keep conditions and uncertainty. Distinguish observations, hypotheses, design judgments and measured results. Following the [review template](templates/review.md), list the location, issue, basis, suggestion and whether an author decision is needed, grouped into must-fix, to-confirm and optional improvements.

## How the fictional example continues

| Stage | Where to look | Observable change |
|---|---|---|
| Draft and outline | [Draft](demo/draft.md), [outline](demo/outline.md) | The goal is shorter waiting time; record counts cannot answer a timing question. |
| First round | [Polished draft](demo/first-pass.md), [review](demo/review.md) | "May" is kept. The review also asks what "observed" is based on, and whether shorter time is a goal or a result. |
| Author reply | [Simulated decisions](demo/decisions.md), [revised draft](demo/revised.md) | Fewer file opens is written as the design rationale for batch writes; waiting time is still to be measured. |
| Resumed revision | [Shortened design section](demo/resumed.md) | The text is shorter but keeps the tentative tone, the goal and the confirmed design rationale. |

## Re-runnable check and scope

From the project root:

```sh
python3 demo/check_format.py
```

The [check script](demo/check_format.py) fills the revised draft into the [example template](demo/template.html), regenerates [formatted.html](demo/formatted.html), and verifies the title, the order of the two sections, the paragraph text, field filling, and the A4 / 25 mm margin / centered-title style settings. Run it in normal Python mode: the check uses `assert`, which is disabled in optimized mode.

The release candidate actually re-ran this command, and the output matched the bundled HTML. In a test copy with the margin changed to 12 mm, the same check fails. The table above shows writing behavior on one fictional manuscript; semantics, sufficiency of evidence and author decisions still need human judgment. Different models, real manuscripts, official Word/LaTeX templates and actual printed pagination have not been verified.

## Content sources

The workflow and blank templates are organized from rules set by the author; the demo text and HTML test template are this project's fictional example. The check script imports only the Python standard library. This version includes no third-party papers, research data or official submission templates. For a real manuscript, get the template from the target institution's official guidelines, record its source and applicable version, and follow that source's terms for reproduction and distribution.

## License

The workflow, templates, fictional demo and check script are licensed under the [MIT License](LICENSE).
