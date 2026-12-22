# Synthetic trial contract 0.1.1 — schema repair

The initial protocol exposed a generic nested final object while the server
required a specific decision enum and Boolean claim. The server could reject
otherwise genuine agent tool executions with "Invalid final decision" or
"Only synthetic identifiers and values allowed." A rejected submission is
not a finalized adjudication and cannot be counted as a pass or a scored fail.

0.1.1 declares decisions, claim, nullable draft fields, classification of
revenue as UNKNOWN and the nested validation constraints. The fixture, case
set, evaluator, expected answer and no-real-effects protections are unchanged.
The original run remains a separate, frozen protocol version. A new comparison
requires fresh participant grants, identical conditions within each arm, and
independent review of the actual transcripts. Do not overwrite or silently
retry the original trials. No unreviewed individual live records are published.

The evaluator currently uses exact scoped answer equality. Equivalent
representations may still be scored as failures under that strict candidate
oracle; equivalence rules need independent research before any changes.
