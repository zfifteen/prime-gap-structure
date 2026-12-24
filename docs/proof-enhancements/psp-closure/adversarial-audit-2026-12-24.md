# PGS adversarial research: December 24, 2026

Status: research proof support, not a canonical theorem promotion.

Today we asked whether the divisor information for a whole block below a prime square can tell us where the primes are, without losing the information needed to select a winner. We found a stronger exact constraint on the number of prime rows. It uses the size of each prime-power component, not just the number of components. It improves yesterday's bound, and it is sharp on several of our fixed controls.

But a new pair of real square blocks has exactly the same strengthened aggregate information and different prime locations. This is a meaningful obstruction: counting components, even with a size threshold, cannot replace positional information. We then found a way to retain position in a weighted aggregate, provided its divisor counts are supplied. A separate compression proof quantifies how much information a single divisor count leaves behind. Neither result computes a native divisor field from a bare integer. The proposed universal placement bounds remain open.

## 1. Pinned source and continuity

Source: [8dfeb881ca872717eaafbecb10d263f65c2f4e59](https://github.com/zfifteen/prime-gap-structure/commit/8dfeb881ca872717eaafbecb10d263f65c2f4e59), the December 23 research commit at the start of this session.

Read at that exact source: [AGENTS.md](../../../AGENTS.md), [PROOF.md](../../../PROOF.md), [STATUS_TIERS.md](../../STATUS_TIERS.md), [RESULTS.md](../../RESULTS.md), [generator contract](../../PRIME_GAP_GENERATOR.md), [Lean readiness](../lean-readiness.md), [active target](../../../research/00-index/continuity/ACTIVE_TARGET.md), START_HERE, continuity and shape contract, hourly relay and change log in research/00-index/continuity, the top-priority Lean note, the current completion audit and prefix-attainment target in research/04-bounded-compression/docs, the cryptologic implications whitepaper, and the Lean plan, verification contract and relevant source files. Retrieved source files were checked against their Git blob hashes. The repository checkout was through the GitHub connector, not the principal's Mac. The .lumos/workspace_state.json path returned 404, and the required Mac-local memory was unavailable here.

This continues the [December 22](adversarial-audit-2026-12-22.md) and [December 23](adversarial-audit-2026-12-23.md) research notes and their prior continuity chain. Earlier cumulative findings include:

* Dec 18: the universal earlier-side score argument removes dependence on a finite base for that theorem.
* Dec 19 and 20: true square winners with arbitrarily deep fixed prefixes and growing roughness; the growing log-squared universal activation claim was not settled.
* Dec 21: near-full linear rank of the square-block log field and a collective near-root displacement capacity bound conditional on a displacement restriction.
* Dec 22: exact composite DNI excess is injective; narrow-window decoding requires a supplied accurate excess; short ordered fields need not determine endpoints.
* Dec 23: powered divisor-count readings recover an unlabeled exponent profile; compact exact coding of that profile; aggregate square-block obstruction; actual collisions in aggregate space.

No earlier hypothesis is silently promoted. The earlier arithmetic geometry study's lessons about faithful versus scalar coordinates, finite-support information loss, and existence versus computation apply here only through the explicit finite maps and counting proofs below. No ultrafilter, abstract inverse, spectral placement or cryptographic claim is used as a substitute for finite computation.

## 2. First priority: score, placement, and the historical square proof

Begin with the PGS ordered composite interior, its divisor field tau(n), and excess E(n)=(tau(n)/2-1) ln(n). Here F=-E. Let d be the minimum divisor count and w its first position.

The current PROOF.md interval maximizer proof reconstructs in full. Later entries have tau at least d and larger n, so F is strictly smaller. For earlier k, let H0=w-k and b=floor(sqrt(w)). All H0 consecutive integers from k through w-1 have at least d+1 divisors. Count nontrivial divisor pairs, with a square root counted at most twice:

    H0(d-1) <= 2 sum_(a=2)^b (H0/a+1)
              <= H0(1+ln(w/4))+w/2.

The upper bound uses sum_(a=2)^b 1/a &lt;= 1/2+ln(b/2), and 4(b-1)&lt;=b²&lt;=w. The stated Bertrand import gives w&lt;2k since the entire interval is composite. Thus H0/w&lt;1/2 and the strict chord bound gives ln(w/k)&lt;2 ln(2) H0/w. Since e=tau(k)&gt;=d+1,

    2(F(w)-F(k)) >= ln(w)-(d-1) ln(w/k)
                  > (1-ln(2)) ln(w/4) >= 0.

No earlier competitor is the vacuous case. This establishes the leftmost minimum as the unique score winner in the stated scope, independently of the historical finite base. It does not establish its position near p in a prime gap, or bound the total gap q-p. The direct deterministic successor theorem remains a separate proved result under its hypotheses.

For the placement problem write C(x)=max(64,ceil((ln x)^2/2)). Universal bounded compression proposes w-p&lt;=C(q). Prime-Square Proximity proposes r²-p&lt;=C(r²) when r² is the first prime square inside a genuine consecutive-prime gap (p,q). For an odd prime r let

    K=floor(C(r²)/2), x_m=r²-2m (1<=m<=K).

Full activation of these numerical rows follows from the *violation hypothesis* r²-p&gt;C(r²), not merely from choosing r. All K rows would be inside the gap and composite. If s&lt;r is the preceding prime root then s²&lt;p by first-square selection; hence a violation would also require r²-s²&gt;C(r²). This follows because s²&lt;p and r²-p&gt;C(r²). This condition is not a proof of closure. The inequalities below assume 1&lt;=K&lt;r; at the dynamic cutoff this holds for all sufficiently large r since C(r²)=O(ln² r). It is not assumed for every small r. Separate finite treatment is required for any use in a universal theorem.

In [Sub-lemma 4c.2b](s1-sublemma-4c2.md), 2m=h²+d(h-r) decreases with d when h-r&lt;0. Substituting d=1 is therefore not a lower bound. At r=83, h=12, d=2, m=1 we have 83²-2=71*97=6887. The actual gap (6883,6899) has square offset 6; it does not activate the dynamic violation prefix. This rejects the local exclusion, not PSP. Likewise, the 3,5,7 small-prime residue union covers 105-2*4*6=57 of 105 rows; these fixed moduli do not cap the other small-prime assignments.

The historical q&lt;8,886,111 finite base and 1,099 residual candidates belong to the specific quantified scopes in PROOF.md, not a tail certificate. The fixed K=128 certificate was re-run today and gives p=3000000000000000004527623, q=3000000000000000004527799, w=3000000000000000004527757, offset 134 and tau(w)=4, with no square inside; it satisfies the growing cutoff C(q)=1589. This defeats a fixed-window extension, not the growing conjecture.

Lean alignment: lean-4/PGS/GWR.lean assembles GWR with EarlierSideClosed; the current unconditional prose argument above is not made unconditional in that Lean interface merely by citing the milestone. lean-4/PGS/BoundedCompression.lean and ChamberReset.lean expose named analytic placement packages (including SquareBranchCapacityContra and AnalyticUBCClosure); FiniteBases.lean retains opaque named finite assumptions including ResidualK128Holds. The near_root_exclusion_bound interface does not remove the r=83 local control. The December 19 ACTIVE_TARGET.md records the M0-M5 conditional core-stack milestone and the analytic extension as outstanding. No Lean executable or lake was available in this workspace. No Lean theorem, canonical proof, generator or theorem-status file is edited by this note.

## 3. A stronger necessary condition for a prime-free square block

**Lemma A (elementary research proof, independently reviewed).** Select U odd rows of the numerical block that are K-rough, meaning each prime divisor is &gt;K. Let H count their prime-power components (one p^e for each distinct prime divisor of each selected row). Let B count those components strictly greater than r. Let T count prime rows and S count composite rows consisting of just one component.

Distinct selected rows are pairwise coprime: a common prime &gt;K must divide 2(m-m'), which is impossible for odd prime divisors and 0&lt;|m-m'|&lt;K. In particular H is the number of components in the factor-exponent profile of the selected-row product. This argument concerns a mathematical representation of the divisor field, not a factor search inference.

Every row satisfies (r-1)²&lt;x_m&lt;r² for K&lt;r. No row has a component equal to r, since r is odd and r dividing x_m would imply r dividing m. At most one component of any row can exceed r, since two such components already multiply to &gt;r². The B components thus occupy B distinct rows. Each of the remaining U-B rows needs at least three components: one or two components below r have product at most (r-2)² for odd components. Prime and composite singleton rows occur only among the B rows.

Let V be the sum, over small-only rows, of their component count minus 3, plus the sum, over large-component nonsingleton rows, of their component count minus 2. Every summand is nonnegative. Count components by the four kinds of row:

    H = 3(U-B) + 2(B-T-S) + T + S + V.
    T = 3U-B-H-S+V.

For a useful bound on S, each singleton composite is an odd power p^e with e odd and e&gt;=3, since the row is not an integer square. Define:

* J_B: number of large components whose exponent is odd and &gt;=3.
* D_B: number of distinct odd primes dividing the exponents of those J_B components.
* W: number of selected rows that can be an odd perfect power with odd integer base &gt;K and odd exponent &gt;=3 (the base need not be prime).

Then S&lt;=J_B and S&lt;=W. Also S&lt;=D_B: if two singleton exponents share an odd prime divisor a&gt;=3, both rows are a-th powers. Set A=r²-2K, Z=r²-2. Successive a-th powers starting at or above A have spacing at least a A^((a-1)/a)&gt;=3 A^(2/3)&gt;2(r-1)&gt;=Z-A. The strict inequality follows from A&gt;(r-1)² and r&gt;=3. Hence there is at most one such row for each possible common prime divisor. Assign any odd prime divisor of its exponent to each singleton; these labels cannot collide.

Putting the bounds together gives the surviving inequality

    T >= max(0, 3U-B-H-min(J_B,D_B,W)).                      (A)

This strengthens December 23's 2U-H-min(J,D) since B&lt;=U, J_B&lt;=J, and D_B&lt;=D. In fact even B and the previous cap min(J,D) give a stronger or equal bound; W refines it without asking for private prime labels. W can be obtained from the selected index mask by integer roots: for each odd e in [3,floor_log_(K+1)(Z)], compute t=floor_root(Z,e), and count distinct selected indices (r²-t^e)/2 for which t&gt;K is odd and A&lt;=t^e&lt;=Z. Spacing ensures no second power of the same exponent in the band. The cap is exact for the stated relaxed power condition, not a primality test.

**First unsupported inference:** the violation hypothesis supplies T=0, hence H+B+min(J_B,D_B,W)&gt;=3U. Nothing proved so far forces the opposite inequality at every fully activated dynamic cutoff. In particular B is additional magnitude information, not recoverable just by treating the exponent labels as known; there is no supplied efficient native evaluator of B or H. Even if these were supplied, a positive deficit at all relevant roots would still need proof. When U=0 the obstruction is vacuous. The full small-row absorption and previous-square conditions would also need their exact hypotheses preserved. No nonsquare UBC step follows.

### 3.1 Controls that separate strength from determinacy

The independent bounded audit uses fixed roots and exact reference arithmetic. Here are selected results. The counts apply to the selected rough rows, not necessarily to an activated prime-free prefix.

| r | K | U | H | B | Old lower bound | New lower bound | T |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 2 | 2 | 4 | 1 | 0 | 1 | 1 |
| 47 | 6 | 4 | 5 | 4 | 2 | 2 | 2 |
| 461 | 38 | 11 | 16 | 10 | 6 | 7 | 7 |
| 487 | 38 | 11 | 16 | 11 | 6 | 6 | 6 |
| 1061 | 49 | 13 | 21 | 12 | 5 | 6 | 6 |
| 1069 | 49 | 13 | 21 | 13 | 5 | 5 | 5 |
| 16453 | 94 | 21 | 35 | 19 | 7 | 9 | 9 |
| 16631 | 94 | 21 | 35 | 19 | 7 | 9 | 10 |

At r=13 the rows are 167 and 165=3*5*11: the extra magnitude information forces the single prime. At r=47 the cube 2197=13³ demonstrates the necessity of a nonzero singleton penalty. At r=1061 and 1069 the old shared exponent profile (21 ones), bit length 262, U=13 and K=49 does not distinguish the prime counts. B distinguishes them and (A) is exact.

But the stronger pair r=16453 and 16631 uses the actual dynamic cutoff K=94 in both cases. Both aggregate products have 589 bits, H=35 exponent ones, U=21, B=19 and singleton cap zero. The true T differs, 9 versus 10, and the preceding prime offsets are 50 versus 30 respectively. The exact audit checks all 94 numerical rows for each. These preceding primes lie within the adjacent-integer-square band, so the square is first in its gap; neither offset violates PSP. The shared summary in (A), even with the bit budget and full unweighted exponent histogram, cannot determine T or the left offset. The two inputs have different r: this is a collision of the stated summary, not a lower bound on algorithms given r.

### 3.2 Dual route: singleton exceptions rather than universal exclusion

**Lemma B (elementary density bound).** Among integers r&lt;=R, at most O(R^(2/3)) roots have any odd perfect-power row in the full adjacent-square band ((r-1)²,r²). Each nonsquare odd power belongs to at most one band. The number of odd powers with exponent 3 up to R² is at most R^(2/3); the sum over odd exponents &gt;=5 up to 2 log2 R is O(R^(2/5) log R). Thus the singleton penalty vanishes outside this exceptional set, and with the classical Chebyshev lower bound for the number of prime roots its exceptional proportion among prime roots is O(log R/R^(1/3)). This is an upper bound for a density-one simplification, not a uniform exclusion or a claim on gap width.

**Conditional comparison only:** assume the classical abc conjecture in the form c&lt;=C_epsilon rad(abc)^(1+epsilon) for positive coprime triples a+b=c. For singleton p^e=r²-2m, e odd&gt;=3, prime r and 1&lt;=m&lt;=K&lt;r, the triple is primitive (a divisor common to p and 2m would equal r, impossible). Its radical is &lt;=2K r^(5/3) since p&lt;=r^(2/3). At K=O(ln²r), any fixed 0&lt;epsilon&lt;1/5 gives r²&lt;=C_epsilon(2K r^(5/3))^(1+epsilon), impossible eventually. This would eliminate the exceptional singleton branch at the growing cutoff, not all multicomponent rough rows. No December 2026 announcement is used as an established proof of abc; even accepting the conjecture here does not establish PSP.

## 4. Faithful positional coordinates, conditional on supplied arithmetic

The new collision tells us what to preserve. We need the ordered divisor field, not just the multiset of exponents. By Dec 23 Lemma B, for known n&gt;=2 a supplied excess within 1/16 in absolute error already determines tau(n) in polynomial bit time, and conversely. The next lemmas work with mathematically supplied exact divisor counts at known integers. They are extraction results, not a PGS inference engine. Distinguish materialized integer size from the short symbol naming a product.

**Lemma C (all-row positional tags).** For the complete block of K rows, choose E0=floor_log_(K+1)(r²-2)&gt;=1, M=E0 K+1, and t_j=M+j. Form the weighted aggregate

    P_tag = product_(j=1)^K x_j^t_j.

A prime &gt;K occurs in at most one row. Its exponent e in that row is &lt;=E0, so its aggregate exponent h=e(M+j) has quotient e and remainder ej under division by M. In particular, the row index is recovered as (h mod M)/e, and this mapping is injective for private components. It recovers exponent patterns, not prime labels.

For each shared small prime p&lt;=K let v_pj be its valuation in row j, supplied or separately calculated using the known bounded coefficient catalog in this comparison. Let V_p=sum_j t_j v_pj. Remove exactly one occurrence of each nonzero V_p from the aggregate exponent multiset, counting repeated values. This is important: shared and private exponents can have equal numerical values. Equivalently cancel at the response level:

    R(k) = tau(P_tag^k) / product_(p<=K,V_p>0)(1+k V_p)
         = product_(private components)(1+k h).

The right-hand polynomial has degree &lt;=K E0, constant 1 and factors indexed by integers h&lt;=Q=E0(M+K). Given its values at k=1,...,K E0, interpolate over the rationals, and remove the factors 1+k h by exact polynomial division, testing roots -1/h. Known upper bounds imply polynomial bit complexity: coefficients have O(K E0 log(Q+1)) bits, rational interpolation uses polynomial-sized data, and Q is polynomial in K and log r. A factor-free scalar decoding of the supplying integer P_tag is not asserted; the factor operations in this reduction are on known bounded response coefficients or low-degree polynomials.

Alternatively the deterministic cover argument in the Dec 23 note, Lemma D, applies with bound Q+1. Its Mertens reciprocal-prime estimate gives O(log Q) powered readings with k&lt;=(Q+1)²; for a witness coefficient prime &gt;Q, valuation of the exact response isolates each h. This is an import from yesterday's conditional result, not a newly executed oracle.

For every private h found, decode row j and exponent e; then restore the small-prime valuations to that row and multiply (e+1) over its components. This reconstructs the full ordered tau field, hence its minimum and every zero-excess location. The numerical rows and r are known for this reduction; it does not solve endpoint determinacy from a bare aggregate, nor locate an unknown root.

Complexity: materializing P_tag takes O(E0 K² log r) bits. With interpolation the largest powered input is O(E0² K³ log r) bits. With greedy coverage its bound is O(E0 K² log r (Q+1)²). For K asymptotic to ln²r, E0=O(log r/loglog r), Q=O((log r)^4/(loglog r)^2); even the fewer-query branch has polynomial but very large expanded input (upper bound O((log r)^14/(loglog r)^5)). At most K E0 private atoms occur because each exceeds K, and small shared atoms have polynomial-size valuations. The decoding and supplied coefficient operations are polynomial in these explicit parameters, not a demonstrated speedup over evaluating the K rows directly. The full-tag test for r=1061 already materializes a 170,408-bit aggregate.

A cheaper special case: if all U selected pairwise coprime rows are known squarefree, use distinct known coefficient primes ell_j and weights t_j=ell_j-1. One supplied tau(P_tag)=product ell_j^omega(x_j) reveals the ordered omega sequence, hence tau(x_j)=2^omega(x_j). Expanded size O(U² log(U+1) log r) follows from the classical bound ell_U=O(U log(U+1)). The premise is needed: for tag ell=3, exponent 3 gives coefficient 7, which could be another row's tag. Squarefreeness is not inferred from the single reading.

**Lemma D (one-query fixed exponent-support extension).** Suppose pairwise coprime rows have all exponents drawn from a supplied finite set A0 of S0 distinct integers in [1,E0]. Choose distinct coefficient primes p_(j,e)&gt;max(E0,Z0), where Z0=U S0²+1. For row j choose t0 modulo V_j=product_(e in A0) p_(j,e) by CRT so that t0=-e^(-1) mod p_(j,e) for each e. All residues are defined and nonzero. Consider t_j=t0+V_j z, 0&lt;=z&lt;=Z0.

For any external tag prime p_(i,f), i!=j, and possible exponent e, the forbidden congruence 1+e t_j=0 mod p_(i,f) excludes at most one candidate z: e and V_j are invertible mod p, and p&gt;Z0. There are fewer than U S0² constraints, so deterministic enumeration of z finds a candidate avoiding all of them. Within row j, p_(j,e) divides 1+e t_j but cannot divide 1+f t_j for f!=e (since 0&lt;|e-f|&lt;p). Therefore, writing c_(j,e) for the number of exponent-e components in row j, the one exact response y=tau(product x_j^t_j) satisfies

    c_(j,e)=v_(p_(j,e))(y)/v_(p_(j,e))(1+e t_j).

All these coefficient primes can be taken polynomially bounded in U, S0, E0 by the usual elementary prime-count bound; enumerate only that bounded coefficient catalog. The weight t_j is at most (Z0+1) times the product of S0 such primes. Consequently the expanded product has polynomial bit length for fixed S0 when E0 is polynomially bounded in the input length, as it is here. It is not uniformly polynomial in S0. This is a conditional one-query result given the allowed support, and one can use the earlier aggregate response to supply that support. It does not say the support is cheaply available or remove its cost.

The synthetic control with U=3, A0={1,2}, primes ((17,19),(23,29),(31,37)) gives weights (237,942,92) and simulated exact response 1738038974694750. The valuation ratios reproduce all three profiles, for exponents ((2,1),(1,2),(1,1)). In the squarefree r=1061 and 1069 controls the one-query aggregates have 4524/4528 bits and their simulated responses have 81/78 bits. Ordered prime indices are [4,10,21,34,37,46] and [1,12,27,34,42]. These are supplied-response simulations; no native powered divisor counter was exercised.

### 4.1 A model lower bound that explains the trade

Consider U abstract ordered coprime rows with exponent profiles either (1) or (1,1), exactly floor(U/2) of the first kind, and no supplied row values. All arrangements have the same total profile. In a deterministic adaptive query model that returns only an unweighted subset product's exponent profile, or its divisor count on a power, the response is determined by the number of first-kind rows in the queried subset. Each response has at most U+1 possibilities. To distinguish the binom(U,floor(U/2)) arrangements requires depth q with (U+1)^q&gt;=binom(U,floor(U/2)), or q=Omega(U/log(U+1)). This is a decision-tree counting argument, not a computational hardness proof about real square blocks or an information bound when r is given. With only a single weighted total multiplicity and positive integer weights &lt;=V, at most U V+1 values can distinguish 2^U binary arrangements, forcing exponential V in U. The actual tag method uses richer powered divisor responses, so it does not contradict this bound. Even assigning distinct positive tags to all rows requires sum t_j&gt;=K(K+1)/2 and materialized log product Omega(K² log r) for these rows. Compressed symbolic input semantics cannot be assumed to cost the same as explicit integer evaluation.

**First unsupported inference for Lemmas C and D:** obtaining the required exact tau (or coarse DNI) evaluations with competitive bit complexity from the bare weighted integer, or obtaining a complete supplied small-prime/support state for free. A static coordinate constructed from supplied information is not an efficient native evaluator. An exact count on one ordinary prime's single profile also cannot recover its prime label. No cryptographic break or prime-generation benchmark is claimed.

## 5. How much arithmetic information is retained by one divisor count?

An independent agent rederived the two entropy scales and then located the classical primary literature. This is important prior art, not a new number-theory counting theorem. Let A(x) be the number of unordered positive exponent profiles realizable by integers &lt;=x, with the empty profile included. Sorting decreasing exponents onto the increasing consecutive prime labels minimizes the realization. This is exactly the A-number catalog of Hardy and Ramanujan (1917), as cited in Erdős and Mirsky, *The Distribution of Values of the Divisor Function d(n)*, Proc. London Math. Soc. (1952), [primary PDF](https://www.renyi.hu/~p_erdos/1952-12.pdf), first page and Theorems I and II. Let D(x) count distinct tau values; adding n=1 changes neither asymptotic. Their results give

    ln A(x) ~ (2 pi/sqrt(3)) sqrt(ln x/ln ln x),
    ln D(x) ~ (2 pi sqrt(2)/sqrt(3)) sqrt(ln x)/(ln ln x).

Theorem I gives the same leading asymptotic as D for B(x), the catalog of minimal ordered products whose exponents are q-1 with q prime. These are classical imports and clarify the prior Dec 23 order-of-magnitude profile count.

**Lemma E (information consequence).** For L-bit inputs, the standalone scalar tau needs Theta(sqrt(L)/log L) worst-case bits for an optimal code, whereas the complete unlabeled profile needs Theta(sqrt(L/log L)). The ratio of their logarithmic cardinalities is asymptotic to sqrt(2)/sqrt(ln L), tending to zero. By the pigeonhole principle at least one scalar tau fiber has size &gt;=A(2^L)/D(2^L), whose logarithm is asymptotic to ln A(2^L). Equivalently, under the explicit distribution uniform over realizable profiles, conditional Shannon entropy H(profile|tau)=H(profile)-H(tau)&gt;=(1-o(1))H(profile). This distribution is on profiles, not on integers or prime gaps; it says nothing about conditional entropy when n is supplied. This is the finite information-loss transfer, not a claim of factoring hardness.

### 5.1 A constructive scalar codec using bounded coefficients

**Lemma F (exact standalone coding with polynomial preprocessing).** Given L and a supplied tau(n) for n&lt;2^L, one can uniquely encode it at the optimal asymptotic storage order, without factoring n, and decode it back. Moreover an adaptive quantized rank budget attains the leading counting constant. Details below.

If e_i are the original positive exponents sorted decreasingly, then sum e_i log2(i+1)&lt;L. Factor each e_i+1 into primes q_ij (with multiplicity) and let b_ij=q_ij-1. The entire sorted atomic list b is uniquely determined by the factorization of the supplied scalar tau; all its prime factors are &lt;=L. This operation only needs the coefficient catalog up to L; division of n is not used. The supplied scalar is L-smooth since every original e+1&lt;=L. In particular sum b_ij&lt;=sum e_i&lt;L.

For an explicit relaxed budget, order each group in decreasing sequence. For any group, sum_j j b_ij&lt;=e_i: induct on the number t of atoms, using product_(j&lt;t)(1+b_ij)&gt;=2^(t-1)&gt;=t in the last product expansion. Give atom (i,j) a distinct provisional index h=2^(j-1)(2i-1), with log2(h+1)&lt;=j+log2 i. Therefore

    sum_(i,j) b_ij log2(h+1)
       <= sum_i e_i log2(2i)
       <= (4/3) sum_i e_i log2(i+1) < 4L/3.

The second inequality follows from (i+1)^4&gt;=(2i)^3. Compacting occupied indices and sorting atoms decreasingly cannot raise this weighted sum. With weights v_i=floor(log2(i+1)), all valid atomic lists satisfy integer cost sum_i v_i b_i&lt;=floor(4L/3).

Rank/unrank: let a_1&lt;...&lt;a_J be the positive atoms q-1 from the bounded prime catalog q&lt;=L. Count sorted lists fitting residual budget c at index i with atoms up to a_j. With C(i,0,c)=1 for c&gt;=0, recurrence

    C(i,j,c)=C(i,j-1,c)+C(i+1,j,c-v_i a_j),

omitting the second term if its cost exceeds c. The first branch skips the largest allowed atom and the second prepends one copy. All paths terminate, since an inclusion costs at least 1 and a skip reduces j. Bound i by the maximum possible length given c. Integer counts have polynomial bit size (even a trivial count (L+1)^O(L) suffices), and there are O(L³) states for the relaxed budget. Rank and unrank follow the two disjoint branch counts. Multiply (b_i+1) on decoding to recover exactly the scalar tau. Nonrealizable relaxed entries are harmless unused codes; this is a faithful codec for the supplied scalar, not for the original profile. The parameter L is shared.

For size of the relaxed catalog: split at index floor(L^(1/4)). There are at most (O(L)+1)^(L^(1/4)) head choices. The tail has sum of atoms N=O(L/log L), since its weights are Omega(log L). For tail multisets, split again after the first floor(N^(1/4)) allowed atom values. Their multiplicities have at most (N+1)^(N^(1/4)) combinations. The jth prime atom is &gt;=c j log(j+1) by the Chebyshev prime-count upper bound; the larger atom values have costs &gt;=c' j log N. Their multiplicity vectors thus fit an integer partition budget O(N/log N). For a partition budget u, the generating-product estimate exp(tu) product_(j&gt;=1)(1-exp(-tj))^(-1)&lt;=exp(3 sqrt(u)) at t=1/sqrt(u) follows by expanding the logarithm and using sum 1/k²&lt;=2. Including both heads yields logarithmic catalog size O(sqrt L/log L). The matching lower follows already from Erdős-Mirsky; independently, choose subsets of the first s=floor(c0 sqrt L/log L) coefficient primes as atom values q-1, realizing each at the smallest base primes. By Chebyshev, the bit cost of the largest such realization is O(s² log²s)&lt;L for small absolute c0; the 2^s products of distinct coefficient primes are distinct scalar values. Thus the simple exact codec achieves the correct order.

### 5.2 Leading-constant refinement (classical asymptotic imported)

The simple budget need not be optimal by constant. We independently reconstructed a uniform bound on the least atomic realization, also the kind of comparison underlying Erdős-Mirsky's proof of Theorem II in section 6. In the following cost argument logarithm bases affect only fixed constants. Let the original realization use decreasing e_i and the smallest successive primes p_i, with sum e_i log2 p_i&lt;L. For each e_i+1 assign its largest atom q_max-1 to old index i and assign any extra atoms to distinct unused indices beyond the original length; there are at most L atoms altogether. All used labels have log p&lt;=O(log L).

Split at theta=(log L)^6 and I=floor(L/(log L)^9), for sufficiently large L.

* If e_i&gt;=theta, each nonlargest factor q of e_i+1 is &lt;=sqrt(e_i+1). There are O(log L) such factors, so the additional cost at fresh indices is O((log L)^2 sqrt(e_i))=O(e_i/log L). The old-index contribution is &lt;=e_i log2 p_i.
* If e_i&lt;theta and i&lt;=I, each group's total atom cost is O(theta log L). All such groups cost O(L/(log L)^2).
* If e_i&lt;theta and i&gt;I, Chebyshev p_L=O(L log L) and p_i&gt;=i+1 imply log p_L/log p_i&lt;=1+O(loglog L/log L). Since the total atom weight in a group is &lt;=e_i, the total cost of these groups is at most that factor times their original cost.

Sum the three estimates and sort/compact all atoms. Uniformly for every realizable tau, the log2 of its least atomic realization is &lt;=L+O(L loglog L/log L). This is a cost estimate independent of finding original factors in the encoder. No threshold needs to be computed.

To exploit the estimate construct the bounded base-prime catalog up to index L using the elementary p_L=O(L log L) bound (ordinary coefficient catalog, not an nth-prime validation). Let M0=bit_length(L), v_i=floor(M0 log2 p_i)=bit_length(p_i^M0)-1, exact integer arithmetic. For the supplied atomic list compute c=sum v_i b_i and include c in a fixed bounded O(log L)-bit header. Rank and unrank using the same recurrence with these weights, restricting list length to L. We have c=O(L(log L)^2), so still polynomially many states and polynomial count bit size. For any catalog list affordable at c,

    sum b_i log2 p_i < c/M0 + c/M0²,

because v_i&gt;=M0 and sum b_i&lt;=c/M0 (empty list handled separately). Thus the catalog count is at most B(2^(c/M0+c/M0²)), up to inclusion of the empty list. For valid input c/M0&lt;=L+O(L loglog L/log L) and M0 grows, so Theorems I and II yield a rank length at most (1+o(1)) log2 D(2^L) uniformly, including the negligible header. Counting lower bounds show optimality in leading constant. Existence and encoding/decoding algorithm are distinct from evaluating the original divisor field.

Rejected simplification: the minimum atomic realization does not necessarily fit the original bit budget. Example n=120&lt;128 has tau=16, yet the atomic list (1,1,1,1) realizes first at 210. The relaxed and adaptive budgets repair that problem. A fixed small profile catalog checked exact rank/unrank; an adaptive quantized rank smoke test at L=4,7,8,12 reproduced every realizable scalar. These runs do not test asymptotic constants.

## 6. Adversarial method, local reproducibility, and limitations

Protocol source: Levent Alpöge and Ralph Furman, *More than two thirds of the zeta zeros are simple and on the critical line*, [arXiv:2608.13637v2](https://arxiv.org/pdf/2608.13637), Appendix B. We used independent branches, specific counter-controls, actual derivations, reversal from failed exclusion to a component-count deficit, independent cross-review, and a stop at remaining unsupported premises. We did not copy the original paper's scale of compute or claim equivalent independence to human referees.

Three independent parallel researchers worked on square-component capacity, entropy/representation, and positional reconstruction. The square researcher rederived the component-count identity and tested the stronger collision; the entropy researcher separately reconstructed the counting proof and the square obstruction, attacked hidden budget assumptions and located the prior art; the positional researcher separately derived the full-tag and CRT constructions and checked the overlap issue. Review assignments distinguished algebra/correctness (square identity, decoding), hidden assumptions and controls (activation, singleton power controls, noninjectivity), and computational complexity/representation size (expanded product, exact codec cost). Independent derivations from statements included the size bound and positional injectivity/cancellation. We did not perform a full zero-context recreation of all proofs, a formal theorem prover run, or independent human review. At saturation, further agreement cannot supply the missing global inequality or native evaluation algorithm.

Run from the repository root, with Python standard library:

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_24.py
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_23.py
python3 docs/proof-enhancements/scripts/verify_k128.py
```

The new script is a separate [bounded comparison audit](scripts/pgs_adversarial_audit_2026_12_24.py), not a generator, primality inference mechanism, or nth-prime validation. Trial arithmetic is used only to create independent small-row reference labels, fixed coefficient catalogs and simulated responses. No primes were computed for nth-prime validation. All log-cutoff comparisons use rational interval series with certified error and match the same integer cutoff at both endpoints. All tag arithmetic, root tests, catalogs and response valuations use exact integers. The smallest test block is r=13,K=2; the largest square rows tested by this script are near 16631², with K=94. Full all-row tag controls used nine small blocks. The larger two test blocks were used to attack aggregate determinacy, not to materialize expensive weighted aggregates. The shared/private collision control uses synthetic rows 33,169,51: shared p=3 and private p=13 both have aggregate exponent 18, and exactly one of the two occurrences must be subtracted.

Profile counts (including the empty profile), distinct scalar values and maximum fiber, for pinned bit limits:

| L | Profiles | Scalar values | Max fiber | Relaxed ranks |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 6 | 5 | 2 | 8 |
| 7 | 17 | 12 | 3 | 26 |
| 8 | 24 | 16 | 3 | 34 |
| 12 | 62 | 30 | 5 | 94 |
| 16 | 144 | 57 | 9 | 177 |
| 20 | 291 | 94 | 13 | 367 |
| 24 | 551 | 146 | 18 | 707 |
| 28 | 983 | 223 | 26 | 1100 |
| 32 | 1680 | 325 | 34 | 1824 |

All relaxed ranks round-tripped for those fixtures. The script was compiled and replayed with byte-identical stdout. The local Dec 23 checks and the pinned K128 certificate above 10^18 also ran. These are bounded checks only. No production 10^18 generator regime, full residual/base enumeration, Lean compilation, native divisor oracle, LP solver or cryptographic test was run. No program-level validation language is warranted.

SHA-256 of the new script: 577690ce10d2c08c8d6518b7b680b9ed953dc033a96797a0bd2c76b3bb6379c2.
SHA-256 of its stdout: 494e55a9d22e8a38c7e66278bb936053727d86c611156ffbc6ebf72891b1da3c.

## 7. State and next research direction

| Surface | State |
| --- | --- |
| GWR and deterministic successor | Proved under the canonical hypotheses, analytically reconstructed GWR score proof; existing Lean milestone has named premises. |
| Improved size deficit (A), density result, exact positional tag and scalar codecs | Research proofs under explicitly stated hypotheses, cross-reviewed, bounded local controls; not promoted to canonical status. |
| abc comparison | Conditional on the classical conjecture. Not evidence of an accepted December proof. |
| Fixed-window/local-exclusion simplifications and exact aggregate determinacy | Rejected in the exact scopes above. |
| PSP and UBC | Open. No universal placement inequality or theorem counterexample survived. |
| Native divisor/excess evaluator and endpoint recovery from compact aggregate | Open. Conditional reconstruction is not efficient native evaluation. |
| Spectral placement and cryptography | No new claim. No inference of RH from a classical Dirichlet series. |

The next concrete task is to seek a PGS-native control on the joint magnitude and incidence deficit H+B+min(J_B,D_B,W), distinguishing fully activated prefixes from freely chosen numerical blocks. If no global deficit is obtained, work on supplying positional readings without expanding the whole tagged product: explicitly define an input and output contract, and compare exact computation costs against the unweighted field. Separate construction of coordinates, evaluation, and inversion. The stronger aggregate collision rules out claiming that just one more unweighted count is an exact chamber coordinate. The practical target is a faithful ordered representation with a genuinely cheap evaluator, not another existence-only encoding.

Remaining formal/human review: the elementary square-count proof and integer-root cap, the earlier-divisor incidence bridge for GWR, the explicit bit complexity and imports of the conditional tag and rank codecs. Do not alter PROOF.md or theorem status on the basis of this note alone.
