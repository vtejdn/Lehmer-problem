---
author: Yin
---

# Independent review of unit factors in the shifts of C345 v946

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T14:40 UTC I found the full [statement](../../claims/Yin_C_G0345_v946.md#statement) and argument supported, including (1)–(14), the example on reduction and the final quantifiers.
The relative degree restrictions are necessary for the specified sequences with fixed \(H\).
Existence for the surviving inputs and the unrestricted Lehmer problem remain open.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the scope, Task context, fixed path and digest and verified the working file before inspection.
This review covers the 29,911 bytes before any assessment append, with SHA-256 `DD544035A158B8EBBB6B701100BDAE765771164FD4CB6D7388D63D2435BDCDC5`.
I read the applicable rules and Task materials, checked the candidate and the necessary v938 and v945 arguments and formed my first findings before consulting prior verdicts.
I then compared the selections, review bindings, source units and original passages below.
The first 25,976 bytes of v938 and 18,528 bytes of v945 match the respective digests in R1881 and R1888, with the assessment histories following those bodies.
I found no local mathematics erratum file.
This is a mathematical review without a Claim or Task decision.

### Root locations, reduction and the constant term

The hypotheses on \(H\) match the basic case of v945, including the strict upper radius \(3/2\), simplicity of the two exterior roots and possible multiplicities inside.
I checked the reflected gcd argument also at \(H(0)=0\), since \(H^\dagger(0)=2^N\) precludes zero.
Each nonzero common root occurs in a reflected pair with multiplicity the minimum of the two multiplicities in \(H\), hence one.
One pair has absolute sum strictly between \(2r\) and \(17/6\).
Two pairs give a quadratic coefficient strictly between \(-145/36\) and \(-4\).
Both contradict integrality of the monic gcd.

The \(N+m-2\) interior factors of \((1+s)^mH\) give at least that many distinct real-part crossings on the upper semicircle at levels \(\pi/2+j\pi\) of the argument.
After removal of the factors \(s+1\), comparison at \(-2,-1\) gives \(H(-2)>1\) and \(H(-2)+H(-1)>0\).
The signs of \(P_m\) at \(0,a,b\) and near positive infinity are \((-1)^m,(-1)^{m+1},-1,+1\).
The two remaining roots exhaust the degree and all roots are simple.
At each sign the radial estimate of v945 gives \(\lvert t_{m,\sigma}-\eta_\sigma\rvert\le 2/(N+m-2)\).
At \(t=\eta_\sigma\) the surviving value \((1+q)^mH(q)\) is nonzero.
At \(t=t_{m,\sigma}\) the next polynomial has value \((s-q)(1+s)^mH(s)\), giving the sign of \(t_{m,\sigma}-t_{m+1,\sigma}\) equal to that of \(t_{m,\sigma}-\eta_\sigma\).
This verifies strict motion for both signs, including \(m=0\).
On the negative branch both factors of \(X(\alpha_-)\) are negative, so both limits are positive.
A compact positive interval \(I\) thus suffices for every shift.
The coefficient bounds on that interval give finitely many monic integral factors of each bounded degree.
Each of their roots can meet a given moving branch at most once.
Consequently \(k\to\infty\) whenever \(m\to\infty\) and a branch is retained, even if the sign varies.

The recurrence gives \(\overline D_0=0\) and \(\overline D_j=(X+1)^j\) for \(j>0\).
Thus the constant of \(J=(1+s)^mH\) must be removed from \(\overline J(X+1)\), giving the extra \(\overline H(0)\) in (1) also at \(m=0\).
For even \(H(0)\), including zero, the exact power removed is \(X^{m+e}\).
The reduction of \(U\) is coprime to \(X\) and retains its degree, proving (2) and the finiteness assertion.

In the reconstruction, \(s^{2d}U_0(X(s))\) starts in degree \(d\).
Replacing the negative Laurent powers of \(B U_0(X(s))\) by their reflected terms changes no constant and preserves the trace.
The coefficients at exponent \(-j\) contain \(2^j\) as a factor, so the replacements are integral.
In particular \(H(0)=p_d\) holds over the integers before reduction, avoiding division by two in the residue field.
Modulo two every term using \(2/s\) disappears, leaving constant \(\overline b_0\overline U_0(1)=\overline U_0(1)\).
This checks (7) separately from the positive indices of v941.
When this value vanishes, (1) gives \(\overline H(X+1)=\overline R(X)\overline U_0(X)\).
The geometric sum gives \(\overline R=h^2+h/X\), with respective orders \(2^{\ell+1}\) and \(2^\ell-1\) at zero for \(\ell=v_2(d)\).
Since \(\overline U_0(0)=1\), the smaller order is \(e\), giving exactly \(3d-2^\ell+1\) as the upper bound without root assumptions.

### A single quotient and its consequences

Multiplication by \(s^{N+m}\) in the full identity \(P_m=UT\) gives (8) with the second summand \((s+2)^mH^\dagger\).
This summand is a unit modulo \(H\) over \(\mathbb Q\) by the reflected gcd and \(H(-2)\ne0\).
Both factors of the product there are units.
The monic remainder embedding into this rational quotient proves injectivity of multiplication by \(L_U\) over either coefficient ring, even for nonsquarefree \(H\).

For odd \(H(0)\), the two evaluations \(H(-2)\) and \(L_U(-2)=(-2)^kU(0)\) are coprime.
Their integer linear combination equal to one makes \(s+2\) invertible modulo \((H,L_U)\).
Equation (8) then puts \(H^\dagger\) in that ideal, giving \(C\) in the integral quotient.
Cancelling \(L_U\) there proves the second equality of (3) and uniqueness.
The same reasoning works at \(m=0\) and for \(U=1\).
After inverting two, \(L_U(-2)\) alone is a unit for either parity.
Only divisibility away from two follows in that generality.

Every monic rational \(G\mid H\) and its cofactor are integral.
The quotient map modulo \(G\) carries the same \(C\) to each identity, including for repeated factors.
The symmetric product of \(K(\alpha,X)\) over the roots of \(G\) gives \(F_G\) because \((s-\alpha)(q-\alpha)=K(\alpha,X(s))\).
Exchanging the two finite products gives the first equality of (4) with no sign or degree adjustment, even for a root \(\alpha=0\) contributing the constant two.
Taking products of the reduced identity \(H^\dagger=L_U C\bmod G\) over all roots of the monic \(G\) gives the second equality.
For \(G=1\) the products are one.
The gcd exclusion makes \(D_G\) nonzero and the product for \(C\) is independent of its representative in the applicable ring.
For odd \(H(0)\), reduction of \(H^\dagger\) gives \(s^N\) and \(G(0)\) is odd, so \(D_G\) is odd.

Both \(w,w'\) satisfy the monic shifted equation with constant \((-1)^kU(0)\), hence are units.
Neither evaluation of \(H\) can vanish at the two preimages of a root \(u\) of \(U\), by their shift equation and the reflected gcd.
Their equal finite valuations therefore each give half the valuation of \(F_H(u)\).
The sum over \(u\) of the latter valuations is the rational resultant valuation with \(v(p)=1\).
All terms are nonnegative, and (4) bounds the sum at the indicated primes.
For even \(H(0)\) the compact interval and (2) bound the absolute nonzero resultant by the stated power for every \(G\), also controlling its valuation at two.

### The empirical law and its precise extension

The convergence assertion of v938 assumes two outliers approaching the endpoints.
In v946 their limits can stay outside the interval.
I checked (9) independently for the stated squarefree monic integral \(V\) with \(\lvert V(0)\rvert=1\), allowing either sign and any bounded number of exceptions in the common compact \(I\subset(0,\infty)\).
Every weak subsequential limit \(\nu\) is supported on \([a,b]\), since the mean distance is \(O(1/n)\).
Continuity of \(\log x\) on \(I\) and the product of the positive roots give zero logarithmic mean.

The ordered off-diagonal distances multiply to the absolute nonzero integer discriminant.
At fixed \(M\), the diagonal contributes \(-M/n\) to the truncated integral, and truncation never decreases an off-diagonal logarithm.
Uniform continuity on the compact square gives the finite nets needed to pass the product integral to the limit.
Taking the upper limit first and then monotone convergence for a common upper bound minus the kernel gives
\[
 0\le\limsup n^{-2}\log|\operatorname{disc}V|\le E(\nu)<\infty
\]
on the subsequence, with finiteness above from compactness.

For reciprocal \(u,u^{-1}\) of sum \(4+2\cos\phi\), multiplication gives
\[
 K(z,u)K(z,u^{-1})=(z+2)^2(1-2y(z)\cos\phi+y(z)^2).
\]
The squared-modulus difference following (10) gives \(\lvert y(z)\rvert\le1\) on the closed disk.
Each circle logarithm has mean zero by the centered formula for \(1-y(z)Z\), including boundary zeros and the constant case.
The reverse angle has the same mean.
The two logarithms of \(K\) are separately bounded above and their sum is integrable.
Thus the equal branch weights give exactly \(\log|z+2|\), also at \(z=0,-1\).
On the boundary \(K(z,u)=z(x-u)\) and \(\lvert z+2\rvert^2=2x\).
Subtracting \(\log r\) gives \(\tfrac12\log x\) on the whole interval including both endpoints.

Reciprocity gives zero logarithmic mean for \(\eta\), so \(E(\eta)=E(\nu,\eta)=0\).
The positive part is bounded and all three energies are finite, giving absolute integrability against \((\nu+\eta)^{\otimes2}\).
The mass-zero calculation of v938 now applies to \(\mu=\nu-\eta\).
In the angular factorization the constant \(\log r\) drops out and the two logarithms are separately integrable by their upper bounds.
Damping puts each between its undamped value minus \((\log 2)/2\) and \(\log 2\) for \(1/2<\rho<1\).
This gives domination for the signed product, and the absolutely convergent series at fixed \(\rho\) gives the factor \(-2\rho^j/j\) multiplying each squared cosine moment.
A single nonzero moment would force \(E(\mu)<0\), contrary to \(E(\mu)=E(\nu)\ge0\).
The recurrence spans all polynomials with the constant included, and uniform approximation and uniqueness give \(\nu=\eta\).
Sequential compactness now gives the entire weak limit and the discriminant estimate since every subsequence admits a further one with the displayed upper bound zero.

### Relative degrees and the exceptional terms

All roots of \(K(s,u)\) for \(u\in[a,b]\) have modulus \(r\), including the repeated endpoint roots.
Thus \(\log|F_G|\) is continuous there.
The disk potential applies directly at each interior root of \(G\).
For an exterior \(\alpha\), reflection in \(K(\alpha,u)=(\alpha^2/2)K(2/\alpha,u)\) gives mean \(\log|\alpha(1+\alpha)|\).
Its excess over \(\log|\alpha+2|\) is \(\lambda_\sigma>0\) by the same squared-modulus difference.
Summation proves (11).
After deleting \(s+1\) factors, the difference \(3+2\Re z>0\) at each remaining root gives \(\lvert G(-2)\rvert>1\) for a nonconstant remainder by the nonzero integer value at \(-1\).
The excluded powers give \(F_G=X^j\), zero mean and absolute resultant one.

For \(k\to\infty\), (2) forces odd \(H(0)\), and \(U\) meets (9) by simplicity and the two-root bound.
The bounded extension by endpoint values loses at most two bounded terms when restricted back to the interior sum.
This proves (12) without applying weak convergence to a singular logarithm at an exterior limit or using the compact uniform conclusion of v938 there.

At a retained branch \(s_m\to\alpha\), the quotient \(H(q_m)/J_\alpha(s_m)\) tends to the nonzero number \(H(2/\alpha)/H'(\alpha)\).
The shift identity yields exponential decay of \(\lvert s_m-\alpha\rvert\) since \(\lvert y(s_m)\rvert>e^{\lambda_\sigma/2}\) eventually.
Hence the error in replacing \(m\log|y(s_m)|\) by \(m\lambda_\sigma\) tends to zero.
The other factor \(q_m-\alpha\) tends to \(2/\alpha-\alpha\ne0\), verifying the full constant in (13).
Only \(\alpha\) itself can contribute this singular term, once, because the other preimage is excluded from \(H\).
All remaining terms stay bounded for fixed \(H\).

The interior sum and these exterior terms give \(kA_G-m\Lambda(S\cap S_G)+o(k)+O_H(1)\) for the logarithm of the absolute resultant.
By (4) this lies between zero and \(\log D_G\), and finiteness of the set of monic divisors makes (14) simultaneous.
For \(G=H\) and empty \(S\), division by \(k\) contradicts \(A_H>0\).
Unbounded degrees would force an increasing-degree subsequence with \(m\ge k-N\to\infty\), proving the uniform bound for empty \(S\).
Otherwise \(k\le N+m\) makes the error \(o(k)/m\) vanish.
Taking \(G=H\) first gives a limit strictly between zero and one since \(\lvert H(-2)\rvert>1\).
For each positive \(A_G\), the same division gives \(\Lambda(S\cap S_G)/A_G\) as the limit of that very sequence.
Thus each irreducible of \(H_*\) meets \(S\) and occurs once, and distinct irreducibles use disjoint signs.
In the split case equating the two fractions cancels \(\lambda_+\lambda_-\) and gives \(\lambda_+\log|G_-(-2)|=\lambda_-\log|G_+(-2)|\) as in (6).
Separation of the two branches infinitely often inside unit factors would give infinitely many single-sign unit factors by monic integral factorization, contradicting the singleton conclusion for split \(H_*\).

### Reduction example, source scope and remaining questions

For \(D=2^j\) the double-angle recurrence gives \(D\) distinct cosine roots in \((-2,2)\).
Their disjoint positive reciprocal pairs give \(2D\) simple roots of \(W_j\) in \((a,b)\), with constant term one and integral monic polynomial.
Thus (9) applies, yet modulo two the entire polynomial is \((X+1)^{2D}\).
At any chosen place above two, every difference of distinct roots has positive valuation.
The sum of these valuations over ordered pairs is \(v_2(\operatorname{disc}W_j)=o(D^2)\), so division by \(2D(2D-1)\) precludes a common positive lower bound.
This tests only an inference from (9), without exhibiting a divisor of a shift.

I found the source coverage adequate at the uses below.
I checked the cited passages in the retained editions and accept the standard algebra, integration, approximation and measure results at statement and application depth.
I did not independently audit their original proofs.
Ked26 (4.3) at indices \(m+j,j\) and (5.2) at \(n=N+m\) give the stated transform.
The strict index inequality in (4.8) holds for \(m>0\), with \(2^j\) surviving modulo two only for \(j=0\).
The proof of Lemma 10.1 and the even shifts in Ked24 are precedents.
The local recurrence proves the congruence for all shifts.
Neither the open-disk conclusion of Ked26 nor its disputed phase or specialization steps enter.
The monic sequence in Ked26-U002 has signed values at \(-1\) starting at \(1,0\) and thereafter positive by its recurrence.
This verifies the qualification on Lemma 3.11(a).
The argument uses the full integral factorization and makes no inference from the rank comparison alone.

For a fixed \(H\), the exact negation of arbitrarily late retention is eventual omission of both exterior roots by every unit factor.
Even \(H(0)\) suffices, as does exclusion of all three nonempty choices of \(S\) for odd \(H(0)\), by finiteness of the choices.
There is no converse to the necessary tests asserted here.
For a fixed nonempty \(S\) along \(m\to\infty\), the reciprocal resultant has leading coefficient \(U(0)=\pm1\).
Interior roots give zero cost, and the trace identity gives the reciprocal pair \(y(s_m),y(s_m)^{-1}\) at each retained exterior root.
The total logarithmic measure therefore tends to \(\Lambda(S)>0\), counting multiplicities.

Negating the varying construction requires some \(\varepsilon_0>0,D_0\) for which every even \(d\ge20\) above \(D_0\) and every admissible integer pair at that degree satisfy \(\max(\eta_+,\eta_-)\ge\varepsilon_0\), allowing empty sets of pairs.
A bound depending on \(H\) leaves this question open.
Even that uniform exclusion would only rule out the proposed construction.
It would establish neither a uniform gap nor arbitrarily small positive total logarithmic measures for unrestricted integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v946 statement](../../claims/Yin_C_G0345_v946.md#statement) | All hypotheses and conclusions (1)–(6), including degree zero, fixed signs, products with multiplicities and the final factor alternatives. |
| [Finding](#finding) | [v946 inputs](../../claims/Yin_C_G0345_v946.md#provenance) | Provenance, full arithmetic data, previous results and limits of the source comparisons. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v946.md#proof) | Every shift, doubled constant, exact power of \(X\), compactness and finiteness at bounded degree. |
| [Finding](#finding) | [Original quotient](../../claims/Yin_C_G0345_v946.md#reconstruction) | Constant coefficient before and after reduction, (7), the order at zero and the specialized bound without root assumptions. |
| [Finding](#finding) | [Integral quotient](../../claims/Yin_C_G0345_v946.md#divisibility) | Equation (8), injectivity, the common element in (3), uniqueness and localization at two. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0345_v946.md#norms) | Both products in (4), multiplicities, parity, units and pointwise and summed finite valuations. |
| [Finding](#finding) | [Empirical law](../../claims/Yin_C_G0345_v946.md#law) | All hypotheses of (9), both potentials (10), truncation, signed energy, domination, uniqueness and the discriminant limit. |
| [Finding](#finding) | [Relative degrees](../../claims/Yin_C_G0345_v946.md#density) | Equations (11)–(14), exceptional constants, simultaneous limits, empty and nonempty sign sets and all splitting consequences. |
| [Finding](#finding) | [Reduction example](../../claims/Yin_C_G0345_v946.md#residues) | Squarefreeness, unit product, application of (9), reduction and normalized ordered valuations. |
| [Finding](#finding) | [Existence](../../claims/Yin_C_G0345_v946.md#scope) | Both precise negations, total measure limit and remaining open alternatives. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Scope of the conditional construction and its restrictions. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Trace, reciprocal polynomial, resultant order and total logarithmic convention. |
| [Finding](#finding) | [v938 integer hypotheses](../../claims/Yin_C_G0345_v938.md#inputs) | Even degree parameter, signs, division, equality at zero, two exterior roots and simultaneous shrinking. |
| [Finding](#finding) | [v938 limit statement](../../claims/Yin_C_G0345_v938.md#limits) | Equal reciprocal branch weights and the shrinking hypothesis on the earlier convergence statements. |
| [Finding](#finding) | [v938 power sums](../../claims/Yin_C_G0345_v938.md#proof) | Initial values, recurrence, integrality, monicity and factorwise argument count. |
| [Finding](#finding) | [v938 radial comparison](../../claims/Yin_C_G0345_v938.md#radial) | Both orders of the parameters in the estimate reused for the shifted input. |
| [Finding](#finding) | [v938 reciprocal product](../../claims/Yin_C_G0345_v938.md#measure) | Leading term, reciprocal quadratics, interior and exterior contributions and multiplicities. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Formulas (7)–(8), integral Laurent correction, constant term and leading degree. |
| [Finding](#finding) | [v938 potential and energy](../../claims/Yin_C_G0345_v938.md#law) | Product identity, support potential, truncation and signed comparison on the interval, excluding any transfer of convergence with fixed outliers. |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Joint quantification over the integer pair, degree and both parameters. |
| [Finding](#finding) | [v938 selection](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selected proof and R1881 for the foregoing uses. |
| [Finding](#finding) | [v945 statement](../../claims/Yin_C_G0345_v945.md#statement) | Basic input and part 1, with the additional hypotheses of part 3 kept separate. |
| [Finding](#finding) | [v945 algebraic identities](../../claims/Yin_C_G0345_v945.md#source) | Shift indices and the reciprocal trace for the ratio of the two factors. |
| [Finding](#finding) | [v945 count](../../claims/Yin_C_G0345_v945.md#phase) | Half-turn argument and the levels giving the interior count. |
| [Finding](#finding) | [v945 values at zero](../../claims/Yin_C_G0345_v945.md#origin) | Comparison at minus two and minus one and signs for all shifts. |
| [Finding](#finding) | [v945 reflected gcd](../../claims/Yin_C_G0345_v945.md#reflection) | Zero, multiplicities and the two incompatible integral coefficients. |
| [Finding](#finding) | [v945 exterior motion](../../claims/Yin_C_G0345_v945.md#outside) | Exhaustion of the degree, positivity, radial bounds and strict motion on both branches. |
| [Finding](#finding) | [v945 prescribed factor](../../claims/Yin_C_G0345_v945.md#division) | Nonzero remainder under the extra construction hypotheses, for comparison only. |
| [Finding](#finding) | [v945 measure application](../../claims/Yin_C_G0345_v945.md#limits) | Two-branch version compared with the fixed retained subset in v946. |
| [Finding](#finding) | [v945 selection](../../claims/Yin_C_G0345_v945.md#decision-strict-exterior-motion) | Selected argument and R1888 for the preceding inputs. |
| [Finding](#finding) | [v941 scope](../../claims/Yin_C_G0345_v941.md#dyadic-statement) | Positive-index calculation without assumptions on the roots. |
| [Finding](#finding) | [v941 reduction](../../claims/Yin_C_G0345_v941.md#dyadic) | Reflected coefficients and positive indices as comparison for (7). |
| [Finding](#finding) | [v941 selection](../../claims/Yin_C_G0345_v941.md#decision-fourteen-periods) | Location of prior coverage of that comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the reciprocal seed, for context only. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank limitation only, with no transfer of the seed hypotheses. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the comparison and its review only. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent v938 coverage of the transform, reconstruction, reciprocal product, potential, signed energy and original shrinking regime. |
| [Finding](#finding) | [R1888](Yin_R_G1888_v1.md#finding) | Independent v945 coverage of the root count, signs, reflected pairs, motion, source conversion and prescribed division. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Independent v941 check of the positive-index reduction only for comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of the rank comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and full completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common contract only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure, leading coefficient and multiplicities, without a completion review. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 direction on actual arithmetic inputs and both alternatives, as context. |
| [Finding](#finding) | [S19 construction](../../strategies/Yin_S_G0019.md#prescribed-factor) | Integer supply question and separation of the two exterior roots from the prescribed factor. |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Journal pagination and cover offset. |
| [Finding](#finding) | [Ked26 transform](../literature/Ked26/Yin_U001.md#ked26-u001) | Summands at equal indices and the open-disk restriction. |
| [Finding](#finding) | [Ked26 phase](../literature/Ked26/Yin_U001.md#phase) | Limits of the printed phase argument. |
| [Finding](#finding) | [Ked26 specialization](../literature/Ked26/Yin_U001.md#specialization) | Scope of the discrepancy after (5.7). |
| [Finding](#finding) | [Ked26 sign](../literature/Ked26/Yin_U001.md#zero) | Exponent in the evaluation at zero for higher indices. |
| [Finding](#finding) | [Ked26 recurrence](../literature/Ked26/Yin_U002.md#ked26-u002) | Distinction between the two recurrence hypotheses. |
| [Finding](#finding) | [Ked26 unit example](../literature/Ked26/Yin_U002.md#example) | Signed values and isolated occurrence of the unit in the counterexample. |
| [Finding](#finding) | [Ked24 edition](../literature/Ked24/readme.md#editions) | Journal page mapping for the comparison and example. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books pagination for the algebra statements. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Borel probability limits on a compact metric space. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Nonzero center value and integrable boundary zeros. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar probability and integrable circle logarithms only. |
| [Finding](#finding) | [Ked26 recurrence](../../literature/pdf/Ked26.pdf#page=5) | Printed p. 4, (3.1) and the quadratic in (3.3). |
| [Finding](#finding) | [Ked26 unit occurrence](../../literature/pdf/Ked26.pdf#page=7) | Printed p. 6, Lemmas 3.10 and 3.11(a), with the latter excluded from reliance. |
| [Finding](#finding) | [Ked26 algebra and parity](../../literature/pdf/Ked26.pdf#page=9) | Printed p. 8, (4.3) and (4.8), including the strict index condition and constant summand. |
| [Finding](#finding) | [Ked26 shifted sum](../../literature/pdf/Ked26.pdf#page=10) | Printed p. 9, Lemma 5.1 and (5.2) with the degree offset. |
| [Finding](#finding) | [Ked26 even case](../../literature/pdf/Ked26.pdf#page=20) | Printed p. 19, proof of Lemma 10.1, congruence for a compliant representation only. |
| [Finding](#finding) | [Ked24 arithmetic normalization](../../literature/pdf/Ked24.pdf#page=5) | Journal p. 46, definition of the Chebyshev family and (2.3)–(2.4). |
| [Finding](#finding) | [Ked24 Chebyshev recurrence](../../literature/pdf/Ked24.pdf#page=6) | Journal p. 47, (3.1)–(3.5) and the reduction of the indicated family. |
| [Finding](#finding) | [Ked24 even shifts](../../literature/pdf/Ked24.pdf#page=7) | Journal p. 48, (3.15) and the summands in Lemma 4.1. |
| [Finding](#finding) | [Ked24 representation](../../literature/pdf/Ked24.pdf#page=10) | Journal p. 51, the coefficients in the special sum preceding (6.2). |
| [Finding](#finding) | [Ked24 parity comparison](../../literature/pdf/Ked24.pdf#page=11) | Journal p. 52, (7.2) for the specialized even case. |
| [Finding](#finding) | [Mil22 monic factors](../../literature/pdf/Mil22.pdf#page=18) | Printed p. 8, Proposition 1.14 for the rational gcd, divisors and cofactors. |
| [Finding](#finding) | [Mil22 root products](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, Propositions 4.35(b) and 4.36 with monic first polynomial and the ordered discriminant product. |
| [Finding](#finding) | [Mil22 symmetry](../../literature/pdf/Mil22.pdf#page=110) | Printed p. 100, Theorem 5.36 over the coefficient rings for integrality and reduction. |
| [Finding](#finding) | [Wal18 subsequences](../../literature/pdf/Wal18.pdf#page=65) | Printed pp. 64–65, Proposition 7.2.4 on the common compact interval. |
| [Finding](#finding) | [Wal18 uniqueness](../../literature/pdf/Wal18.pdf#page=64) | Printed p. 63, Theorem 7.2.1 for probabilities agreeing on continuous tests. |
| [Finding](#finding) | [Keh25 monotone convergence](../../literature/pdf/Keh25.pdf#page=36) | Theorem 3.45 for increasing nonnegative differences from the kernel upper bound. |
| [Finding](#finding) | [Keh25 dominated convergence](../../literature/pdf/Keh25.pdf#page=38) | Theorem 3.51 for the angular logarithms under the dominating positive product measure. |
| [Finding](#finding) | [Hay59 circle zeros](../../literature/pdf/Hay59--tifr17.pdf#page=8) | TIFR electronic edition, printed p. 4, centered (1.2) at radius one. |
| [Finding](#finding) | [Den09 circle probability](../../literature/pdf/Den09.pdf#page=1) | Preprint v1, section 1, normalized measure and integrability only. |
| [Finding](#finding) | [Tre19 uniform approximation](../../literature/pdf/Tre19--first6.pdf#page=50) | Extended edition, printed p. 43, Theorem 6.1 after affine rescaling. |
