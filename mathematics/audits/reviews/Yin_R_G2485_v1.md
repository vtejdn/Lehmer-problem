---
author: Yin
---

# Independent review of the pole gap and the cost of trigonometric multipliers

<a id="finding"></a>
## The pole gap and the scope of the multiplier bound

At 2026-12-28T10:38 UTC I found that (A) and the multiplier conclusions through (5) in [G0147 v285](../../claims/Yin_C_G0147_v285.md#gap) follow under the stated hypotheses.
The inspected candidate had SHA-256 `AB4B27F74EDB59767D697591209C07295DD6B83D743B0CFD3E55FB56D0A72BAF` before assessment.
The degree-free estimate for the specified pole uses the hypothesis that it is simple and alone in the open disk.
Without that pole condition the estimate concerns the full disk pole sum.

I reviewed this intermediate Claim for Yin as a separate Codex agent with no role in its development.
I received the fixed candidate and checking scope without development discussion, author defenses or a prior verdict on it.
I formed and reported my initial findings from the candidate and the mathematical portions of its direct Claim inputs before consulting their assessments, source records and earlier reviews.
I then checked the source passages below and compared the exact earlier findings for [v201](Yin_R_G1477_v1.md#finding), [v203](Yin_R_G1480_v1.md#finding), [v204](Yin_R_G1481_v1.md#finding), [v154](Yin_R_G1408_v1.md#finding) and [v158](Yin_R_G1412_v1.md#finding).
I used those findings for unchanged inputs within their recorded limits.
The extra source checks below are mine and confer no independent review on any subsequent adaptation of them.
I made no Task assessment and did not inspect developmental or administrative history.

### Integral series and the rank of the box

The radial assumption matches [v201 (2)](../../claims/Yin_C_G0147_v201.md#poles) for normalized arclength, including an initially unbounded pole count and possible vanishing at zero.
It gives rationality and coprimality with \(D(0)=1\) before any specialization.
The attribution for the elementary denominator normalization flagged in R1477 is present in v201.
The finite pole sum tends to \(\mu=m(D)\) by the root formula with this constant term.
For almost every point on the circle, \(\log\max(|N|,|D|)=\log|D|+\log^+|f|\).
Fatou along the admissible radii applies to the nonnegative second summand and gives \(0<\mu\le h\le H\), even with boundary poles.

The actual shift set in [v203](../../claims/Yin_C_G0147_v203.md#shifts) uses at most \(D_0\) enlargements because each adds mass greater than \(\epsilon\) disjoint from all earlier increments inside the old box.
Each enlargement multiplies \(b\) by \(2J_0+1\).
At termination both digit lists run over the same translate of the image of the box of radius \(jb\).
The [collision](../../claims/Yin_C_G0147_v203.md#rounding) uses the real coefficient pair of energy at most two and separation \(e^{-h}>q_0\).
The two differences cannot vanish singly since \(N,D\ne0\).
Using one lift of each exponent after removing the shared translation preserves both specialized polynomials and the bounds \(2M_0|S|\) on their lengths.
Rank zero or a zero generator vector would give a constant quotient.
Since \(\log(1/\epsilon)=O(1+h)\), we have \(D_0\le e^{C(1+h)}\), \(\log(2T_0)=O(D_0\log(2D_0))\) and \(\log K\le\log(2M_0)+D_0\log(2T_0+1)\).
This gives (B) with an integer ceiling.

### The residual pair

Separate monomial shifts only introduce the indicated power of \(z\) in the quotient.
Primitive integral normalization of the rational gcd works simultaneously for the two inputs.
For the content argument I checked [Conrad, Theorem A.2, pp. 6–7](../../literature/pdf/Con26d--author.pdf#page=6).
In any number of variables two primitive integral polynomials have primitive product since their reductions modulo each prime are nonzero in a polynomial domain.
Thus a rational quotient by the chosen primitive gcd is integral after restoring the original content.
No monicity is required.
A factor cannot specialize identically to zero because the product does not.
The degree in each coordinate is additive under multiplication, so base \(2T+1\) encodes every factor without collisions.
The encoded input has measure at most \(\log K\) and its nonzero integral cofactor has nonnegative measure.
The product of \(1+|\alpha|\) over all roots of a univariate polynomial, multiplied by its absolute leading coefficient, bounds its length and gives (C), including constant factors.

A shared hypersurface over the algebraic closure would supply a rational common divisor by multiplying its distinct normalized conjugates as in [AAS25-U001](../literature/AAS25/Yin_U001.md#number-field).
A nonzero common root after specialization is algebraic because each Laurent specialization is nonzero.
Thus a nontorsion common root gives exactly a point \(\xi^u\) on a component of codimension at least two.
In one variable coprimality survives the nonzero power substitution, including negative powers in the Laurent ring.
The [earlier descent](../../claims/Yin_C_G0147_v154.md#descent) explains the use of the original pair at each step.
Its qualitative bound for fixed systems does not supply the varying constants.

<a id="source"></a>
### The varying system in Théorème 1.2

I checked [Amoroso, Andriamandratomanana and Simon, arXiv:2502.10549v2, pp. 1–2](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) and the [conventions on p. 4](../../literature/pdf/AAS25--arxiv-v2.pdf#page=4).
Their \(n,k,D,\widetilde h_1\) are the candidate's \(s,l,\Delta,\widetilde h\).
The norm on the character is Euclidean, the coefficient norm is the sum of absolute values, and the degree concerns each hypersurface in the embedding \(x\mapsto(1:x)\).
The displayed dependence in v285 agrees with (1.1), including the power \(2n\) on the logarithm as confirmed by p. 18.
Neither primitivity of the exponent vector nor an upper bound on the height of \(\xi\) occurs.
The [scope of the older unit](../literature/AAS25/Yin_U001.md#scope) did not establish the explicit estimate.

I checked the following points in the source argument because the dependence on the system is essential here.
I accept (1.1) for the two equations used in v285 with the following justifications for the affected steps.
I use the source's notation in this section and write \(\alpha=\xi^u\).

**Torsion cosets and the choice of a component.**
In the [torsion case on p. 13](../../literature/pdf/AAS25--arxiv-v2.pdf#page=13), membership in the entire support difference set alone does not imply membership in the annihilator lattice.
One needs a nonzero generator in that lattice.
Indeed, restrict a defining equation with monomials removed and repeated factors suppressed to a torsion coset containing \(\alpha\) inside the zero set.
Independence of distinct characters on the subtorus forces two different exponents to give the same character there.
Their difference \(b\) has norm at most \(2D\), and \(\alpha^b\) is a root of unity.
Infinite order of \(\xi\) gives \(b\cdot u=0\), which suffices for (1.1).

Otherwise \(\alpha\) lies on no torsion coset contained in the common locus.
In [Scolie 6.2, p. 14](../../literature/pdf/AAS25--arxiv-v2.pdf#page=14), the minimum dimension at one level does not by itself show that a smaller component survives as a component of the next intersection.
For (1.1) the following choice suffices.
Start with the union \(W'\) of all distinct geometric conjugates of the chosen component \(W\) under the absolute Galois group.
It is rationally irreducible of dimension \(n-k\).
For the flag \(T^{(i)}\) cut out by successive basis vectors of the saturated lattice \(u^\perp\), take \(d_i\) to be the **maximum** dimension of a component of \(W'\cap T^{(i)}\) through \(\alpha\).
Here \(d_0=n-k\), and \(0\le d_i\le n-i-1\) since all the tori contain \(\alpha\) and none is contained in the locus.
In particular \(d_{n-1}=0\).
At the last \(m\) with \(d_m\le n-m-2\), we have \(m\le n-2\) and \(d_{m+1}=n-m-2\).
A component \(Y\) realizing the latter maximum lies in a component at level \(m\) of at most the same dimension, hence equals it.
Thus \(m+1\ge k-1\), and all conjugates of \(Y\) are components at level \(m\) because that intersection is rational.
This proves exactly the common-component property needed on pp. 15–16.
It makes no assertion about every component or the additional algorithmic conclusion of Proposition 6.1.

**Degree and height.**
Put \(Y'\) equal to the full conjugate union, \(E=\deg Y'\), \(B=\deg T^{(m)}\), \(T=T^{(m+1)}\), \(\delta=\deg T\) and \(t=\dim T=n-m-1\).
The estimates needed from [pp. 15–16, (6.6)–(6.7)](../../literature/pdf/AAS25--arxiv-v2.pdf#page=15) are
\[
  E\le D^k B,\qquad E\widehat\mu^{\rm ess}(Y)\le n\widetilde h_1 D^{k-1} B.
\]
For these two equations, intersecting two distinct hypersurfaces without a common component gives \(k=2\).
Write \(H_i=\sum_{j=1}^i1/j\), \(S_n=\sum_{i=1}^n H_i\).
Even using reduced degrees, each projective hypersurface has height at most \(h_1+DS_n/2\) by [the formulas (3.2)–(3.4)](../../literature/pdf/AAS25--arxiv-v2.pdf#page=7).
Indeed the homogenized primitive squarefree part divides the homogenized original up to content, with an integral cofactor.
Its logarithmic sphere mean is at most its unit polytorus mean by conditioning on the radii and increasing each to one by Jensen's formula.
The latter mean is at most \(h_1\) by additivity and nonnegativity for a nonzero integral cofactor, the latter following by iterating the leading coefficient inequality in one variable.
The primitive form has zero finite-place contributions.

Apply [Théorème 4.1, pp. 8–9](../../literature/pdf/AAS25--arxiv-v2.pdf#page=9) to the two hypersurfaces, summing over rational components.
The constant there is at most \(\log 2+n-H_n/2\le n\) by grouping the double sum by the maximum index.
Thus \(\deg W'\le D^2\) and \(h_{\mathbb P^n}(W')\le 2h_1D+(S_n+n)D^2\le nh_1D+nS_nD^2\).
Apply the same theorem to \(W',T^{(m)}\), retaining the components of \(Y'\).
The torus has normalized height zero, and (3.6)–(3.7) compare the projective heights with the essential minimum.
This gives the two displayed bounds since the coefficient of \(D\) added to \(h_1\) is at most
\[
  7(1+1/n)\log(n+1)+\log 2+
  (2n)^{-1}\sum_{i,j=0}^n(i+j+1)^{-1}+S_n
  \le (n+13)\log(n+1).
\]
For the last inequality \(S_n=(n+1)H_n-n\le(n+1)\log(n+1)\).
The double sum is at most \(2(n+1)\) by the same grouping for \(n\ge3\), and equals \(37/10\) for \(n=2\).

<a id="dimension"></a>
**The one-dimensional exception.**
The step from [Corollaire 5.2, p. 12](../../literature/pdf/AAS25--arxiv-v2.pdf#page=12) to [p. 17](../../literature/pdf/AAS25--arxiv-v2.pdf#page=17) needs only
\[
  \delta\le 2^n E\widehat\mu^{\rm ess}(Y)
                  \big(935n^5\log(n^2E)\big)^{2n}.                     \tag{R}
\]
The two occurrences of the essential minimum of \(V\) in the conclusion of that step must refer to \(Y\), as both the preceding bound and (6.7) do.
The cited paper of Amoroso and Viada assumes ambient dimension at least two on [printed p. 357](../../literature/pdf/AV12--published.pdf#page=3).
For \(t=1\) the displayed Corollaire 5.2 can even involve a negative power of \(\log 1\), as for \(T=\mathbb G_m\times\{1\}\), \(Y=\{(2,1)\}\).
In that example both the relative obstruction index and the degree of \(T\) are one.
I do not accept that formula without qualification.

For \(t=1\), write \(T=\{z^a\}\) with primitive exponent vector \(a\) and \(Y=\{\lambda^a\}\).
The inverse monomial on \(T\) given by primitivity shows \(E=[\mathbb Q(\lambda):\mathbb Q]\).
The parameter is nontorsion.
The degree \(\delta\) is the span of \(0,a_1,\ldots,a_n\), by pulling back a generic hyperplane.
The placewise maximum and the product formula give \(\widehat\mu^{\rm ess}(Y)=\delta h(\lambda)\).
For \(E=1\), \(h(\lambda)\ge\log 2\).
For \(E\ge2\) I checked [Voutier, Corollary 2, author version arXiv:1211.3110v1, p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4), which gives \(E h(\lambda)>2/\log^3(3E)\) without an integrality hypothesis.
Both bounds imply (R) for every \(n\ge2\).

For \(t\ge2\) the hypersurface \(Y\subset T\) is contained in no proper torsion coset of \(T\), since containment would force equality by dimension.
Use the coordinate projection \(\phi:T\to\mathbb G_m^t\) of maximum minor \(a_0\) in [Lemme 5.1, pp. 11–12](../../literature/pdf/AAS25--arxiv-v2.pdf#page=11).
The minor is taken on a primitive parametrization of \(T\), equivalently the complementary minor on its annihilator.
The degree bounds of Lemme 2.2 give \(a_0\ge\delta/\binom nt\).
The dual isogeny \(\psi\) has degree \(a_0^{t-1}\) and \(\phi\psi=[a_0]\).
Any component \(Z\) of \(\psi^{-1}(Y)\) maps onto \(Y\), is in no proper torsion coset and satisfies \(a_0\widehat\mu^{\rm ess}(Z)\le\widehat\mu^{\rm ess}(Y)\) by coordinate projection and powering.
The rational hypersurface \(\psi^{-1}(Y')\) has degree at most \(E\).
Indeed, intersect it with the inverse image under \([a_0]\) of a generic line in \(\mathbb P^t\).
The count is \(a_0^{t-1}\deg\psi^{-1}(Y')\) by the finite projective power map and at most \(\deg(\psi)E\) by the linear projection of \(Y'\).
The generic line avoids the boundary images of dimension at most \(t-2\).
Consequently the full conjugate union of \(Z\) is rationally irreducible, with hypersurface obstruction index at most \(E\) and the same essential minimum as \(Z\).
[Amoroso and Viada, Corollary 1.5, p. 359](../../literature/pdf/AV12--published.pdf#page=5) in codimension one gives
\[
   \widehat\mu^{\rm ess}(Z)\ge E^{-1}
            \big(935t^5\log(t^2 E)\big)^{-2(t+1)}.
\]
As \(t+1\le n\) this gives (R).
This application uses an actual hypersurface, avoiding any change of obstruction index convention.

**Constants and source limits.**
Substitution in (R) gives (6.9) with \(E\le D^nB\) in the logarithm.
Use [Lemme 2.3(1)–(2), pp. 5–6](../../literature/pdf/AAS25--arxiv-v2.pdf#page=5) for its indicated basis and put \(x=\lambda_{m+1}(u^\perp)\).
The covolume bounds give \(B\le 2^{n/2} x^n\) and \(x\le c(n,m)\delta/B\) with \(c(n,m)\) as in (6.11).
In particular \(n2^n c(n,m)\le n^{2n}\).
Indeed the cube inscribed in the unit ball gives \(c(n,m)\le 2^n n^{(n-1)/2}\), sufficient for \(n\ge3\), and \(c(2,0)=\sqrt2\).
Using \(n^2 2^{n/2}\le3^n\) gives
\[
  x\le\widetilde h_1D^{k-1}\big(935n^7\log(3Dx)\big)^{2n}.
\]
For \(X=x^{1/(2n)}\), \(A=1870n^8(\widetilde h_1D^{k-1})^{1/(2n)}\) and \(b=(3D)^{1/(2n)}\) this says \(X\le A\log(bX)\).
Writing \(u_0=X/A\) gives \(u_0\le\log(Ab)+u_0/2\) by \(\log u_0\le u_0/2\).
Raising the resulting bound to \(2n\) gives the estimate on [p. 18](../../literature/pdf/AAS25--arxiv-v2.pdf#page=18).
In detail,
\[
  \log((Ab)^{2n})
  \le 2n\log(3\cdot1870 n^8)\log(\widetilde h_1 D^k),
\]
since the two logarithms of the factors \(3(1870n^8)^{2n}\) and \(\widetilde h_1D^k\) are at least two.
The [numerical bound on p. 21](../../literature/pdf/AAS25--arxiv-v2.pdf#page=21) follows from \(3740\log(5610 n^8)\le4^{17/2}\sqrt n\), whose left side divided by \(\sqrt n\) is decreasing for \(n\ge3\), with \(2,3\) checked directly.
Thus \(x\le(4n)^{17n}\widetilde h_1D^{k-1}[\log(\widetilde h_1D^k)]^{2n}\).
A shortest vector satisfies the same bound.

This checks the claimed source dependence at the needed scope despite the qualifications above.
I accepted the stated degree and covolume estimates, projective height formulas, arithmetic Bézout and essential minimum inequalities at the cited interfaces.
I checked the passage to (1.1) for the actual pair and the hypotheses of the Amoroso–Viada and Voutier bounds.
I did not reprove those underlying theorems, audit the full external papers, or check the supplementary algorithmic bounds.
No source-author confirmation is implied.

### Descent, multiplicities and the final exponent

Returning to v285, \(\Delta\le2sT\) and (C) imply \(\widetilde h\Delta^l\le(CWT)^{CW}\).
Even replacing the logarithmic factor in (1.1) by its argument before raising to \(2s\) gives the claimed \((CWT)^{CW^2}\) bound.
With \(a_s>0\), the remaining vector \(u'\) cannot vanish, since otherwise \(a\cdot u=0\) would force \(u_s=0\).
The identity \(\phi(x)\cdot u'=a_s x\cdot u\) specializes both original polynomials at \(z^{a_s}\) and preserves their nonvanishing.
It costs at most \(2T\|a\|_\infty\) in radius and cannot increase either length.
Passing the original pair keeps \(K\) fixed, whereas (C) only bounds the auxiliary residuals.
There are at most \(r-1\) steps, with zero steps allowed.
Iteration of the logarithmic bound gives \(\log(CWT_*)\le\exp(CW\log W)\), independently of the generator sizes and accumulated \(q\).

At each nonzero root the denominator order in excess of that of \(D(z^q)\) is the minimum of the two residual orders, since the substituted reduced pair remains coprime.
This includes torsion roots already in \(D(z^q)\).
After the monomial shift all excess roots are torsion and rationality makes their multiplicities constant on each orbit, giving whole cyclotomic factors as in [Bell, pp. 6–7](../literature/Bel17/Yin_U001.md#bel17-u001).
The scalar is harmless for [v204 (2)](../../claims/Yin_C_G0147_v204.md#separation).
The uncorrected pair \(D(z^q),1\) has unit constant terms, positive total measure \(\mu\) by invariance of arclength, and a surviving nontorsion root strictly inside.
The presentation \(V,1\) has maximum support size \(\#\operatorname{supp} V\).
For small positive \(\mu\) the resulting lower bound for its logarithm is \(c_*\sqrt{\log(1/\mu)}\), while the upper bound is \(s\log(2T_*+1)\le\exp(CW\log W)\).
Taking logs gives \(\log\log(1/\mu)\le CW\log W\le\exp(C(1+H))\).
The complementary range only increases the absolute constant in (A).

### The multiplier and the degree ratio

Positivity and nonvanishing imply \(p_0>0\), and the gap in the sequence gives \(L(P)=p_0\) even for complex coefficients.
The logarithm is integrable at all circle zeros, and concavity gives nonnegative cost invariant under positive rescaling.
After normalization the gap \(n>k\) eliminates negative powers of \(P(1/z)(F-1)\) and every negative moment index occurring in its nonnegative coefficients.
Removing \(a_0\) subtracts exactly \(p_{-j}\) for \(0\le j\le k\).
This gives (3) without assuming convergence of \(F\) in advance.
The analytic germ on the right has the necessary divisibility at zero by formal equality, including when the stated support interval is wider than the actual one.
The only singular term of \(G-J\) inside is the expanding atom, with nonzero residue \(-we^{-\mu}\).
Division gives pole order \(1+\operatorname{ord}_bD_P\).
Other disk poles require other nonzero zeros of \(D_P\).
For the same sequence and \(\mu\), uniqueness of the germ and its continuation preserves the pole condition for every new multiplier satisfying (1).
This permission to enlarge support is conditional on the moment identity.

The variation bound is \(\|\nu-P\,dm\|+2w\le\nu(\mathbb T)+1+2w=2\).
The reflected kernel and square-root estimate of [v201](../../claims/Yin_C_G0147_v201.md#transform) therefore give \(K(2)\) without assuming integral multiplied moments.
The boundary mean of \(|D_P|\) is one, so its radial means are at most one by the positive Poisson kernel.
Hence its positive logarithm has mean at most \(\log 2\).
I checked [Hayman, TIFR edition, printed pp. 1–4, (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8), including the treatment of circle zeros and the [display qualification](../literature/Hay59/Yin_U001.md#hay59-u001).
After removing an initial monomial the center value is nonzero, and the removed contribution is a multiple of \(\log r\) tending to zero.
Thus the radial logarithmic mean tends to \(-\Gamma(P)\), giving the bound on the mean of the negative part.
Adding one in (3) costs at most another \(\log 2\), giving (4).

The actual finite disk pole sum \(g\) includes \(b\) and dominates \(\mu\).
The extra one in \(H\) absorbs the limsup error along admissible radii.
The integer series now satisfies v201, independently of any integrality of \(P\).
For \(g\le1\) the qualitative gap uses a common \(H\) at bounded cost and (A) gives the stated quantitative dependence on \(\Gamma(P)\).
For \(g>1\) both bounds are immediate.
Exactly one simple disk pole gives \(g=\mu\), and taking two logarithms yields the asserted power lower bound on \(\exp\Gamma(P)\).
For the monic circle-root example both reversed factors have only circle zeros, the log integral is zero and Parseval gives \(p_0=\sum_j|r_j|^2\le4^k\).
This includes constants and repeated roots and requires no lower bound on the positive atom weight.

When \(g=\mu<\log2\), the nonzero integer leading coefficient of \(D\) has modulus below two.
Together with \(D(0)=1\) this makes \(b\) an algebraic unit.
The minimal polynomial of \(b\) has unit constant term and contains the only interior root once.
All conjugates of \(b\) remain poles by coprimality, and the total measure of that polynomial is \(\mu\).
Fatou applied to (4) gives the reduced pair height bound as before.
The [short presentation](../../claims/Yin_C_G0147_v203.md#estimate) has at most \(2K\) terms counted separately because it is integral.
The [linear estimate of v158](../../claims/Yin_C_G0147_v158.md#bounds) uses \(M\) from the reduced pair and permits arbitrary common factors in the short pair.
Thus \(d/(M\mu)\ll K^3\), giving (5) for sufficiently large ratio.
In the stated range \(M/d\le\mu^{-1+\epsilon}\) that ratio is at least \(\mu^{-\epsilon}\).
No degree-ratio hypothesis enters (2), and none of these arguments supplies a bounded-cost multiplier for a general Lehmer input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v285.md#origin) | Distinction between integral original moments and positivity after multiplication, without review of development history. |
| [Finding](#finding) | [Pole sum](../../claims/Yin_C_G0147_v285.md#gap) | All nonzero integral Taylor germs under the radial bound, multiplicities, rationality, boundary height and (A). |
| [Finding](#finding) | [Common generators](../../claims/Yin_C_G0147_v285.md#box) | Collision at joint height, common translation, lifts, rank, length and (B). |
| [Finding](#finding) | [Quantitative descent](../../claims/Yin_C_G0147_v285.md#descent) | Entire argument including (C), geometric codimension, varying character estimate, powers, lengths and recursion. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0147_v285.md#completion) | Excess multiplicities, torsion, measure, separation and all logarithmic scales in (A). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0147_v285.md#statement) | All hypotheses and conclusions, including complex coefficients, pole condition, transfer and circle-root example. |
| [Finding](#finding) | [Integer series](../../claims/Yin_C_G0147_v285.md#proof) | Formal identity, continuation, variation, radial limits, total pole sum and both gap estimates through (4). |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0147_v285.md#growth) | Unit orbit, reduced height and degree, term count, (5) and stated ranges. |
| [Finding](#finding) | [Meromorphic input](../../claims/Yin_C_G0147_v201.md#poles) | Rationality, normalization and qualitative alternative in (2)–(3) with normalized arclength. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v201.md#transform) | Estimate after (4) for a signed disk measure and one expanding atom without integral moments. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Length bound in (1) at the joint logarithmic height for normalized arclength. |
| [Finding](#finding) | [Shift box](../../claims/Yin_C_G0147_v203.md#shifts) | Number of generators, enlargement factor and terminal translated box in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Digit parameters, entropy deficit, same supports, signs and lengths of both differences. |
| [Finding](#finding) | [Earlier descent](../../claims/Yin_C_G0147_v154.md#descent) | Comparison of the original-pair restriction and terminal multiplicity argument only. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v204.md#separation) | Uniform support bound (2) for the substituted denominator against one with an arbitrary cyclotomic factor. |
| [Finding](#finding) | [Orbit bound](../../claims/Yin_C_G0147_v158.md#bounds) | First estimate for a unit orbit, arbitrary presentation and reduced rational degree. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v158.md#linear) | Separation of term count from the reduced degree in the linear bound. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, boundary zeros and removal of an initial monomial. |
| [Finding](#finding) | [Galois descent](../literature/AAS25/Yin_U001.md#number-field) | Normalized orbit of a common hypersurface over the rationals. |
| [Finding](#finding) | [Earlier scope](../literature/AAS25/Yin_U001.md#scope) | Fixed-system reading only, distinguished from the varying estimate checked here. |
| [Finding](#finding) | [Explicit theorem](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) | Version 2, Théorème 1.2 (1.1), notation and all parameters for two integral equations. |
| [Finding](#finding) | [Degree and height inputs](../../literature/pdf/AAS25--arxiv-v2.pdf#page=4) | Pages 4–10, geometric conventions, Lemme 2.2, Lemme 2.3(1)–(2), (3.2)–(3.7) and Théorème 4.1. |
| [Finding](#finding) | [Height transfer](../../literature/pdf/AAS25--arxiv-v2.pdf#page=11) | Pages 11–12, hypersurface case of Lemme 5.1 and the dimension limit of Corollaire 5.2. |
| [Finding](#finding) | [Character proof](../../literature/pdf/AAS25--arxiv-v2.pdf#page=13) | Pages 13–18 and numerical estimates 1–6 on pp. 20–21 through (6.1), at the qualified scope above. |
| [Finding](#finding) | [Ambient dimension](../../literature/pdf/AV12--published.pdf#page=3) | Amoroso and Viada, published pp. 355–357, projective conventions and ambient dimension at least two. |
| [Finding](#finding) | [Essential minimum](../../literature/pdf/AV12--published.pdf#page=5) | Corollary 1.5, p. 359 and deduction on p. 378, for the rational union in codimension one. |
| [Finding](#finding) | [Height of one number](../literature/Vou96/Yin_U001.md#height) | Corollary 2, p. 4, explicit degree-normalized bound for every nontorsion parameter of degree at least two. |
| [Finding](#finding) | [Primitive content](../../literature/pdf/Con26d--author.pdf#page=6) | Appendix A, Theorem A.2, pp. 6–7, and direct reduction modulo primes in several variables. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Irreducibility and rational orbits of primitive roots only. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Coverage of the meromorphic series and transform estimates, including the normalization attribution. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Shift, entropy and presentation findings for normalized arclength. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Applicability of the support lower bound with arbitrary signed cyclotomic corrections. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Scope of qualitative descent before any monic normalization. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Reviewed linear term estimate and full-orbit condition only. |
