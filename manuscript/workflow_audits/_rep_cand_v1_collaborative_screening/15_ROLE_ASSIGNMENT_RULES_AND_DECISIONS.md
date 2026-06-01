# Role assignment rules and decisions

- REP-primary: highest combined REP rank.
- REP-near-neighbor: near composition to primary with L1 distance <= 2 at.%.
- REP-ductility-safe: high O3 candidate with diversity check.
- REP-phase-safe: high O4 candidate with diversity check.
- REP-boundary: exploration-boundary role, OOD warning preserved.
- REP-center: closest candidate to Fe19Co16Ni29Cr23Al6Ti8.
- REP-current-confirmation: highest-ranked existing current CAND in REP ranking.
- REP-reserve: remaining diverse high-ranked candidates.

Composition diversity rule: avoid selecting candidates with L1 distance < 2 at.% unless assigning near-neighbor role.
