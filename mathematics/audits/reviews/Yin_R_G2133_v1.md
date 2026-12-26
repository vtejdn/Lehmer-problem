---
author: Yin
---

# Review of the discriminant bound for neutral Salem coefficients

## Finding

At 2026-12-26T08:11 UTC I found no gap in either part of the theorem, the multiplier applications or the final counting test in [C933 v118](../../claims/Yin_C_G0933_v118.md#statement).
I verified the entire working candidate, lines 1–242, against SHA-256 `9EDFA4A8AAEB783E728A8C5E45997A2046250B7FA05694E87D2F3A34A796571D`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in proof development.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their decisions, source inspection evidence and earlier reviews.
I used no development discussion, draft, author defense or prior verdict on this candidate.
I checked the selected findings and their bindings at the scopes below, taking C219 v3 as a proved input without repeating the audits of its antecedents.
This is an independent review of the intermediate argument only.

### The two indices and the discriminant

The Salem number is nontorsion, and its monic separable minimum has total logarithmic measure \(\mu=\log\alpha\).
C219 v3 uses the same power-basis discriminant and calls the candidate's \(R\) its \(D\).
Its selected statement and R1441 cover \(\mu\max(1,R)^\delta\ge a_\delta>0\) uniformly in the degree for every fixed \(\delta>0\).
Thus no bounded subsequence of \(R\) is possible, and taking \(\delta=u/2\) gives \(\mu R^u\to\infty\) for each fixed \(u>0\).
Taking logarithms for arbitrary fixed \(\delta\) gives \(D=\log(1/\mu)=o(\log R)\).
Since \(1\le\Delta\), we have \(R\le d\), whence also \(\log d=o(d\mu)\) by taking \(u=1/2\).
No uniformity as the exponent tends to zero enters the proof.

Clearing a denominator of \(\gamma\) in \(O\) works at every integer index because \(\alpha^{-1}\in O\).
The unit recurrence permutes the finite set of states at that denominator, so any period gives the same test for vanishing on all shifts, even when \(n<d\).
Since \(P(S)x=0\), the map \(F\mapsto F(S)x\) descends to \(O\simeq\mathbb Z[X]/(P)\) with image \(H\).
Its kernel consists of \(a\in O\) with \(\operatorname{Tr}(\gamma aO)\subseteq\mathbb Z\), since the nonnegative powers span \(O\).
The interpolating trace pairing of C345 v626 becomes triangular with diagonal ones after reversing columns.
Thus this condition is exactly \(P'(\alpha)\gamma a\in O\), with no maximal-order assumption.

Writing \(v=P'(\alpha)\gamma\), the kernel \(I\) has index \(h\) and \(vI\subseteq O\).
Multiplication scales its covolume by \(|N(v)|\) even for fractional \(v\ne0\).
This verifies the extension of the index calculation in C904 v165 directly.
In particular
\[
  1\le [O:vI]=h\Delta |AB|\prod_{z\in Z^+}(H_z t_z)^2
    =\Delta e^b G^{d-2}.
\]
This gives (3), including the loss \(2\log d\) from the two real roots.
For any nonvanishing integral Laurent numerator \(Y(\alpha)\) we have \(I=O\), \(x=0\) and \(h=1\), without a width restriction.
For the period estimate, the order of the whole kernel of \(P(S)\) is the lattice index \([\mathbb Z^n:P(S)\mathbb Z^n]\).
No root is torsion, so the determinant in C933 v113 (6) gives \(h\le\prod_{P(z)=0}|1-z^n|\le2^d e^{n\mu}\) for every \(n\) under consideration.
The prime-period estimates are unnecessary.

### Lower bounds for the minimum of the two costs

The slope \(32t/(1+32t)\) increases in \(\log t\), so the logarithmic branch lies above its tangent in (4).
That tangent is nonpositive up to \(ue^{-2}\) because \((1+x)\log(1+x)\le2x\) for \(x=32u\le1\).
Above that point \(Kd\mu t^2\ge Ke^{-2}t\ge32t\), which dominates the logarithmic branch.
This checks both branches globally.

Put \(Q=R^\epsilon\) for the first hypothesis, including \(\epsilon=1\), or \(Q=e^{-C}R\) for \(b\le Cd\).
Then (3) gives \(dG\ge Q^{d/(d-2)}d^{-2/(d-2)}\ge Q/2\) eventually.
As \(Q\le d\) and \(\mu Q\to\infty\), \(u=Q/(32d)\) lies in the prescribed interval and \(G\ge u\).
The sum of the linear corrections is nonnegative, giving \(L\ge s\log(1+Q/d)\ge Q/8\) since \(s\ge d/4\) and \(\log(1+y)\ge y/2\) on \([0,1]\).
For any fixed \(a>0\) one has \(\mu^a R^\epsilon=(\mu R^{\epsilon/a})^a\to\infty\), also giving the claim for \(e^{-C}R\) by using exponent one.
The undiscounted Laurent case has \(b\le D=o(d)\) under its product hypothesis.

For (5), \(Kd\mu v_0^2=D/(4s)=o(1)\) and \((Kd\mu v_0)^2=Kd\mu D/(4s)=o(1)\).
The quadratic comparison is \(1+2\log y\le y^2\) at \(y=t/v_0\).
Up to \(1/32\) the proposed line is at most \(2Kd\mu v_0t\le16t\), below the logarithmic branch.
From there the latter has slope at least \(1/2\) in \(\log t\), exceeding \(D/(2s)\).
Summation gives \(L\ge(D/4)(1+2\log(G/v_0))\), forcing \(G\le v_0\) when \(L\le D/4\).
Substituting in (3) gives exactly (1) since \((dv_0)^{-2}=4Ks\mu/(dD)\).
At the boundary all \(t_z=v_0\) satisfy (3) with equality and give \(L=D/4\) in the stated relaxation.
This yields no arithmetic example.

The logarithm in (1) contributes \((d-2)(-D-\log D+\log(4Ks/d))/2\).
Together with \(-2\log d\) this gives the stated expansion, with total error from \(d\log R\) of order \(o(d\log R)\).
For \(H_z=1\) and \(|AB|\le1/\mu\) one has \(\log h\ge b-D\), so subtracting \(d\log2\) preserves the leading term.
The kernel bound gives the other inequality in (2), without any trace energy hypothesis.

### Real products, comparison and Gram determinants

Removing a monomial preserves the real product and the neutral moduli, and a nonzero polynomial of degree below \(d\) cannot vanish at \(\alpha\).
In C933 v117's dual calculation let \(\sigma=\alpha+\alpha^{-1}\).
The two derivative factors give \((\sigma^2-4)T'(\sigma)^2\) in absolute value and \((\sigma-2)T'(\sigma)\ge |P(1)|\ge1\).
Thus the reciprocal product is at most \(\tanh^2(\mu/2)\le\mu^2/4\).
The binomial contributes \(4\sinh^2(j\mu/2)\le\mu^{-2}\) in the specified range, with \(2D/\mu=o(d)\).

The short-row section of v117 supplies the radial power-sum estimate independently of the trace window.
Removing \(2d-3\) unordered pairs costs at most \(4d\log3\) in the ordered logarithmic sum.
The comparison with \(\sqrt r\,|z-w|\) costs \(O(d)\) more, and the diagonal adds \((d-2)\log d\).
This gives the required \(O(d\log d)\) bound for the nonnegative series.

I accept Vou96, Corollary 2, at the statement scope of the recorded primary-source inspection in arXiv:1211.3110v1, §1, pp. 1 and 4.
The degree is at least two and \(d\,h(\alpha)=\mu>2/\log^3(3d)\), where \(h(\alpha)\) denotes absolute logarithmic height.
I did not reinspect the PDF or audit Voutier's proof.
The source evidence and normalization suffice for this use.
Since \(d^{-1}=o(\mu)\), \(1-e^{-2\mu}/r\sim2\mu\).
The complementary series is \(O(1+D)\), and the Cauchy–Schwarz bound divided by \(d\mu\) is \(O((\log d)^{7/2}\sqrt{1+\log\log d}/\sqrt d)=o(1)\).
Each neutral factor is \(\alpha|1-e^{-\mu}z|^2\), with an absolutely convergent logarithmic expansion at each input.
The real pair costs \(O(1+D)=o(d\mu)\) in logarithms.
Consequently the denominator has logarithm \((1+o(1))d\mu\), while the numerator has logarithm at most \(k\mu+2\log\ell(Y)\).
The fixed margin in the width condition therefore suffices.

The use of v117 (2) is a comparison with the proposed selection test.
For an integral trace one can take \(n=\lceil D/\mu\rceil\) with zero energy, and the preceding estimates give the required product bound.
The charges and pair convention coincide, so strict success along a shrinking subsequence would contradict that result.
Its energy hypothesis is absent from the discriminant argument.

For \(m=d-2\), the neutral derivative product contains the square of the neutral Vandermonde modulus.
One copy cancels against the evaluation determinant, leaving the reciprocal product in the test.
The bounds \(m^{m/2}\) and \(9^m\) yield \(1/(81m)\) for the lower bound on the \(m\)-th root of the Gram determinant.
Multiplication by \(\operatorname{diag}(z)\) sends each column to the next and the preceding span into the enlarged span, so successive squared distances are nonincreasing.
Every nonempty prefix has at least the same geometric mean.
For dimensions proportional to \(d\), the dimension times this mean stays bounded below by a positive constant.
A squared norm of order \(o(D/(d\mu))\) would suffice by the quadratic branch, but \(D/(d\mu)\to0\).
It gives no lower bound for the shortest vector.

### The counting test

For the uniform subset, the two-point inclusion probability is \(q(q-1)/(M(M-1))\).
Subtracting \(q^2/M^2\) gives the stated covariance.
The off-diagonal sum of phases is \(\left|\sum_{j=0}^{M-1}z^j\right|^2-M\), giving the displayed variance factor and the upper bound \(q\).
The expected weighted cost off \(J\) is at most \(qW\), so at least half the words meet the cutoff, including all words when \(W=0\).

The strict cell inequality ensures two distinct good words coincide in all cells, also when the product is empty.
Each complex difference has modulus at most \(2\sqrt2\,q/H_z\le3q/H_z\) on \(J\).
Off \(J\) the common centering cancels and the squared norm is at most \((2\sqrt{2qW})^2=8qW\).
Taking the logarithmic branch on \(J\) and the quadratic branch elsewhere yields exactly the stated upper bound with constants \(96\) and \(8K\).
The difference is a nonzero integer polynomial with \(k<M\) and \(\ell(Y)\le2q\le d\), so \(k\mu+2\log\ell(Y)\le d\mu/2+o(d\mu)\) uniformly.
For \(q=1\) this gives a binomial up to sign and monomial.
The cell allowance grows through the middle by the ratio \((M-q)/(q+1)\) of consecutive binomial coefficients, while the bound off \(J\) scales with \(q\).

The numerical upper bound itself dominates the discounted \(L\) for the **base** element \(1/P'(\alpha)\).
On \(J\) this follows from \(96q\ge32\) and off \(J\) from \(8q\ge1\).
For this element \(h=1\) and \(|AB|<1\), hence \(b\le2\sum_z\log H_z<M\log2\) under the cell condition.
Part 1 gives a lower bound of order \(R\), which exceeds \(D/4\) eventually.
The same reasoning applies to a fixed \(O(d)\) logarithmic budget without asserting a collision beyond the cell condition.
It requires no identification of these discounts with the actual coefficients of a difference.
This obstruction neither excludes a shrinking Salem sequence nor settles the original Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v118 statement](../../claims/Yin_C_G0933_v118.md#statement) | Salem sequence, arbitrary periods and discounts, both conclusions, relaxation and Laurent specialization. |
| [Finding](#finding) | [Subgroup index](../../claims/Yin_C_G0933_v118.md#index) | Kernel and trace dual, fractional norm, discriminant, pairing, (3) and group order. |
| [Finding](#finding) | [Supporting lines](../../claims/Yin_C_G0933_v118.md#tangents) | Both branches of (4) and (5), uniform constant, fixed powers, (1), (2) and equality in the relaxation. |
| [Finding](#finding) | [Real embeddings](../../claims/Yin_C_G0933_v118.md#range) | Binomial and general width conditions, radial series and the asymptotic real derivative product. |
| [Finding](#finding) | [Selection target and Gram bound](../../claims/Yin_C_G0933_v118.md#test) | Conditional contradiction, Vandermonde cancellation, prefix estimates and shortest-vector limitation. |
| [Finding](#finding) | [Counting test](../../claims/Yin_C_G0933_v118.md#selection) | Variance, exceptional cells, centered differences, uniform widths and obstruction for the numerical bound itself. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v118.md#origin) | Limits of the obstruction and conditional subgroup requirement only. |
| [Finding](#finding) | [C219 v3 gap](../../claims/Yin_C_G0219_v3.md#gap) | Original power-basis discriminant, fixed arbitrary positive exponents and divergence along the whole sequence. |
| [Finding](#finding) | [C219 v3 decision](../../claims/Yin_C_G0219_v3.md#decision-subpower-discriminant-gap) | Proved statement and selected independent coverage for all such exponents. |
| [Finding](#finding) | [R1441](Yin_R_G1441_v1.md#finding) | Reviewed determinant, descent and uniformity leading to the full-sequence assertion used here. |
| [Finding](#finding) | [C345 v626 setting](../../claims/Yin_C_G0345_v626.md#statement) | Identification of the digit order with the Salem power order. |
| [Finding](#finding) | [C345 v626 trace dual](../../claims/Yin_C_G0345_v626.md#conductor) | Unimodular pairing by interpolation on the order. |
| [Finding](#finding) | [C345 v626 decision](../../claims/Yin_C_G0345_v626.md#decision-salem-period-power-saving-reviewed) | Selection of the trace-dual calculation. |
| [Finding](#finding) | [R562 v763](Yin_R_G0562_v763.md#finding) | Independent verification of the power-basis trace pairing. |
| [Finding](#finding) | [C904 v165 joint index](../../claims/Yin_C_G0904_v165.md#ideal) | Comparison with integral multiplication and the coefficient pairing, extended directly in v118. |
| [Finding](#finding) | [C904 v165 decision](../../claims/Yin_C_G0904_v165.md#decision-full-orbit-norm-and-ranks) | Scope of the earlier integral ideal calculation. |
| [Finding](#finding) | [R562 v1849](Yin_R_G0562_v1849.md#finding) | Independent coverage of that joint index only. |
| [Finding](#finding) | [C933 v113 periodic group](../../claims/Yin_C_G0933_v113.md#statement) | Forward shift and subgroup for every positive period. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Lattice index and factorization (6) before prime restrictions. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected group order argument. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent coverage of the lattice index and root product. |
| [Finding](#finding) | [C933 v117 mixed estimate](../../claims/Yin_C_G0933_v117.md#statement) | Comparison using (2) with the required period, product, zero energy and one representative per pair. |
| [Finding](#finding) | [C933 v117 neutral sums](../../claims/Yin_C_G0933_v117.md#short) | Radial discriminant estimate before restriction to the short row matrix. |
| [Finding](#finding) | [C933 v117 real product](../../claims/Yin_C_G0933_v117.md#dual) | Integral trace generator and reciprocal derivative product at the two real roots. |
| [Finding](#finding) | [C933 v117 decision](../../claims/Yin_C_G0933_v117.md#decision-two-costs-on-neutral-pairs) | Selected statement and both local arguments used in the comparison and applications. |
| [Finding](#finding) | [R2132](Yin_R_G2132_v1.md#finding) | Coverage of the precise mixed estimate, neutral discriminant and trace dual specialization. |
| [Finding](#finding) | [Vou96 source unit](../literature/Vou96/Yin_U001.md#vou96-u001) | Recorded primary-source statement inspection and limits. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Degree, nontorsion, total logarithmic measure and explicit lower bound. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version and page locators for the normalization and corollary. |
