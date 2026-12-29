---
author: Yin
---
# Squares in the difference of two Salem trace polynomials

<a id="finding"></a>
## Independent review of the construction and the signed counts

At 2026-12-29T09:13 UTC I found the full argument of [C967 v2](../../claims/Yin_C_G0967_v2.md#question) valid at SHA-256 `F7CDC4586620420A6AEEBC5C45674FB7EA5612C9E11351A913616231181B53F9`.
Sheng Yin is the human record author.
I worked in a separate agent context and took no part in developing or repairing the proof.
I read the fixed candidate and the necessary mathematical passages and reported my initial findings before consulting prior assessments, reviews or source notes.
I received no development discussion or author defense.

### The three residues and the fixed example

Modulo \(A\) and \(B\) the surviving terms are respectively \(-BH^2\) and \(AK^2\).
A common zero of \(H,D\) would force \(A\) or \(K\) to vanish there, contrary to the two coprimality hypotheses.
Squaring \(AK/H\) therefore gives \(AB\) modulo \(D\).
The constant term of \(Q^\sharp\) equals the leading coefficient of \(Q\), so cancellation of the monic terms gives precisely \(b=g+2m-\deg D\).
For a Salem number \(\tau\) the lifted quotient at levels four and five costs at most \(48\log\tau\) at interior zeros and poles.
All nonzero roots of the lifted difference are on the circle, and the zero at the origin is excluded from the cost.
Thus the uniform bound in v1 would force \(\limsup |c|<81/4<21\) along any such shrinking sequence.

I recomputed all five steps \(U_{j+1}(z^2)=U_j(z)U_j(-z)\) from the degree-ten polynomial by integer convolution.
Through degree five the last two products give \((1,-17,56,-121,181,-209)\) and \((1,-177,-616,-1113,-1547,-1745)\), with reciprocal remaining coefficients.
I obtained the same lists by lifting \(A,B\) and verified \(B(T^2-2)=-A(T)A(-T)\).
The six values for \(A\) are \(-1,3/32,-1,13/32,-9,14559\), placing its roots on the positive half-line where \(T\mapsto T^2-2\) is strictly increasing.
The displayed Bézout combination reduces to the constant one modulo five, excluding a monic integral common factor.
The degree-four difference has leading coefficient \(160\) and value \(-960\) at \(-2\).
For the proposed linear factors I obtained
\[
 400D=66360T^6+101801T^5-231497T^4-195909T^3+303067T^2+5018T-52321 .
\]
Exact rational substitution reproduces all seven entries, with alternating signs and \(c=1659/10\).
At \(1\) the values of \(A,B\) are \(-1,-769\), and at \(-39/20\) their numerators over \(3200000\) are \(-2847325739,23954261\).
This checks simplicity, location and coprimality independently of the general construction.

### Positive measures and the last gap

For \(g=1\) the constant difference has the required empty root set.
For \(g\ge2\), the negative residues of \(y=Q/P\) give \(y'>0\) off the poles.
The \(g\) solutions of \(y=-s^2\) exhaust the degree and the substitution has differential \(ds=-y'(x)\,dx/(2\sqrt{-y(x)})\).
The two partial fractions thus give exactly (1), with integrable endpoint powers and \(2\mu(E)=\sum_i(d_i-a_i)\) by expansion.

Positivity on the support gives invertible moment systems and the monic minimum.
Combining the integrals in (2) removes the diagonal denominator and orthogonality leaves the first nonzero term of the Cauchy integral at \(T^{-n-1}\), with coefficient the positive squared norm.
Multiplication by \(\chi\) gives the asserted leading error for both degrees \(2n\) and \(2n+1-b\).
At degree \(2n\) any competing pair satisfies (2) by the \(2n\) zero conditions on a polynomial of degree at most \(2n-1\).
The decay then forces the same moments, and interchanging the pair with the reciprocal weight proves the assertion for \(k\).
The sign-change argument on the convex hull works even with gaps since the measure is positive on the component interiors.

Division by \(h\) and interpolation of the remainder prove (4), including positivity of every weight.
The combined integrand in (2) has degree at most \(2n-1\) in \(x\), giving (5) also for shorter \(\chi\).
For the repeated node \(u\), the ratio in the test integral is uniformly below one on the first components and uniformly above one on the last.
Hence eventually a quadrature node exceeds two.
As \(v\downarrow d\), the norm bound passes to each limit away from \(d\) and then to the full punctured support by monotone convergence.
Without a zero at \(d\) the density would have exponent \(-3/2\) or \(-5/2\) there.
Dividing by \(T-d\) leaves the unique preceding minimizer for either weight.
Taking maxima with \(d\) joins the paths continuously even in degree zero.
At a largest zero of \(h\) at or above two, (5) gives strictly negative \(k\) because all nodes are below two.
At the first contact of \(k\) with two, \(h(2)>0\), giving (6) just before contact, including at a path junction.

### Separation and the coefficient

A nonzero \(p-rq\) cannot vanish on an open subinterval, since squaring would identify the rational square with \(Q/P\) despite its simple poles.
Successively independent evaluations thus exist in every open product of node neighborhoods for each endpoint constraint and for each system with one node omitted in degree \(n-1\).
The corresponding full-rank conditions are open and their finite intersection is dense.
An additional common factor would contradict uniqueness after replacement by another monic factor.
On an open set of double contacts at a given node, variation of that node would force zero derivatives of all lower coefficients by the invertible interpolation system.
This would fix a pair agreeing with \(r\) on an interval.
Consequently simple contacts can be imposed simultaneously, and the other factor \(k+rh\) is nonzero at every node.

The signs of \(P(d_i)\) and \(-Q(a_{i+1})\) are opposite, and the signs of \(Y(d),Y(2)\) are negative and positive respectively.
These disjoint gaps exhaust \(\deg Y=g-1\), also for \(g=2\).
The exchanged factors \(S,J\) have equal degrees and use disjoint interior endpoints.
They multiply the difference by \(SJ\) without changing the quotient.
Separate small neighborhoods protect the simple roots and mutual separation of the multipliers during rational approximation.
The degree of the difference stays fixed by monicity and the positive next coefficient.
Avoiding the finitely many endpoint hyperplanes for both multipliers also excludes every root of \(AB\) from the difference.

For square \(\chi\) the monic square root gives \(c\le 2\mu(E)<4+\gamma-\beta\).
For degree \(2n\) with all nodes in \((-2,2)\setminus E\) and \(\chi>0\) on \(E\), adjacent paired intervals miss \(E\).
Cancelling coincident endpoints leaves strictly alternating poles and zeros with negative residues in \(p^2/\chi\).
Their absolute sum is the total paired length \(\ell\).
Equation (1) gives \(c\le 2\mu(E)+2\ell\), and \(\ell+\sum_{i<g}(d_i-a_i)\le4\) gives the bound \(8+\gamma-\beta\).
Only the stated strict margin or arbitrarily small slack is used after perturbation.

### Arbitrary contact order

The pole-minus-zero convention integrates to \(\log F\) with the stated sign.
All moments below \(s=b-1\) vanish and the \(s\)-th is \(c\), even after common cancellations.
At \(\gamma\) the difference is positive, so interior roots of \(D\) imply \(c>0\).
The substitution for \(S_s\) gives \(2\int_0^\pi|\sin((s+1)\theta)|\,d\theta=4\), and its exterior sign gives the lower bound without a bound on \(s\).
For bounded orders the exterior integral tends to zero uniformly.
For growing orders the increasing ratios \(S_s/S_{s-j}\) make the corrected test nonpositive on the exterior interval.
The adjacent ratio divided by \(e^t\) equals \(1+e^{-2mt}/\sum_{k=0}^{m-1}e^{-2kt}\), between \(1\) and \(1+1/m\).
Thus for fixed \(l\) the \(l\) coefficients in the average tend individually to one before division by \(l\).
Sine orthogonality and Cauchy–Schwarz give the limiting norm loss at most \(\pi\sqrt{2/l}\).
Taking the sequence upper limit before \(l\to\infty\) and separating bounded and divergent subsequences proves (7).
Division by \(L\) is uniform for \(L\ge1\), and \(L=0\) gives \(c=o(1)\).
On any sequence with \(\gamma\to2\) and \(|c|\ge21\), integrality of the count gives \(L\ge6\) eventually.

The unique exterior conjugate of \(\tau\) forces degree preservation under every positive power by counting embeddings over the power field.
Reciprocal pairing gives the half-degree irreducible traces with distinct exterior roots.
In the dyadic product, cross terms pair with an even coefficient and signed squares gain one digit on inputs congruent modulo \(2^s\) for \(s\ge1\).
The first step fixes the coefficients modulo two.
The resulting divisibility by \(2^{t+1}\) survives constant-one division and \(1/T=z+O(z^3)\).
This gives (9) also for bounded \(t\), and the exterior counts cancel at every interior threshold.
Each interior trace represents one upper semicircle root.
Since the multiplier contribution is doubled and its undoubled absolute count is at most \(m\), the stated degree bound follows.

### Delay and unbounded discrepancy

For \(1\le b\le2n+1\) the leading error \(T^{n-b}\) times a positive constant gives exact order \(b\) after dividing by \(h\) and squaring against \(Q/P\).
For odd node degree, positivity puts the first node to the left of the support.
After the pairing, \(R\chi\) is nonnegative throughout the hull.
At an off-support root \(z\) of \(h\), the integrand \(h(x)/(z-x)\) is a polynomial in \(x\) after cancellation and (4) gives \(-\lambda_z h'(z)\).
Thus the integral term of \(Rk/h\) has at most a simple pole of residue \(-\lambda_z(R\chi)(z)\).
At a pole of \(R\) the term \(Rr\) has strictly negative residue, so coincident poles add without a double pole.
On the support (5) gives the same sign directly.
Every surviving pole has negative residue, giving alternating poles and zeros with the first point a pole and the last a zero.
The count is \(0\) or \(-1\), including the constant case.
The count for \(R^2Q/P\) takes values \(0,-1,-2\) on the indicated regions.
Right continuity handles the endpoints, so subtraction gives \(L\le2\) and (7) gives \(\limsup c\le8\) for interior multipliers as \(\gamma\to2\).
Preservation of higher contact under arbitrary perturbation is unnecessary.

For the converse construction one can take \(t\) near \(-2\) away from the finite excluded set, ensuring \(\eta>0\) and \(\eta\ne1\).
If \(m<b\), a constant shift of the scaled cosine polynomial at degree \(q>b\) changes the quotient only at order \(q\), and all four levels are regular for sufficiently small nonzero shift.
Once \(m\ge b\), truncating the Laurent correction leaves an error \(O(T^{m-b-1})\) before division by \(H\).
Its changed coefficients are rational and tend to their original values, so the new quotient retains \(b,c\).
For each fixed insertion the old roots persist away from \(t\), and the two scaled factors of the limiting difference have disjoint simple roots by coprimality.
The unchanged order gives exactly \(2q\) additional roots by degree, retaining simplicity and all required separations.
For odd \(q\) the three reciprocal levels are nonzero and strictly between \(-1\) and \(1\).
On \(0<\theta<\pi/2\), the \((q-1)/2\) intervals \(j\pi/q<\theta<(j+1)\pi/q\) with \(0\le j<(q-1)/2\) each give a positive preimage of every such level under \(C_q\).
Splitting \(V\) on the negative side and then choosing the insertion scale sufficiently small therefore decreases \(N(t)\) by at least \(q-1\).
The base solution and the new point can be held fixed as these odd degrees grow.

### Sources and limits

I checked the cited applications against the independent findings [R2620](Yin_R_G2620_v1.md#finding), [R1497](Yin_R_G1497_v1.md#finding) and [R1219](Yin_R_G1219_v1.md#finding).
I used v1's analytic estimate at its established scope and checked the dyadic congruence directly.
The angular comparison concerns a variance inequality for a powered list at two arc lengths and supplies no premise for (9).
I checked the [English edition of Gonchar and López Lagomasino, pp. 450–451](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=2537&what=fullteng#page=2) for the convex hull exclusion, weighted denominator and quadrature method.
Nodes in \(I\) lie inside the convex hull, beyond the stated scope of that method there.
I checked (2.2) and the next display on p. 3 of both [Yattselev's institutional manuscript](https://scholarworks.indianapolis.iu.edu/bitstreams/3ced2c3b-b80c-4e90-8731-3c4a14b6ab62/download#page=3) and [arXiv v1](https://arxiv.org/pdf/2202.00800#page=3).
The corresponding data are \(f=1-r,\ q_n=h,\ p_n=h-k,\ v_n=\chi\).
Orthogonality annihilates the divided difference of \(h\) against \(h\,d\mu/\chi\), converting (2) to that squared-denominator error formula.
These comparisons identify the method, with all needed finite identities proved locally.
I did not re-audit external proofs, the underlying metric estimates of v1, its unrelated arithmetic at 863 or the development history.
The result gives neither a general construction with \(c\ge21\) on shrinking inputs nor a resolution of the unrestricted problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace conditions](../../claims/Yin_C_G0967_v2.md#question) | Rational hypotheses, three residues, circle lift, order and shrinking Salem implication. |
| [Finding](#finding) | [Degree-ten example](../../claims/Yin_C_G0967_v2.md#example) | Both powers, exact arithmetic, all signs, root locations and gcd tests. |
| [Finding](#finding) | [General construction](../../claims/Yin_C_G0967_v2.md#general) | Every input pair including degree one, simple interior roots and positive first coefficient. |
| [Finding](#finding) | [Measures](../../claims/Yin_C_G0967_v2.md#measure) | Partial fractions, variable changes, endpoint integrability and total mass in (1). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0967_v2.md#interpolation) | Positive weights, multiplicities, uniqueness, both orthogonal polynomials and (2)–(3). |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0967_v2.md#crossing) | Quadrature, (4)–(6), both limits at the endpoint and the first contact. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0967_v2.md#splitting) | Open dense choices, simple contacts, endpoint signs and degree exhaustion. |
| [Finding](#finding) | [Restoring labels](../../claims/Yin_C_G0967_v2.md#labels) | Real factor exchange, cancellation and rational perturbation with strict root conditions. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G0967_v2.md#coefficient) | Square and general positive weights, repeated nodes, interval lengths and perturbation limits. |
| [Finding](#finding) | [Signed counts](../../claims/Yin_C_G0967_v2.md#counts) | All real interior multipliers, unrestricted difference roots, both signs, (7)–(8) and every order. |
| [Finding](#finding) | [Dyadic application](../../claims/Yin_C_G0967_v2.md#dyadic) | Varying discrepancy, all admissible Salem sequences, (9), circle counts and degree cost. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0967_v2.md#delay) | Every indicated order, odd degree, coincident poles, exact ratio and interior multiplier hypothesis. |
| [Finding](#finding) | [Unbounded counts](../../claims/Yin_C_G0967_v2.md#unbounded) | Any indicated rational starting solution, both degree cases, preservation of order and coefficient and arbitrarily large discrepancy. |
| [Finding](#finding) | [Earlier square tests](../../claims/Yin_C_G0967_v1.md#test) | Trace pair and residue requirements only. |
| [Finding](#finding) | [Analytic bound](../../claims/Yin_C_G0967_v1.md#bound) | Uniform implication (1), distinct points, parity and omission of zero. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0967_v1.md#mean) | Order of limits in the established coefficient estimate. |
| [Finding](#finding) | [Lifted powers](../../claims/Yin_C_G0967_v1.md#powers) | Cost of the two levels and use of auxiliary circle factors. |
| [Finding](#finding) | [Original polynomial](../../claims/Yin_C_G0967_v1.md#obstruction) | Degree-ten input, power recursion and fourth trace only. |
| [Finding](#finding) | [Dyadic congruence](../../claims/Yin_C_G0858_v4.md#construction) | Coefficient digit gain, reversal convention and distinct powered orbits. |
| [Finding](#finding) | [Angular comparison](../../claims/Yin_C_G0917_v8.md#angles) | Separate arc variance and the two lengths, for comparison only. |
| [Finding](#finding) | [Gonchar and López Lagomasino](../literature/GL78/readme.md#edition) | English edition, §2, pp. 450–451, interpolation setting and method attribution. |
| [Finding](#finding) | [Yattselev](../literature/Yat22/readme.md#edition) | Institutional manuscript and arXiv v1, §2.1, p. 3, orthogonality and remainder formulas only. |
| [Finding](#finding) | [Problem scope](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain and total measure normalization only. |
