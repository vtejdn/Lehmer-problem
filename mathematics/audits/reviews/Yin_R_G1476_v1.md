---
author: Yin
---

# Independent review of bounded-width perturbations and the Mahler gap

<a id="finding"></a>
## The whole perturbation and its complete nontorsion part

At 2026-12-12T13:25 UTC I found the statements and proofs of [G0345 v900](../../claims/Yin_C_G0345_v900.md#gap) valid, with the scope of the doubling argument at measure zero clarified below.
I reviewed the entire working candidate with SHA256 `0482E61BBACE667353E88F0781CF438035A1B5E7EE931AC7A537331B5C644497`.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed input, the review assignment and the intended use in the perturbation test, without development dialogue, author defenses or prior findings on this candidate.
I examined the candidate and the necessary arguments first, then consulted the reviews of its dependencies at the scopes indicated below.

### Two bounds for the same level set

I kept \(H\) fixed, counted roots with multiplicity and used probability measure \(d\theta/(2\pi)\).
Removing powers of \(z\) separately preserves the two boundary moduli.
Logarithms and their differences are defined almost everywhere, even at common factors with circle zeros.
For complex coefficients only the estimates with \(d\) sufficiently large in terms of \(H\) are asserted.

For a root of modulus \(r>0\) put \(t=\theta-\beta\) and \(D=1+r^2-2r\cos t\).
Where \(D>0\), the second derivative of the log distance is \(r((1+r^2)\cos t-2r)/D^2\).
The difference \(D^2-((1+r^2)\cos t-2r)^2=(1-r^2)^2\sin^2 t\) gives the absolute bound in the candidate.
Outside the excluded arcs the angular distance \(\Delta\in[0,\pi]\) to each exceptional direction is at least \(K_H/\sqrt d\).
Since \(\sin(\Delta/2)\ge\Delta/\pi\), the total error is at most \(2H\pi^2d/(4K_H^2)\).
Choosing \(K_H\) large makes this at most \(d/8\).
The circle roots of \(A\) contribute at least \(\max(d/4,4/l^2)\) to the negative curvature on a gap of length \(l\).
The error consumes at most half this contribution, even when both endpoints lift the same root.

On a monotone segment of length \(h\) in the band, integrating from the end of smaller absolute slope gives variation at least \(h^2/l^2\), hence \(h\le l\sqrt{2s}\).
This part of the [earlier gap argument](../../claims/Yin_C_G0345_v90.md#curvature) needs no interior maximum on a truncated interval.
There are at most two branches on each of \(O_H(1)\) pieces per gap.
The gaps total \(2\pi\) and the removed arcs have total length \(O_H(d^{-1/2})\), proving (4).
This agrees with [the earlier arc review](Yin_R_G0562_v90.md#circle-shift-loss) on the branch estimate.
A varying \(|B|\) requires the additional control inside the arcs.

### Uniform derivative bound

In the chart with sign \(\sigma\), the numerator of \(z-\rho\) is \((\sigma-\rho)+i(\sigma+\rho)x\).
For \(\rho=-\sigma\) it is constant, but the denominator still contributes \(-x/(1+x^2)\) to the derivative of the log modulus.
Otherwise the numerator contributes the real part of \(1/(x-\pi)\) on the real axis, with \(\pi\) its zero.
This gives (5) with the full signed degree \(d+a-b\), even if all \(d\) circle roots are omitted in this chart.

Each normalized quadratic in \(W\) lies between zero and \(1+x^2\) for real \(x\).
Multiplication clears the exceptional fractions and the denominator \(1+x^2\), leaving polynomial terms of degree at most \(K-1\).
Dividing \(W(x)\) by \(x-t_j\) leaves remainder \(W(t_j)\ge0\).
Repetitions add these residues.
For instance \(A=(z-1)^d,\ B=z-1\) with \(d>1\) gives zero residue at the shared coordinate in the chart containing \(1\), even though \(f\) is singular there.
The partition deletes such zeros of \(W\).

Choose \(4H+1\) distinct fixed test points \(y=i+v\) with \(1/64\le v\le1/32\).
Each disk of sufficiently small fixed radius about one of the at most \(4H\) exceptional coordinates and conjugates removes at most one test point.
For \(H=0\) any single test point works.
At a surviving point both distances in each quadratic are bounded below, and for large \(|\pi|\) both are comparable to \(|\pi|\).
Also \(|1+y^2|=v\sqrt{4+v^2}\), so \(|W(y)|\gg_H1\) and \(|y/(1+y^2)|>10\).
Every real pole has distance at least one from \(y\).
Thus the last term of (5) dominates the other two by at least \(10(d-H)-d-O_H(1)\), proving \(|V(y)|\gg_H d\).

For a real pole \(t\), the remainder of \(1/(y-t)\) after order \(K\) about \(x\) is exactly
\[
  \frac{(-1)^{K+1}(y-x)^{K+1}}{(x-t)^{K+1}(y-t)} .
\]
This identity also works outside the disk of Taylor convergence.
Since \(|x-t|/|y-t|\le 1+|x-y|\) and \(|x-y|\) is bounded, the remainder sum is controlled by (7).
The power \(K+2\) is even and the residues are nonnegative, so the summands in the derivative have a common sign.
The polynomial part has zero remainder and vanishing derivative of order \(K+1\).
The finite Taylor sum and (7) now give (8) even when every residue vanishes.

### Partition and logarithmic loss

A common denominator for \(V^{(j)}\) divides \(\prod_t(x-t)^{j+1}\) over distinct finite real poles.
After clearing it, each nonidentity threshold equation has degree \(O_H(d)\).
Removing equality points, poles and zeros of \(W\) therefore leaves \(O_H(d)\) intervals per chart.
Identities need no cuts, and a derivative witnessing (8) anywhere on an interval stays above the half-threshold in modulus throughout.

When \(|V|\le\sqrt s\), the witnessing order is positive once \(c_Hd/2>1\).
For interval length \(h\) the difference with step \(h/(2j)\) integrates the constant-sign \(j\)-th derivative over a cube of that side, so
\[
  (c_Hd/2)(h/(2j))^j\le 2^j\sqrt s .
\]
Otherwise \(W>0\) and its uniform upper bound give \(f'=V/W\) of fixed sign and modulus \(\gg_H\sqrt s\).
This gives band length \(O_H(\sqrt s)\) on that interval.
Since \(|d\theta/dx|=2/(1+x^2)\), summation gives \(O_H(ds^\gamma)\) with \(\gamma=1/(2(K+1))\).
Combining with (4) costs at most a constant times
\[
    \sqrt s+\min(d^{-1/2},ds^\gamma)
    \le \sqrt s+(d^{-1/2})^{2/3}(ds^\gamma)^{1/3}.
\]
This proves (2) uniformly in \(u\), with the stated \(\eta_H=\gamma/3\).

Taking \(u=0\) excludes a matching level of positive measure and bounds the integral of \((-\log|f|)_+\) by integrating \(O_H(e^{-\eta_H t})\) for \(t>0\).
For \(0\le w\le1\), \(1-e^{-w}\ge(1-e^{-1})w\), and the loss is bounded for \(w\ge1\).
This proves integrability with a uniform bound at \(w=|f|\).
The two triangle inequalities give (3) since \(|z^k|=1\) and the maximum of the two log moduli is integrable.

### Integer outputs and the gap

Write \(g=\log\max(|A|,|B|)\).
For a nonzero integer polynomial \(T\), the [root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) gives \(m(T)\ge0\) and \(\sup_{\mathbb T}|T|\le2^{\deg T}e^{m(T)}\).
Thus \(\int g_-\le\int(\log|B|)_-\le H\log2\).
Suppose \(m(F)\le M\).
For sufficiently large \(d\), (3) bounds \(\int g\) above by \(M+O_H(1)\), and \(\log^+|F|\le g_++\log2\).
Below the threshold for \(d\), the two supports before addition have sizes at most \(d+a+1\) and \(b+1\).
Offsets preserve these counts and cancellations only reduce their sum.
For the actual \(r\le d+2H+2\) terms of \(F\), summing [the ordered coefficient bounds](Yin_R_G1140_v1.md#finding) gives \(\sup_{\mathbb T}|F|\le2^{r-1}e^{m(F)}\), also for \(r=1\).
In both cases
\[
  \|\log|F|\|_1=2\int\log^+|F|\,d\nu-m(F)\le 2M+O_H(1).
\]
This covers constants, arbitrarily high orders at zero and arbitrary coefficient sizes, including \(H=0\).
A fixed nonzero integer factor times a cyclotomic product satisfies the root hypothesis for a sufficiently large fixed \(H\), as does a varying factor with the same bound on nonzero off-circle roots.

Under the monicity hypothesis write \(F=\pm z^e N U\) with \(U\) the full monic cyclotomic product and \(N\) monic integral, free of zero and torsion roots.
In [G0147 v200](../../claims/Yin_C_G0147_v200.md#removal) take the two nontorsion polynomials to be \(N,1\) and the two cyclotomic products to be \(U,1\).
The coprimality is automatic, \(N=1\) is allowed, and \(h(NU,1)=\int\log^+|F|\,d\nu\).
The required conclusion is the length estimate for \(CN\).

I checked this use against [the independent review of removal](Yin_R_G1474_v1.md#finding) and the two steps that supply the estimate.
In [the pair construction](Yin_R_G1473_v1.md#finding) the common denominator at zero is \(e^h\), so the first nonzero integer coefficient gives separation \(e^{-h}\).
For a fixed height bound \(H'\) the energy bound two permits the finite choice of thresholds before the inputs are known.
The band of energy at most \(\epsilon\) costs at most \(C_{q,M'}\epsilon |S|\) in entropy outside \(S+\Lambda\), with \(M'\) the digit bound.
The strict entropy deficit gives a collision, and rounding plus the discarded tails cost less than \(3e^{-H'}/4\) per coefficient.
Thus the short relation is exact, with both entries nonzero and both lengths bounded in terms of \(H'\).

In [the descent](Yin_R_G1408_v1.md#finding) these lengths bound the number of variables and the initial coefficient lists.
After removing a multivariate gcd the residuals have no common geometric hypersurface, since the product of the distinct normalized Galois conjugates of its defining factor would give a rational common divisor.
A common nontorsion zero after specialization therefore gives a point \(\alpha^u\) on a component of codimension at least two.
The bounded character gives \(\alpha^{b\cdot u}=1\), hence \(b\cdot u=0\).
Restricting both original forms along the primitive relation preserves their specializations and lowers the rank with finite branching.
In rank one a Laurent Bézout identity survives power substitution, and in rank zero both residuals are nonzero constants.
The terminal integral pair thus has uniformly bounded lengths and no common nontorsion zero.
At every nonzero nontorsion point its orders have minimum zero and difference the multiplicity in \(N\).
Consequently its numerator after removing a monomial is \(aCN\) with \(a\) a nonzero integer and \(C\) a monic cyclotomic product, by Galois invariance of the remaining torsion multiplicities.
Dividing by \(a\) preserves integrality and cannot increase length.
No bound on \(U\) or on the degrees enters the argument.

If \(0<m(F)<\log2\), the leading integer coefficient must have modulus one.
Taking \(M=\log2\) above gives one support bound \(r_H\) for the nonzero integer polynomials \(CN\), since each occupied coefficient costs at least one in length.
As \(m(CN)=m(N)=m(F)\), the fixed-support gap \(\eta(r_H)>0\) gives (1) with \(\delta_H=\min(\log2,\eta(r_H))\).
A monomial has measure \(\log|a|\) for its nonzero coefficient \(a\).
A lower bound for the total measure supplies no lower bound for the positive measure of a selected factor if other nontorsion factors can supply the total.

### Doubling and the two traces

Normalize the sign of the irreducible reciprocal unit output to obtain a monic \(P\), and put \(G=P_{[2]}\) with all multiplicities.
On a positive measure window irreducibility excludes torsion roots, so the fourth bound in [the five tests](../../claims/Yin_C_G0147_v200.md#window) gives the third.
No preservation of degree under powering is required for this implication.

At measure zero the full equivalence is outside its stated hypotheses.
For example \(A=z+1,\ B=1,\ k=2,\ H=0\) gives \(P=\Phi_3=G\), so coprimality in the reverse direction would fail.
The forward estimate used here still applies directly.
Indeed \(P(z)P(-z)=(-1)^{\deg P}G(z^2)\), so invariance of circle probability gives \(\|\log|G|\|_1\le2\|\log|P|\|_1\).
The leading coefficient of \(P^2+G^2\) is two, and the triangle inequality gives
\[
  0\le L_P=\tfrac12\big(m(P^2+G^2)-\log2\big)
  \le \int\log\max(|P|,|G|)\,d\nu\le3\|\log|P|\|_1 .
\]
This also covers the linear unit cases and shared circle zeros.
The restriction on the cited equivalence leaves no gap in the boundedness conclusion.

For a root \(\alpha\) put \(w_\alpha=\alpha\) if \(|\alpha|\le1\) and \(w_\alpha=1/\bar\alpha\) otherwise.
Expanding the log modulus of \(1-w_\alpha e^{-it}\) gives
\[
   \sum_\alpha w_\alpha^j=-2j\int e^{ijt}\log|P(e^{it})|\,d\nu(t)
   \qquad(j\ge1).
\]
For \(|w_\alpha|=1\) the radial series converges in \(L^2\) by square summability of \(1/n\), with the stated log modulus as its almost everywhere limit.
Each exterior root has \(x=\log|\alpha|>0\), with \(\sum x=m(P)\le M\).
Its correction has modulus \(e^{jx}-e^{-jx}\le2je^{jM}x\).
Thus \(|T_j(P)|\le2j\|\log|P|\|_1+2je^{jM}m(P)\), uniformly for each fixed \(j\).
In particular neither \(L_P\) nor \(|T_2(P)-T_1(P)|\) can diverge on the proposed fixed windows for these whole outputs.
This exclusion leaves perturbations of unbounded span or unbounded off-circle root count undecided and makes no Task completion judgment.

### Source coverage

I checked [Akhtari and Vaaler, Theorem 1.1](../literature/AV19/Yin_U001.md#av19-u001), arXiv:1810.12413v1, p. 2, (1.4)–(1.6), and [Dobrowolski and Smyth, Theorem 2](../literature/DS17/Yin_U001.md#ds17-u001), arXiv:1606.04376v2, p. 2, against the retained originals.
The former allows arbitrary increasing nonnegative exponents and uses multiplicative measure \(e^{m(F)}\).
The latter isolates zero for total logarithmic measures at fixed support, including the univariate case with no degree bound.
I also checked [Bombieri, Masser and Zannier, Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20), published pp. 20–21, for an irreducible component over \(\overline{\mathbb Q}\) in rank at least two, with all twists one and the bound depending only on the component.
I accept these inputs at statement and applicability depth without a new audit of the external proofs.
I used the recorded [centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) after stripping zeros at the origin and checked the elementary boundary coefficient calculation above.
I found no missing substantive source or unresolved mathematical dependency at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Perturbation theorem](../../claims/Yin_C_G0345_v900.md#gap) | All hypotheses and conclusions (1)–(3), uniform log norm and length bounds, applications and limits on individual factors. |
| [Finding](#finding) | [Angular curvature](../../claims/Yin_C_G0345_v900.md#curvature) | Exceptional radii, multiplicities, single-root gaps, truncated branches and (4). |
| [Finding](#finding) | [Rational derivatives](../../claims/Yin_C_G0345_v900.md#derivatives) | Both charts, omitted points, collisions, normalization of the test value, remainder and (5)–(8). |
| [Finding](#finding) | [Sublevel bounds](../../claims/Yin_C_G0345_v900.md#levels) | Degree count, finite differences, interpolation exponent, null levels and integrated loss for (2) and (3). |
| [Finding](#finding) | [Arithmetic and fixed windows](../../claims/Yin_C_G0345_v900.md#arithmetic) | Both ranges of circle-root count, pair specialization, support gap, doubling and reflected power sums, including the zero-measure boundary. |
| [Finding](#finding) | [Constant-modulus shifts](../../claims/Yin_C_G0345_v90.md#statement) | Comparison with the earlier all-circle case only. |
| [Finding](#finding) | [Gap calculation](../../claims/Yin_C_G0345_v90.md#curvature) | Endpoint curvature and integration on a monotone segment after truncation. |
| [Finding](#finding) | [Ordered support](../../claims/Yin_C_G0912_v2.md#centered-logs) | Indexed coefficient bound summed over the surviving terms of the whole polynomial. |
| [Finding](#finding) | [Separate nontorsion parts](../../claims/Yin_C_G0147_v200.md#removal) | Length conclusion of (2) from (1) for the coprime pair \(N,1\) and corrections \(U,1\). |
| [Finding](#finding) | [Five tests](../../claims/Yin_C_G0147_v200.md#window) | Uncorrected log norm implies bounded doubling integral for irreducible nontorsion reciprocal units. |
| [Finding](#finding) | [Doubling normalization](../../claims/Yin_C_G0147_v58.md#limit) | The formula for the integral with the full square multiset and subtraction of \(\log2\). |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Uniform short integral presentation with no degree or common-factor constraint. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Square energy and separation at the first nonzero coefficient. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Uniform coordinate bounds and order of choices in the entropy deficit. |
| [Finding](#finding) | [Finite supports](../../claims/Yin_C_G0147_v199.md#supports) | Sumset bound and low-energy band chosen before truncation. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Collision, tail size and exact nonzero presentation. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v154.md#descent) | Finitely many residual pairs, specialization and removal of all common nontorsion zeros. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0345_v236.md#source) | Theorem 4.1 on a geometric component, with trivial twists, giving an integral relation on exponents. |
| [Finding](#finding) | [Mahler convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, root multiplicity and leading coefficient. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Circle integrability and mean after removing powers of the variable. |
| [Finding](#finding) | [Sparse coefficients](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 at index \(0\le j\le r-1\), including arbitrary gaps. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero integer multiple \(CN\) at fixed support and unchanged total measure. |
