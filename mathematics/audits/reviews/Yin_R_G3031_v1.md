---
author: Yin
---

# Degree and decay for integer-valued polynomials on trace coefficients

## Finding

At 2026-12-31T03:52 UTC I found the full argument of [C1010 v1](../../claims/Yin_C_G1010_v1.md#statement) mathematically sound at its stated scope.
I checked the entire working file of 22,548 bytes with SHA-256 `BFD46B1250A31C92B463983006758A51E84FA84819B6D6FB9F16A12456135B87`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, the research scope and coordination facts, including the status of other work.
I formed my initial findings from the candidate and the cited mathematical material before consulting the relevant decisions, earlier review findings or source assessments.
I received no proposer discussion or defense.
This review covers the intermediate claim and its application to strict records and makes no Task decision.

### Inverse pairs and the norm

The extremum argument works because the first nonconstant term at a proposed nonzero extremum can be made real with either sign and dominates the remainder.
A zero maximum on a disk would force the polynomial to vanish identically.
Each quadratic \(z^2-y_i z+1\) has an inverse pair with product one, including a double root at either endpoint, so choosing one root of modulus at least one gives exactly its contribution to the total logarithmic measure.
The recurrence for \(C_j\) recovers the symmetric Laurent terms with integral leading coefficient one for \(j\ge1\).
The resulting triangular basis gives existence and uniqueness of the integral trace vector for a monic reciprocal polynomial of degree \(2g\) with constant term one.

In each homogeneous part in the \(y_i\), the leading exponent partition \(\lambda\) determines the powers \(\lambda_j-\lambda_{j+1}\) of the elementary symmetric functions uniquely.
The product has individual degrees at most \(\lambda_1\) and uses exactly \(\lambda_1\) factors.
Successive cancellation thus preserves the individual degree bound and gives the required ordinary degree bound in \(x\).
Distinct leading monomials also give injectivity, and successive univariate root bounds on the real box give positive norm for every nonzero \(H\).
The box has compact image \(K_g\) and is parametrized by the unit circles.

Each Laurent coordinate has exponents in \([-L,L]\) by separate affinity of the elementary symmetric functions.
Multiplication by \(w^L\) after inversion removes all negative powers in that coordinate.
The disk estimate at \(w=1/z_i\) costs \(|z_i|^L\), so iteration costs precisely \(e^{Lm(P_x)}\), also for \(L=0\).
At an integral point with \(H(c)\ne0\), the lower bound one for its modulus gives the implication from (1) and the upper bound in (4).

### Weight, denominators and the degree test

Strict norm below one forces vanishing at all integral trace vectors in \(K_g\), including the vector from all \(y_i=2\), and excludes nonzero constants.
Comparison in \(-uB'(u)\) gives the coefficient \(-j\) of \(x_j\) in \(p_j\), with the other terms in earlier variables of weight at most \(j\).
The inverse triangular substitution over the rationals preserves the same filtration, hence preserves maximal weight.

If \(W\le g\), the signed blocks and the remaining ones fill exactly \(g\) places, including when \(W=g\).
Inversion preserves each block, so its contribution to the reciprocal polynomial is the square of \(z^{m_\ell}-\epsilon_\ell\).
The full trace vector is therefore integral and lies in \(K_g\).
Summing the \(j\)-th and \((-j)\)-th powers over block \(\ell\) gives the multiplier \(2m_\ell\epsilon_\ell^{j/m_\ell}\) for \(m_\ell\mid j\) and zero otherwise.
Odd parity in every label costs at least \(\sum_\ell m_\ell=W\).
At equality each block receives just one factor of its own index and no weight remains for the ones.
Even with repeated sizes the surviving coefficient is \(a\prod_j n_j!\prod_\ell(2m_\ell)\), since the blocks are labelled.
This contradicts vanishing and proves the strict weight bound.

The \(j\) preceding nodes are consecutive with \(a_j\) just outside, giving denominator \((-1)^j j!\) and the shifted binomial formula, including negative integer arguments.
The product basis has distinct leading monomials and evaluation on each set of nodes of total index at most \(s\) is triangular with diagonal one.
Terms of higher total index vanish there, so integer node values force integral coefficients through index \(s\) even for a higher degree polynomial.
Since \(\prod_i j_i!\) divides \(|\mathbf j|!\), multiplication by \(L!\) clears every denominator of \(H\) and then of \(G\).

The nonzero highest weight part gives a homogeneous polynomial of degree \(W\) in \(y\).
Its monomial \(y^\lambda\) contributes \(z^\lambda\) with signed exponent sum \(W\), which excludes cancellation from a lower degree or any choice of an inverse power.
Every exponent has absolute coordinate sum at most \(W\), hence \(rL\ge W>g\) for the maximum support size \(r\).
The coefficient attaining support size \(r\) need not attain weight \(W\).
Its \(2^r\) sign variants are distinct and have the same coefficient \(b\) by individual inversion.
Orthogonality for probability arclength gives \(2^{r/2}/L!\le 2^{r/2}|b|<1\).

The signed density has mean one and is nonnegative since the sum of its \(r\) signed cosines is bounded below by \(-r\).
Selecting the cosine with label \(j\) requires a nonzero frequency and contributes \(s_j/(2r)\) for either matching exponent before the sign average.
At most \(r\) coordinates can contribute, and odd parity requires each of the \(r\) labels exactly once.
Even when several \(k_j\) coincide, exchanging their labels gives a separate summand of the product expansion.
Permutation and inversion symmetry give \(b\) for all \(2^r\) orientations of each of the \((g)_r\) injections.
The outer sign product cancels the product of the selected signs, giving \((g)_r b/r^r\) with no division by multiplicity factorials.
Its modulus is bounded by the norm, giving (7).

Along a proposed violating sequence with fixed \(0<\varepsilon<1\), (6) gives \(r=O(\sqrt g\log g)=o(g)\), and \(rL>g\) forces \(L\to\infty\).
Eventually \((g)_r\ge(g/2)^r\) and \(\log(g/(2r))-1>0\), so the comparison at \(g/L<r\) in (7) gives \(L^2/g>1-\log 2/\log L\).
This contradicts \(L^2/g\le(1-\varepsilon)^2\) uniformly in the choice of \(H\).
The conclusion is asymptotic and assumes strict norm below one.
It gives no sufficiency at the degree threshold.

### Small norm and the prescribed value

In the example, \(j=6g-1\) covers the right endpoint \(v=6g\).
The two groups of factors give an upper bound of \((j+1)!(n-j-1)!\), and both \(j+1\) and \(n-j-1\) are at least \(2g\).
The resulting bound \(4^{-2g}\) gives rate at least \(2\log(4)/9\) per degree.
The coefficient of \(z^{2g-1}\) is \(c_1\), so bounding the root sum and retaining the linear terms in \(\prod_i(1+u_i)\) gives \(|c_1|\le2g+e^\mu-1\).
For \(\mu<\log 2\) integrality puts \(c_1+4g\) among the zeros of the binomial polynomial.

For positive \(\mu\), the number \(h\) of exterior indices lies between one and \(g\).
The coefficient of \(v^h\) selects products of \(h\) powered roots and has individual \(y_i\)-degrees at most \(k\), hence rational coefficients and ordinary degree at most \(k\) in \(x\).
On \(K_g\) every selected product has modulus one.
At \(c\) the set of all exterior indices uniquely maximizes the modulus even with repeated roots, since every replacement loses a factor strictly greater than one.
The sum of the remaining moduli divided by \(e^{k\mu}\) is at most \((\binom{2g}{h}-1)\tau^k\).
For fixed \(c\) this is eventually at most one half, justifying rational normalization and the norm estimate for \(R_k\).

For \(j\ge1\) the first \(j\) centered nodes give \(a+b=j-1\) and \(a!b!/j!=1/(j\binom{j-1}{a})\le2^{1-j}\).
The two extra factorial ratios cost at most \((j+M)^{2M}\), so (8) holds with \(B_0\) included.
For interpolation of the point mass, the nonzero nodes through index \(j\) have absolute product \(\lfloor j/2\rfloor!\lceil j/2\rceil!\).
Comparing the leading term with that of \(B_j\) gives \(|b_j|=\binom{j}{\lfloor j/2\rfloor}\le2^j\), also at zero.
At any node through total index \(s\) all contributing indices lie in its coordinatewise lower box, so the sum factors and gives the required point values.
The coefficient growth cancels the exponential factor of (8), leaving at most \(C(s+1)^{2Mg+g}\) in (9).

The product \(D_sR_k\) has degree at most \(n=s+k\) and agrees with \(D_s\) on these nodes.
Its low coefficients are therefore unchanged integers.
Rounding the rest changes each coefficient by at most one half, preserves the value one at \(c\) and gives integer values everywhere on the lattice because the translation is integral.
Summing (8) over at most \((n+1)^g\) indices above \(s\) gives the error in (10).
With \(s=\lfloor k\mu/\log 2\rfloor\), both exponential terms together are at most \(3e^{-k\mu}\).
For fixed \(g,c,M\) the logarithm of the polynomial prefactor is \(O_{g,c,M}(\log(n+1))=o(k)\).
The norm is eventually below one, so the value at \(c\) excludes a constant and the positive numerator permits division by the degree bound \(n\).
Since \(n/k\to1+\mu/\log 2\), the lower bound in (4) follows without any attainment assumption.

### Strict records and source scope

For degree at most \(d\), the ceiling \(M(P)=e^{m(P)}\le2\) bounds each coefficient in degree \(j\) by \(2\binom ji\) at distance \(i\) from the leading term.
The constant two supplies a competitor, so bounded-degree minima exist and failure of the full gap forces infinitely many strict decreases to zero.
At a strict decrease below \(\log 2\), the minimizer has degree \(d\) and its leading coefficient has modulus one.
Removing a zero root would preserve the measure in smaller degree, and the nonzero constant coefficient has modulus bounded by \(M(P)<2\).
A sign change thus gives a monic polynomial with constant term of modulus one.
Any proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Eventually \(M(P)<\theta_0\) for the real root \(\theta_0>1\) of \(X^3-X-1\), so Smyth's theorem applies to a nonzero algebraic integer distinct from one and gives \(P(z)=z^dP(1/z)\).
This forces constant term one, and exclusion of \(1,-1\) gives even degree.
This is the portion of C933 v35 required here.
No step of C1010 needs a further restriction on the degrees of powers.

I checked the selected C933 decision and the independent R1890 finding and bindings for (9).
The first 27,255 bytes of C933 v35 match the SHA-256 recorded in R1890.
I used the retained source inspections for Den09, arXiv v1, Section 1, pp. 1–2, and Smy71, published edition, p. 169 and the inspection of pp. 169–175.
The root formula includes the leading coefficient, allows unit-circle zeros and uses natural logarithms without degree normalization.
The endpoint qualification in the Smy71 coefficient lemma does not affect its strict theorem.
I checked the cited interfaces without reauditing the original papers.
I found no unresolved external mathematical premise.
The supplied citations leave separate source attribution for the locally proved fundamental theorem of algebra, the polynomial maximum principle on a disk and the fundamental theorem of symmetric polynomials to be checked.
Their local arguments suffice for the mathematical finding.

The [question in S74](../../strategies/Yin_S_G0074.md#mechanism) and its [separation requirement](../../strategies/Yin_S_G0074.md#separation) provide context.
The linear shifted power sums of C904 v306 serve only as a comparison.
If a shrinking record sequence exists, (1) with an absolute \(\eta>0\) on an infinite subsequence would force \(m(P)\ge\eta\) there by (2), a contradiction.
For each input with \(\mu>0\), (4) places \(\rho_g(c)/\mu\) between \(\log 2/(\mu+\log 2)\) and one, so this ratio tends to one along any such sequence.
The threshold for \(k\), the prefactor and its exponent can vary with the input, and \(s\) uses \(\mu\).
The proof supplies neither uniform nonvanishing at an absolute rate nor a uniform degree estimate for reaching a prescribed fraction of the rate.

### Confirmation of the source comparisons

At 2026-12-31T03:56 UTC I extended this finding to the 23,023-byte working revision of C1010 v1 with SHA-256 `9D82557361652036CCE5E411C9307522074370D3FC6159692B146C1EA561D144`.
Removing just the supplied insertion at the opening of [the inverse pair argument](../../claims/Yin_C_G1010_v1.md#pairs) in memory reproduced the 22,548-byte file with the exact original digest recorded above.

I checked the [Sha23 comparison](../literature/Sha23/readme.md#polynomials) against the retained notes on printed and PDF pp. 54 and 88.
Theorem 6.33 and Corollary 6.34 give a complex zero and factorization with multiplicities for a nonconstant complex polynomial.
Continuity gives a maximum of the modulus on the compact closed disk, and Corollary 7.52 excludes an interior maximum for a nonconstant polynomial.
For a constant the boundary value already gives the maximum.

I checked the [Mil22 comparison](../literature/Mil22/readme.md#symmetric) against printed pp. 99–101 of the retained edition, corresponding to PDF pp. 109–111.
Theorem 5.36 on printed p. 100 gives the expression in elementary symmetric polynomials over the same commutative ring with identity.
The successive exponent differences in (11)–(12) sum to the largest exponent \(\lambda_1\).
C1010 proves locally that this controls the ordinary degree throughout the subtraction procedure.

These comparisons resolve the three attribution questions above.
I checked the statements and their applicability without auditing the source proofs.
The mathematical finding and all other scope limits remain unchanged.

### Confirmation of the Mahler measure attribution

At 2026-12-31T03:59 UTC I extended this finding to the 23,110-byte working revision of [C1010 v1](../../claims/Yin_C_G1010_v1.md#statement) with SHA-256 `761F5AAFCA74F04A7D4906F969EEF71C5D2A0C47702303F076E6129BDF2BB71A`.
Reversing only the supplied attribution replacement in memory reproduced the preceding 23,023-byte revision with SHA-256 `9D82557361652036CCE5E411C9307522074370D3FC6159692B146C1EA561D144`.

I confirmed the [integral normalization](../literature/Den09/Yin_U001.md#mahler-measure) against [Den09, arXiv v1, §1, pp. 1–2](../../literature/pdf/Den09.pdf#page=1).
Deninger defines the integral of the logarithmic modulus with respect to Haar probability and mentions Jensen's formula on p. 1.
The explicit root sum is the [deduction in the source unit](../literature/Den09/Yin_U001.md#root-formula-scope) and does not appear on those pages.

I checked the [centered formula and boundary argument](../literature/Hay59/Yin_U001.md#hay59-u001) against [Hay59, Part I, §1.2, printed pp. 3–4](../../literature/pdf/Hay59--tifr17.pdf#page=7), including [(1.2) on p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8).
Writing \(P(z)=z^qQ(z)\) with \(Q(0)\ne0\) preserves the boundary modulus on the unit circle.
At radius one, (1.2) gives the boundary mean as \(\log|Q(0)|+\sum_{0<|\alpha_j|<1}\log(1/|\alpha_j|)\), counting multiplicities.
Boundary zeros have integrable logarithmic singularities and zero correction.
Substituting \(\log|Q(0)|=\log|b|+\sum_{\alpha_j\ne0}\log|\alpha_j|\) gives the stated total root formula including the leading coefficient.
This confirms the revised attribution and preserves the mathematical finding and all other scope limits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v1 context](../../claims/Yin_C_G1010_v1.md#origin) | I checked the scope of the prescribed value and the comparison with linear congruences. |
| [Finding](#finding) | [C1010 v1 statement](../../claims/Yin_C_G1010_v1.md#statement) | I checked all hypotheses, (1)–(4), the small-norm example and both limiting quantifiers. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G1010_v1.md#pairs) | I checked the trace representation, symmetric degree conversion, positive norm and complex estimate (2). |
| [Finding](#finding) | [Weighted degree](../../claims/Yin_C_G1010_v1.md#weight) | I checked the filtration, the signed blocks at and below the boundary and the repeated block factors. |
| [Finding](#finding) | [Centered Newton basis](../../claims/Yin_C_G1010_v1.md#basis) | I checked integral evaluation, triangular recovery and the factorial denominator. |
| [Finding](#finding) | [Fourier degree test](../../claims/Yin_C_G1010_v1.md#degree) | I checked (5)–(7), the labelled multipliers for repeated frequencies and the uniform asymptotic conclusion. |
| [Finding](#finding) | [Binomial example](../../claims/Yin_C_G1010_v1.md#example) | I checked the endpoint estimates, absolute exponential rate and vanishing for small measure. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G1010_v1.md#powers) | I checked the degree bound, unique maximal subset and normalization for each fixed input. |
| [Finding](#finding) | [Interpolation and rounding](../../claims/Yin_C_G1010_v1.md#rounding) | I checked (8)–(10), integer values after rounding, growth at fixed input and the lower rate in (4). |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G1010_v1.md#limits) | I checked the subsequence implication, the limit of the ratio and the remaining uniformity questions. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#den09-u001) | I checked the edition and inspection scope of the arXiv v1 source. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the convention in Section 1, pp. 1–2, including roots on the circle and the leading coefficient. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction in (9) through irreducibility, positive reciprocity and even degree. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the record argument and its evidence. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the reviewed revision, independent relationship and coverage of the record reduction used here. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the reciprocal conclusion on printed p. 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the retained inspection of printed pp. 169–175. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the qualification about the constant case and the hypotheses on the minimizer. |
| [Finding](#finding) | [C904 v306 comparison](../../claims/Yin_C_G0904_v306.md#statement) | I checked only the form of the linear combination and its universal integrality condition. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain, total measure and scope of the conditional application. |
