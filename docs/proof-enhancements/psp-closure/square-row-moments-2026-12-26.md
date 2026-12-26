# What the position of a divisor count adds

**December 26, 2026. Research proof support and bounded comparisons.**

The two square blocks disputed in today's audit really do have the same December 24 summary. The second contains an extra prime because two units of component load fall on the same row. We can measure that overlap directly.

A harder block shows why whole numbers matter. At root 424171123, the first three signed sums allow 3,195 ways to distribute nine whole units among the permitted rows. The fourth sum eliminates every one. If we allow fractions of a unit, even the first five sums fit. These are exact statements about the specified data and comparison models.

[Source before this addendum](https://github.com/zfifteen/prime-gap-structure/commit/97a7def43e2160e7a92815824257309f84c72894) · [Reproduction script](scripts/pgs_square_row_moments.py) · [Canonical proof](../../../PROOF.md)

## 1. The comparison that resolves the December 26 question

For an odd prime root `r`, take `C = max(64, ceil(2 ln² r))`, `K = floor(C/2)`, and look at `x_m = r² - 2m` for `1 <= m <= K < r`. These are the odd integers in the numerical window. When this is the first prime square in its gap, a violation of Prime-Square Proximity (PSP) would force every row inside that gap. The window can contain primes.

The [December 24 script](scripts/pgs_adversarial_audit_2026_12_24.py) filters the **whole** window in `size_bound`. It keeps a row if every prime divisor exceeds `K`. These are the K-rough rows. The [December 26 reconciliation](adversarial-audit-2026-12-26.md) tested all rows and the actual prime-free prefix. Neither selection implements that filter. A component here is a maximal prime power, counted once per distinct prime base. The bit length is taken after multiplying just the selected rows.

| Reading | 16453 | 16631 |
| --- | ---: | ---: |
| Full numerical rows | 94 | 94 |
| Rows strictly inside the gap before the square | 24 | 14 |
| K-rough rows U in the full window | 21 | 21 |
| Components H | 35 | 35 |
| Components greater than r, B | 19 | 19 |
| Exponent list | 35 ones | 35 ones |
| Bit length of selected product | 589 | 589 |
| Prime rows T | 9 | 10 |
| First prime distance below the square | 50 | 30 |

The earlier collision stands for this summary. The roots, row masks and numerical products themselves differ. The December 24 code and output reproduced the two hashes printed in [the original note](adversarial-audit-2026-12-24.md).

## 2. A second measurement separates the blocks

For the rest of the argument remove proper perfect powers from the rough mask. This discards no prime. It avoids treating a composite with just one prime-power component as a prime. For example, at `r=47, K=6` the last row is `2197=13³`. None of the seven dynamic windows in the comparison contains a proper perfect power. Sections 2 through 4 use the retained mask. Section 5 uses every row.

On row `m` let `h_m` be the number of components and `b_m` the number of them exceeding `r`. Write

    s_m = h_m + b_m - 3
    D_j = sum s_m m^j                 E_j = sum s_m² m^j
    J   = sum (s_m³ - s_m).

Every prime row survives the filter because `x_m > (r-1)² >= K`. A prime row has `s_m = -1`. A composite has `s_m >= 0`. Indeed, every row lies strictly between `(r-1)²` and `r²`. Two components at most `r` cannot fill it, since both would be odd and neither can equal the prime `r`. If `r` divided the row, it would divide `m`. Three or more components already suffice for the inequality. A remaining singleton must be prime.

In the December 24 notation, `D_0 = H+B-3U`. The nonnegative load `s_m+1` totals 12 in both blocks. At 16453, twelve rows each carry one unit. At 16631, ten rows carry one and row 19 carries two. The latter row is `276590123 = 103 × 139 × 19319`. This is the extra unit V in the earlier identity. The squared sums `E_0` are 9 and 11.

**Counting rule.** Set `A = (E_0 - D_0)/2`. Then

    max(0, A - J/6) <= T <= A.

Each prime contributes one to A and zero to J. A composite of value `s >= 0` contributes `s(s-1)/2` to A, between zero and `(s³-s)/6`. The difference is `s(s-1)(s-2)/6`. This proves both bounds. When `J=0` all entries are in `{-1,0,1}` and `T=A`. The aggregate inputs suffice to check the condition. In particular the two answers are `(9+9)/2=9` and `(11+9)/2=10`.

**Failure controls.** At `r=1000000087`, row 229 has `s=2`. Here `J=6` and `A=21`, while the true count is 20. Also, at roots 107 and 109 even the full unordered histogram of `(h,b)` agrees, seven (1,1) and two (2,1), yet the first prime distances are 2 and 14. This is why the position weights matter.

## 3. A finite tensor test for a prime-free window

Place row `m` at `v_m=(1,m)`. At order `d` take the symmetric tensor

    M_d = sum s_m v_m^(tensor d).

An entry with `j` second coordinates is exactly `D_j`. Thus the tensor has only `d+1` distinct readings to request, including the zeroth. The choice of coordinates is inspired by [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026). The proof here uses finite power sums. It does not invoke a wire bound or assume any unreviewed theorem in that preprint.

If all rows are composite, `M_d` must be a nonnegative **integer** combination of those same tensors. In particular, if `D_0=N >= 0`, there must be a multiset of N positions from the retained mask whose power sums agree with `D_1,...,D_d`. Repetitions are allowed. If `D_0 < 0`, the old scalar bound already suffices. Infeasibility certifies a prime. Feasibility alone says nothing about whether a proposed allocation can arise from the arithmetic rows.

**General finite bound.** Write `V = sum max(s_m,0)`, so `D_0=V-T`. If there is a prime and `D_0 >= 0`, the integer test must reject by order V. To see this, put one copy of every prime position alongside the hypothetical N positions. This gives V positions whose power sums agree through order V with the V positive units of the actual rows. Newton's identities determine the monic polynomial of a multiset of V numbers from these V power sums. The multisets would coincide, although the positive units have no prime positions. This is impossible. The bound is conditional on the actual surplus and can be large. The elementary estimate `V <= (E_0 + D_0)/2` follows row by row.

### The 738-offset example

Use the [existing record](../../../research/04-bounded-compression/docs/findings/square_record_anatomy_424171123.md) at `r=424171123`. Here `C=790, K=395, U=65, H=151, B=53`. The old lower bound gives zero. The mask and the moments are supplied separately. The test does not receive the prime labels.

| j | D_j | E_j |
| ---: | ---: | ---: |
| 0 | 9 | 15 |
| 1 | 1447 | 3699 |
| 2 | 325357 | 1170729 |
| 3 | 77963911 | 395350911 |
| 4 | 18881763109 | |
| 5 | 4471905292567 | |

**Integer weights first fail at degree 3.** The multiset `(3,19,75,138,196,216,231,283,286)` already matches degrees 0 through 2. Enumerating all nondecreasing nine-tuples with those first three readings gives 3,195 multisets and 3,157 distinct cubic sums. None equals 77,963,911. The nearest misses by 7,560.

The script splits each sorted tuple uniquely after four entries. It matches the sums and square sums of the two parts. For k entries of sum S and square sum Q, `S² <= kQ`. If the entries are at most e then `Q <= eS`. These bounds and the ordering tests discard only impossible parts. A separate local recursion chose the first seven entries and solved for the final two from their sum and squared difference. Both enumerations gave identical sorted output, with the digest pinned in the script.

**A precision check.** Keep the mask and degrees 0 through 2 exact. Modulo 32,768, one multiset still matches the cubic reading. Modulo 65,536, the target residue is 41,607 and the nearest possible residue has circular distance 8. An independently established bound placing the true cubic sum within 7 of 41,607 modulo 65,536 would suffice to rule out the all-composite model. This tolerance applies only to that reading on this fixture.

**Real weights first fail at degree 5.** The following nonnegative weights on permitted positions reproduce all five moments through degree 4.

| m | Weight |
| ---: | ---: |
| 31 | 40225/14007 |
| 40 | 71626/425733 |
| 54 | 75763/156975 |
| 234 | 3807677/1476825 |
| 249 | 196918/67925 |

At degree 5, take the nonnegative polynomial `q(t)=t(t-40)²(t-240)²` on the positive rows. Its weighted sum computed from `D_0,...,D_5` is **-108,368,046,873**. No nonnegative real weights can do this. Both degree thresholds refer only to the specified moments, mask and unrestricted nonnegative weights. They make no minimality claim among all possible measurements.

## 4. Recovering the positions from nine readings

When `J=0` the indicator of a prime is exactly `(s_m²-s_m)/2`. Consequently the prime position power sums are `P_j=(E_j-D_j)/2`. If `P_0=T`, the first T positive powers determine the positions by Newton's identities. For the record, supply just `J=0` and the first four entries of each column in the table. The reconstruction receives K and these nine integers.

    (P_0,P_1,P_2,P_3) = (3,1126,422686,158693500)
    t³ - 1126t² + 422595t - 52863678 = (t-369)(t-378)(t-379).

The distances are twice the roots, **738, 756 and 758**. They agree with the [earlier rough-row audit](../../../research/04-bounded-compression/docs/findings/square_tail_rough_defect_audit_424171123.md). This recovers previously known positions from different supplied information. The integer test in section 3 uses no E or J readings. The recovery here needs no retained mask. Neither procedure supplies its own measurements.

## 5. A separate result for the ordered divisor field

Can the original list of divisor counts be recovered without any component information? Yes, given enough exact weighted sums. This result applies to any bounded integer field, including nonsquare windows. It uses classical discrete orthogonal polynomials.

Let `a_0,...,a_(n-1)` be integers of magnitude at most L, with `n,L >= 1`. Supply the first k binomial moments

    C_j = sum a_t binom(t,j),   0 <= j < k.

Define `q_0=1` and `q_(j+1)=q_j (n-1-j)/(n+j)`. It suffices to choose the first k for which

    q_k (1 + 4(n-1)L²) < 1.

Such k exists since `q_n=0`. For `k < n` the product gives `q_k <= exp(-k²/(2n))` by summing `(2i-1)/(n+i-1)` over i from 1 to k. Hence `O(min(n, sqrt(n log(2nL))))` exact readings suffice. On the dynamic square block we may take `n=K, L=2r` by divisor pairing, giving `O(K^(3/4))` readings.

### Proof and decoder

Use the grid `t=0,...,n-1` and forward difference `Δf(t)=f(t+1)-f(t)`. For `0 <= j < n` set

    F_j(t) = binom(t,j) binom(n+j-1-t,j)
    g_j(t) = Δ^j F_j(t) / binom(n-1,j).

Here `g_j(0)=1`. Summation by parts moves the j differences onto any test polynomial with sign `(-1)^j` and backward differences. The boundary terms vanish since `F_j` vanishes at 0 through j-1 and n through n+j-1. Thus `g_j` is orthogonal to lower degrees. Its leading coefficient is `(-1)^j binom(2j,j)/(j! binom(n-1,j))`. Applying the same identity to `g_j` itself and summing `F_j` by Vandermonde's identity gives

    sum g_j(t)² = binom(2j,j) binom(n+j,2j+1) / binom(n-1,j)²
                = 1/(q_j-q_(j+1)).

Take `P = sum_(j<k) (q_j-q_(j+1))g_j / (1-q_k)`. Then `P(0)=1` and orthogonality gives `sum_(t>0) P(t)² = q_k/(1-q_k)`. Expand P in the binomial basis using its forward differences at zero. Its weighted sum against the field is a linear combination of the supplied readings. By Cauchy-Schwarz its difference from the first entry is at most `L sqrt((n-1)q_k/(1-q_k)) < 1/2`. Exact rounding recovers that entry.

Shift the remaining field left and pad the last place with zero. Pascal's identity gives `C'_0=C_0-a_0` and `C'_j=C_j-C'_(j-1)` for positive j. The same polynomial now recovers the next entry. Iterate to the end. Rounding assumes exact consistent moments and the stated magnitude bound.

### Payload cost

The script recovered every divisor count on the full odd windows below. Bit totals sum ordinary unsigned integer bit lengths and omit framing.

| Root | Rows | Readings | Raw bits | Reading bits |
| ---: | ---: | ---: | ---: | ---: |
| 424171123 | 395 | 137 | 1825 | 33301 |
| 1000006981 | 429 | 146 | 1962 | 37996 |

The number of readings fell, while the payload grew substantially. The comparison computes all reference rows to form the readings. It establishes neither a bit saving nor an evaluation speedup. For a full consecutive composite interval the recovered divisor field suffices for the proved Gap Winner Rule. An odd-only list by itself does not select a winner over both parities.

## 6. Scope and reproduction

Run from the repository root with Python 3.11 or later and SymPy. The script imports the existing December 24 rational cutoff and integer-root helpers.

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_square_row_moments.py
```

The comparison path uses SymPy only for fixed reference labels. The moment tests and inversion take supplied inputs. Local checks include all 3,279 fields of length 1 through 7 over {-1,0,1}, seven fixed dynamic windows, a separate cube control, and the independent record enumeration. The 1000006981 window reaches row magnitude above 10^18. No generator benchmark, Lean build or new theorem promotion is claimed.

The positional test is a finite [truncated moment problem](https://doi.org/10.1016/j.jmaa.2017.02.060) with an added whole-weight condition. The field decoder uses the classical [Hahn family](https://dlmf.nist.gov/18.19) and [difference formulas](https://dlmf.nist.gov/18.20). Related uniqueness questions concern [polynomial zeros at 1](https://www.impan.pl/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/159/4/82821/the-multiplicity-of-the-zero-at-1-of-polynomials-with-constrained-coefficients). No priority claim is made for those methods.

**The open step.** Bound the signed moments on a putative fully composite dynamic window without already knowing the rows. A useful next target is to enclose the cubic sum modulo a power of two while controlling the lower moments and the mask. The finite example shows what precision would suffice on one input. It gives no universal separation. PSP and universal bounded compression remain open.
