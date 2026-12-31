---
author: Yin
---

# Independent review of distinct absolute frequencies on trace coefficients

## Finding

At 2026-12-31T05:01 UTC I found the full argument of [C1010 v4](../../claims/Yin_C_G1010_v4.md#statement) sound for (1)–(3) and for the stated implication of the proposed span condition.
I checked the entire 14,948-byte working file with SHA-256 `6A5D8EF4DD97917138D2C5CD3A82A008A87D1C83BD9BD5885E767607C1248A0B`.
Sheng Yin is the human record author.
I worked in a fresh context as a delegated Codex reviewer and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, review questions, coordination facts and notices of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable decisions, review findings and local source evidence.
I received no proof development dialogue or author defense.

The [individual resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) retains the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).
The [separation test in S74](../../strategies/Yin_S_G0074.md#separation) concerns a prescribed factor and requires nonvanishing there.
This finding covers an intermediate proof and makes no Claim or Task decision.

### The two coefficient systems

Each substitution for \(x_j\) has degree at most one in each \(y_i\), giving the bound \(L\) on each absolute exponent.
Independent inversions group the signs at every nonzero coordinate into \(C_j(y_i)\), with a single contribution \(B_0=1\) at zero.
Permutations make the resulting coefficient a function of the multiplicities.
Clearing \(H\) clears the Laurent coefficients by integral substitution.
Conversely the grouped sum after clearing those coefficients is symmetric over the integers.
For leading exponent partition \(\lambda\), subtracting the corresponding product of elementary symmetric functions uses a leading coefficient of one and exactly \(\lambda_1\) factors.
Distinct partitions give distinct leading monomials, so this recovers the original polynomial over the same ring and proves equality of the least denominators.
The same reasoning applies to the retained orbits and to \(V_F\) over a polynomial coefficient ring, including reduction with repeated roots.

Expansion of \(V_{F_x}\) counts each ordered tuple once, so applying \(\Lambda_Q\) gives \(H(x)\) with every multiplicity already present.
For \(x\in\mathbb Z_{(p)}^g\) every coordinate denominator is invertible modulo \(p^{v_p(D)+1}\).
An integral representative therefore gives a difference divisible by that power for \(DH\), hence a difference in \(p\mathbb Z_{(p)}\) for \(H\).
This gives integrality on \(M_g\), and concatenation of root lists gives the multiplication inclusion for the modules.

### Lifting and the degree filtration

For \(L\ge1\) the choice of \(h\) gives \(h\le4(L+1)\) and \(p^h\ge(2L+2)^4>hL\).
The full list of \(h\) Frobenius iterates gives a polynomial fixed coefficientwise over \(\mathbb F_p\), even for a shorter orbit repeated several times.
Lifting its coefficients supplies the stated product modulo \(p\).
After setting the variables with \(a_j\le q\) to zero, any nonzero vector in the remaining \(u\) coordinates gives a nonzero polynomial in \(Y\) by distinct monic degrees, also in characteristic two.
Each Frobenius permutation excludes at most \(L\) field elements at that vector, so some product survives.

In one variable a nonzero product spans degree \(h\) and its multiples span every higher degree.
For \(u>1\), on each hyperplane of a chosen nonzero product the restricted family still has only the origin as a common zero.
At division \(i\) the degree is \(d-i+1\ge d-h+1>(u-1)(h-1)\).
Thus the induction hypothesis gives homogeneous multipliers on the hyperplane.
Lifting them and subtracting leaves a multiple of the defining linear form.
Restoring the previous factors at each step keeps the subtracted terms in the ideal, and the final remainder contains the entire chosen product, including repeated factors.
Restoring the discarded variables accounts for the second summand of (5).
A maximal square submatrix witnessing full row rank over the extension has nonzero determinant already in \(\mathbb F_p\), hence unit determinant after lifting.
For \(u=0\) the variables alone span every positive degree, covering \(d<h\).

At the least admissible \(q_d\), the first summand of (5) uses \(E_d\ge E_{d-h}\) whenever present.
The second uses \(q_d\ge a_j\) together with \(p^{a_j}T_j\in M_1\) and the inductive inclusion in degree \(d-1\).
Starting at \(M_0=R\) gives the claimed inclusion with exponent \(E_d\).
For each \(q\ge0\), \(q_d>q\) holds exactly for the positive \(d\le(h-1)\#\{j\mid a_j>q\}\).
Counting these pairs through \(d=g\) gives \(E_g\le(h-1)\sum_j a_j\).
Testing the scaled monomials now bounds \(v_p(D)\) by this same quantity independently of \(g\).

### Interpolation and the number of frequencies

The two proposed lifts of a generator at odd \(p\) differ by \(p\) and have distinct \((p-1)\)-st powers modulo \(p^2\), so one has the required valuation.
For \(t>1\) the \(U_i\) are distinct and \(C_i(U_k)=C_k(U_i)\), including \(i=0\) or \(k=0\).
Doubling the numerator expanded first in the monic \(B_i\) gives coefficients in \(R\) when written in the \(C_i\) basis.
Evaluation isolates exactly \((2/\delta_j)\prod_{k\ne j}(U_j-U_k)T_j\).
At \(j=0\) the choice of \(a_0\) allows an extra \(v_p(2)\) since multiplication by two preserves \(M_1\).

For odd \(p\), the order modulo \(p\) is \(p-1\).
At two, \(5\) lies in the subgroup congruent to one modulo four and \(v_2(5-1)=2\).
The calculation needs no generator of the full unit group modulo powers of two.
In the binomial expansion a power prime to \(p\) preserves the valuation of the difference from one, and a \(p\)-th power raises it by one since the linear term has strictly least valuation in these ranges.
Thus at two the valuation is \(2+v_2(m)\) for every \(m\), and at odd primes it is \(1+v_p(m)\) precisely when \(p-1\mid m\), with zero elsewhere.
The difference of two nodes contributes both \(|j-k|\) and \(j+k\), counted twice when one index is zero.
Both exponents lie between one and \(2L\), since \(j\ne k\) and \(U_j-U_k=(t^j-t^k)(1-t^{-j-k})\).
Distinct contributing odd primes give distinct divisors \(p-1\) of \(m\), and the sum of all \(v_p(m)\log p\) is \(\log m\).
Each exponent therefore costs at most \(\tau(m)\log(m+1)+2\log 2+\log m\) in the weighted sum over primes.
Summing over at most \(s^2\) ordered pairs, allowing \(s\log 2\) for the initial doubling and multiplying by \(h-1=O(\log(2L))\) gives (1), including \(L=1\).

For the selected minimal factor the maximal radius is the positive root by the two reverse triangle inequalities in the factored parent equation.
Reciprocity and exclusion of \(\pm1\) give the integral trace representation of degree \(g\).
With \(t\) the logarithmic house, \(2\cosh(nt)=1+2\cosh t\) gives \(t\le\log(3)/(n-1)\) and \(nt\to\operatorname{arcosh}(3/2)<1\).
Hence \(t\le1/g\) eventually since \(g\le n\).
In C1010 v3, joint dilation gives \(tW\ge\eta L\), so a term of maximal weight uses at least \(\eta g\) coordinates and \(\eta\le1\).
Its orbit supplies at least \(2^{\eta g}\) sign choices, forcing \(\log D\ge\eta L+\eta g(\log 2)/2\) by orthogonality.
I also checked the sharper \(g f(\eta)\) term used in v4.
The odd label counts in sign averaging must all equal one at maximal weight, and repeated magnitudes still give separate injections.
For support fraction \(v<1/4\) this gives \(\log D-\eta L\ge gv\log(3/(4v))\), whose right hand side increases through \(1/4\).
For \(v\ge1/4\) the orbit bound covers the small branch through \(\eta=1/64\) since \(\log(48)/64<(\log 2)/8\).
The orbit bound alone covers the upper branch.

For any \(\epsilon>0\), \(a+1\le 2^a\le p^{\epsilon a}\) outside finitely many primes, and each exceptional prime contributes a bounded ratio uniformly in \(a\).
Using \(L\le Ag\) in (1) gives \(s\gg_{A,\eta,\epsilon}g^{(1-\epsilon)/2}/\log(2g)\) whenever the test exists.
This proves (2) uniformly and excludes the indicated bounded collections of bounded intervals, even with arbitrary mixing among terms.

### The projection and its value

C1005 v2 supplies \(g\le n\ll g\) and \(\beta\le m(P_c)<\log\theta_0<\log 2\) with fixed \(\beta>0\) for all sufficiently large multiples \(N\) of six.
In the lower estimate the template \(a=X,\ b=X^2+X+1\) at exponent \(2N\) gives \(XG_{2N}\), so the bound for rational factors of positive measure applies to \(P_c\) itself.
The upper estimate passes from the parent by nonnegativity of the cofactor measure.
The relation length \(2N\) tends to infinity, and the strict limiting comparison allows the reciprocity theorem at \(\alpha_N>1\).
With the total natural logarithm convention the leading coefficient contributes zero here and each inverse pair contributes exactly \(t_i\), including zero on the circle.

The binomial is integral also at negative integers by \(\binom{-k}{q}=(-1)^q\binom{k+q-1}{q}\) for \(k>0\).
The bound \(|c_1|\le2g+e^{m(P_c)}-1<2g+1\) places \(c_1+4g\) among its zeros.
The two factorial upper bounds on \([2g,6g]\) bound \(\|B\|_{K_g}\) by \(\binom{q}{2g}^{-1}\le4^{-2g}\).
The individual trace degrees of \(E\) are at most \(rn\), so elimination gives integer coefficients and \(\deg H\le2q+rn=O(g)\) for fixed \(r\).
Each coordinate of a frequency of \(E\) belongs to \(\{0,\pm rn\}\).
The difference between two such entries is zero or has modulus at least \(rn>2q\).
Thus the only shift supplied by \(B^2\) that stays in the retained set is the zero vector.
This proves the actual identity \(\Pi_{rn}H=bE\).
Since \(b\) is the mean of a real square, \(0\le b\le256^{-g}\), and \(\|E\|_{K_g}\le5^g\) gives both norm bounds.

Conditionally on the other angles, the translate of \(-2\cos\theta_1\) has density at least \(1/(2\pi)\) inside its interval of length four.
The portion at distance at least \(1/4\) from every integer has length two.
On it \(j=\lfloor v\rfloor\) lies between \(2g\) and \(6g-1\), and multiplying the two groups of lower bounds gives \(4^{-q}/\binom q{j+1}\ge8^{-q}\) for \(|B|\).
Squaring and averaging gives \(b\ge64^{-q}/\pi\).
The integral coefficient vector of \((Y-2)^g\) therefore gives \(0<b5^g<1\), proving failure of integer values after projection.

At least \(\beta g/2\) indices have \(t_i\ge\beta/(2g)\), since the others contribute at most \(\beta/2\) in total and each index contributes at most \(1/g\).
On these indices \(rn t_i\ge r\beta/2\) and the reverse triangle inequality gives the lower bound \(D_r\).
For every index, division of the parent equation by \(z_i^n\) and composition give \(C_{rn}(y_i)=C_r(1+y_i)\).
The arguments are within \(O(1/g)\) of \([-1,3]\), where \(C_r\ge-2\).
For fixed \(r\) a derivative bound on a compact complex neighborhood gives modulus at least \(1-O_r(1/g)\) for each factor of \(E\), costing at most \(O_r(1)\) in the remaining logarithmic sum.
One can first fix an integer \(r>16\) with \((\beta/2)\log D_r>8\log64+2\) and then let \(g\) grow.
Substituting \(q=8g+1\) gives \(\log|bE(c)|\ge 2g-\log64-\log\pi-O_r(1)\), which proves (3) eventually.

### Scope of the last implication

For all frequencies through \(L\), the multinomial factor places the absolute values and exactly \(g-a_0\) positions carry independent signs.
Thus \(w_a\) counts the orbit once, so weighted Cauchy–Schwarz and orthogonality with probability arclength give \(|\Lambda_Q(v)|\le\|v\|_*\|H\|_{K_g}\).
On \(M_g^{\mathbb Z}\) the functional is integral by its values on the generators.
The strict cutoff \(e^{\eta L}\) makes its modulus less than one there for the indicated short vectors.
On integral points of \(K_g\) the strict inequality follows from \(L\ge1\) and \(\eta>0\).
Vanishing passes to the rational span by linearity.
For each fixed \(A,\eta>0\) the proposed membership for every \(1\le L\le Ag\) on all sufficiently large selected factors would therefore force vanishing.
Membership and the existence of linear degree separating tests on infinitely many selected factors remain unresolved.
In (3) the projected polynomial fails integrality, and the unprojected one vanishes at \(c\).
The fixed choice of \(r\) uses a uniform positive lower bound on measure unavailable along shrinking strict records.

### Evidence and source limits

The mathematical bodies through the last proof line of C1010 v1, C1010 v3 and C1005 v2 reproduce the respective final working digests in R3031, R3033 and R3020.
I checked the selected decisions and applicable findings at the interfaces below, including the elementary divisor estimate in C933 v2.
I used the established factor estimates at their reviewed scope without reopening the underlying arithmetic proof.

I found the local source evidence sufficient for the uses checked.
Mil22, Kea Books edition, pp. 65–66, supplies the cyclicity invocation in the proof of Proposition 4.19 and the field and Frobenius facts of Proposition 4.20.
Nat26, DLMF 1.2.8, §3.3(i), (3.3.1)–(3.3.2), identifies the interpolation numerator for distinct nodes.
The local calculation supplies the integral scaling.
Den09, arXiv v1, §1, pp. 1–2, supplies Haar probability normalization.
The root sum follows in Den09 U001 from Hay59, Part I, §1.2, pp. 3–4, (1.2), with integrable boundary zeros and zero correction there.
I used the retained source inspections at statement and applicability depth without a fresh audit of the originals, the cyclicity exercise or earlier Galois theory.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v4 statement](../../claims/Yin_C_G1010_v4.md#statement) | I checked all hypotheses, the uniformity of (1) and (2), and the example and integrality assertion in (3). |
| [Finding](#finding) | [Separation problem](../../claims/Yin_C_G1010_v4.md#origin) | I checked the role of nonvanishing and the distinction between support in one term and frequencies across all terms. |
| [Finding](#finding) | [Products of linear forms](../../claims/Yin_C_G1010_v4.md#forms) | I checked the least denominator in both directions, symmetric elimination, the functional and localization. |
| [Finding](#finding) | [Reduction to degree one](../../claims/Yin_C_G1010_v4.md#reduction) | I checked the finite field products, hyperplane induction, lifting of (5), filtration and exponent in (4). |
| [Finding](#finding) | [Rational interpolation](../../claims/Yin_C_G1010_v4.md#interpolation) | I checked the constant entry, valuations at all primes, summation and the uniform obstruction. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1010_v4.md#projection) | I checked the actual projection, integrality failure, both norm bounds, (6) and growth on the selected factor. |
| [Finding](#finding) | [All frequencies](../../claims/Yin_C_G1010_v4.md#limits) | I checked the orbit weights, strict cutoff, rational span implication and unresolved scope. |
| [Finding](#finding) | [C1010 v1 inverse pairs](../../claims/Yin_C_G1010_v1.md#pairs) | I checked the monic elimination, individual degree conversion and reciprocal pairing. |
| [Finding](#finding) | [C1010 v1 binomial](../../claims/Yin_C_G1010_v1.md#example) | I checked the norm estimate and vanishing below the stated measure threshold. |
| [Finding](#finding) | [C1010 v1 scope](../../claims/Yin_C_G1010_v1.md#limits) | I checked the incompatibility of a fixed positive lower bound with shrinking measures. |
| [Finding](#finding) | [C1010 v3 statement](../../claims/Yin_C_G1010_v3.md#statement) | I checked (2), (3) and (6) with the same test, degree, denominator and house. |
| [Finding](#finding) | [C1010 v3 dilation](../../claims/Yin_C_G1010_v3.md#dilation) | I checked the weight and support lower bounds from nonvanishing. |
| [Finding](#finding) | [C1010 v3 orthogonality](../../claims/Yin_C_G1010_v3.md#coefficients) | I checked the sign orbit count and the normalized sum of squared coefficients. |
| [Finding](#finding) | [C1010 v3 sign averaging](../../claims/Yin_C_G1010_v3.md#signs) | I checked the labeled injection count for a term of maximal weight. |
| [Finding](#finding) | [C1010 v3 rates](../../claims/Yin_C_G1010_v3.md#rates) | I checked both branches of the positive denominator exponent. |
| [Finding](#finding) | [C1010 v3 selected factor](../../claims/Yin_C_G1010_v3.md#family) | I checked the integral trace vector and eventual logarithmic house bound. |
| [Finding](#finding) | [C933 v2 divisor estimate](../../claims/Yin_C_G0933_v2.md#size) | I used only the uniform elementary estimate for the divisor count. |
| [Finding](#finding) | [C1005 v2 statement](../../claims/Yin_C_G1005_v2.md#statement) | I checked the family, degree and both total measure bounds in (1). |
| [Finding](#finding) | [C1005 v2 largest root](../../claims/Yin_C_G1005_v2.md#root) | I checked maximal modulus for the root in the selected factor. |
| [Finding](#finding) | [C1005 v2 factor bounds](../../claims/Yin_C_G1005_v2.md#measure) | I checked the fixed template, passage to the factor and strict reciprocity threshold. |
| [Finding](#finding) | [C879 v1 template](../../claims/Yin_C_G0879_v1.md#statement) | I checked the fixed rational template and positive measure hypothesis used in C1005 v2. |
| [Finding](#finding) | [C879 v1 rational factor](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked that the reviewed moment bounds give uniform lower bounds for the individual rational factor. |
| [Finding](#finding) | [C345 v306 limiting integral](../../claims/Yin_C_G0345_v306.md#limit) | I checked the strict integral comparison used in C1005 v2 independently of primality. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the use of cyclicity for the odd prime interpolation and the extension and fixed field used in (5). |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the coefficient ring in the comparison behind C1010 v1. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the attribution for distinct nodes and the local use of the product numerator. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derived formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign of the interior correction and the treatment of unit circle zeros. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#den09-u002) | I checked the relation length and the scope including zeros in the input to C1005 v2. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for the selected algebraic integer in C1005 v2. |
| [Finding](#finding) | [R3031](Yin_R_G3031_v1.md#finding) | I checked the review coverage of elimination and the binomial example. |
| [Finding](#finding) | [R3031 comparisons](Yin_R_G3031_v1.md#confirmation-of-the-source-comparisons) | I checked the confirmation of the symmetric polynomial comparison. |
| [Finding](#finding) | [R3031 attribution](Yin_R_G3031_v1.md#confirmation-of-the-mahler-measure-attribution) | I checked the final digest and the distinction between normalization and root sum. |
| [Finding](#finding) | [R3033](Yin_R_G3033_v1.md#finding) | I checked the review coverage of the denominator, orbit and family estimates. |
| [Finding](#finding) | [R3033 clarification](Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | I checked the final digest and the attribution clarification. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I checked the reviewed evidence for the selected factor in (1) of C1005 v2. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | I checked the scope of the divisor estimate in C933 v2. |
