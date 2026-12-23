# Targeted S3 source audit for lead reviewer

Date: 2026-12-22. Internal author1 same-model audit, authorized by user. Scope: F006, F022, F025, F036, F044, F048, plus subsequent F008 publication/version correction. No other reviewers, keys, original review repository, ROB/E2/E1 item lists or outcomes were consulted. Existing root outputs and frozen S1/S2 were not changed. Outcome/gain numbers are deliberately omitted. Line references use supplied plain-text files; publication-version PDF pages refer to physical PDF pages.

Rules: fulltext_instructions_v2.md C-2/C-3/C-5/C-7; frozen codebook C-7 through C-11; row_grain_ruling_v1.md self-run MAS comparators. A source is eligible because of a demonstrated content-adjudicating MAS arm, not its label. Proposed system and independently rerun comparators must both be checked.

| Item | Audit recommendation | Qualifying arm / first exclusion | Main evidence |
|---|---|---|---|
| F006 / D037 | exclude | X1; timing caveat below | Sec 2.2 and 3, TXT 124–188 |
| F008 / D153 | exclude from formal set on available accepted-era evidence; version uncertainty remains | X2 for project-linked workshop-era report; do not describe study as preprint-only | Early project PDF Sec 4 pp 6–7; App D p 27; later D153 differs |
| F022 / D131 | exclude | X5 | Sec 4, Fig 1–2, Appendix 7 and Table 2 |
| F025 / D109 | exclude | X1 under frozen C-7/C-8 | Sec 2–2.2; RxQA methods; App A.11 |
| F036 / D048 | include | PrismPrompt expanded expert deliberation | System Design/Decision Maker; MedQA experiment |
| F044 / D082 | exclude | X2, not X1 | Appendix F.2 self-run MAS; benchmark remains open diagnosis |
| F048 / D119 | include; published | Self-run MDAgents comparator | Appendix C.1 and Table 1; PMLR accepted PDF confirms |

## F006 — MARC

The default biomedical QA configuration is not content-adjudicating MAS. Sec 2.2 (TXT 124–160) instructs the evidence agent not to conclude; the reasoner issues the verdict; the last agent only extracts that verdict unchanged. Sec 3 (179–182) maps this three-agent pipeline to PubMedQA/MedQA. This is evidence provision followed by single reasoning and output formatting, hence X1 under C-2/C-7.

Important correction to a simplistic exclusion: the extended radiology configuration explicitly has a fifth evaluator of the full generated report against reference criteria (Sec 3, TXT 183–188). Do not claim that no evaluator exists. The source does not demonstrate that this evaluator adjudicates, revises, selects or gates a clinical answer before its final release; it also discusses future optional evaluators/refinement in the Discussion (225–246). Therefore I retain X1 for the demonstrated inference configuration, with this timing uncertainty explicit. If the lead interprets that final radiology evaluator as pre-release content adjudication, X1 should not be asserted categorically; no scored text MCQ benchmark or extractable comparative quantitative experiment is supplied in the representative use cases (Discussion describes comprehensive benchmarking as future work). Inclusion is unsupported under either interpretation.

## F022 — E-valuator

Sec 4 (TXT 425–445) uses an LLM verifier on tool-call trajectories, while a non-LLM process reward model handles the separate mathematical reasoning setting. Appendix 7 (1901–1933) identifies MedQA with OctoTools and a judge LLM seeing the original problem and partial trajectory after tool calls. The MedQA arm therefore satisfies the content-verification requirement and concerns an actual medical MCQ task; X1 is not appropriate.

Its reported MedQA outcomes are verifier false-alarm control, rejection power/run length, AUC and calibration error. Figure 2 accuracy/token analysis concerns MATH and aggregate MMLU-Pro, not MedQA. I found no MedQA final-answer accuracy, correct/total count, or convertible equivalent in the main text, figures, tables or appendices. Thus X5 is the most specific first applicable exclusion: an evaluated medical MCQ task exists, but an eligible answer-accuracy result is not extractable. Do not treat verifier AUC, power or false-alarm rate as answer accuracy.

## F025 — AMIE with management reasoning

