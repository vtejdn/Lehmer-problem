---
author: Yin
---

# Independent review of divided traces at all primes

<a id="finding"></a>
## Derivative valuations and the cost of correcting the traces

At 2026-12-29T23:57 UTC an isolated reviewing agent for Yin found that (1)–(4) of [G0904 v303](../../claims/Yin_C_G0904_v303.md#statement) and the additional conclusions in its proof hold at the stated scope.
The submitted file had SHA-256 `569E6EE202D5C13F88C7880A16DC7BBA642464C1FF577C638EDFF424151CDF74`.
The reviewer had no part in development and received the fixed claim without development discussions, author defenses or previous findings.
The reviewer reported an initial judgment on the argument before consulting the cited inputs, their assessments and the relevant review evidence.
The selected decisions for all seven supporting or comparative claims establish the passages used.
The review checked those interfaces without repeating the full proofs of earlier results or auditing their external references.
The Task links identify the setting only.
This finding covers neither the account of the research discussions nor Task completion.

### From moments to local contacts

Since the inverse of the unit belongs to the same order, the integral traces extend to a bilateral sequence periodic modulo \(N\).
The general argument in G0147 v190 applies to this sequence for every \(N\).
The moments of the atomless part have vanishing mean square because the normalized geometric kernel is bounded by one and tends to zero off the diagonal.
Uniform almost periods of the atomic part in the residue period lattice have bounded gaps, so translates of each fixed index meet the set where the atomless coefficients are small.
The atomic moments therefore suffice and belong to \(N^{-1}\mathbb Z\), making a sufficiently accurate almost period exact.
Fourier inversion on that period and Galois conjugacy give full primitive orbits even for unequal complex weights.
Applying the integral polynomial \(Q\) in the shift gives (5).
Multiplication of the expansion at infinity by the monic \(P\) gives a numerator of degree below \(d\) with coefficients divisible by \(N\).
Its value at \(u\) is \(Q(u)P'(u)\), proving (6) also at ramified primes.
For empty support this forces \(v_p(P'(u))\ge e\) everywhere in the sum.

### The truncated count and its use after powering

On each path the cumulative integral of \(h_s\) is absolutely continuous and reaches \(R\) by depth \(R\).
Indeed truncating each nonnegative summand at \(R\) preserves the lower bound on their sum, and a target path has its own diagonal summand.
The integral of \(g_s\) stops at the first such crossing and equals \(R\), including when the cumulative integral has a plateau.
Summing over targets gives the squared norm because \(g_s^2=h_sg_s\).
Summing over the other set gives the pairing with \(n_s\), proving (7) by Cauchy–Schwarz with ordered pairs and diagonals.

For \(x>0\) each selected root has positive contact with targets of its own residue order.
The \(m\) powered sets of original roots are disjoint by their distinct positive logarithmic measures \(j\mu\), and each power is injective by the degree hypothesis.
For \(j=q\ell\) and \(q\mid a\), the prime-to-\(p\) order of a powered target is \((a/q)/\gcd(a/q,\ell)\).
The totient comparison applies even when \(q\) and \(a/q\) share factors.
Including every \(p\)-level up to the largest one costs at most twice the size of that level, also at two and at level zero.
For fixed \(j\) each original target occurs as a root of a factor \(X^j-\eta\) in characteristic zero.
Thus coalescing images still supply all original linear factors, and the extra factors have integral roots even when \(p\mid j\).

### Ordered pairs and the discriminant

Within one exponent the diagonal costs \(xe\) per node.
The valuations subtracted for original differences at that node sum to at most \(v_p(P'(u))\le(1-x)e\).
For each retained off-diagonal pair the remaining term is at most the valuation of the integral difference quotient, even if the remaining term is negative.
The full product of the quotients over unordered pairs has absolute value \(I_j\) by the change of power basis.
Across exponents all pairs, including two powers of the same root, enter the resultant.
The groups use disjoint sets of labels and every omitted quotient or cross difference has nonnegative valuation.
This proves (8) with the factor two on the left.

The discriminant comparison for arbitrary \(J\) applies since the powered polynomials have degree \(d\) and are pairwise coprime.
Dividing its upper bound by \(md\) costs at most \(\Delta+\log t+2t^2\mu\), since \(\sum_{j\in J}j=qm(m+1)/2\le t^2\).
For each \(a\), summing the weights \(1/\varphi(q)\) over the allowed \(q\) cancels \(D_t(a)\).
The floor bound \(m\ge t/(2\sqrt q)\) and \(\varphi(q)\gg q^{7/8}\) give the stated finite \(C/t\) bound on the sum of multipliers, including \(t=1\).
The disjoint target groups used at one prime have total size at most \(S\).
Thus weighted Cauchy–Schwarz costs at most \(S\sum_{p^e\parallel N}e\log p/d=AH\), giving (1).

### Integration and the boundary \(N=d\)

Each threshold indicator integrates to \((e-v_p(P'(u)))_+/e\).
For \(0<\mu\le1\) the ceiling in the choice of \(t\) costs at most a factor two.
After squaring, the cases \(W\le V\) and \(W>V\) give the integrable powers \(x^{-1/2}\) and \(x^{-2/3}\), respectively.
The input from G0219 v10 uses \(L=\max(2,\Delta)\), so \(\mu\to0\) forces \(\Delta\to\infty\), \(d\to\infty\) and \(V\ll\Delta\).
The norm of \(P'(\alpha)\) bounds the sum of the subtracted valuations weighted by \(\log p\) over all roots and primes dividing \(N\) by \(\log|\operatorname{disc}P|\).
For \(N\ge d\) this gives \(D\ge H-\log d+\Delta\ge\Delta\) eventually, so (2) forces \(D^3\ll F\).
For \(N\ge d^{1+\epsilon}\) the same lower bound is at least \(\epsilon H/(1+\epsilon)\), giving the asserted growth of \(S/d\).

Theorems 1 and 2 of G0147 v280 already suffice with cap one and divisibility parameter zero, since the actual untruncated deficit eventually equals \(\Delta\).
Writing \(Z=AH\), the bound \(\Delta^3\ll Z^2\mu\) forces \(Z\to\infty\).
If \(\Delta\ge Z^{1/4}\), multiplying by \(\mu\) and using the determinant bound gives \(Z^2\mu^2\gg(\log Z)^3\).
Otherwise \(\mu\gg Z^{-3/4}\) suffices.
For \(N=d\) and bounded \(A\), eventual monotonicity of \((\log Z)^{3/2}/Z\) gives (4) along every sequence with \(\mu\to0\), which suffices since the right side of (4) tends to zero.
Expanding the positive part in \(D\) gives the two nonnegative terms in the exact accounting, whose sum is \(o(d\log d)\) by (3).
The content bound \(d^{o(1)}\) excludes divisibility of every derivative coefficient by \(d\) on large strict records.
The valuation argument requires no such coefficientwise conclusion and supplies no existence assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v303.md#origin) | Earlier restriction to odd primes with squarefree reduction and the role of the derivative. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v303.md#statement) | All admissible units, denominators, finite complex measures, positive integers \(t\) and thresholds \(0<x\le1\), with the separate hypotheses of (2)–(4). |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0904_v303.md#support) | Periodicity, full orbits, the remainder modulo \(P\), (5)–(6) and empty support. |
| [Finding](#finding) | [Balls](../../claims/Yin_C_G0904_v303.md#balls) | Both nonempty finite unit sets and every real \(R>0\), including diagonals in (7). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0904_v303.md#powers) | Residue orders, image costs, collisions of target powers and all prime levels. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0904_v303.md#index) | Original differences, sign, multiplicity, (8), normalization and the two weighted sums proving (1). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0904_v303.md#integration) | Pointwise optimization, integrability, (2)–(3) and growth for fixed \(\epsilon>0\). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0904_v303.md#boundary) | Determinant estimate, both ranges of \(\Delta\), (4), exact accounting and the scope of the content comparison. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Provenance of the stated continuation only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Scope and total measure convention only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#statement) | Strict comparison with every lower degree at positive measure. |
| [Finding](#finding) | [Power preservation](../../claims/Yin_C_G0904_v46.md#records) | Torsion quotients would give a lower-degree competitor. |
| [Finding](#finding) | [Earlier setup](../../claims/Yin_C_G0904_v302.md#statement) | Degree, measure, deficit and constant in the divisor comparison. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0904_v302.md#divisors) | Totient sum for the prime-to-\(p\) orders, multiplier sum and convergence. |
| [Finding](#finding) | [Earlier traces](../../claims/Yin_C_G0904_v302.md#traces) | Comparison with the restriction on primes in the earlier denominator bound. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General bilateral periodic residues, arbitrary modulus, full orbits and necessity of the annihilator congruence. |
| [Finding](#finding) | [Discriminant notation](../../claims/Yin_C_G0904_v58.md#statement) | Full degree of the powers and the truncated deficit. |
| [Finding](#finding) | [Joint discriminant](../../claims/Yin_C_G0904_v58.md#images) | The identity for \(A_J^2\) and upper bound (3) for arbitrary distinct positive exponents. |
| [Finding](#finding) | [Discriminant lower estimate for the measure](../../claims/Yin_C_G0219_v10.md#bound) | Absolute estimate for nonzero nontorsion algebraic integers in the small-measure limit. |
| [Finding](#finding) | [Determinant theorems](../../claims/Yin_C_G0147_v280.md#statement) | Lower half of Theorem 1 and arithmetic application of Theorem 2 at the actual deficit. |
| [Finding](#finding) | [Determinant limit](../../claims/Yin_C_G0147_v280.md#limit) | Fixed cap and strictly positive lower constant as both parameters diverge. |
| [Finding](#finding) | [Derivative content hypothesis](../../claims/Yin_C_G0904_v48.md#statement) | Strict record and the bound on the positive gcd of derivative coefficients. |
| [Finding](#finding) | [Content comparison](../../claims/Yin_C_G0904_v48.md#content) | Subpolynomial growth excludes full divisibility on sufficiently large records. |
