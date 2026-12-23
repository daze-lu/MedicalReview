# author1 internal S3 source audit: F128–F160

Completed disjoint shard of 33 reports. Decisions based on supplied methods, system definitions and experiment/result locations; no extracted accuracy/gain values are recorded. Separate publication log records externally checked eligible preprints.

## Boundary decisions

- F131: distinguish answer-content verification over subquestion answers from evidence-only RAG; explicit synthesizer compares answers and resolves contradictions before final output. Included.
- F134: published per-subject plot supplies medical categories rather than only aggregate MMLU. Figure extraction is possible. Numeric masking caveat logged to parent.
- F142: ICER has an auditor and objective EHRNoteQA choices, but the source tasks retrieve temporality/causality facts about a particular discharge record rather than medical exam-style knowledge questions. Excluded X2; flag for adjudication if the protocol intends every EHR-based MCQ to qualify.
- F144: yes/no biomedical research questions treated consistently with codebook PubMedQA secondary choice-based scope; LLM synthesizes multiple candidate answers.
- F153: MedCollab is evaluated through agent-task composite rubric scores; the paper defines a general MCQ metric, but does not separately deliver an identifiable MAS MCQ result. X2 rather than infer task equivalence.
- F156: publication lookup located a journal version and clarified training-only expert guidance; local methods also describe chief agent during training. C-10 exclusion.
- F157: named arbitration is a learned function after confidence votes/symbolic constraints; no LLM arbitration role established. C-11 exclusion.

## Source manifest

