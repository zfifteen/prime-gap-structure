# Divisor-field certificate prototype

Navigation file. The review document is [`index.html`](index.html); open it in a browser.

A certificate format and independent verifier for claims about the divisor-count field of a prime gap interior, prototyped on the offset-134 counterexample recorded in [PROOF.md](../../../PROOF.md).

The idea: certifying a *lower bound* on a divisor count is much cheaper than computing the divisor count. On the 134 example, 165 of 175 interior rows settle with no factorization by either party, and the certificate is 4,595 bytes against 9,658 for the existing script. When the interior minimum is 3, the whole instance certifies with zero factorizations.

```sh
python3 prove.py > certificate.json     # or: python3 prove.py <p>
python3 verify.py certificate.json
python3 attack.py certificate.json
```

| file | role | dependencies |
| --- | --- | --- |
| [`index.html`](index.html) | review document, lemmas, measured results, attack list | none |
| [`verify.py`](verify.py) | verifier; trusts nothing in the certificate | standard library only |
| [`prove.py`](prove.py) | prover | SymPy |
| [`attack.py`](attack.py) | tamper suite, 21 corrupted certificates | standard library only |
| [`certificate.json`](certificate.json) | certificate for the offset-134 counterexample | data |
| [`novelty-assessment.md`](novelty-assessment.md) | separate document: an outside novelty audit of this repository | prose |

Revision 3 incorporates two audit passes by Gemini. The first found a soundness bug in the exponent handling of `pratt_verify` and `exhibited_tau_exact`, plus two denial of service vectors through an unvalidated smooth bound. The second found a parser differential at JSON ingestion and corrected the framing of the open question. All are fixed and covered by the tamper suite; see sections 7 and 8 of `index.html`.

Status: research prototype. Measured on the gaps listed in `index.html`. No canonical status is affected and [PROOF.md](../../../PROOF.md) is untouched.