Sec 2 (TXT 256–278) documents two separately purposed Gemini agents: Dialogue Agent and Mx Agent. Mx creates a substantive clinical management plan; it is not merely a retriever. The Dialogue Agent calls Mx as a tool and uses the latest plan as conversation input. The Mx internal procedure generates draft plans and merges/refines them using ensemble refinement (TXT 450–461), a frozen C-8 control.

Appendix A.11 dialogue prompts (TXT around 4700–4820) provide patient summary, diagnostic hypotheses and management plan in agent_state. The dialogue planner decides the next response and whether sufficient information was gathered; response generation and refinement improve the conversational response and patient-fact consistency. I did not find an explicit independent clinical correctness judgment, selection between Mx alternatives, or clinical correction of the Mx plan by the Dialogue Agent. Merely using its clinical plan as speaking context is not enough under C-7. This is the substantive basis for X1, rather than calling the whole system RAG.

The RxQA evaluation is another safeguard against over-inclusion: its methods explicitly ingest formularies with the Mx Agent and prompt the question zero-shot (TXT 1291–1301). It does not describe testing the full two-agent dialogue path on these MCQs. If the lead considers the Dialogue Agent's handling of the Mx plan sufficient content aggregation, that is an interpretation boundary requiring explicit acknowledgment; the MCQ evaluation still documents the Mx ensemble-refinement path.

## F036 — PrismPrompt

System Design (TXT 290–306) and Decision Maker (358–435) first obtain independent expert analyses. Agreement permits early stopping. Any disagreement triggers an expanded expert meeting with substantive exchanges and repeated deliberation; voting occurs only after these rounds fail to reach agreement. This is not the frozen C-9 pattern of independent vote with a judge only for residual ties. Conditional early stopping does not remove the content-adjudicating pathway.

The implementation/evaluation (TXT 488–504 and results tables) uses this expanded meeting on MedQA and reports extractable medical MCQ results with comparison arms. The supplied PDF is the IEEE Network journal version, with publication footer and DOI. Recommend include, published.

## F044 — AgentClinic

Appendix F.2 (TXT 1090–1106) explicitly states that the authors benchmark Multi-Agent Debate and MedAgents across backbones; doctor agents debate and converge or collaborate in structured clinical teams. They are self-run MAS arms under the row-grain ruling. X1 is therefore contradicted by the appendix.

The relevant outcome is still open-ended diagnosis in simulated clinical interaction. Methods (127–151) convert MedQA questions into OSCE-like case JSON with information separated across patient, doctor, measurement and moderator agents. The paper distinguishes these diagnostic dialogues from static MCQ evaluation (around 323–326), and Appendix I/J provides case/dialogue structure without an answer-choice selection task. For NEJM the authors expressly remove the original options (403–406). Static MedQA results in Figure 3 are individual-model comparisons; the Appendix F.2 MAS experiments use AgentClinic cases rather than a demonstrated static MCQ arm. Recommend X2, retaining the distinction between original MCQ source material and the task actually scored.

## F048 — MA-RAG / From Conflict to Consensus

The proposed system samples solver paths and ranks through token entropy or a learned lightweight BERT binary classifier (Sec 3, TXT 291–318). That alone is not IN1 under C-8/C-11. However Appendix C.1 (981–1000) explicitly says the authors implement MDAgents with the same Qwen backbone; Table 1 includes this arm on text medical MCQ benchmarks. This self-run MAS comparator qualifies the report under the row-grain ruling.

