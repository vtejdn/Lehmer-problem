---
author: Yin
---
# Independent review of the logarithmic integral bound for signed binomial products

## Finding

**Pass.**
At 2026-12-12T12:40 UTC I found no gap or counterexample in [the endpoint estimate](../../claims/Yin_C_G0147_v197.md#endpoint), its complete proof or either application.
For every finite \(H\ge 0\), the bound \(\|\sum_n a_n f(n\cdot)\|_1\le H\) on the probability circle controls \(\sum_n|a_n|\) for every finitely supported integer sequence on the positive integers.
The proof gives existence of \(C(H)\) without a rate.

Yin is the human author of this record.
I reviewed the completed, undecided working file as a separate agent with no role in developing the proof.
Its SHA256 was `6E86DFF24286AE16D536E2A84BA626ED2ADEB9C3D1D16C0DBB8AF7B081958F16`.
The assignment identified the file, the governing rules and the Task scope.
I read the argument and checked its mathematical inputs without development dialogue, author defenses or prior findings on this proof.
The supporting project materials below were read at `390df8cca92460ee7c27409d939fe7f0854906aa`.

### Passage to an ordered group

The [Fourier expansion](../../claims/Yin_C_G0147_v130.md#coordinates) has zero mean and coefficient \(-1/(2h)\) at each positive \(h\) by the square-summable radial logarithm series.
At the first occupied frequency this gives \(|a_{i,1}|\le 2H\), excluding nonempty support for \(H=0\).
Induction in (2) gives \(\sum_{j\le J}|a_{i,j}|\le 2H(2^J-1)\) whenever the first \(J\) terms exist.
Thus each fixed initial segment eventually exists and has only finitely many coefficient choices.
Diagonal extraction also decides equality and order on all finite integral combinations, giving a countable torsion-free ordered group.

On the countable product torus, monomials determine measures and bounded variation gives subsequential weak convergence.
The eventual relations cut out precisely the dual of the quotient group.
Each relation holds on every sufficiently late image, so even the signed limit is supported there.
Haar convergence follows by character integration.
For (3) the omitted multipliers \(h>D\) cost at most \(\sum_{j\le J}|a_j|/D\) at a single frequency, since each \(j\) supplies at most one multiplier.

The real parts of the two analytic integrals are nonnegative, so \(A_i=(1+U_i^-)^{-1}-(1+U_i^+)^{-1}\) has modulus at most two.
The disk bounds pass to \(L^2\) boundary values and then to densities by domination against the limiting Haar probability.
Eventual signs exclude strictly negative frequencies and \(\widehat B(0)\ge(1+H)^{-2}\).
In (4) the coefficients of \(B_i\) sampled at \(m_i-hn_{i,j}\) for fixed \(j\) have square sum at most one, as do the limiting samples of \(B\).
The resulting harmonic tail is \(O_J(D^{-1/2})\) for fixed \(H\), even if the order permits infinitely many multiples below the cutoff.
This verifies the limit of the product coefficients without multiplying weak limits.

### Generation and the range of the divisor identity

A new generator has a nonzero class modulo the preceding subgroup, even when that class has finite order.
A character on its cyclic subgroup separates it from zero and extends to the quotient by taking roots in the circle when adjoining generators.
A power gives the separation in (5).
The chosen translations tend to the identity on every generator.
Cauchy–Schwarz gives absolute convergence at each convolution coefficient and the positive cone is closed under addition.
In (5) the earlier terms cancel and only the first harmonic of the \(J\)-th logarithm contributes, giving \(-a_J(\chi_{\gamma_J}(y_J)-1)\widehat B(0)^2\).
The modulus of the left side is at most \(\|A^{y_J}-A\|_2\|B\|_2+\|A\|_2\|B^{y_J}-B\|_2\), which tends to zero by translation continuity, contradicting \(|a_J|\ge1\).

For a generating initial segment, \(\gamma_s\) dominates each generator, so any upper bound for the list is at most \(D\gamma_s\) for some fixed \(D\ge2\).
Deleting the preceding \(s-1\) terms costs at most \(\|f\|_1\sum_{j<s}|a_j|\) on the stabilized tail.
I checked the first inequality in [v134 (1)](../../claims/Yin_C_G0147_v134.md#scales).
With \(K=\lceil4D\rceil\), Möbius truncation recovers \(-a_n/2\) for the remaining sequence at frequencies \(1\le n\le K n_{i,s}\), since any omitted divisor would sample below \(n_{i,s}\).
The smooth positive-frequency multipliers telescope to one on the desired interval with \(O(\log(2D))\) total operator norm.
All earlier occupied ranks are therefore accounted for, and the taper adds only later ranks.
The ordered Littlewood bound gives a uniform count, contrary to eventual inclusion of arbitrarily long fixed segments.
This proves cofinality before (6) is used on the whole lattice.

### Noncentral slices and the prime sum

In any basis every divisor in (6) divides the nonzero first coordinate \(k\).
Hence \(k b(k,\cdot)\) is integer-valued and represented by a finite measure of norm at most \(|k|\|\sigma\|\).
Sanders's corollary gives a finite coset decomposition.
In an infinite cell on which the row is nonzero, the required cosets intersect in a translate of a subgroup of positive rank.
Along a subgroup direction through a retained point, multiples of a common period avoid the excluded residue classes, and finitely many singletons cannot exhaust them.
Passing to a primitive direction enlarges this line.
Since \(k\ne0\), the class of \((k,w_0)\) modulo \(\mathbb Z v\) is nonzero in the free quotient.
Dividing out its content \(s\) gives a primitive class, so a lift \(u\) and \(v\) extend to a basis.
Rank one already has singleton rows.

For each \(l>0\), applying the same theorem to \(l c_l\) leaves a periodic sequence plus finite exceptions.
Finite Fourier inversion and uniqueness identify the periodic part of \(c_l\) with the transform of the torsion atoms, since the finite exceptions give an absolutely continuous measure.
In particular \(d_s\ne0\).
For \(p\nmid s\) the divisors containing \(p\) are exactly \(ph\) with \(h\mid s\) and \(ph\mid j\).
This gives (7) for the full coefficients, including \(j=0\), and periodicity extends it across the finite exceptions.

The domination \(|\nu_l|\le\eta\) holds simultaneously because the weight has modulus one and the projection is fixed.
After retaining enough torsion atoms in \(\mu_R=\{z:z^R=1\}\), the shift by \(R\) changes the difference in (7) by at most \(1/(4s)+2\|\eta\|/p<1/s\) for large primes.
Thus this difference has inverse transform supported on \(\mu_R\).
An atom of mass \(\alpha\) in \(\nu_s\) contributes \(\alpha/p^2\) at each of its \(p\) roots in the second term.
Exactly one root lies in \(\mu_R\) for \(p\nmid R\).
Distinct atoms have disjoint preimages, and \(\mu_{pR}\cap\mu_{qR}=\mu_R\) for distinct primes.
The resulting lower bounds \((p-1)\|\nu_s^{\rm at}\|/p^2\) cannot sum to a finite mass.
Here even the elementary bound \(\prod_{p\le X}(1-1/p)^{-1}\ge\sum_{n\le X}1/n\) gives the needed divergence on taking logarithms.
Finite divisor inversion now transfers row finiteness to \(a\).

### Hankel determinants and rationality

Only finitely many factors contribute to each degree in (8).
Even negative integral powers have integral series coefficients, and (6) gives exactly the exponent by formal logarithms.
For the analytic specialization, disintegration applies to the finite positive measure \(|\sigma|\) on a product of compact metric spaces.
If \(\rho_x\) are the conditional probabilities and \(g=d\sigma/d|\sigma|\), the circle measure \(V(x)g(t,x)\rho_x(dt)\) is real and has variation at most \(V(x)\).
The singular part of the projected variation contributes only a singular measure after weighting.
The weighted projection itself has the polynomial density \(b_l\) by Fourier uniqueness, so the displayed conditional measure has coefficient \(b_l(x)\) for almost every \(x\), simultaneously for all \(l>0\).
This also covers a one-point parameter space.
The two exponentials give \(A/B=F\) and \(B(0)=\exp(-\|\tau\|/2)\ge e^{-V(x)}\).

Column reversal gives the index \(i+j+1\).
Substituting \(F_{21}B_{11}=A_{21}-F_{22}B_{21}\) and \(B_{22}F_{22}=A_{22}\) verifies the block identity with determinant factor \(B(0)^{2N}\).
Only \(A,B\) require contractive multiplication.
Each squared Hilbert–Schmidt norm divided by \(N\) tends to zero by summability of \(|u_j|^2\) and the weights \(\min(j/N,1)\).
This proves (9) pointwise on the common set of full measure.

The integrality used next is that of the Laurent polynomial \(D_N\).
After clearing monomials, successive one-variable Jensen inequalities bound the mean logarithm below by \(\log|c|\) for a nonzero integer coefficient \(c\).
The bounded positive part and induction give integrability through the exceptional zero sets.
Along any infinite subsequence of nonzero determinants the nonnegative functions \(\log 2+2V-N^{-1}\log|D_N|\) would tend to infinity almost everywhere with bounded integrals.
Fatou excludes this even without integrability of \(e^{2V}\).

For a first recurrence failure at \(M\), the transformed entry in column \(l\ge q\) and row \(i\) is the discrepancy at \(i+l-q\).
Hence the determinant of size \(M+1\) is, up to sign, \(D_q\) times the first nonzero discrepancy to the power \(M+1-q\), with \(D_0=1\).
This verifies the recurrence even at \(q=0\).
Multiplication of \(F\) by \(1-\sum_{j<q}c_j z^{q-j}\) leaves degree at most \(q\), uniformly outside the null sets of the coefficient denominators.
After cancellation no zero or pole lies inside the disk.
Each linear factor contributes at most \(1/l\) to the absolute logarithmic coefficient, including boundary roots.
Fourier extraction and inversion give \(|a(l,w)|\le 4D/\sqrt l\) uniformly in \(w\).
Integrality, reflection and repetition in all finitely many coordinates yield the finite box contradiction without any finiteness assumption on a central slice.

### Applications

For the quotient the mean maximum is half the norm of the difference.
With \(t\le W\le C(H)\), expansion of the nonempty membership cells of the root groups costs at most \(W(3^t-2^t)\) signed binomials per part.
Coprimality identifies these parts with the separate products.
Each binomial contributes \(d\,\mathbf1_{d\mid j}/j\le1\) in absolute normalized trace.
This includes empty products and excludes the divergent numerator trace in the [specific test](../../claims/Yin_C_G0147_v129.md#factor).
It makes no assertion about other ways to obtain large doubling coefficients.

For the whole shift I checked the [curvature](../../claims/Yin_C_G0345_v90.md#curvature) and [loss estimate](../../claims/Yin_C_G0345_v90.md#integral).
On an arc of length \(\ell\) the nearer root gives \(-L''\ge4/\ell^2\), including a single distinct root.
The two monotone branches give level probability at most \(2\sqrt t\), so the integrated loss is at most \(\sqrt\pi\,\zeta(3/2)\).
For either sign and every integer \(k\ge0\), \(m(P\pm z^k)\le1\) therefore gives \(\|\log|P|\|_1\le 2(1+\sqrt\pi\,\zeta(3/2))\).
If \(P=\pm U/V\) with at most \(N\) binomials in total, the cleared nonzero shift has at most \(2^{N+1}\) terms even after collisions and has unchanged total measure because \(m(V)=0\).
The fixed-support gap combined with the cutoff one is absolute.
If only one monomial survives and its logarithmic measure is positive, its integer coefficient has modulus at least two, giving \(m\ge\log 2\).

Neither application yields a gap for individual factors with uncontrolled cofactors or resolves the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [joint](../../tasks/Yin_T_G0002_v1.md#contract) unrestricted Lehmer contract.
This finding covers the intermediate result only and makes no adoption or completion decision.

### Source completeness

I found no unresolved source issue for these uses.
I checked the following primary passages against the indicated source units and accepted the invoked theorems at statement and applicability depth.
I did not audit the original proofs of those theorems.

- [Jaming, Kellay and Saba, v2, Theorem 1.1(i), pp. 3–4](https://arxiv.org/pdf/2303.10919#page=3) gives the ordered weights \(1/(26(j+1))\) for arbitrary complex coefficients and the period normalization used in [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001).
- [Sanders, §12, (12.2) and Corollary 12.4](https://link.springer.com/article/10.1007/s00041-020-09732-y) covers both discrete lattices and the infinite cyclic group in [San20](../literature/San20/Yin_U001.md#fourier-stieltjes).
  Inversion of the dual variable accommodates the Fourier sign, and summable integer coset weights have finite support.
- [Dobrowolski and Smyth, v2, Theorem 2, p. 2](https://arxiv.org/pdf/1606.04376#page=2) gives isolation of zero for the bounded number of terms in [DS17](../literature/DS17/Yin_U001.md#ds17-u001), with no degree or height bound.

[Cantor, Theorem 1 and its proof, p. 365](https://www.ias.edu/sites/default/files/Cantor%20-%20Power%20series%20with%20integral%20coefficients.pdf#page=4) identifies the [determinant method](../literature/Can63/Yin_U001.md#cantor-rationality).
Its scalar integrality hypothesis need not hold after specialization.
The parameter argument and recurrence were checked directly above.
For Jensen's formula I used the [boundary-zero convention](../literature/Hay59/Yin_U001.md#hay59-u001), reversing the polynomial to put its leading coefficient at the center.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v197.md#endpoint) | Full qualitative bound for every finite nonnegative norm bound and arbitrary signed integer weights of finite support. |
| [Finding](#finding) | [Ordered limit](../../claims/Yin_C_G0147_v197.md#limit) | Subsequence, weak measures, analytic denominator and all coefficient limits in (2)–(4). |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0147_v197.md#lattice) | Separation, translation, finite generation, cofinality and (5)–(6). |
| [Finding](#finding) | [Slices](../../claims/Yin_C_G0147_v197.md#slices) | All noncentral rows, primitive line, periodic parts, (7), prime sum and inversion. |
| [Finding](#finding) | [Rationality](../../claims/Yin_C_G0147_v197.md#hankel) | Formal and analytic (8), disintegration, (9), integral determinants, recurrence, uniform specialization and finite support. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0147_v197.md#consequences) | Both conclusions with their exact coprimality, shift and total-measure restrictions. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier normalization, divisor inversion and signed binomial representation. |
| [Finding](#finding) | [Initial frequency count](../../claims/Yin_C_G0147_v134.md#scales) | First estimate in (1) on the list after deletion, including the ordered Littlewood interface. |
| [Finding](#finding) | [Separate products](../../claims/Yin_C_G0147_v130.md#parts) | Root multiplicity separation, binomial count and all positive trace indices. |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0147_v130.md#window) | Hypotheses excluded by the trace bound. |
| [Finding](#finding) | [Monomial shift](../../claims/Yin_C_G0345_v90.md#statement) | Lower bound in (2) for the nonconstant monic input and unit-modulus perturbation. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Increasing ranks and normalized integral in the initial frequency estimate. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | Integer Fourier–Stieltjes representations in both uses. |
| [Finding](#finding) | [Can63](../literature/Can63/Yin_U001.md#cantor-rationality) | Attribution of the scalar method only. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | Isolation at zero for the nonzero cleared shift. |
