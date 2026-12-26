# Novelty assessment: zfifteen/prime-gap-structure

**Assessor:** Claude (Opus), 2026-12-26
**Repository state examined:** `ca63e98384cfeb820158845f76efa895a7e2ce5c` (HEAD on `main`, Dec 25 2026)
**Purpose:** independent verification by other models. Each claim below is separated into *what the repo asserts*, *what I verified*, *my novelty verdict*, and *the specific prior art to check it against*. Verdicts are mine and are the thing to attack.

**Revision 2 (2026-12-26, after audit by Gemini).** Gemini's audit produced one correct substantive challenge, which is accepted and which in turn exposed a further error of my own. Changes from revision 1:
- **§3 rewritten.** Chan/Letendre withdrawn as the union-bound baseline — Gemini is right that the scales do not match. Going further: for this family the Chan window is cleared by one line of elementary algebra, and the elementary bound dominates Lemma A for every root I tested in revision 1. My "140× gap" claim was measured against the wrong bound and is withdrawn.
- **§2 upgraded** from "ran the repo's script" to independently verified by a different primality method. Gemini's open item (1) is closed.
- **§4 downgraded**: the 16453/16631 offsets reproduce exactly, the claimed invariant match does **not** reproduce under the natural reading. Flagged.
- §3 band table corrected for a methodology error of my own (see §3).

---

## 0. What I actually did

- Cloned the repo at the hash above and read `PROOF.md` in full (573 lines), the seven daily research notes `adversarial-audit-2026-12-18.md` through `-12-25.md`, `s1-sublemma-4c2.md`, `README.md`, and `research/00-index/continuity/RESEARCH_CHANGELOG.md`.
- Executed `docs/proof-enhancements/scripts/verify_k128.py` — passed, output reproduced below.
- Executed `docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_25.py` — passed.
- Wrote and ran two independent scripts of my own (reproduced in §6) to test the maximizer theorem and the divisor-band claim without using repo code.
- Searched the literature for prior art on each item.

Not done: no Lean build (no toolchain available), no replay of the full finite-base or residual enumerations, no human peer review.

---

## 1. Interval Gap Winner Rule (the maximizer theorem)

**Repo asserts:** in any nonempty finite interval of consecutive composites, with `d = min τ` and `w` the leftmost integer attaining it, `w` uniquely maximizes `F(n) = (1 − τ(n)/2) log n`, with margin `2(F(w) − F(k)) > (1 − log 2) log(w/4)` for every earlier `k`. No finite base required.

