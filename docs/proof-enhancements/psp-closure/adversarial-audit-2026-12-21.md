# PGS adversarial research: December 21, 2026

A block of composites immediately before a prime square contains far more independent arithmetic information than its small-prime coverage map reveals. Today we proved a quantitative rank bound for the divisor field of such a block, a corrected near-root capacity inequality, and a simultaneous rough-row result inside genuine square-winning gaps. We also showed that every feasible labeled small-prime incidence pattern occurs in a genuine square-winning gap at a smaller, logarithmic activation scale. This separates lossless arithmetic representation from the much simpler task of identifying which rows are covered by small primes.

**Status:** non-authoritative research deductions, subject to external mathematical and formal review. Classical analytic inputs are comparisons, never PGS output selectors. No counterexample to or proof of the proposed log-squared placement law was found. No canonical proof, theorem status, or generator is changed.

Source snapshot: [461e0e97be7a1501c37d064aa24ee0d346673714](https://github.com/zfifteen/prime-gap-structure/commit/461e0e97be7a1501c37d064aa24ee0d346673714), yesterday's research commit. Reviewed repository instructions, theorem text, status and Lean ledgers, active artifacts, and prior December 18, 19 and 20 reports. Prior arithmetic geometry lessons about exact-copy, ultrafilter computability, rank, entropy and ineffective bounds are used only with explicit representation hypotheses below.

## 1. Continuity and the exact question

The native ordered gap object is the divisor-count field tau(n) on the interior of consecutive primes p and q. Write d_I for its minimum, and w for the first row attaining that value. The proved Gap Winner Rule selects w as the unique maximizer of F(n)=(1-tau(n)/2)log n, or minimizer of excess E(n)=-F(n). This concerns ordering, not the position of w.

For clarity, reconstruct the key earlier side of the current proof. For k<w in a composite interval, set H=w-k, b=floor(sqrt w), e=tau(k), d=d_I. Bertrand gives w<2k. Each of the H earlier rows has tau>=d+1, and each proper divisor can be paired with a divisor a between 2 and b. Each a occurs in at most H/a+1 rows. Consequently H(d-1)<=2 sum_{a=2}^b(H/a+1)<=H(1+log(w/4))+w/2. The last step uses the harmonic integral and 4(b-1)<=b²<=w. With x=H/w<1/2, the strict log chord gives log(w/k)<2(log 2)H/w. Combining gives (d-1)log(w/k)<(log 2)(2+log(w/4)). Then 2(F(w)-F(k))>=(log w)-(d-1)log(w/k)>(1-log 2)log(w/4)>=0. The later side follows from ordered comparison. No finite base enters this deduction. The December 20 tangent alternative and divisor-incidence injection remain available for formalization.

The proposed universal cutoff is C(n)=max(64,ceil((log n)²/2)). Universal bounded compression (UBC) asks w-p<=C(q); Prime-Square Proximity (PSP) asks r²-p<=C(r²) for the first interior prime square w=r². For odd prime r, put M=floor(C(r²)/2), and x_m=r²-2m. Under a PSP violation, all x_m, 1<=m<=M, really are composite interior rows. The nearest earlier prime square lies below p. These hypotheses must not be replaced by a numerical window in which some rows can be prime. The two conjectures are distinct (C(r²)<=C(q)), and neither is a bound on total gap width.

The canonical square audit already records two invalid steps: small factors can occupy many rows (e.g. m=2 mod 3 when r>3 is prime); in 2m=h²+d'(h-r), taking d'=1 uses the coefficient h-r<0 in the wrong direction. The control r=83, m=1, ell=71, cofactor=97, h=12, d'=2 is in the genuine gap (6883,6899), but only six units from the left endpoint. It refutes the local step, not PSP. The pinned K128 certificate remains a counterexample to the fixed 128 bound only. Replayed today with offset 134. The optional finite base and residual tables have stated finite scopes; they cannot discharge the analytic tail.

Today the primary target is a collective constraint on the row field, with exact arithmetic controls before any wider claim.

## 2. A corrected collective capacity bound near the root

**Elementary lemma.** Let r be an odd prime, 1<=K<sqrt r, and consider the composite rows x_m=r²-2m, 1<=m<=K (no assumption about the other rows). For each use the least prime factor ell=r-h and cofactor r+h+d'. Both h and d' are even; h>=2. Exactly,

    2m = h² + d'(h-r).

If d'<=-2, the right side is at least h²+2(r-h)>=2r, impossible since m<r. Thus d'>=0. When d'=0, m=h²/2=2j², so at most floor(sqrt(K/2)) symmetric rows occur. When d'>=2, h²+2h>=2r+2m and h>sqrt r (r+2sqrt r<2r+2). For a fixed positive d', increasing an admissible even h by 2 increases the value of m by 2h+2+d'>K. Hence every positive d' occurs at most once in these rows.

For any real 0<=H0<r, the number with h<=H0 is bounded by

    floor(sqrt(K/2)) + floor(H0²/(2(r-H0))).

Indeed d'=(h²-2m)/(r-h)<H0²/(r-H0) for such a nonsymmetric row. Count the possible positive even d' using their injectivity. This is a valid replacement for a restricted near-root capacity argument. It is NOT an exclusion of all nonsymmetric rows. As H0 approaches r, the bound becomes large. The failed proof implicitly needed a uniform bound on h or d' that has not been established. This applies to the actual dynamic M eventually, since M<sqrt r for sufficiently large r; it does not establish full activation.

## 3. Rough rows in the whole numerical block and in actual gaps

The count of rows with no small factor has a much tighter scale than the old cap assumed. Write R_K(r;z) for the number of indices 1<=m<=K with no prime t<=z dividing x_m. This definition includes prime rows when x_m>z; it is not automatically a composite count.

### A. Uniform upper bound and positive-proportion lower bound

For z>=K and odd r, each odd prime t<=K prohibits one residue m=r²/2 mod t. By the unconditional upper sieve in Tao and Teravainen, Lemma 3.2, and Mertens' product bound, uniformly in r,

    R_K(r;z) <= A K/log K                       (K>=3).

In particular R_M(r;M)=O(M/log M) in the full dynamic numerical block. Under full activation the remaining M-R_M rows are the small-factor composites. This is M-O(M/log M), not an upper bound by pi(M)+floor(sqrt(M/2)).

There is a matching lower order for a positive proportion of prime roots. Fix a>0 and let K be of order (log R)^a with 0<a<=2, z=ceil(2(log(2R))²)>=K (assume K<=z). Consider prime roots R<r<=2R and the set B of indices m<=K with m not congruent to 2 mod 3. For odd prime t<=z define rho_t(m) to count reduced residues u mod t with u²=2m mod t, and g_t(m)=rho_t(m)/(t-1). The prime 2 is irrelevant. For m in B, g_3=0. For t>=5, g_t is 0 or 2/(t-1), including zero if t divides m, and g_t<=1/2.

For each m uniform lower Bonferroni works exactly as in yesterday's Section 2B, now without imposing an extra prime modulus. Let V_m=prod_{3<=t<=z}(1-g_t(m)), product over primes. Truncate at the least odd J>=100 loglog z, with squarefree d made of the selected primes and at most J factors. CRT gives rho(d)=prod rho_t distinct reduced classes mod d; their expected count in the dyadic root interval is N*g(d), N=pi(2R)-pi(R). The sum of the absolute discrepancies weighted by rho(d)<=2^J is negligible compared with N/(log z)^2: d<=z^J=R^o(1), 2^J=(log z)^O(1)<=log R eventually, and Bombieri-Vinogradov gives arbitrarily large fixed log savings for the sum of maximum reduced-class errors. Distinct d are summed once. Bonferroni is a lower bound because J is odd. Uniformly V_m>>1/(log z)^2 by comparison with prod(1-1/t)^2 for t>=5, and S=sum g_t<=3 loglog z+O(1). The omitted absolute main-term tail is at most sum_{j>J}S^j/j!=O(2^-J)=o(V_m). Thus for all m in B the count of rough prime roots is at least (1-o(1))N V_m, uniformly.

Improve the lower mean beyond the pointwise bound. For t>=5, in each complete block of t indices of either allowed residue class mod 3, the sum of g_t is exactly 1: summing rho_t over all m residues counts the t-1 nonzero roots once. The unfinished block costs O(1) because g_t<=2/(t-1). Therefore the average of g_t over B is 1/t+O(1/K), uniformly for t<=K. For K<t<=z use g_t<=2/(t-1), whose sum is O_a(1) since log z/log K is bounded. Also sum g_t²=O(1) uniformly. Using log(1-g)>=-g-2g² for 0<=g<=1/2 and Mertens gives

    average_{m in B} log V_m >= -loglog K-O_a(1).
    sum_{m in B} V_m >>_a K/log K.

The second line is Jensen's inequality (or AM-GM). Summing the uniform Bonferroni lower counts yields >>_a N K/log K rough incidences. Since each prime root contributes at most A K/log K by the upper bound, a positive proportion of the N roots contribute at least c_a K/log K each. No independence of primality across rows was assumed.

Taking K=floor((log R)^2)<=M(r) on (R,2R], z>=M(r), gives R_M(r;M) of exact order M/log M for a positive proportion of roots. These are numerical blocks, not necessarily inside their prime gaps. Under the hypothetical full activation condition, each such rough row would require a proper prime divisor >M, private to that row because a shared odd prime divides m-n. If the row is prime, its large factor is itself and not proper. Hence roughness alone cannot decide activation.

### B. Genuine gap version including nonsymmetry

For fixed 0<a<1 put H=floor((log R)^a), K=floor(H/2), z as above. The positive proportion from A survives after excluding roots with a prime at some signed distance <=H from r². Reproduce the December 20 Section 2A estimate: for fixed signed nonzero u, forbid r=0 mod t up to Z=R^(1/4), and forbid r²+u=0 mod t for t>B0=max(3,H) through Z. Added classes do not overlap zero. Tao and Teravainen's upper sieve and Ford, Heath-Brown and Konyagin Lemma 3.1 bound the count by O_delta(R |u|^delta log B0/(log R)^2), also for reducible shifts. The uniform quadratic-prime-pair estimate costs O_delta(R H^(1+delta) log(H+3)/(log R)^2) over all signed offsets; choose delta>0 with a(1+delta)<1. This is o(N). Neither Hardy-Littlewood nor RH was used.

Also remove roots whose adjacent integer-square intervals contain no prime. By Heath-Brown Theorem 1, the total length of gaps of width >=sqrt p with starts p<=Y is O_eta(Y^(3/5+eta)). At dyadic R the failed adjacent-square intervals charge length >=R per interval, disjoint on each side, to such gaps (start <=4R²). This gives O_eta(R^(1/5+eta)) bad roots after reparameterizing eta. Thus the remaining positive proportion have both endpoint distances>H and r² as the only integer square in their gap. These are genuine first-square GWR winners, and all first K backward odd rows are composite.

For each such root at least c_a K/log K rows are rough at threshold z>=M(r). Remove the O(sqrt K) possible symmetric rows m=2j². This leaves order K/log K nonsymmetric rough composite rows, with d'>=2 and distinct least prime factors >z (indeed the rows are pairwise coprime). Every such index m also lies below floor(sqrt r/2) eventually. This is a simultaneous growing family of controls against the local 4c.2b exclusion, stronger than the single-row December 20 result.

Compounding with Section 2: if U>=c_a K/log K such rows occur, put H0=sqrt(c_a r K/(4 log K)). Since H0=o(r), the near-root capacity bound is sqrt(K/2)+(c_a/8+o(1))K/log K<U/2 eventually. At least half the rough nonsymmetric family then have h>H0, and their positive adjustments are distinct. The corrected inequality cannot be closed by confining all h to a fixed multiple of sqrt r.

**First unsupported inference:** replacing H by C(r²) breaks a(1+delta)<1. The full numerical-block result A supplies no endpoint exclusion at that scale. Nor does pairwise coprimality supply a bound on how many proper factors exist. No PSP violation or closure follows.

## 4. A rank-trace theorem for the PGS arithmetic field

This is the strongest exact algebraic result today, and needs no sieve or distribution premise. Consider x_j=r²-2j for odd integer r and 1<=j<=K<r. Let x_min=r²-2K>1. For every prime ell occurring in at least one row, define V_{ell,j}=v_ell(x_j). Give each prime one owner i where V_{ell,i} is maximal (ties arbitrary). Define the non-owner factor product

    W = product_ell ell^(sum_j V_{ell,j} - max_j V_{ell,j}).

For each non-owner j, ell^{V_{ell,j}} divides both x_i and x_j, hence divides 2(j-i). Since all rows are odd, V_{ell,j}<=v_ell(j-i). Summing over j!=i gives v_ell(W)<=v_ell((i-1)!(K-i)!)<=v_ell((K-1)!). Therefore

    W divides (K-1)!.

Prime factors >K cannot occur in two rows. W is consequently computable by extracting only small-prime powers through K; no residual factorization needed for this quantity (given r,K). In particular, the proof accounts for repeated occupancy and arbitrary multiplicities, unlike a one-prime/one-row approximation.

**Rank bound.** Let D_Q denote rational-linear span dimension. Then

    D_Q{log x_j : 1<=j<=K}
       >= K - floor(log W/log x_min)
       >= K - floor(log((K-1)!)/log x_min).

Proof: build a real K by K ownership matrix A with column j given by

    A_ij = sum_{ell owned by i} V_{ell,j} log ell / log x_j.

Every column sums to one, each entry is nonnegative, and the sum of off-diagonal entries is at most log W/log x_min. Thus tr A>=K-log W/log x_min. A has induced 1-norm 1, so all complex eigenvalues have modulus <=1. The number of nonzero eigenvalues counted with algebraic multiplicity is <=rank A because zero's algebraic multiplicity is at least its geometric multiplicity. Therefore tr A<=sum |lambda|<=rank A. No symmetry, normality or diagonalizability is needed. A is a product of an ownership-log weight matrix, the integer matrix V, and an invertible log diagonal. Hence rank_R A<=rank_R V=rank_Q V. Finally rational dependencies among log x_j are precisely kernel relations of V: clear denominators, exponentiate, apply unique factorization. Integer rounding yields the bound.

The weaker clean-room proof uses only factors >K. For each small odd prime mark one row of maximal valuation. Unmarked small parts collectively divide (K-1)!; at most floor(log((K-1)!)/log x_min) unmarked rows can be entirely K-smooth. Thus at least K-pi_odd(K)-floor(log((K-1)!)/log x_min) rows have private primes, and each private prime forces the corresponding coefficient of any log relation to vanish. The trace argument removes the pi_odd term and also exploits small factors.

An independent elementary route for formalization: a column with off-diagonal mass <1/2 has strict diagonal dominance. At most floor(2 log W/log x_min) columns fail this condition, and the principal submatrix of good columns is nonsingular by the maximum-absolute-coordinate argument on its transpose. This establishes the same near-full-rank asymptotic without spectral theory, at a factor-two loss in the deficiency bound.

Consequences:
- For K of log-squared order, D_Q>=K-O(log r loglog r)=(1-o(1))K for every such block. For K~(log r)^a, 0<a<1, the factorial bound actually gives D_Q=K eventually.
- On a genuinely activated composite block, E(x_j)=(tau(x_j)/2-1)log x_j has a nonzero rational scalar, so its rational span has exactly the same dimension. Outside activation a prime row has E=0; no unconditional excess-rank equality there.
- The proof also works for step 1 consecutive integers >1 (and any progression whose step is coprime to each row). Hence for any K there exist composite intervals of length K with full excess-rank K: start immediately after N+1 for N a sufficiently large multiple of (K+1)!, so N+2 through N+K+1 are composite and their minimum is > (K-1)!. These lie in genuine gaps. No bound on winner position is negated by this observation.
- For a relation-faithful rational-coordinate representation c_j in Q^D, with no spurious rational relations, ker(a -> sum a_j c_j) is contained in ker(a -> sum a_j log x_j). Thus D>=D_Q. A fixed rational-linear dimension cannot faithfully encode every complete DNI field. This is NOT a bound on arbitrary real-coordinate dimension (R itself has infinite Q-dimension), nonlinear encodings, or bit size. The symbolic formula x_j=r²-2j plus r,K stored in binary is an O(log r+log K)-bit description of the entire numerical block, and can give exact symbolic logs on demand. Computing excess additionally requires tau, whose cost cannot be ignored. The theorem supplies neither fast decoding of tau nor endpoint determinacy.

This is a direct, checked transfer of the prior rank and faithful-versus-scalar controls, not a claim that all compression is impossible. Its ownership trace is inspired by the rank/trace style in Appendix B, not a use of the zeta-zero argument. Classical literature on large prime factors and multiplicative dependence in short intervals includes Sylvester-Schur, and Erdos and Turk, Products of integers in short intervals (1984), Section 4. No novelty claim relative to the literature is made without deeper comparison.

## 5. Arbitrary small-prime signatures and their information loss

A separate classical comparison shows why capacity based solely on a realizable periodic small-prime mask faces a concrete obstacle.

Let K=floor(c log X) for sufficiently small fixed c>0, P0=product of odd primes t<=2K, and let a0 be ANY reduced residue class modulo P0. Consider the signed nonzero rows m in [-K,K], each x_m=r²-2m. Prescribe r=a0 mod P0. A labeled mask records, separately for each t<=2K, exactly which signed rows are divisible by t.

**Completion theorem:** for all sufficiently large X, every such mask is realized by some prime root sqrt X<r<=X whose enclosing gap contains no other integer square and whose two endpoint distances exceed 2K.

Proof: small-prime-covered rows need no further constraints. The same uniform upper sieve for the row index, now shifted to an interval of length 2K+1, bounds uncovered rows by A K/log K for an absolute A (including or omitting m=0 only changes at most one). For each uncovered signed m choose a distinct odd prime t_m>2K, t_m=1 mod 8|m|, t_m<=K^16. These exist uniformly: Maynard's unconditional prime-in-progression lower bound (2013 Theorem 3.2; arXiv version Theorem 2), applied with x=K^16 >= (8|m|)^8 eventually, supplies >> K^14/log K choices for large moduli (a weaker bound than the direct K^14.5/log K suffices); bounded small moduli use fixed-modulus PNT-AP. Removing primes <=2K and previously chosen primes leaves many. Quadratic reciprocity gives a nonzero b_m with b_m²=2m mod t_m, including negative m since t_m=1 mod 8. CRT extends the prescribed class to a reduced class mod Q0=P0 product t_m. Since log P0<=3K eventually,

    log Q0 <= (3+16A)K.

Choose c<1/[8(3+16A)]. Then Q0<X^(1/8), Q0 tends to infinity, and Maynard gives >> X^(13/16)/log X prime roots in this class up to X. Remove at most sqrt X small roots and O_eta(X^(1/5+eta)) adjacent-square exceptions by the preceding Heath-Brown argument summed dyadically. Plenty survive. Every signed odd row is composite by a proper small or assigned large divisor, and every odd displacement from the odd square gives an even composite. Thus distances exceed 2K. The assigned t_m is private among signed rows, since a shared factor would divide m-m' with |m-m'|<=2K. The original labeled mask is unchanged.

The exact first unsupported extension is K of log-squared order: P0 alone then has log size of that order, exceeding the X>=Q0^8 range. This procedure gives existence, not exact chosen endpoint values, not a fast encoder of gap successors, and not a PSP counterexample.

**Representation consequences at the certified logarithmic scale.** For each t<=2K odd prime, the signed row range sees every nonzero residue mod t. Each of the (t-1)/2 possible nonzero square residues produces a nonempty column mask, and different such masks have disjoint support. Choices are independent by CRT and all product choices occur in genuine square-winning gaps by the theorem. Thus the exact count of labeled masks is

    N_K = product_{3<=t<=2K prime} (t-1)/2,
    log N_K = 2K+o(K).

The asymptotic follows from the prime number theorem and sum 1/t=O(loglog K). A self-contained lossless fixed-length binary code for these masks requires at least ceil(log_2 N_K) bits worst case. A mixed-radix code indexing each square residue achieves exactly that length. Variable-length maximum size loses at most one bit. This is a constructive, efficient representation of the mask only.

The affine hull of the flattened labeled masks has exact real dimension

    D_K = sum_{3<=t<=2K prime} (t-3)/2
        ~ K²/log(2K).

Each set of column masks is linearly independent by disjoint nonempty supports, so its affine dimension is one less than its cardinality. The Cartesian product makes the sum of those affine dimensions exact. Partial summation with PNT gives the asymptotic. Every exact affine linear decoder from d real features (with no root-dependent side information) needs d>=D_K, although nonlinear discrete encoding takes only O(K) bits. These are different representation models.

Even stronger, if labels are merged into a single covered/uncovered bit vector, the uncovered support always has size O(K/log K) by the upper sieve. Hence the number of possible union masks is at most

    sum_{j<=A K/log K} binomial(2K,j)
       = exp(O(K loglog K/log K)) = exp(o(K))

(where integer floors can be used; the upper estimate follows from the elementary binomial bound). Pigeonhole therefore gives a single union mask with at least exp((2-o(1))K) distinct labeled masks, ALL realized in genuine first-square gaps. A union-only enumerative code needs only O(K loglog K/log K) bits. This proves an exponential fiber size for forgetting labels rather than assuming it from a rank heuristic.

Important limits: the decoder receives only the code and shared K and prime catalog. Given r as free side information, all incidence columns can be computed directly and the additional storage lower bound disappears. None of these results proves ambiguity of endpoints given the full divisor field, nor an efficient inversion of a cryptographic function. The masks do not determine the full multiplicities or tau values. Every actual completion has its own endpoints, not a chosen endpoint common to the family.

## 6. Exact controls, review and formal status

Reproduce from repository root:

    python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_21.py
    python3 -m py_compile docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_21.py

The [single-file standard-library companion](https://github.com/zfifteen/prime-gap-structure/blob/main/docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_21.py) uses exact integers and Fraction; classical divisibility and certificate replay are downstream proof support, not PGS inference or nth-prime validation. No production search or nth-prime validation was run. SHA256 e43a35091ebba1c055e3d6ebaa291225c42f44ef57c7c628a9c65bb3bac1796d.

The previous high-root fixture was replayed by recursive Lucas order certificates and all 99 composite interior rows. r=1000006981, p=1000013962048734289, q=1000013962048734389, square offset 72, right distance 28. The same rational enclosure proves C(r²) and C(q) lie in [841,882]. Exactly 35 backward odd rows are strictly inside the gap. Nine have no divisor from 2 through 441: m=1,12,16,19,22,24,27,30,31. These are all nonsymmetric. No PSP violation.

| K | W bit length | Exact trace rank lower bound | Rows with private prime |
|---:|---:|---:|---:|
| 35 | 75 | 34 | 35 |
| 421 | 2340 | 382 | 421 |
| 441 | 2474 | 400 | 441 |

The last column establishes exact log rank K by small-part extraction alone; for K=35 this also establishes exact excess rank 35 on the certified composite prefix. K=421 and 441 are numerical blocks, and m=36 is actually p (prime); no full activation or exact excess rank is asserted. The tests use exact floors by powers x_min^b<=W<x_min^(b+1), not floating logs.

Executed local output:

    pinned source: 461e0e97be7a1501c37d064aa24ee0d346673714
    certified genuine prefix: 35 odd rows, 9 rough at M<=441: [1, 12, 16, 19, 22, 24, 27, 30, 31]
    rank and factorial small-part identity: 3660 small blocks
    r,K,pi_odd,b,private lower,private,W bits,c,trace rank lower: 1000006981 35 10 2 23 35 75 1 34
    r,K,pi_odd,b,private lower,private,W bits,c,trace rank lower: 1000006981 421 81 51 289 421 2340 39 382
    r,K,pi_odd,b,private lower,private,W bits,c,trace rank lower: 1000006981 441 84 54 303 441 2474 41 400
    exact valuation-matrix rank checks: 153
    rank-deficient control: r=97, K=83, relation bits 24892
    near-root capacity controls: 302 prime roots, 7130 composite rows
    wheel mean: 5760 21 68224 533/45
    signed masks: 180 affine dimension 12 bits 8 max covering modulus bits 59 (CRT roots not asserted prime)
    union masks: 50 max labeled fiber: 12
    assigned t_m: {-7: 113, -6: 97, -5: 41, -4: 193, -3: 73, -2: 17, -1: 89, 1: 137, 2: 241, 3: 313, 4: 257, 5: 281, 6: 337, 7: 449}
    All exact local proof-support controls passed.

The rank-deficient control at r=97, K=83 explicitly verifies a nontrivial multiplicative relation (coefficients in script) with a 24,892-bit common product, disproving unconditional full log rank for every K<r. The wheel mean exactly matches the product of reduced-class proportions on 5,760 finite CRT tuples, not a test of BV. For K=7 all 180 labeled masks were completed synthetically, with 50 distinct union masks and maximum fiber 12; exact rational elimination gave affine rank 12, and the mixed-radix code round-tripped each mask. The synthetic integer CRT roots were not asserted prime; the analytic theorem, not this experiment, proves genuine-gap realizability for large X. A local control cannot establish an asymptotic constant. Replayed the exact December 20 audit (byte-matched pinned source) and pinned K128 certificate, including 4,656 GWR windows, 453,088 ordering keys, 62,249 tangent identities; no production generator change.

**Review contract:** Following Appendix B, exploratory tracks were separate from criticism. Four independent research agents attacked full square incidence, endpoint/CRT completion, uniform analytic bounds, and clean-room rank. The rank proof was rederived from the theorem statement only, then sharpened through trace. The algebra and complexity consequences were reviewed independently of the proposer; the uniform analytic mean and completion argument were cross-reviewed with distinct failure modes (hidden endpoint premise, local residue obstruction, uniformity and size). Exact finite checks tested signs, CRT and rank without using experiments as proofs. No confidence or vote was used as mathematical evidence. The remaining formal and external reviews are explicitly pending; redundant internal review stopped at saturation.

| Review criterion | Result | Action / limit |
|---|---|---|
| Claim alignment with PROOF.md and full gap hypotheses | Passed local research review | Separate numerical, partial and full activation |
| Algebra, parity, factorial and trace bounds | Passed local research review | Integer exact checks, no arbitrary precision log needed |
| Representation and complexity | Passed local research review | Explicit rational and affine models; root side information considered |
| Reproducibility and applicable prior certificate regression | Passed local proof-support replay | Python compile/run, fixed high-magnitude fixture, no production claims |
| Diff and prose scope | Reviewed locally before commit | Only this note, script, append-only changelog; render and remote scope check before push |
| Lean and full production regression | Not executed | No lean/lake/elan or full repository checkout available; no program-level validation claim |

The current [Lean audit](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/lean-readiness.md) and source show GWR.lean still packages EarlierSideClosed; BoundedCompression.lean uses SquareBranchCapacityContra and AnalyticUBCClosure; ChamberReset.lean supplies a necessary near-root bound, not universal exclusion. The July milestone remains a historical conditional machine-check, and today's rank and near-root results have no Lean implementation. Useful first formal target is the elementary valuation-difference and factorial divisibility lemma, then diagonal dominance or stochastic trace, not a proof of UBC by assuming its tail.

## 7. Cumulative result and next direction

- The GWR theorem stands with its strict earlier margin, independent of placement. The fixed K128 rule stays false. PSP and UBC stay open; earlier small-prime and nonsymmetric closures remain invalid. The new admissible capacity concerns bounded h only.
- Yesterday's almost-logarithmic gap activation and single rough row now compound to a positive proportion of actual square winners with order K/log K such rows. The full numerical block has the same optimal rough-slot order on a positive proportion, but no proof of complete activation. Prior nonsquare winner lower bounds and the density-one prefix load estimate remain unchanged.
- The rank/trace and labeled-mask affine and entropy results put precise limits on what "compression" can mean: full faithful rational relation preservation is not the same as winner-only, sparse union, or parameterized computation. They do not settle endpoint determinacy. The next exact question is what additional information beyond union coverage and rank can distinguish a proper large factor from a prime row, while keeping the actual left prime endpoint; a bounded certificate for at least one prime in the full dynamic block would require a new mechanism. The corrected capacity inequality can restrict a candidate mechanism with an independent bound on h, but no such bound survives today. Do not infer RH from DNI Dirichlet series identities or infer an RSA, ECC or lattice break. No cryptographic attack was attempted.
- Prior source-to-spectral placement remains unresolved: dimension of an arithmetic field or a finite ownership matrix is not a spectral placement theorem for zeta zeros.

Substantive session shorter than a measured hour. The completed local review supports the stated mathematical deductions, not formal or human peer endorsement. Local Lumos state, principal machine-only memory, Lean toolchain, and the full production suite were not available here.

## Source and continuity links

Pinned repo paths and primary comparison sources read for this session:

- [AGENTS.md](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/AGENTS.md), [PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/PROOF.md) (lines 118-245 GWR; 324-345 placement; 347-375 fixed cutoff; 376-418 finite computations; 420-479 PSP), [STATUS_TIERS.md](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/STATUS_TIERS.md), [RESULTS.md](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/RESULTS.md).
- [Square audit](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/psp-closure/s1-sublemma-4c2.md), [December 18](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-18.md), [December 19](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-19.md), [December 20](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-20.md), [prior script](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_20.py), [K128](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/docs/proof-enhancements/scripts/verify_k128.py).
- [Continuity START_HERE](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/research/00-index/continuity/START_HERE.md), [ACTIVE_TARGET](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/research/00-index/continuity/ACTIVE_TARGET.md), [continuity contract](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/research/00-index/continuity/continuity_and_shape_contract.md), [prefix target](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/research/04-bounded-compression/docs/prefix_attainment_theorem_target.md), [completion audit](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/research/04-bounded-compression/docs/current_completion_audit.md).
- [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/lean-4/PGS/GWR.lean), [BoundedCompression.lean](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/lean-4/PGS/BoundedCompression.lean), [ChamberReset.lean](https://github.com/zfifteen/prime-gap-structure/blob/461e0e97be7a1501c37d064aa24ee0d346673714/lean-4/PGS/ChamberReset.lean).
- Tao and Teravainen, [arXiv:2109.06291](https://arxiv.org/pdf/2109.06291), Lemma 3.2 (unconditional upper sieve); published [DOI 10.1112/jlms.12663](https://doi.org/10.1112/jlms.12663). Ford, Heath-Brown and Konyagin, [arXiv:1411.6543](https://arxiv.org/pdf/1411.6543), Lemma 3.1 (possibly ineffective constants).
- Heath-Brown, [arXiv:1906.09555](https://arxiv.org/pdf/1906.09555), Theorem 1; Maynard, [arXiv:1201.1777](https://arxiv.org/pdf/1201.1777), Theorem 2, published [Acta Arithmetica 157 (2013)](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/157/3/83060/on-the-brun-8211-titchmarsh-theorem) Theorem 3.2.
- Wu, [DOI 10.1017/S144678871800023X, full publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf), equation (2.1) for Bombieri-Vinogradov. Ordinary PNT, Mertens and CRT used in named comparison deductions.
- Shorey and Tijdeman, [Prime factors of arithmetic progressions and binomial coefficients](https://pub.math.leidenuniv.nl/~tijdemanr/shoretij.pdf), survey context. Erdos and Turk, [Products of integers in short intervals](https://bibliotekanauki.pl/articles/1392673.pdf), Section 4, multiplicative dependence literature.
- Alpöge and Furman, [arXiv:2608.13637v2](https://arxiv.org/pdf/2608.13637), Appendix B, research protocol only, not a mathematical premise for PGS.
