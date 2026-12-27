---
author: Yin
---

# Independent review of the closed-disc formulas and the estimate in ND26

## Finding

I found no mathematical gap in the full argument of [Yin_C_G0940_v1](../../claims/Yin_C_G0940_v1.md#statement).
It proves the closed-disc count with multiplicities and the logarithmic identity (1).
Under the stated local hypotheses it also proves (3) for every real \(\Lambda>C\).
The specialization gives (3.11) on printed p. 16 of ND26 for a fixed sufficiently large \(\Lambda\) depending only on \(F\).
This finding concerns the intermediate Claim alone.

I conducted this review for Sheng Yin at `2026-12-27T16:56` UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
The working candidate had SHA-256 `34D0210568990B18452F51D66729E74EFC1789ABDF5AB3934F02B8993E9D665F`.
I read the candidate with assessment histories withheld and checked the local mathematical passage in ND26 U002 and the method described in Che09b U001.
I formed my initial proof findings before examining the detailed source objections and comparing the original pages.
I used no prior project verdict, proposer discussion or defense.
The bindings below distinguish the candidate's proof from the source comparisons.

### The algebra and the factorization

Since \(\gamma_0\ne0\), only finitely many weighted coefficients can reach or exceed its modulus.
This gives a last maximizer \(m\) and a strict bound \(\theta<1\) for the normalized tail, including when several indices maximize.
Completeness of \(\mathbb C_\ell\) gives coefficientwise limits for Cauchy sequences in \(A\).
The uniform Cauchy bound passes to these limits, so the convergence is uniform in the index and the limiting coefficients still tend to zero.
In each convolution term of degree \(n\), an index at least \(n/2\) supplies a vanishing tail bound against a bounded sequence.
The ultrametric inequality gives the same bound for the sum.
For \(|x|\le1\), the binomial coefficients and powers of \(x\) have modulus at most one, so translation by \(x\) has operator norm at most one on polynomials.
Density extends it to an algebra map with inverse translation by \(-x\).
The first nonzero coefficients of translated series multiply, giving additive orders even at boundary points.
Scaling an increment by \(\tau\ne0\) preserves the first nonzero degree.
For \(m=0\), the strict tail bound gives \(|h(x)|=1\) everywhere on the closed unit disc and both sides of (1) vanish.

For \(m>0\), each subtraction in division by \(P\) has norm at most the current dividend norm, and successive quotient terms have strictly decreasing degrees.
The resulting linear maps \(Q,B\) have norm at most one and extend by density, with all remainder coefficients of degree at least \(m\) still zero.
As \(Q(X^m)=1\), the map \(q\mapsto 1-Q(Tq)\) preserves the unit ball and contracts differences by at most \(\theta\).
The iterates starting at one have successive differences bounded by \(\theta^{n+1}\) and hence converge in that ball.
The limit satisfies \(\|1-q\|<1\), so the geometric series for \(q^{-1}\) converges and \(|q(x)|=1\) throughout the disc.
In the division of \(X^m-Tq\) the quotient is exactly \(q\).
Moving \(Tq\) to the other side gives \(hq=X^m-B(X^m-Tq)\), with a remainder of norm at most one.
This also covers \(T=0\).

### Splitting and multiplicities

Density gives arbitrarily close approximations to each coefficient by elements of \(\overline{\mathbb Q_\ell}\).
An error less than one keeps each approximant integral, and the leading coefficient can be kept equal to one.
For fixed degree \(d>0\), leading-term dominance confines every approximating root to the unit disc.
The distance to the nearest root \(y_{n+1}\) of \(P_{n+1}\) is at most each of the \(d\) distances from \(y_n\) to its roots, so \(|y_{n+1}-y_n|^d\le |P_{n+1}(y_n)|\).
Since \(P_n(y_n)=0\), the right side is at most \(\|P_{n+1}-P_n\|\), which tends to zero.
The ultrametric inequality bounds every later displacement by the supremum of the intervening steps, so the selected roots converge.
Uniform approximation on the disc and continuity give a root of the limit polynomial.
Division by its monic linear factor has zero remainder and leaves a monic integral quotient by the same division estimate.
Induction therefore splits the polynomial even in the presence of repeated roots.

The unit \(q\) has order zero everywhere, so the \(m\) linear factors account for exactly the orders of \(g\) after rescaling.
The nonzero constant term excludes \(w_i=0\).
The constant term of (4) gives \(\prod_i (|w_i|/r)=|g(0)|/\|g\|_r\), with the negative logarithm giving the sign in (1).
Every boundary root contributes a factor of modulus one at zero and retains its full multiplicity in the count.

### The finite-place estimate

For \(b>\Lambda E\), integrality gives convergence at \(e^{-b}<1\).
The index in (2) gives \(\mu_b\le CE+(t-2)b\), and every index at least \(t-1\) has weight at least \((t-1)b\).
The separation is strict since \(b>CE\).
The closed-disc formula gives at most \(t-2\) zeros and (5), since \(\log(e^{-b}/|w|)=v(w)-b\).
For \(t=2\) only index zero can minimize, so the sum is empty and \(v(R(\beta))\le(C+C_\lambda)E\).
A nonzero constant \(g\) also falls under \(m=0\).

Roots of powers of \(\ell\) realize \((\log\ell)\mathbb Q\) as available valuations, so one can decrease \(b\) strictly to \(\Lambda E\) from above.
The nested discs include \(v(w)=b\) at each stage and exclude \(v(w)=\Lambda E\) throughout.
At a common point the same translated truncations converge coefficientwise on both discs, giving the same order in the original variable.
Any finite selection of zeros with multiplicities lies in one disc, so the zeros in the union have total multiplicity at most \(t-2\).
Each such zero has finite positive valuation because \(g(0)\ne0\) and \(b>0\).
Thus the sum in (5) is bounded by the fixed sum of \(v(w)\) over the zeros in the union.
Since \(v(a)\ge0\) and \(-v(\lambda)\le C_\lambda E\), we have \(v(R(\beta))\le v(g(0))+C_\lambda E\).
Letting \(b\) decrease gives exactly the coefficient \(C+C_\lambda+(t-2)\Lambda\) in (3).
For \(E=0\), \(0\le\mu_b\le(t-2)b\to0\) and the proof uses only radii below one.

### Source comparison

I compared the application with Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, printed and PDF pp. 15–17, especially [p. 16](../../literature/pdf/ND26--hexagon-v1.pdf#page=16).
Equation (3.6) uses \(v(\ell)=\log\ell\) and includes \(v(t!q)\ge v(t!)\) at a finite place.
In the case \(v(R(\beta))>E\), the selected direction and reciprocal monomial give \(a=f_Y(0,0)=\lambda A_i(\beta)\), \(v(a)\ge0\) and \(|v(\lambda)|\ll_F E\).
Differentiating \(f(a^2w,\phi(w))=0\) at zero gives \(a^2\lambda R(\beta)+a\phi'(0)=0\).
At the assumed simple nonzero root, applying \(T\partial_T\) to \(F(T^u)=T^mP(T)\) in ND26's notation gives \(R(\beta)=\alpha^{m+1}P'(\alpha)\ne0\).
Differentiating an integral series preserves integrality and passing from a coefficient of degree \(1\le k<t\) to degree \(k-1\) costs \(v(k)\le v(t!)\).
Thus the degree bound on p. 16 gives \(j_0\le t-2\).
For \(\lambda=\beta^{-b_j}\) the bound \(|v(\lambda)|\le\|b_j\|_\infty\sum_i |v(\beta_i)|\le\|b_j\|_\infty E\) allows \(C_\lambda=\max_j\|b_j\|_\infty\).
With \(t,C,C_\lambda,\Lambda\) fixed by \(F\), the error in (3) is \(O_F(E)\) and the final sum uses \(v(w)>\Lambda E\) with multiplicities.
The construction of the series, the upstream estimates and the subsequent critical point, ramification and discriminant arguments lie outside this finding.

I checked William Cherry, *Lectures on Non-Archimedean Function Theory*, arXiv:0909.4509v1, printed and PDF p. 17 and pp. 21–27.
The monic truncation satisfies \(K(P,1)=\deg P\) and \(\|P\|=1\), exactly the normalized dominant case of [Lemma 2.4.1](../../literature/pdf/Che09b.pdf#page=21) on pp. 21–22.
With inner radius zero and \(g(0)\ne0\), the indices \(k(g,0)\) and \(K(g,0)\) both vanish.
[Theorem 2.4.4](../../literature/pdf/Che09b.pdf#page=25) then states the count \(K(g,r)=m\), and [Theorem 2.5.1](../../literature/pdf/Che09b.pdf#page=26) states (1) for nonconstant \(g\) analytic on a larger open disc.
The candidate proves the formulas directly even when convergence is given only through the specified closed disc.

I separately checked the three examples in Che09b U001.
On p. 17 the comparison with the preceding nonzero coefficient gives \(1/8\) for \(2+8w+w^2+w^3\) over \(\mathbb C_2\).
Indices zero and two tie for the maximum at \(2^{-1/2}\) between \(1/8\) and one.
On p. 26 the last maximizing index for \(w-\ell\) jumps from zero to one at the first critical radius, where the new logarithmic contribution is zero.
On p. 27 the cubic with roots \(\ell^3,\ell^2,\ell\) has \(k=1,K=2\) at \(r'=\ell^{-2}\), since the coefficient moduli in ascending order are \(\ell^{-6},\ell^{-3},\ell^{-1},1\).
For \(r'<r<\ell^{-1}\) both earlier roots contribute, giving \(2\log(r/r')\) where the printed circle count gives \(\log(r/r')\).
These failures concern steps of the printed arguments.
The proof reviewed here uses neither induction through critical radii nor the annular preparation theorem.

I rechecked the local ND26 U002 passage after its source supplement changed during review.
The finite-place passage identifies the step leading to (3.11) and links a separate preparation argument.
Che09b U001 describes the division and contraction method.
I could not independently verify from those passages when the contraction argument originated.
This limitation concerns provenance only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0940_v1.md#origin) | I checked the attributions and the limit on the stated provenance. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0940_v1.md#statement) | I checked the hypotheses, count, logarithmic identity and full quantifiers in (2) and (3). |
| [Finding](#finding) | [Unit disc](../../claims/Yin_C_G0940_v1.md#gauss) | I checked completeness, translation, scaling, the strict tail bound and the zero-index case. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0940_v1.md#division) | I checked both operator bounds and the degree restriction after passage to the limit. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0940_v1.md#contraction) | I checked convergence, invertibility and the polynomial identity (4). |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0940_v1.md#roots) | I checked approximation, splitting by induction, multiplicities and the boundary in (1). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0940_v1.md#application) | I checked (5), the exhaustion, the constants and the cases of two terms and zero local error. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0940_v1.md#scope) | I checked the convergence assumptions and the exact boundary of the application. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I identified the Hexagon v1 original and matched the printed page labels. |
| [Finding](#finding) | [ND26 notation](../literature/ND26/Yin_U002.md#nd26-u002-simple) | I checked the derivative identity at the assumed simple root. |
| [Finding](#finding) | [ND26 local quantity](../literature/ND26/Yin_U002.md#nd26-u002-local) | I checked the valuation convention and the factorial term in (3.6). |
| [Finding](#finding) | [ND26 finite place](../literature/ND26/Yin_U002.md#nd26-u002-finite) | I compared the local hypotheses and the sum through (3.11) with the original on p. 16. |
| [Finding](#finding) | [ND26 supplement](../literature/ND26/Yin_U002.md#nd26-u002-local-sources) | I checked which local argument the dated supplement identifies for the zero estimate. |
| [Finding](#finding) | [ND26 citation of Cherry](../literature/ND26/Yin_U002.md#nd26-u002-reduction) | I checked the passage for reference 13 against the lecture statements and examples. |
| [Finding](#finding) | [ND26 preparation](../literature/ND26/Yin_U002.md#nd26-u002-preparation) | I identified the separate preparation argument for provenance only. |
| [Finding](#finding) | [Che09b edition](../literature/Che09b/readme.md#edition) | I matched the lecture edition and printed page labels. |
| [Finding](#finding) | [Che09b statements](../literature/Che09b/Yin_U001.md#che09b-u001) | I checked the extremal indices and the disc specializations of both theorem statements. |
| [Finding](#finding) | [Che09b increments](../literature/Che09b/Yin_U001.md#increment) | I verified the linear endpoint example and the cubic increment on pp. 26–27. |
| [Finding](#finding) | [Che09b isolation](../literature/Che09b/Yin_U001.md#isolation) | I verified the intervening critical radius in the example for p. 17. |
| [Finding](#finding) | [Che09b division](../literature/Che09b/Yin_U001.md#replacement) | I checked the cited division method and its role in the local proof. |