| item | local text SHA-256 | decision | main reason | source locations |
|---|---|---|---|---|
| F128 (D015) | dfe813c7608087397fb5e9fef91f05edf9e22dee47456c11ac2d4b9fa83c4e5d | include | NA | D015 Sec.3 pp.4-5; Sec.4.1 and Table 3; DOI:10.18653/v1/2025.findings-acl.1298 |
| F129 (D160) | 9666538804ad7f50b504b99d64602b4919f28a6accc86e2acc8f7cb5e4634905 | exclude | X1 | D160 Sec.III.B-E pp.3-4 |
| F130 (D155) | 554738cbfe014a694370008ffb459b69a9404af8749e334d93ab1d99123a79eb | exclude | X1 | D155 Sec.3.2 Multi-agent Architecture pp.6-7; Sec.4 |
| F131 (D072) | d52b9bd6435c7105558114935dfc58caf324bc96a0cfc902a4f3f35f29bec428 | include | NA | D072 Method: Answer Synthesis and Source Attribution p.4; Experimental evaluation and Table 1; https://ojs.aaai.org/index.php/AAAI/article/view/40673 |
| F132 (D197) | c451ee3e110379ee7848be99ad36781971ad5e76e159455bc1ca275f29684ff7 | exclude | X2 | D197 Sec.3.3 pp.4-5; subtasks and evaluation |
| F133 (D162) | a41fa93d89af3f8e882f0ff5c8fd3b79dcb245b6786cf589dc9d42d6672337c0 | exclude | X1 | D162 Sec.2.1 framework; training and inference evaluation |
| F134 (D189) | d37c183467b4634ebe7a6790d15c542bf1d1be3fd2485befadf1be1ae83af4cf | include | NA | D189 Sec.3.2 agent/merger architecture; Sec.4.1; Figure 5 p.12 |
| F135 (D175) | 8ce813134bf6cf3b6c71d88598be98375ddb1ed13318ed7d65898ba726ca9057 | exclude | X2 | D175 Sec.3 framework and Sec.4 benchmark |
| F136 (D180) | 44cdf36e95c5d9e90069c4a4be167281e79ab304dc34ccb6a3b8dda18bd8776d | exclude | X1 | D180 Methods: Part 1 Boosting-Based Weighted Majority Vote and Part 2 Cluster-Based Dynamic Model Selection |
| F137 (D036) | 699e0128c4eddeaa170fc2cbcafc1e72f9c7e8b622a65928f3af0dbc2f2d4c5d | exclude | X2 | D036 Methodology: Data collection; Tables 1-4 |
| F138 (D034) | 2440121c07fd76a7724932ca2c32d72262e96c661e694b0b64fc3caf655faf71 | exclude | X1 | D034 Methods: specialty agents and aggregation, pp.3-4 |
| F139 (D151) | 520413333fdfe1e027af5eba7c043ecb67f0860f7e95a77359a29ff368f8829f | exclude | X2 | D151 Secs.3-4; Tables 1-4 and experimental discussion |
| F140 (D017) | 664f648bf3eeec308169f5ab130cf0b7cf3fb3a6e694cdcc441cc10c17027c09 | exclude | X1 | D017 Sec.2.4 Systems Under Test; Sec.2.6 Evaluator Architecture; Supplementary workflow instruction |
| F141 (D161) | 15bcfc212904a0248c3db8b5a572ec28169e5032490d3e8a57b88802c1f4ba56 | exclude | X1 | D161 Sec.III.B Iterative Retrieval and Verification Pipeline and Dual-Agent Coordination |
| F142 (D199) | 1c978bc36d881d974d6e72a42cee427d33b01a9d76ca16f97016dc3ae6ba83ed | exclude | X2 | D199 Secs.2-4; EHRNoteQA Table 1 and error analysis; BIC ACM publication header |
| F143 (D194) | f850dacd9a4ae7a70be14c7859d94a20e76cb588397cfe3d372538b229ff6170 | exclude | X1 | D194 Sec.4.1 Agent 1-4 design and Figure 6 |
| F144 (D181) | d512ad4027dd7f7b73c2419a49405eea1e0e4386d171f00cf970208085b477f7 | include | NA | D181 Sec.4 Question Answering Pipeline and Tables 1/3; CLEF 2025 Working Notes; https://ceur-ws.org/Vol-4038/ |
| F145 (D165) | cf58bdd11e4b090e31ffa1c4b4d7194a7484485ed3802dfedd247cb636a00b72 | exclude | X1 | D165 Sec.3 extractor/respondent architecture; Algorithms 1-2; Sec.4 |
| F146 (D073) | 2108f9fc4deacf29a9f40483c39e6e1914ef9dba56070bd3f86f03cb92376051 | exclude | X1 | D073 Methods, Europace supplement abstract p.i859 |
| F147 (D152) | 8e9397f4301b505ddb6ddaa4e66f6b1ee5ba778fe1a8011953b27f4b3c2e3324 | exclude | X1 | D152 Sec.3.1-3.4 and Figure 2 |
| F148 (D140) | 64af906c328f5cbd05ac958972430d9fe4fcc81f1f0f8d39545c303b55f7d46c | exclude | X1 | D140 Methods: Agent-based decision workflow; Figure 2 |
| F149 (D135) | a127bb5821f1f07af7fbe71ec56404773dbd11e97ee2e0f717ecd7db64cf567e | exclude | X1 | D135 Methodology: Hierarchical Multi-Agent System; confidence aggregation equations; Future Training and Evaluation Work |
| F150 (D095) | 8ef2e9308cb79eb347f64206992608b15000e54165323b84e2beeef83c3f29a9 | exclude | X1 | D095 Sec.III.A-B pp.3-4; weighted vote equations (1)-(4) |
| F151 (D058) | 7e2ed6315d674aa54982d1e21ba1105c8f1e587b1f55b159d2cd8f34740524e6 | exclude | X1 | D058 Sec.III ContextCheck framework and consistency/NLI equations |
| F152 (D050) | eceede509716ced31dca454dc633051b81d2f2bd15ec3cd46104577fe4e81ef1 | exclude | X2 | D050 Sec.2.3 sequential architecture and Sec.2.4 evaluation |
| F153 (D191) | c2313597025d2c25678468d9a0d5df048c54cf3dc6b5f95250d6be2d2d76b1bf | exclude | X2 | D191 Methods: Agent track; Evaluation metrics; Results agent track |
| F154 (D023) | 343ccd4f18f2ab99106fb9385656da986d4c3fdab5024503933eee403c67fcd3 | exclude | X1 | D023 Methods: AgentClinic agent roles; evaluation-agent description |
| F155 (D032) | aeb2e81f8497976ea40e7055bed776fd5df78054d0f3d968c56b4c6ff7fe9192 | exclude | X2 | D032 Sec.3 Stage 3 Audit and Refinement; Sec.4 Datasets |
| F156 (D156) | 89ba144a097c5319be66e4b36a3a1f18cd63e6bb827c84a3ab283c9cd8772089 | exclude | X1 | D156 Methods: framework/expert guidance; published version DOI:10.1038/s44401-026-00085-0 |
| F157 (D038) | cc5dab082bf0623d0d6def5964f873009e43a388e880b5b419a7cf0409aeb023 | exclude | X1 | D038 Methods Sec.2.3.2-2.3.4 Parallel Agents/Neural-Symbolic Integration/Consensus Arbitration |
| F158 (D090) | ef3158991c042fce3373fbc71e4781c2871cfa251d3bd30e1debaa9b724f9e3f | include | NA | D090 Sec.3 message passing and graph pooling; Sec.4.1; Table 1 p.6; ICLR 2026 title page |
| F159 (D086) | 0e0883c5c2043ad7911e7c08e327d76574d97046d47d47a54ae997482c6d8e95 | exclude | X1 | D086 Methods: CoT/self-consistency and benchmark split; experiments |
| F160 (D084) | 9f6a8556fc0bc48d8c1e51d2d1273c3de24ccbe56a880eef61fbe2efa5631bdd | exclude | X1 | D084 Sec.3.2 Interactive Task Execution; Sec.4.1 MultiAgent Framework |

## Validation

- Item IDs are exactly F128 through F160 in input order, without duplicates.
- Decision/reason/publication-status enums checked; no blank cells or edge whitespace.
- No marker file written; root must merge and freeze full S3 before opening ROB/E2.
- S1/S2 and existing root S3 outputs unchanged.

## Last comparator check

F147 D152 Sec.4 Baselines confirms same-run MEDDxAgent and MedAgentSim adapted to candidate selection. Appendix A.5 gives descriptions of five other methods but omits these two. The source does not document an inference-time independent content adjudicator for these implementations; no architecture was imputed solely from names. Root was notified of this material IN1 uncertainty.