Primary publication verification: [PMLR proceedings page](https://proceedings.mlr.press/v306/wu26ba.html) identifies ICML 2026, PMLR volume 306. Downloaded the page's [final PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26ba/wu26ba.pdf) into author1/F048_published.pdf and extracted text for version comparison. The accepted PDF retains Table 1 medical benchmark columns and the Appendix C.1 same-backbone self-run MDAgents statement (physical PDF p 15). Therefore include, published. Do not label the proposed MA-RAG path itself as qualifying MAS.

## F008 — TAO publication and version correction

Publication search on 2026-12-22: exact title plus ICML/workshop; workshop official website; author homepage; project-linked paper; OpenReview forum/PDF. Primary evidence:

- [Author homepage](https://ybkim95.github.io/) lists this exact work under ICML MAS Workshop 2025 (website lines 317–326).
- [Official workshop submission guide](https://mas-2025.github.io/MAS-2025/) states double-blind review and provides acceptance/camera-ready dates; it has named organization and review requirements. Although non-archival, it meets C-7's reviewed workshop qualification. Lack of archival proceedings alone does not mean lack of peer review.
- [OpenReview forum](https://openreview.net/forum?id=UBmoEhKBcJ) and [PDF endpoint](https://openreview.net/pdf?id=UBmoEhKBcJ) were inaccessible through available web/API routes. Exact accepted camera-ready identity remains unverified.
- The [author project](https://tiered-agentic-oversight.github.io/) links its Paper button to [project PDF on GitHub](https://github.com/tiered-agentic-oversight/tiered-agentic-oversight.github.io/blob/main/paper/paper.pdf). The GitHub commit API reports a single upload on 2025-07-25, close to the workshop and before the supplied September revision. Saved PDF and text as author1/F008_project_paper.pdf/.txt. It is an anonymous 46-page manuscript; it is useful accepted-era evidence, but not proven identical to the accepted OpenReview camera-ready.

The early project PDF Sec 4 pp 6–7 and Appendix D p 27 list five safety evaluations: generic SafetyBench physical/mental-health multiple-choice safety knowledge; Medical Triage preference/ethical decision-maker-attribute alignment; MedSafetyBench harmful medical prompts; medical red-teaming; and visual safety attack resistance. SafetyBench is objective MCQ, but the text describes general safety understanding rather than substantive medical examination competency. Medical Triage explicitly measures agreement with a targeted ethical attribute, rather than an objectively correct medical examination answer. I found no MedQA, PubMedQA, MedMCQA or medical MMLU experiment; appearances in references are not experiments. Recommend X2 for this accessible workshop-era report, with borderline general-health safety MCQ scope stated explicitly.

The supplied D153 September revision adds MedQA/PubMedQA experiments (Appendix/Table 9). Those results cannot automatically be attributed to the accepted workshop version. Consequently the previous unqualified X11/preprint_only assertion must be withdrawn: a peer-reviewed workshop report exists. Best supported disposition is to treat publication as established, formal eligibility as X2 based on accessible early report, and record version uncertainty. If the lead elects to require direct accepted camera-ready identity before a definitive exclusion, mark this as an unresolved version check rather than falsely claiming preprint-only. The late-added MCQ experiments remain unverified as peer reviewed.

## Source integrity

- shared/fulltext/D037.txt SHA-256 `e7876d300f0464f3922867038a6f11d405b39de8b3308335a475d52dc263e7c5`
- shared/fulltext/D153.txt SHA-256 `2963a8574963a489a9bc17b8c3405d35c9eac2fed938afc87d28fb1671e42fd1`
- shared/fulltext/D131.txt SHA-256 `c2b2e8d4d2e6b42abd1db741971a098751e96f2b08f9d11be9771062d17ef55e`
- shared/fulltext/D109.txt SHA-256 `d145bdcfe06dd2d5388c4d965a3f11d061187348e3e895b29105e1e676d88a57`
- shared/fulltext/D048.txt SHA-256 `e3ca72863b5694a562fdb3fa4a6e3abe7bd307419ca1169e45bb9fa16d939917`
- shared/fulltext/D082.txt SHA-256 `ba4c73b4f6a5bbc8690a9d3e363631c4045b7ceeecd3c633d5b755b411e8c5eb`
- shared/fulltext/D119.txt SHA-256 `d7e73d8f67dc3b85dc883e42c3cb734c3921bb1bcad598f4f5b05d19d8daadcd`
- author1/F048_published.pdf SHA-256 `75061624f465d91632e18fc5c282355aa4becef23e786caf65bb841f3adb03d9`
- author1/F008_project_paper.pdf SHA-256 `85cdaa8c5c6ce1e5fc147e8577af910477c3645c4d65811593bc7fbb9c8536bf`
