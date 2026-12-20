---
author: Yin
---
# Thin-annulus resultants, short lattice multiples and cofactor avoidance

<a id="annular-resultant-cofactor-avoidance"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Prove a uniform upper bound on the cofactor-tolerant Sylvester tower score or thin-annulus resultant supremum along first window powers of strict Mahler records by exhibiting short integral multiples avoiding the prescribed irreducible factor, or isolate a forced-multiplicity and discriminant-deficit countermodel. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek one integral multiple of the first-window power whose degree times log coefficient norm beats the necessary tower bound. Compare the exact resultant maximum and the two-order section with this target. |
| parent | [Arithmetic heights and resultant route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Periodic lifts and annular comparisons in S4](Yin_S_G0004.md#periodic-lifts) | Split from S4 on 2026-12-16 UTC to elevate the C147v225--v228 thin-annulus resultant and short-multiple cofactor-avoidance duality as an independently managed primary route distinct from S4's torus averages and S8's dyadic-grid signed correlations. |

<a id="mechanism-and-duality"></a>
## Three-way duality on power towers and thin exterior annuli

2026-12-16 UTC.
Split from [parent S4](Yin_S_G0004.md#arithmetic-resultant-route) under the [macro-strategic convergence](Yin_S_G0001.md#adaptive-allocation) because [C147v225](../claims/Yin_C_G0147_v225.md#statement), [C147v226](../claims/Yin_C_G0147_v226.md#statement) and [C147v228](../claims/Yin_C_G0147_v228.md#statement) reduce the unrestricted positive-gap question along degree-preserving strict records to a divisibility problem on full \(\mathbb Z[z]\) polynomials (automatically satisfying the rank-\(\ge d/2\) integrality observation gate of [C910v16](../claims/Yin_C_G0910_v16.md#statement)).

Let \(P\in\mathbb Z[z]\) be a hypothetical sequence of strict Mahler-measure records of even degree \(d\ge 2\) preserving degree at all positive powers with \(0<m(P)\to 0^+\), and let \(F=P_j\in\mathbb Z[z]\) be the first dyadic power (\(p=2\)) entering the fixed positive window \(1\le m(F)<2\) (\(j\to\infty\)).
1. **Unconditional tower divergence with arbitrary integral cofactors ([C147v225](../claims/Yin_C_G0147_v225.md#cost), [Theorem 1](../claims/Yin_C_G0147_v225.md#tower)):**
   Define the cofactor-tolerant Sylvester score
   \[
   T(F)=\inf_{\substack{k\ge 1,\ U,V\in\mathbb Z[z]\setminus\{0\}\\ F^k\mid U,\ F\nmid V}}
   \left(\frac{\deg U+\deg V}{k d}+\frac{h(U,V)}{k}\right).
   \]
   On any prime-power tower \(P_i\) of a degree-preserving nontorsion algebraic unit, Sylvester elimination forces \(T(P_j)\ge 2\sqrt{c_p(j+1)}-c_p\) (\(c_2=(\log 2)/6\)) with no hypothesis on exterior root counts, moduli or arguments.
   Consequently, proving a uniform upper bound \(T(F)=O(1)\) on first window entries of strict records (or on the larger power-stable reciprocal window class of [C147v225](../claims/Yin_C_G0147_v225.md#criterion)) suffices to establish a uniform positive Mahler gap.
2. **Equivalence to thin-annulus resultants and bounded-degree trigonometric tests ([C147v225](../claims/Yin_C_G0147_v225.md#weights), [Theorem 3](../claims/Yin_C_G0147_v225.md#finite); [C147v226](../claims/Yin_C_G0147_v226.md#statement)):**
   Let \(\mathcal Q_d\) consist of all monic irreducible \(Q\in\mathbb Z[z]\) of degree \(n\ge 1\) whose roots all lie in the thin exterior annulus \(e^{1/d}<|\gamma|<e^{2/d}\) (so \(n/d<b=m(Q)<2n/d\) and \(\operatorname{Res}(F,Q)\ne 0\)), and let \(\mathcal Q_d(F)\subseteq\mathcal Q_d\) be the admissible Poisson-smoothed subfamily of unbounded degree \(n\to\infty\) satisfying the cofactor resultant cap (1) of [C147v226](../claims/Yin_C_G0147_v226.md#statement).
   Reversal symmetry (\(Q\) versus \(Q^*\), which share unit-circle modulus while having disjoint roots) and convex duality yield
   \[
   \frac{1+m(F)/2+\mathcal B(F)}{4}\ \le\ \frac{T(F)}{4}\ \le\ R_\infty(F)\ \le\ R(F)\ \le\ T(F)\ \le\ 6+\frac{m(F)}{2}+8\mathcal B(F),
   \]
   where \(R_\infty(F)=\lim_{N\to\infty}\sup_{Q\in\mathcal Q_d(F),\,\deg Q\ge N}\frac{\log|\operatorname{Res}(F,Q)|}{n(1+d b/n)}\) fixes \(F\) *before* taking the auxiliary degree \(n=\deg Q\to\infty\), and \(\mathcal B(F)\) tests even trigonometric polynomials of degree at most \(d\) constrained only against irreducibles \(A\ne F\) of degree at most \(16d\log(2d)\).
3. **Unconditional short multiples versus forced \(F\)-multiplicity and discriminant deficit ([C147v228](../claims/Yin_C_G0147_v228.md#statement), [#multiplicity](../claims/Yin_C_G0147_v228.md#multiplicity), [#removal](../claims/Yin_C_G0147_v228.md#removal)):**
   Covolume comparison on the \(n\)-dimensional lattice of multiples of \(Q\in\mathcal Q_d\) guarantees a nonzero \(C\in\mathbb Z[z]\) of degree \(<n\) with \(\log\|Q C\|_1\le\frac{4n}{d}+o_F(n/d)\) as \(n\to\infty\) for fixed \(F\).
   Writing \(k=\operatorname{ord}_F C\), \(s=k d/n\in[0,1)\), \(h=\frac{d}{n}\log\|Q C\|_1\), \(R=\frac{1}{n}\log|\operatorname{Res}(F,Q)|\), and \(\Delta_F=\frac{(d\log d-\log|\operatorname{disc}F|)_+}{d}\) ([C926v12](../claims/Yin_C_G0926_v12.md#discriminant-error), [C219v10](../claims/Yin_C_G0219_v10.md#bound)), one has
   \[
   R\le h+2 m(F)+s\,\Delta_F+s\log\frac{2e}{s}.
   \]
   If \(k=o_F(n)\) along a sequence achieving \(R_\infty(F)\), dividing \(C\) by \(F^k\) produces \(D=C/F^k\in\mathbb Z[z]\) avoiding \(F\) with \(\log\|Q D\|_1\le\frac{4n}{d}+o_F(n/d)\), immediately bounding \(R_\infty(F)\) and \(T(F)\).
   Conversely, \(R\ge 10+\eta\) (\(\eta>0\)) forces **every** short multiple (\(h\le 4+o_F(1)\)) to carry positive \(F\)-multiplicity density \(s\,\Delta_F\ge\eta\) (already impossible when \(\Delta_F=0\)).

<a id="next-step"></a>
## Current tests and the order of the limits

2026-12-20 UTC.
Let \(F\) have degree \(d\) at the first positive dyadic window of a strict record, with \(j\) squarings.
For \(k\ge1\) and nonzero \(G\in\mathbb Z[X]\) divisible by \(F^k\), price the larger of \(\lambda\deg G/d\) and \(\log\|G\|_1\) per copy.
By [C147 v229](../claims/Yin_C_G0147_v229.md#statement) its infimum \(B_\lambda(F)\) at \(\lambda=1\) lies between \(T(F)/2\) and \(T(F)\).
The [finite construction](../claims/Yin_C_G0147_v229.md#proof) has no requirement on the other factors.
For every \(\lambda>0\) the exact value is the supremum of
\[
  \frac{\log|\operatorname{Res}(F,Q)|}{\deg Q+d\,m(Q)/\lambda}
\]
over primitive nonreciprocal irreducibles with nonzero constant coefficient, or the limiting supremum over monic expanding irreducibles of growing degree.
The [realization](../claims/Yin_C_G0147_v229.md#source) uses the [Orloski–Sardari statement](../audits/literature/OS23/readme.md#realization).
Keep the distinction between the open band with inner radius one there and the tighter two radii and simultaneous tests of [v226](../claims/Yin_C_G0147_v226.md#statement).

The constructive target on a subsequence of every shrinking sequence is [one multiple with \((\deg G)\log\|G\|_1=o(jdk^2)\)](../claims/Yin_C_G0147_v229.md#records).
The degree and coefficient costs need not be comparable.
On the other side, test whether the normalized resultant can be controlled using the distribution of all roots of an expanding \(Q\).
In both tests the record and \(F\) are fixed before allowing auxiliary degrees or multiplicities to grow.

The [simultaneous section in C147 v231](../claims/Yin_C_G0147_v231.md#section) gives the two conductor memberships and exact mixed resultants.
Test the [joint cost](../claims/Yin_C_G0147_v231.md#limits) after projection, retaining the squared multiplicities in the discriminant.
Bounded measure before projection alone cannot control this cost in the [large order regime](../claims/Yin_C_G0147_v231.md#reduction).
Set aside the [signed shifts](../claims/Yin_C_G0147_v231.md#shifts) of bounded relative width, retaining the pure sections and [unexcluded adjacent representatives](../claims/Yin_C_G0147_v231.md#adjacent).
The [binary construction without same-degree ancestry](Yin_S_G0019.md#binary-window) has yet to meet the measure window.

### Earlier tests that motivate these comparisons

2026-12-16 UTC.

Preserve the exact quantifier order throughout: \(F=P_j\) (with its ancestor strict record \(P\)) is fixed before \(n=\deg Q\to\infty\) in \(\mathcal Q_d(F)\), and do not conflate the annular degree regime of [C147v226](../claims/Yin_C_G0147_v226.md#records) with the bounded-list principal-part rounding regime of [C147v227](../claims/Yin_C_G0147_v227.md#one-cofactor).

1. **Sublattice cofactor avoidance and strict-record minimality:**
   Test whether restricting the multiple lattice \(\{Q C:\deg C<n\}\) to a hyperplane or modular-congruence coset transverse to \(F\mathbb Z[z]\) (accounting for the simultaneous derivative-rank constraint of [C147v226](../claims/Yin_C_G0147_v226.md#multiplicity) and [C147v228](../claims/Yin_C_G0147_v228.md#multiplicity)) yields a short vector avoiding \(F\) at linear incremental covolume cost, or whether ancestor strict-record minimality prevents \(\Delta_{P_j}\) from supporting uniform forced multiplicity across \(\mathcal Q_d(P_j)\).
2. **Two-order conductor and principal-part upper comparison ([C147v227](../claims/Yin_C_G0147_v227.md#conductor)):**
   Test whether choosing auxiliary factors \(Q_1,\ldots,Q_t\) from the conductor ideal between the original and powered orders bounds \(T(F)\le 2L+\eta/d+M+E_\tau(a,\eta)\) uniformly along a subsequence of every shrinking strict-record sequence without assuming small annular resultants in advance.
3. **Large-\(\Delta_F\) window falsification probe (coordinated with [S19](Yin_S_G0019.md#window-falsification-and-multiscale)):**
   Before multi-round attempts to prove \(T(F)=O(1)\) on the entire enlarged window class of [C147v225](../claims/Yin_C_G0147_v225.md#criterion) without record ancestors, test explicit power-stable reciprocal units \(F\) in \(1\le m(F)<2\) with growing discriminant deficit \(\Delta_F\) to check whether \(T(F)\) or \(\mathcal B(F)\) can grow when \(F\) lacks dyadic roots of smaller Mahler measure.
