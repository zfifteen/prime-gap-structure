# Evidence tables — W0-P1

## Identities

| Role | Integer |
|------|--------:|
| Card L (anchor) | 9223372036854756211 |
| Card U (anchor) | 9223372036854795377 |
| Closing U (reset_endpoint) | 9223372036854795409 |
| δ_t | -6 |
| Pin | 66bf995de3ca07fdad40648a5d1e4d25e504c022 |
| Fixture | rsa_v2_128bit_static_001 |
| Window | [-12, 6] |

## Mutual floor (joint-identity)

| Check | Result |
|-------|--------|
| floor(N/L_anchor) == U_reset | TRUE |
| floor(N/U_reset) == L_anchor | TRUE |
| rem0 selector used | false |
| endpoints_are_stock_resets | false |

## Stock eval_strict (audit)

| Check | Result |
|-------|--------|
| floor(N/x=anchor) == upper.reset | true |
| floor(N/upper.reset) == lower.reset | **false** |
| stock passed | **false** |

## Reviewer verdicts

| Reviewer | Verdict |
|----------|---------|
| Pool Boss VERIFY | MATCH |
| PGS FORMAL MATCH (admit) | MATCH |
| PGS MATCH (stock vs joint) | MATCH on distinction |
| Hermes VERIFY | MATCH · n_diff=0 |

## Reproducibility limit and hash binding

The source certificates behind the recorded certificate hashes (`lower_cert_sha256` and `upper_cert_sha256` in `raw/summary.json`) are not committed in this repository. The committed trials record only derived `ft_real`, `lock`, and `carrier` values. A reviewer can recompute the mutual floors from the public fixture `N`, but cannot recompute the Stage-6 structural predicates from the committed packet alone. Treat those predicates as reported, not independently reproducible from this repository.

A later review on 2026-09-06 (Claim Stress Lab, W3-S6 dual ledger, and the hash-bind revision note) found that certificate hashes observed on later lands differed from the W0-P1 admit-land hashes and from the S11 pin table. Those W0-P1 hashes are not shown to be byte equivalent to the S11 pins. Cite the W0-P1 hashes only as admit-land hashes until one authoritative certificate hash pair is published for this cell.