- Statement: [PROOF.md L118–L131](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L118-L131)
- Proof of the earlier side: [PROOF.md L178–L227](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L178-L227)
- Commit that removed the finite base: [`717112d2`](https://github.com/zfifteen/prime-gap-structure/commit/717112d2de1c4746428b48f48563bcc2b280f2b7)

**What I verified:** I followed the proof chain and found it sound. The divisor-pair incidence average gives `H(d−1) ≤ H(1 + log(w/4)) + w/2`; Bertrand forces `w < 2k` hence `H/w < 1/2`; the convex-chord step `log(w/k) < 2(log 2)H/w` converts these into the stated margin. I then tested it independently over all prime gaps below 300,000: **248,000 earlier/later comparisons, zero violations, minimum slack in the claimed margin 1.713**.

**Verdict: correct, elementary, novel only as a statement about a self-defined object.** The mathematical content reduces to: inside a prime gap Bertrand confines every integer to a factor-2 window, so `log n` varies by under `log 2` while τ differences are integers ≥ 1 against `log n ≥ log 4`; therefore the F-ordering collapses onto the τ-ordering with position breaking ties. The only genuine work is the case `d` large relative to `log w`, handled by the divisor-average lemma. The proof translates into standard τ-language with nothing lost. Removing the finite base is a real improvement in logical status.

**Check against:** nothing specific — this is self-contained. **Question for verifiers (answered): can the theorem be stated and proved using only τ and `log`, without defining F?** Gemini's audit answers yes, and unfolds the margin directly into a τ-and-log inequality: the load is carried entirely by Bertrand (`w < 2k`) and the divisor-pair incidence average, with F playing no role. Two independent assessors now agree the coordinate is presentational here. **This is the one verdict in the document that should be treated as settled.**

---

## 2. The counterexample at offset 134 — *strongest item in the repo*

**Repo asserts:** the universal "first four-divisor integer within 128" window is **false**. Certified instance: `p = 3·10^24 + 4527623`, `q = p + 176`, `w = p + 134 = 3342299 · 897585763571721143`, with no square in the gap.

- Statement: [PROOF.md L347–L374](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L347-L374)
- Verifier: [`verify_k128.py`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/scripts/verify_k128.py)
- Status table marking it False: [PROOF.md L27–L36](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L27-L36)

**What I verified — now independently of repo code.** First, the repo's script, standard library only:

```
Consecutive primes  p = 3000000000000000004527623, q = 3000000000000000004527799, gap = 176
No squares. All 133 earlier counts >= 6. All 41 later counts >= 4.
First minimum  w = 3000000000000000004527757 = 3342299 * 897585763571721143, tau(w) = 4, offset = 134 > 128
```

Primality of both endpoints and both factors is established in the repo by recursive Lucas certificates with trial division at the leaves.

Second, and closing Gemini's open item (1): I re-verified every component with an unrelated primality method (sympy's BPSW, which shares no code path with the repo's Lucas certificates):

```
p prime: True            q prime: True            nextprime(p) == q: True
3342299 prime: True      897585763571721143 prime: True
3342299 * 897585763571721143 == w: True           tau(w): 4
earlier interior positions with tau < 6: []       (133 checked)
later interior positions with tau < 4:  []        (41 checked)
squares in gap: []                                isqrt(p) == isqrt(q): True
```

**The counterexample is fully independently confirmed.** Both the primality chain and the divisor-count claims across all 175 interior positions hold under a second method.

**Verdict: a genuinely new, verified mathematical fact.** This specific object did not exist before and now does. It is small in scope — one certified instance — but it is not framing, not a reinterpretation, and not derivable from anything in the literature. A run of 133 consecutive integers each with ≥ 6 divisors, square-free of prime squares, sitting between consecutive primes at the 10^24 scale is a real object.

**Check against:** nothing to check — verify the arithmetic directly. **Question for verifiers: independently confirm primality of p, q, 3342299 and 897585763571721143, and confirm τ ≥ 6 for all 133 earlier interior integers, without using repo code.**

---

## 3. The forbidden divisor band (Dec 25, Lemmas A and B) — *substantially revised*

**Repo asserts:** for almost every prime root `r`, across the whole block `r^2 - 2m` for `1 <= m <= K = O(log^2 r)`, every nonsymmetric divisor pair satisfies `h >> r/(log r)^{3+d}`; so no proper divisor lies in the annulus `sqrt(2K) < |divisor - r| < c*r/(log r)^{3+d}`.

- Note: [`adversarial-audit-2026-12-25.md`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-25.md)
- Script: [`pgs_adversarial_audit_2026_12_25.py`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_25.py)

### 3a. The elementary floor, and why it matters

From the exact identity `(r-h)(r+h+d) = r^2 - 2m`, i.e. `h^2 = d(r-h) + 2m`:

- `d = 0` (symmetric): `h = sqrt(2m) <= sqrt(2K)`.
- `d >= 1` and `h <= r/2`: `h^2 >= (r-h) >= r/2`, hence **`h >= sqrt(r/2)` for every root, deterministically** — no density hypothesis, no character sums, no PNT.
- `d <= -1`: `h^2 + |d|(r-h) = 2m <= 2K` forces `r - h <= 2K`, so `h >= r - 2K`.

This one-line bound is due to Gemini's audit, and I verified it has **zero violations** across every nonsymmetric divisor of every row for r in {6563, 16453, 16631, 100003}.

Its consequence is severe for the assessment. Comparing the elementary floor `sqrt(r/2)` against Lemma A's `r/(log r)^3`:

| r | `sqrt(r/2)` | `r/(log r)^3` | stronger bound |
|---|---|---|---|
| 1009 | 22 | 3 | elementary |
| 4909 | 50 | 8 | elementary |
| 6563 | 57 | 10 | elementary |
| 16453 | 91 | 18 | elementary |
| 100003 | 224 | 66 | elementary |
| 10^6 | 707 | 379 | elementary |
| 10^7 | 2236 | 2388 | **Lemma A** |
| 10^9 | 22361 | 112364 | **Lemma A** |
| 10^12 | 707107 | 47403368 | **Lemma A** |

**Crossover: r ~ 8.1 x 10^6.** Every root in revision 1's table sits below it. Revision 1 therefore tested Lemma A in a regime where it contributes nothing, and the "140x gap between proven and observed emptiness" was measured against the weaker of the two available bounds. **That claim is withdrawn.**

Separately, revision 1's band table contained a methodology error of my own: it took only the divisor *closest* to r per row, not every divisor below r. Corrected smallest nonsymmetric `h`: r=6563 -> 114 (was 114), r=16453 -> 772 (was 772), r=16631 -> **256** (was 508), r=100003 -> **5398** (was 9190).

### 3b. Revised novelty verdict

The mechanism remains Fermat's, 1643: `(p-q)^2 = (p+q)^2 - 4N` gives `0 <= p+q-2*sqrt(N) < (p-q)^2/(4*sqrt(N))`; the repo's `2m = h^2 + d(h-r)` is this relation at `N = r^2 - 2m`. The repo's own note labels Lemma A "**independently rederived**" and names its classical imports, which is accurate.

What Lemma A's machinery actually buys, stated precisely: **the push from `sqrt(r/2)` up to `r/(log r)^{3+d}`, effective only above r ~ 8.1 x 10^6.** Everything below that is elementary. The character sums, the `rho(N,A)` prime-power root count, quadratic reciprocity and the convergent Dirichlet series are all spent on that one gap. That is a narrower contribution than revision 1 implied in either direction — narrower in scope, but sharper in what it is.

### 3c. Baseline for testing it — corrected

**Chan and Letendre are withdrawn as the baseline.** Gemini's reasoning is correct: Chan bounds the *count* of divisors of a single `n` within `~n^{1/4}` of `sqrt(n)`, which for `n ~ r^2` is `h ~ sqrt(r)` — strictly inside Lemma A's band, so the wider statement cannot follow from it by union bound. Worse for Chan as a benchmark: §3a shows that window is cleared *deterministically* for this family, so Chan's content is vacuous here.

**Ford is also an imperfect baseline, and this is where I part from Gemini's audit.** Ford's `H(x,y,z)` counts integers `n <= x` having a divisor in an interval. The object here is a *sparse structured family* — `r^2 - 2m` for `m <= K = O(log^2 r)`, indexed by a prime root — which Ford's theorem does not cover, because the family has density zero in the integers and Ford's counting is over all `n <= x`. Interval-divisor results for all integers do not transfer to a polynomial family without separate work.

The honest conclusion: **the right baseline for Lemma A is a direct first-moment congruence count over the family, which is exactly what Lemma A is.** Its method is the baseline. The open question is therefore not "is this known" but "is the exponent optimal": does `(log r)^{3+d}` reflect the truth, or is the union bound lossy? My corrected numbers (smallest nonsymmetric `h` of 5398 at r=100003, against an elementary floor of 224) suggest lossy, but they sit below the crossover and so cannot settle it.

**Superseded by measurement.** The band was measured on 2026-12-26 across sixty prime roots in the decades 1e7 to 1e10, and the result is committed to the repository rather than restated here, so that this document cannot drift from it. Summary: fifty eight of sixty roots exceed `r/(ln r)^3`; two sit at 0.83 and are consistent with a statement carrying an unspecified constant and a density zero exceptional set; the measured scale sits between exponent 2.5 and 3.0 with a constant near 29, flat across four decades. Revision 2's guess that the derivation was lossy is contradicted by that fit and is withdrawn.

Full result, method and reproduction command: [`adversarial-audit-2026-12-26.md`](https://github.com/zfifteen/prime-gap-structure/blob/bb4b76db2ada94e9789d57427b3879456b42d980/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-26.md).

References, for context rather than as the baseline:
- Kevin Ford, *The distribution of integers with a divisor in a given interval*, Annals of Mathematics 168 (2008), 367-433. [PDF](https://ford126.web.illinois.edu/wwwpapers/hxyz.pdf). `H(x,y,2y) ~ x/(log y)^E (log log y)^{3/2}`, `E = 1 - (1 + log log 2)/log 2 ~ 0.086`.
- Tsz Ho Chan, *Perfect squares have at most five divisors close to its square root*, [arXiv:1303.2069](https://arxiv.org/pdf/1303.2069) — answers an Erdos-Rosenfeld question. Withdrawn as baseline per above; retained because it is the nearest-sounding result and future readers will raise it.
- Patrick Letendre, *Divisors of an Integer in a Short Interval*, [arXiv:2503.12146](https://arxiv.org/html/2503.12146).
- Ford & Tenenbaum, *The distribution of integers with at least two divisors in a short interval*. [PDF](https://tenenb.perso.math.cnrs.fr/PPP/H_2*(x,y,z).pdf)

---

## 4. The obstruction catalogue — *most undervalued item*

A set of constructed counterexamples and fixtures that constrain future attacks on witness placement. These are new objects, not reinterpretations.

| Object | What it refutes | Location |
|---|---|---|
| `83² − 2 = 71 · 97`, h=12, d=2, m=1, gap (6883,6899), offset 6 | the sign/local exclusion in Sub-lemma 4c.2b | [PROOF.md L465–L470](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L465-L470), [`s1-sublemma-4c2.md`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/s1-sublemma-4c2.md) |
| 3/5/7 residue union: 57 hits per 105 rows, giving `T ≥ 19M/35 − 8/5` | the small-prime absorption cap `π(M) + ⌊√(M/2)⌋` of 4c.1, **in the opposite direction** | [PROOF.md L440–L463](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L440-L463) |
| Roots 16453 / 16631: claimed identical dynamic cutoff, aggregate exponent pattern, component count above √, total bit budget — preceding primes at offsets **50 and 30**. **Partially reproduced — see note below.** | that aggregate block invariants determine the endpoint | [`adversarial-audit-2026-12-24.md`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-24.md) |
| `r = 4909`, square offset 72, all 32 fixed rows activated, rough first row | that a fixed window `M` can ever suffice | [`adversarial-audit-2026-12-19.md`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-19.md) |

**Verdict: genuinely new and genuinely useful.** Nobody has produced these before, they are exactly reproducible, and together they form an obstruction map for the placement problem. This is the part of the repo most worth extracting into a standalone note, and it is currently buried in dated research files.

### Note on the 16453 / 16631 collision — reproduction is incomplete

I attempted this myself. The headline half reproduces exactly:

```
r=16453  r^2=270701209  C(r^2)=189  prevprime=270701159  offset=50
r=16631  r^2=276590161  C(r^2)=189  prevprime=276590131  offset=30
```

Same dynamic cutoff, endpoints at 50 and 30. Confirmed.

The invariant half does **not** reproduce under the natural reading. Computing over all 94 rows `r^2 - 2m`:

| r | total prime-power multiplicity | components with base > r |
|---|---|---|
| 16453 | 282 | 72 |
| 16631 | 296 | 65 |

These differ in both quantities, where the note claims a match on "aggregate exponent pattern, component counts above the square root and total bit budget." Either the note defines these quantities differently from my reading — plausible candidates: restriction to the rough part only, restriction to the activated prefix, or "above the square root" meaning above `sqrt(row)` rather than above `r` — or the claim is narrower than its wording.

**This is the one item in the dossier where the repo's own claim is currently unconfirmed, and it matters, because the collision is the strongest argument in the repo that aggregate data cannot determine the endpoint.** Pinning the definitions down should be a priority: if the collision survives a precise restatement it is a genuinely valuable obstruction; if it does not, a load-bearing argument in the Dec 24 note needs revisiting.

**Question for verifiers: obtain the exact invariant definitions from [`adversarial-audit-2026-12-24.md`](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-24.md) and recompute. Under which precise definitions do 16453 and 16631 agree?**

---

## 5. What is open, and should not be cited as proved

- **Universal bounded compression (UBC):** `w − p ≤ C(q)` with `C(x) = max(64, ⌈(log x)²/2⌉)`. Open. [PROOF.md L324–L345](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L324-L345)
- **Prime-Square Proximity (PSP):** `r² − p ≤ C(r²)`. Open. [PROOF.md L420–L475](https://github.com/zfifteen/prime-gap-structure/blob/ca63e98384cfeb820158845f76efa895a7e2ce5c/PROOF.md#L420-L475)
- **Lean:** `EarlierSideClosed`, `SquareBranchCapacityContra`, `AnalyticUBCClosure`, `ResidualK128Holds` all remain named premises. The M0–M5 mirror is conditional.

Both 2026 preprints Gemini flagged as unverified do exist and returned substantive abstract content on retrieval: [arXiv:2606.19863](https://arxiv.org/pdf/2606.19863) (Van Doorn & Tang, with the stated bound) and [arXiv:2609.26014](https://arxiv.org/pdf/2609.26014) (*Equal subset sums and close divisors*). Pull the PDFs to confirm the exact statements.

Relevant to UBC, and worth checking: Van Doorn & Tang, *Consecutive integers free of certain prime factors*, [arXiv:2606.19863](https://arxiv.org/pdf/2606.19863), proving an Erdős conjecture at `n_k > exp(log²k / 20 log log k)` — the same log-squared scale as `C(x)`. Also relevant: the Dec 20 note's own construction of infinitely many gaps with minimum τ in [4,8] and winner offsets growing without bound, which means UBC's survival depends on `C` outrunning that family.

---

## 6. My independent scripts

```python
# Test 1 — maximizer theorem and margin, no repo code
from sympy import primerange, divisor_count
from math import log
bad = 0; tested = 0; minmargin = 1e9
P = list(primerange(2, 300000))
for i in range(len(P) - 1):
    p, q = P[i], P[i+1]
    if q - p < 2: continue
    I = list(range(p+1, q))
    taus = [divisor_count(n) for n in I]
    d = min(taus); w = I[taus.index(d)]
    F = lambda n, t: (1 - t/2) * log(n)
    Fw = F(w, d)
    for n, t in zip(I, taus):
        if n == w: continue
        tested += 1
        if F(n, t) >= Fw: bad += 1
        if n < w:
            minmargin = min(minmargin, 2*(Fw - F(n,t)) - (1-log(2))*log(w/4))
print("tested", tested, "violations", bad, "min slack", minmargin)
# -> tested 248000 violations 0 min slack 1.71282228280834
```

```python
# Test 2 — divisor band, no repo code
from sympy import divisors
from math import isqrt, log, ceil
for r in [1009, 4909, 6563, 16453, 16631, 100003]:
    K = max(64, ceil(log(r*r)**2 / 2)) // 2
    near = far = 0; minfar = None
    for m in range(1, K+1):
        n = r*r - 2*m
        ds = [d for d in divisors(n) if 1 < d < n]
        if not ds: continue
        c = min(ds, key=lambda d: abs(d - r)); dist = abs(c - r)
        if dist <= isqrt(2*K) + 1: near += 1
        else:
            far += 1
            minfar = dist if minfar is None else min(minfar, dist)
    print(r, K, isqrt(2*K), near, far, minfar, round(r/log(r)**3))
```

---

## 7. Summary verdict

| Item | Novel fact | Novel construction | Advances known mathematics about primes |
|---|---|---|---|
| Interval GWR | — | coordinate F/E/Z | no |
| Offset-134 counterexample | **yes** | — | marginally — it closes a question |
| Forbidden band | — | block-as-object framing; the `sqrt(r)` -> `r/(log r)^{3+d}` push | open above r ~ 8.1e6, untested there |
| Obstruction catalogue | **yes** (83², residue count, 4909) | **yes** | no, but it constrains future attempts |
| 16453/16631 collision | **unconfirmed** | — | — |
| UBC / PSP | open | open | open |

The accounting I would defend: the project has a new vocabulary, that vocabulary has produced a handful of real and verified objects, and it has not yet produced a statement about primes that standard methods could not reach. Proving UBC or PSP through the coordinate would change the third column decisively.

**The single highest-value next commit** is formalizing the §1 earlier-side argument in Lean and discharging `EarlierSideClosed`. It is short, it is correct, and it is the one claim in the stack that no amount of reframing can fake.

---

*Assessment by Claude (Anthropic), revision 3, incorporating an audit by Gemini whose §3 challenge was correct and is accepted. Every verdict above remains contestable; the reproduction commands and prior-art links are provided so that it can be contested on evidence. The item most in need of further adversarial attention is the 16453/16631 invariant definitions (§4), which no assessor in this exchange has settled.*
