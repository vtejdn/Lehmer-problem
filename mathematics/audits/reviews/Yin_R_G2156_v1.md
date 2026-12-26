---
author: Yin
---

# Exterior roots, the prime logarithm matrix and two roundings in C933 v139

## Finding

At 2026-12-26T11:07 UTC I found that the argument supports [C933 v139](../../claims/Yin_C_G0933_v139.md#statement) with all its stated quantifiers.
There is one omitted detail in the finite cutoff at line 443 for perturbed rounding.
The coarse bound displayed earlier does not by itself imply that cutoff.
The exact Möbius sum verifies it, and even the weaker support estimate in the same sentence suffices asymptotically.
I found no unresolved gap in (1)–(11).

I was the isolated reviewing agent for Sheng Yin and took no part in developing the proof.
I checked the entire working candidate, lines 1–527, with SHA-256 `425C26FC95FE31A5574263AE92310AAD6E35FE57F85EFD58CFD7C487480A600A`.
I formed my initial findings from the statement, argument and cited mathematical passages before consulting the fixed input decisions, earlier findings and source inspection evidence.
I then compared the relevant interfaces and attributions at the locators below.
The earlier reviews concern their own inputs only.
This is an intermediate proof review and makes no Task decision.

### Product coordinates and exterior data

Reciprocity gives constant coefficient one and \(P(z)=\prod_\beta(1-\beta z)\).
Irreducibility and positive measure exclude every zero at a root of unity.
The symmetric Laurent recurrences give the monic \(Q,\Psi_n\), and the \(m\) distinct values \(t_\ell\) detect every remainder of degree below \(m\).
Evaluation diagonalizes multiplication by \(Q\), so \(|\mathcal A|=\prod_\ell|Q(t_\ell)|\) is finite and nonzero.
The kernel of the map from \(\mathbb Z[t]\) to \(\mathcal A/\bar Y\mathcal A\) is \((\Psi_n,Q,Y)\).
This identifies the index in v127 (18), including index one for a unit even when the quotient ring is trivial.

With \(2h\equiv1\bmod n\), the symmetric power sum for \(D_a\) is integral in \(t_\ell\).
Multiplying by the quotient at \(z_\ell^a\) with exponent \(a'\) cancels the middle factors, and \(aa'\equiv1\bmod n\) leaves one.
All denominators are nonzero.
Reduction of the numerator index up to sign and \(D_1=1\) permit every signed product.
The exponents of \(D_2,D_a\) for \(a>2\) are respectively \(c_2-1,c_a\), with \(c_1\) fixed by the sum, also when \(m=2\).
The absolute denominator \(2|\sin\theta_\ell|\) occurs once and its square changes \(8/n\) to \(2/n\) in (1).

The formal recurrence preserves integral coefficients for either sign of the exponent.
Comparing negative logarithmic derivatives gives \(\sum_{j\mid k}jp_j=\sum_\beta\beta^k\).
Hence \(b_j-p_j\) is the negative exterior difference in (5), and subtraction of \(p_j\) preserves the centered residue even at a half-integer.
The bound \(2d/\sqrt j<1/2\) for \(j>T\) suffices here for \(r_j=0\).
For \(0<t<1\) absolute convergence permits grouping by \(k\), with coefficient \(-s_k/k\) of \(t^k\Re(z^k)\) by conjugation symmetry.
At one the finite rounded sum contributes \(-R\log(1-t)+O(1)\) to \(H_1(t)\).
At a nontrivial node all its factors are nonzero at the limit since \(T<m<n\).
All reflected linear factors survive at both types of node, and reflection removes precisely \(\mu\) from \(F_\ell\).
Thus the exterior residues alone give \(R,H^*\) by radial limits, without termwise passage to the boundary.
The substitution \(c=r+k\) is a bijection onto the sum constraint \(1-R\) for \(k\), with \(Mc-F=Mk-H^*-\mu\mathbf 1\).
This verifies both the constraint and the constant in (6).

### A common node for signed products

Omitting the node \(1\) leaves a largest angular gap of \(4\pi/n\), so the same \(w_\beta\) works for every \(a\).
For \(a\le\sqrt n\), the bounds \(4/n\le\delta=\delta_{\beta,a}\le2\) give \(2\delta^2\le4\delta\) and \(8\pi^2a^2/n^2\le2\pi^2\delta\).
The nonzero multiplication determinant for \(1-X^a\) gives
\[
 \prod_{|\beta|=1}|1-\beta^a|\ge 2^{-(d-u)}e^{-a\mu}.
\]
Squaring and comparing with the product of \(\delta_{\beta,a}\) yields the stated logarithmic loss.
For \(a>\sqrt n\) the loss is at most \(u\log n\le a\mu\) under the length hypothesis.
Negative exponents cost at most \(u|c_a|\log2\), which explains why only positive exponents enter \(D_+\).
Averaging over the \(u\) roots after summing the signed logarithms gives one node with the required lower bound.
Repeated choices of node require no multiplicity factor.
Conjugation places it in the half grid, and the one small factor in \(P(w_\beta)\) gives the prefactor \(2\mu n/((2\pi)^2 4^{d-1}e^{2\mu})\).
Taking logarithms proves (2) uniformly.

### Inversion and the real minimum

On the probability space \(G\), the substitution \(b=a\ell\) gives \(\chi(a)=\chi(b)\bar\chi(\ell)\), hence \(M\chi=\lambda_\chi\bar\chi\).
The two cosine exponentials have equal character sums by evenness, and passage from all nonzero residues to \(G\) supplies the factor \(1/2\) in (8).
At frequencies divisible by \(n\) the exponential is constant and a nonprincipal character sums to zero.
Partial summation bounds the radial tail by \(O(n/J)\) uniformly up to the boundary.
In the squared unnormalized Gauss sum the inner sums are \(n-1\) and \(-1\), giving \(n\).
The matrix therefore acts by the multipliers in (8) followed by a permutation of an orthonormal basis.

For nonreal \(\psi\), both period sums for \(\psi,\psi^2\) vanish.
Partial summation beyond \(n\) gives uniform value and derivative tails \(O(1)\) and \(O(\log(2n))\) for \(1\le\sigma\le2\).
The initial derivative sum is \(O(\log^2(2n))\).
The logarithmic Euler weights are nonnegative, including weight three at the ramified prime.
With \(L_0=\log(2n)\) and \(h=c_0L_0^{-9}\) the lower bound at \(1+h\) is \(\gg c_0^{3/4}L_0^{-7}\), whereas the loss is \(O(c_0L_0^{-7})\).
A single sufficiently small constant works for every \(n\).

The squares have index two, leaving at most one nonprincipal real mode.
When it is even, pairing opposite indices makes \(U>0\) and gives \(\log U=2\lambda_\chi\).
At each nontrivial root \(A_aB_a=1\), and reindexing after cancellation of the common denominator gives \(V(\zeta^\ell)=U^{\chi(\ell)}\).
At one the negative factors contribute inverses modulo \(n\).
Inversion pairs within each sign class and the only fixed points \(1,-1\) are both positive for \(\chi\), so \(V(1)\equiv-1\).
For a residue \(q\) with \(\chi(q)=-1\), monic division of \(V(X)+V(X^q)\) gives a constant integral remainder because it takes the same value at \(n-1\) distinct roots.
Consequently \(U+U^{-1}\equiv-2\bmod n\), and positivity forces \(U+U^{-1}\ge n-2\ge3\), including \(n=5\).
Thus \(\max(U,U^{-1})\ge3/2\).
In the squared inverse row bound this mode costs only \(O(1)\), and all others together cost \(O(mL_0^{14}/n)\).
Parseval in probability normalization gives (7) with no extra factor of \(\sqrt m\) and no excluded prime.

The rows and columns permute the same entries, so \(M\) commutes with \(\Pi\).
Every column has sum \((\log n)/2\), so the mean of \(Mv-F\) is fixed on the affine hyperplane.
The centered equation is uniquely solvable over the reals by (7), giving equality in the arithmetic and geometric mean bound exactly at \(x\).
A sublevel bounds all residuals above and their fixed sum bounds them below, so (7) makes the integral sublevel finite.
The same injectivity separates products up to sign.
The nonzero integral determinant over the nontrivial grid and the full product with \(|P(1)|\ge1\) give \(0\le(n-1)\langle F\rangle\le n\mu+d\log2\).
Thus \(A=o(1)\) and \(\mathcal J(x)\sim\mu\) throughout (3).
In translated variables \(M\Pi(x-r)=\Pi H^*\) fixes the centered part, and \(\sum_a(x_a-r_a)=1-R\) fixes the mean.
Integer translation commutes with the stated tie rule, so the two tests in (6) use respectively \((1-R)e_1\) and the repaired rounding of \(x-r\).

### Sampling at good primes

For fixed \(P\) in an interval, the separation of nonzero fractions for distinct primes is at least \(1/(\kappa N)^2\), more than twice the exclusion radius.
Thus each root removes at most one prime.
For the reflected factor the relevant fraction is \(-\ell/n\), so the distance \(\theta\) is \(\gg_\kappa n^{-2}\) on the nonzero grid.
For \(a\le B\) the residue permutation gives \(\theta\ge1/n\).
The near strip contributes \(O_\kappa(\log^2(2n)/B)\) to the mean squared truncation error, since \(|1-w|\gg\theta\) and there are \(O(n/B)\) points in the strip.
The geometric tail with partial summation is \(O(1/(B\theta))\), uniform also in the radial limit.
The remaining strips contribute \(O(B^{-1}\sum_{j\ge1}j^{-2})\).
Restricting to half the nonzero grid costs at most \(\sqrt2\) in root mean square.

Summing the factor errors with \(d+\sum_{a\le B}|b_a|\ll d\log^2(2n)\) gives \(O_\kappa(d\log^3(2n)/\sqrt B)\).
The low cosine coefficients agree by divisor inversion.
For \(B<k\le B^2\), \(\sum_{a\mid k}\tau(a)\le\tau(k)^2\) and the exponent \(1/8\) give the bound \(O(dk^{-3/4})\).
Only the polynomial is evaluated on the full grid including zero.
The condition \(2B^2<n\) rules out sum and difference aliases between distinct frequencies, so the high part costs \(O(dB^{-1/4})\) in root mean square, even after the bounded restriction factor \(\sqrt{n/m}\).
Centering contracts that norm.
After (7) the two errors have orders \(dL_0^7B^{-1/4}\) and \(dL_0^{10}B^{-1/2}\).
The missing mean costs \(O((1+dL_0^2)/m)\) and the omitted coordinates cost at most \(2d/\sqrt B\).
Since \(B\asymp n^{1/3}\) and \(L_0^3\ll B^{1/4}\), these give (9), uniformly \(o(1)\) in (3).

### Finite cutoff and the two integer costs

If \(\|v-b\|_\infty\le1/6\) and \(q_a(v)\ne0\), then \(|b_a|\ge1/3\), with \(|q_a(v)|\le3|b_a|\) and \(|q_a(v)|\le9|b_a|^2\).
At line 443 the earlier estimate \(2d/\sqrt a<1/2\) for \(a>T\) leaves the range \(1/3\le |b_a|<1/2\) for a perturbed vector.
The candidate does not spell out the following finite check.
Only squarefree divisors contribute in the definition of \(b_a\), so \(|b_a|\le d\,2^{\omega(a)}/a\), where \(\omega(a)\) counts distinct prime factors.
For \(a>16d^2\ge64\) and \(\omega(a)\le3\), one has \(2^{\omega(a)}\le8<\sqrt a\).
With at least four distinct primes,
\[
 \frac{2^{\omega(a)}}{\sqrt a}\le\frac{16}{\sqrt{2\cdot3\cdot5\cdot7}},
\]
since the smallest four distinct primes are \(2,3,5,7\) and every further prime contributes a factor at most \(2/\sqrt{11}<1\).
Thus \(|b_a|<4/\sqrt{210}<1/3\) in both cases.
This verifies the asserted cutoff even at the rounding threshold.
Independently, the stated \(a\ll d^{4/3}\) from the divisor estimate already puts all nonzero rounded coordinates below \(T\) for sufficiently large \(d\).

In C926 v18 (4) the distance comparison concerns the original separable list.
The undamped comparison follows from the disk identity for two roots on the same side and equality for opposite sides.
Damping costs \(t/2\) per ordered off-diagonal pair.
Their distance product is \(|\operatorname{disc}P|\ge1\) and each radial weight occurs \(2(d-1)\) times.
The \(d\) diagonal factors are at least \(1-e^{-t}\).
Taking \(t=1/T\) and using \(e^{-j/T}\ge e^{-1}\) through \(T\) proves (10) with no assumption on degrees of powers.

For the unweighted sum, the harmonic sum over \(h\) and Cauchy–Schwarz over \(j\) cost \((1+\log T)^{3/2}\) times the square root of (10).
For the weighted sum, Cauchy–Schwarz on the divisors gives the factor \(\max_{a\le T}\tau(a)\) times \((1+\log T)\) times (10).
The divisor exponent \(\epsilon/4\) costs \(O_\epsilon(d^{\epsilon/2})\), leaving the other half of the exponent for the two logarithms.
The linear bound on \(|q_a(v)|\) therefore gives \(O(\sqrt d\log^2(2d))\) for the unweighted cost, and the quadratic bound gives \(O_\epsilon(d^{1+\epsilon})\) for the absolute weighted cost in (11).
The repair at one increases each by at most \(1+\sum_a|q_a(v)|\).
No equality of the rounded vectors is needed.

Bounded degree and bounded measure would bound all integral coefficients, so \(d\to\infty\) in (3).
There \(d,\mu^{-1}=o(\log n)\), implying \(d\log n\le\mu\sqrt n\) eventually and \(\log(\mu n)\sim\log n\).
For \(u=d-2>0\), \(d/u\le2\).
With \(\epsilon=1/2\), (11) gives a loss \(O(d+\sqrt d\log^2(2d)+\mu\sqrt d)=o(\log n)\) in (2).
This proves the liminf in (4) for \(b\) at all these primes and for \(x\) on the good primes.
For any bounded-cost product, (2) forces \(W(c)+(\mu/d)D_+(c)\gg\log n\) at all primes in (3) under the same root count.
Subadditivity and (11) give the stated bound for \(h=c-c(v)\), whose sum is zero.

### Scope and source checks

For the order comparison, the full grid product is \(|P(1)|\,|\mathcal A|^2\).
The v113 lower estimate retains angles near zero by comparison with the factors of \(e^{-\mu}|P(1)|\).
Together with \(\log|P(1)|\le\mu+d\log2\) and \(d\log(2N)=o(N\mu)\) this gives \(\log|\mathcal A|\sim n\mu/2\) on good primes.
The example in v137 takes \(\log N=(d\log(2d)/\mu)^2\), and the binomial bounds of C219 v9 give more than \(d\) primes for sufficiently large fixed \(\kappa\).
The lower bounds here concern the specified representatives before subtraction of \(QG\).
The v137 representative has the additional \(Q'\).
Even starting with a product \(Y\), subtraction of \(QG\) can leave the family, since for large constant integers \(G\) the absolute multiplication determinant of \(Y-QG\) tends to infinity.
The argument leaves open other exponent choices, other repairs, the corrected minimum and the unrestricted alternatives of Lehmer's problem.

I checked DDK19, published pp. 286–288, especially (2)–(3), against the cited U and the local article.
The conductor is \(n\), and replacing the embedding \(h\ell\) by its negative changes both sines together.
The proof defines its product family explicitly and needs no signature rank theorem or independent proof of the generator theorem.
I checked Con26i, Definition 2.1 and Theorem 2.2(2) with its proof on pp. 1–2 of the 19-page notes.
Over the prime field the trace is the identity, with the required zero extension and additive character.
For CDPR16 I used the local statement checks in C917 v43 and v180 and the corresponding findings R1566 and R1790 for the 25 February 2016 author version, Theorem 2.6(1)–(2), p. 6, and the related calculation in §3.
I did not inspect that original afresh or audit the stronger analytic bounds.
They serve as attribution only.
The prime transform, nonreal estimate and real-character argument used here are all proved locally.
C917 v48 supplies a comparison with an odd-mode circle norm only.
I found no unsupported source dependence at these interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Selection problem](../../claims/Yin_C_G0933_v139.md#statement) | Whole statement, quantified prime ranges, normalization, both rounding rules and (1)–(4). |
| [Finding](#finding) | [Unit products](../../claims/Yin_C_G0933_v139.md#products) | Integral quotient, signed parametrization, index and sine cancellation in (1). |
| [Finding](#finding) | [Exterior translation](../../claims/Yin_C_G0933_v139.md#exterior) | Euler sign, ties, finite support of \(r\), both radial limits and the affine constraint in (5)–(6). |
| [Finding](#finding) | [Neutral roots](../../claims/Yin_C_G0933_v139.md#neutral) | Common nodes, both frequency ranges, signed weights and the single contribution for (2). |
| [Finding](#finding) | [Centered inverse](../../claims/Yin_C_G0933_v139.md#inverse) | Character transform, Gauss sum, nonreal estimate, possible quadratic character and the norm in (7)–(8). |
| [Finding](#finding) | [Real optimum](../../claims/Yin_C_G0933_v139.md#real) | Unique minimizer, integral attainment, mean bounds, asymptotic and translation of both tests. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v139.md#sampling) | Exclusions, strip errors, frequency cutoffs, centering and the uniform rate (9). |
| [Finding](#finding) | [Rounding costs](../../claims/Yin_C_G0933_v139.md#rounding) | Finite cutoff qualification at line 443, (10)–(11), both lower bounds in (4) and changes of exponents. |
| [Finding](#finding) | [Scope of the bounds](../../claims/Yin_C_G0933_v139.md#scope) | Prime supply, quotient size and limits before the unrestricted integral correction. |
| [Finding](#finding) | [Origin and evidence](../../claims/Yin_C_G0933_v139.md#origin) | Mathematical comparison and source attributions only. |
| [Finding](#finding) | [Individual problem](../../tasks/Yin_T_G0001_v1.md#contract) | Original objective and normalization for the scope comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Contract reference in the provenance only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total natural logarithm, leading coefficient and multiplicities. |
| [Finding](#finding) | [C933 v127 hypotheses](../../claims/Yin_C_G0933_v127.md#statement) | Reciprocal input, prime period and trace setting. |
| [Finding](#finding) | [C933 v127 trace quotient](../../claims/Yin_C_G0933_v127.md#sine) | Integral quotient and the one common correction in (14)–(16). |
| [Finding](#finding) | [C933 v127 representative](../../claims/Yin_C_G0933_v127.md#pressure) | Index kernel, uncorrected scaling in (18) and the good-prime size application. |
| [Finding](#finding) | [C933 v137 normalization](../../claims/Yin_C_G0933_v137.md#statement) | Index and energy (1), additional derivative (2) and prime growth (4). |
| [Finding](#finding) | [C933 v137 units](../../claims/Yin_C_G0933_v137.md#basis) | Equation (8), embedding, sign and inverse in the integral ring. |
| [Finding](#finding) | [C933 v137 determinant](../../claims/Yin_C_G0933_v137.md#pole) | Nonzero integral product for a small frequency, adapted to all neutral roots. |
| [Finding](#finding) | [C933 v137 correction](../../claims/Yin_C_G0933_v137.md#correction) | Equation (20) and the domain of the minimum over integral corrections. |
| [Finding](#finding) | [C933 v137 prime choice](../../claims/Yin_C_G0933_v137.md#transfer) | Choice of interval and effective prime supply for sufficiently large fixed ratio. |
| [Finding](#finding) | [C933 v113 hypotheses](../../claims/Yin_C_G0933_v113.md#statement) | Nonzero constant coefficient, prime-period setting and total measure. |
| [Finding](#finding) | [C933 v113 exclusion](../../claims/Yin_C_G0933_v113.md#order) | Separation of fractions, treatment of zero and the order estimate (6)–(7). |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial bounds for the interval count used in v137. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral constant-one series and the negative residual coefficient. |
| [Finding](#finding) | [C917 v182 signs](../../claims/Yin_C_G0917_v182.md#rounding) | Equation (2), full minus reflected traces and the centered residue at ties. |
| [Finding](#finding) | [C917 v182 divisor estimate](../../claims/Yin_C_G0917_v182.md#degree) | Weighted divisor comparison behind (6), without importing a rounding threshold for perturbed inputs. |
| [Finding](#finding) | [C917 v48 comparison](../../claims/Yin_C_G0917_v48.md#exterior) | Exterior phase, odd indices and quadratic circle norm in (C)–(D). |
| [Finding](#finding) | [C933 v36 Gauss sum](../../claims/Yin_C_G0933_v36.md#gauss) | Unnormalized character sum and the change of variables in the squared modulus. |
| [Finding](#finding) | [C917 v43 inverse](../../claims/Yin_C_G0917_v43.md#inverse) | Elementary nonreal estimate and attribution of the related CDPR16 calculation. |
| [Finding](#finding) | [C917 v43 truncation](../../claims/Yin_C_G0917_v43.md#sampling) | Single-factor tail only, with the grid and exceptional samples checked anew. |
| [Finding](#finding) | [C917 v180 characters](../../claims/Yin_C_G0917_v180.md#characters) | General modulus estimate for nonreal characters and the two CDPR16 statement checks. |
| [Finding](#finding) | [C147 v7 divisor bound](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary bound for every fixed positive exponent. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | Distinction between the powered-orbit hypotheses and the separate upper estimate. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected sums, ordered pairs and the exponential weight at depth \(1/T\). |
| [Finding](#finding) | [C926 v18 discriminant](../../claims/Yin_C_G0926_v18.md#distances) | Equation (4) for the separable monic original polynomial, including the diagonal and damping terms. |
| [Finding](#finding) | [DDK19 unit](../literature/DDK19/Yin_U001.md#ddk19-u001) | Published edition and real units at odd prime-power conductor. |
| [Finding](#finding) | [DDK19 sine formula](../literature/DDK19/Yin_U001.md#sine-signatures) | Sections 2–3, embedding convention, numerator sign and equations (2)–(3). |
| [Finding](#finding) | [DDK19 article](../../literature/pdf/DDK19.pdf#page=3) | PDF pp. 3–5, printed pp. 286–288, formula and representative choices. |
| [Finding](#finding) | [Con26i notes](../../literature/pdf/Con26i.pdf#page=1) | Definition 2.1, Theorem 2.2(2) and proof, pp. 1–2, trace and zero extension. |
| [Finding](#finding) | [C933 v127 decision](../../claims/Yin_C_G0933_v127.md#decision-odd-projections-at-prime-periods) | Selected input and R2143. Trace quotient and the single representative. |
| [Finding](#finding) | [C933 v137 decision](../../claims/Yin_C_G0933_v137.md#decision-cost-before-integral-correction) | Selected input and R2154. Unit formula, determinant, correction and interval choice. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected input and R2128. Periodic order and exclusion. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selected input and R1457. Interval prime count. |
| [Finding](#finding) | [C917 v22 decision](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selected input and R1522. Formal Euler recursion. |
| [Finding](#finding) | [C917 v182 decision](../../claims/Yin_C_G0917_v182.md#decision-real-and-integral-grid-tests) | Selected input and R1792. Coefficient and weighted repair arguments. |
| [Finding](#finding) | [C917 v48 decision](../../claims/Yin_C_G0917_v48.md#decision-periodic-exterior-test) | Selected input and R1571. Exterior comparison only. |
| [Finding](#finding) | [C933 v36 decision](../../claims/Yin_C_G0933_v36.md#decision-covering-and-geometric-blocks) | Selected input and R1891. Gauss calculation and Con26i passage. |
| [Finding](#finding) | [C917 v43 decision](../../claims/Yin_C_G0917_v43.md#decision-odd-grid-transfer) | Selected input and R1566. Character estimate and sampling steps. |
| [Finding](#finding) | [C917 v180 decision](../../claims/Yin_C_G0917_v180.md#decision-prime-power-grid-inverse) | Selected input and R1790. Bounds for characters at one. |
| [Finding](#finding) | [C147 v7 decision](../../claims/Yin_C_G0147_v7.md#decision-toric-cyclotomic-limits) | Selected input and R1257. Divisor estimate in the sampling criterion. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selected input and R1642. Energy definition and discriminant estimate. |
| [Finding](#finding) | [R2143](Yin_R_G2143_v1.md#finding) | Equations (14)–(18), normalization, simultaneous correction and size on good primes. |
| [Finding](#finding) | [R2154](Yin_R_G2154_v1.md#finding) | Unit inverses, small-frequency product, DDK19 signs, scope of (20) and prime choice. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Separation and the near-zero case of (7). |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Elementary two-sided prime count at the opening of the selection argument. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Integrality, uniqueness and signs for successive cancellation. |
| [Finding](#finding) | [R1792](Yin_R_G1792_v1.md#finding) | Ties and weighted divisor inequality for the original rounding rule. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Odd-index phase and circle comparison only. |
| [Finding](#finding) | [R1891](Yin_R_G1891_v1.md#finding) | Unnormalized sum and change of additive character. |
| [Finding](#finding) | [R1566](Yin_R_G1566_v1.md#finding) | Elementary alternative, single-factor truncation and CDPR16 Theorem 2.6(1) and §3 attribution. |
| [Finding](#finding) | [R1790](Yin_R_G1790_v1.md#finding) | Modulus dependence, nonreal argument and CDPR16 Theorem 2.6(1)–(2) statement check. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Arbitrarily small fixed exponent in the divisor bound. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | General separable domain of (4), reflected distances and ordered-pair coefficients. |
