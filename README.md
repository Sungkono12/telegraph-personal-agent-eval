# Telegraph Season II Part 2: Personal Agent Evaluation Pool Material

Mission 09 Personal Agent, Evaluation Pool Material track.
Official mission: https://github.com/telegraphprotocol/bounties/issues/197

## Contribution

70 disclosed synthetic preference-pair rows uploaded through the signed Anjoman
Evaluate flow on 17 December 2026. Row content stays private, as required for
evaluation material. This repository publishes the validator, upload receipts,
row counts and hashes so reviewers can verify the contribution without exposing
the pool material.

| Intent | Rows | Node state |
|---|---:|---|
| LANGUAGE_TRANSLATION_GENERAL | 20 | admitted |
| QUESTION_ANSWERING_GENERAL | 20 | admitted |
| TEXT_SUMMARIZATION_GENERAL | 15 | admitted |
| TASK_EXECUTION_QUALITY_GENERAL | 15 | admitted |

Submitter: `0x9bf603F81Fc2FFd40d6F26D7613ccbC9ee09CeCD`

Verify:

```bash
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x9bf603F81Fc2FFd40d6F26D7613ccbC9ee09CeCD&limit=500"
python3 validate_rows.py your-rows.jsonl
```

Focus: Indonesian and bilingual personal-agent requests, constraint and negation
preservation, date and timezone handling, conflicting sources, budget limits,
honest balance reporting, package isolation, and disclosure. Every row carries
`truth`, `chosen`, `rejected`, `label_kind: preference_pair`, and disclosed
synthetic provenance.

No deposit, fee, token approval or fund-moving transaction was used. Uploads
were EIP-191 signed messages only. Rows become eligible at the next epoch
freeze if they remain admitted.

## Final entry

Final Anjoman entry draft: `FINAL-ENTRY.md`. Official final form:
https://anjoman.ai/dashboard/submit by 1 January 2027, 23:59 UTC.
