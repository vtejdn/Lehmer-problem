---
author: Yin
---

# Exterior power sums and determinant costs at a fixed positive measure window

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T22:30 UTC I found no mathematical gap or unresolved necessary source input in [Yin_C_G0917_v26](../../claims/Yin_C_G0917_v26.md#statement), lines 1–612, 40,058 bytes, SHA-256 `13B10F1C36DCBA1EE9F25FFD14E7F2AE84BA7972AE4EEC03B846937DE12EA313`.
I recommend acceptance of the stated results, including (1), (9), (11), (13), (16), (19) and (20), with the scopes below.
This finding makes no adoption or Task decision.

Yin is the human record author.
I am a separate Codex reviewer and took no part in development or repair.
I received the fixed object and review requirements without proposer discussion, defense or a prior verdict on it.
I worked through the statements, proofs, underlying arguments and source interfaces before comparing earlier project findings.
I used the following working texts of C0917 for the two principal inputs.

* [v24](../../claims/Yin_C_G0917_v24.md#statement), lines 1–246, SHA-256 `7B0ACA397C8FDEB26368A450AA372221AB422F17600FA7B2EB7C8591DFE26C42`.
* [v25](../../claims/Yin_C_G0917_v25.md#statement), lines 1–532, SHA-256 `409BF6724F7420016CE2C2B980D2D2E00BE4176BC7A7157929FDE72FA36BD6B3`.

The reasoning below checks their required assertions directly.
It distinguishes the estimates needed in the fixed window from the separate small-measure comparison in the introduction and conclusion.
The bindings concern these texts and the indicated uses, with no transfer to a changed proof.

### Quantifiers and normalization (lines 10–48)

I use [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and the [house convention](../literature/Smy08/Yin_U001.md#smy08-house).
Circle averages use probability arclength and all logarithms are natural.
For a constant-one product the total logarithmic measure is the sum of the positive log moduli of its bases, with multiplicity.
Zeros on the integration circle have integrable logarithms and zero Jensen weight.
Symmetry of the full powered list gives integral coefficients and \(m(F_j)=j\mu\) even if some powers repeat.
Here \(0<g\le\mu\).

Fix \(0<u<(\log 2)/64\) and \(0<\delta\le1\).
Take any sequence of monic irreducible integer minima of nontorsion units with all positive powers preserving degree, \(\mu_i\to0^+\) and \(g_i\ge\delta\mu_i\).
For the least dyadic \(a_i\) with \(a_i\mu_i\ge u\), eventually \(\mu_i<u\), \(a_i\to\infty\), and the previous dyadic level gives \(u\le a_i\mu_i<2u\).
At level \(q\) the powered measure lies in \([qu,2qu)\).
For each of \(C=\mathcal D,\mathcal S\) the asserted conclusion is
\[
  \max_{\substack{q=2^k,\ k\ge0\\q\le1/\delta}}\frac{C_{q a_i}(P_i)}{q a_i}\longrightarrow\infty .
\]
A failure gives a single subsequence with a common finite upper bound at every \(q\in\mathcal Q_\delta\).
All admissible sets are nonempty and the integral costs are nonnegative, so a separate choice within one of each infimum suffices.
The level used for the contradiction may depend on the subsequence.
In general this gives no separate divergence assertion for each level and requires no minimizer.

Write \(G^j=F_j/F_{2j}\) with \(G(0)=1\) for dyadic \(j\).
The [full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) is coefficientwise, including at the bad primes for the polynomial.
Indeed the powering map on coefficients is coordinatewise Frobenius modulo \(p\) by integral symmetric functions.
For congruent integer vectors modulo \(p^s\), \(s\ge1\), the differences of the \(p\)-th powers and of the remaining terms divisible by \(p\) gain a digit.
Starting at the prime-free part of the exponent gives v25 (16).
Equivalently apply [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) to the integral companion matrix raised to that prime-free part, then reverse.
Thus \(F_j/F_{2j}\in1+2jz\mathbb Z[[z]]\).
In the expansion of \((1+p^{r+1}Z)^{1/p^r}\) for \(p^r>1\), \(Z\in z\mathbb Z[[z]]\), the coefficient multiplying \(Z^l\) has valuation \(l-v_p(l!)\ge1\) for \(l\ge1\).
At other primes the recursive divisor is a unit.
This checks the [witness-one specialization](../../claims/Yin_C_G0858_v4.md#root-test) of [PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010#page=1), with order one immediate.

Hence the determinant pair has quotient \(((A/B)G(-z)/G(z))^j\) and sum of the two log measures \(M=6j\mu\).
Formal inversion and successive removal of constant-one binomials preserve integrality of the root and its Euler exponents.
A base of largest modulus \(\exp(2jg)\) from \(F_{2j}\) cannot also occur in the denominator unless two conjugates have opposite \(2j\)-th powers.
That would identify their \(4j\)-th powers, forbidden by the degree assumption.
The lower power and torsion have smaller modulus.
This proves nonvanishing for every correction as in [v22](../../claims/Yin_C_G0917_v22.md#power).
If \(g=\mu\), take \(\delta=1\).
A Salem minimum has just one exterior conjugate, with a singleton fiber at every power.
Galois transitivity carries this property to every conjugate.

### Reflection, interpolation and the exterior test (lines 50–209)

The coefficient of \(-b^{-1}\log R\) is \(\sum\epsilon_\gamma\gamma^n/(bn)\).
Expansion of the formal binomials gives \(Je\), with \(d\) indexing the harmonics in the divisor sum.
For the [linear factors](../../claims/Yin_C_G0909_v7.md#coefficients) the positive Fourier coefficient of the logarithmic modulus is \(-\gamma^n/(2n)\) on the closed base disk, using the square-summable radial limit on its boundary.
Outside, reflection replaces the base by \(1/\bar\gamma\) and adds a constant.
This gives the sign and factor two in (2), including common factors, and conjugation symmetry makes the coefficients real.
The [log maximum identity](../../claims/Yin_C_G0147_v199.md#height) gives
\[
 \|w_s\|_1=\frac2b(2h_s-m_s(X)-m_s(Y))\le4h_s/b
\]
since both constants are one.
After scaling, undoing the damping multiplies the reflected inverse power by \(e^{2sn}\) for \(u_\gamma>s\).
For \(0<u_\gamma\le s\) the new exterior difference vanishes.
These two cases give (4) including equality at the threshold.

At scale \(N\) the compact cutoff symbols with exponential parameter in \([0,1]\) have common bounds on support, supremum and variation of the derivative, including the jump at zero.
Their sampled second differences have absolute sum \(O(1/N)\), giving kernel bound \(O(\min(N,1/(N\|x\|_{\mathbb T}^2)))\) off zero and bounded integral.
For \(v\le0\) the Poisson law with parameter \(e^v\) has mass one, including its limit at \(v=0\).
Translation by \(-\theta_\gamma\) contributes \(e(n\theta_\gamma)\).
The endpoint in (4) is at most \(s\) and the summed lengths are at most \(2M\), so subtracting that correction from the undamped list yields (3) through \(2N\) with an even real representative.

At the \(T\)-th occupied index \(N_T\), the exponents of \(R\) are \(be_n\), so the count in v24 is exactly \(T\).
For \(b\ge(1+M_0)(1+T)^2\), v24 (1) divided by \(b\) and (3) bound the cost through \(N_T\) independently of \(T\).
Add \(H_0\) before choosing \(T>C(H_1)\) from v25 (7), then fix the threshold on \(b\).
Integrality gives sum at least \(T\), a contradiction.
With fewer than \(T\) occupied indices the same radial estimate at \(N\) gives the bound through \(2N\) for \(c\), and v25 (7) bounds the initial absolute sum.
The empty list causes no difficulty.
For the approximate version choose the tolerance and the possibly larger support bound from v25 (9) at the same \(H_1\) in both applications.
Only the prefix of \(e\) through \(N\) is used up to this point.

Subtract from the exact representative of \(c\) the columns with coefficients \(e_m\), \(m\le N\).
Each [column](../../claims/Yin_C_G0147_v130.md#coordinates) is represented by \(-2\log|1-e(mx)|\), of fixed integrable norm.
Every proper divisor at \(n\le2N\) is at most \(N\).
Thus the residual after adding \(r_n\) is exactly zero through \(N\) and \(e_n\) thereafter through \(2N\), even in the approximate version.
The latter entries must be integral to conclude (7) with integers throughout.

For \(|n|\le N\) the two modulations of the Poisson law in (8) give \(e^{vN}e^{-v(N\mp n)}\).
For \(1\le n\le N\), integration from zero to \(u_\gamma\) recovers the difference of radial powers divided by \(n\).
The total norm after translation and signs is at most \(2\sum(e^{Nu_\gamma}-1)/(bN)\).
The exponential of \(-2\pi i\sigma\) in the convolution algebra converges absolutely with norm at most \(\exp(2\pi\|\sigma\|_{\rm TV})\).
Its coefficients are \(e(-\widehat\sigma(n))=e(r_n)\) on the tested interval.
Evaluation at \(-x\) gives (9) for all complex weights, with no loss from a mean term.

For \(G_*>0\), the increasing secant slope of the exponential gives the stated majorant.
The floor in the proposed \(N\) is eventually positive uniformly for \(G_*\le M_0\).
At \(x=\log b+\log\log b\) the factor \((e^x-1)/(bx)\) equals \((\log b-1/b)/(\log b+\log\log b)\le1\) eventually.
Smaller \(NG_*\) only improves this.
If there are no exterior bases the list and its cost vanish and the formula dividing by \(G_*\) is unused.
Cyclotomic corrections change neither exterior datum.
A nonzero test polynomial has positive supremum, and a bounded subsequence of normalized infima would give a single bound in (9) for all its lists.
This proves the exterior-only implication without a house-fraction bound.

### The bilateral constraint and varying steps (lines 211–318)

Multiplication by \(e(-N_i x)\) before pushing forward by \(x\mapsto h_i x\) gives the coefficient at \(N_i+l h_i\), with no dilation of mass.
For weak sequential compactness one can split the real and imaginary parts into four positive measures, pass to limits of their bounded masses and use [Wal18, §7.2, Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) on the normalized nonzero pieces.
Zero limiting masses contribute nothing.
Because \(h_i=o(N_i)\), each fixed shifted index eventually lies in the prescribed interval and those with \(l\le0\) are in its first half.
The integer limits on this one subsequence give (12), including \(k_0=0\).
For \(l=-m\) the coefficients \(-v_{-m}\) decay as a polynomial times \(B^{-m}\).
The averages of \(\widehat\eta(-m)e(-mx_0)\) pick out the mass at \(x_0\) by dominated convergence of the normalized geometric sums.
They tend to zero.
No absolute continuity or decay on the positive side is required.

For a polynomial of degree \(a\) at \(\lambda\), the highest derivative term in \(P_\lambda(z\,d/dz)(1-\lambda z)^{-1}\) has numerator with value \(a!\) times the leading coefficient at \(z=1/\lambda\).
Its pole has order \(a+1\).
Other distinct terms and the holomorphic Cauchy transform do not affect it.
On \(|z|<1\) every positive component of the transform has positive real part unless it vanishes.
The principal square root has real part at least its modulus divided by \(\sqrt2\), giving the bound \(\sqrt{2m_0}\) on the half moment by averaging at the origin.
The four parts, subadditivity and concavity as in [C0147 v201](../../claims/Yin_C_G0147_v201.md#transform) give a uniform positive logarithmic mean.

I checked [Can63, p. 362](../literature/Can63/Yin_U001.md#bounded-characteristic) and [Theorem 1, p. 365](../literature/Can63/Yin_U001.md#cantor-rationality).
The mean criterion applies to the holomorphic transform.
Adding a rational function stays in the field of quotients of bounded holomorphic functions, so the meromorphic \(K\) qualifies.
Its Taylor series at zero has integral coefficients at every order, although it can have radius less than one.
Cantor gives rationality.
Fixed degree bounds and denominator constant one give rational linear equations from the vanishing tail.
A basis of the augmented rows yields a rational solution since a complex one exists.
For the reduced primitive denominator \(D\), \(DK\) is a polynomial with integral coefficients and Bézout gives \(c/D\) integral as a series for some nonzero integer \(c\).
Reduction modulo each prime divisor of \(c\) uses that \(\bar D\ne0\) in the power series domain.
Division and repetition with multiplicity give \(1/D\) integral and \(D(0)=\pm1\).
This also matches [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134) after normalization.

For \(|\xi|=1\) the kernel multiplied by \(1-r\) has modulus at most one and tends to zero except at \(e(x)=\xi\).
Absence of atoms therefore rules out a boundary pole of the rational sum, since the finite rational part \(V\) is regular there.
The reversal of \(D\) up to sign is monic integral.
Every conjugate of an inverse interior pole is an inverse pole by reduced rational coprimality.
None has modulus one, and the expanding conjugates are among the distinct bases of \(V\).
The minimal polynomial is separable, giving \(0<m(\beta)\le d_*\log B\) regardless of pole orders.

I checked the theorem in [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [Dim19 v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1).
If \(d_*\log B<(\log2)/8\), then \(M(\beta)<2^{1/8}<5/4<\theta_0\), the last comparison following by evaluating \(x^3-x-1\).
Here \(M(\beta)\) denotes multiplicative measure.
Since \(|\beta|>1\), Smyth gives a reciprocal minimum.
There is no self-inverse root, so \(d\) is even and at least two, and exactly \(d/2\) roots expand with common modulus \(B\).
The polynomial is monic irreducible, noncyclotomic and has constant one.
Dimitrov gives \(d\log B\ge(\log2)/4\).
The [accepted Annals abstract](https://annals.math.princeton.edu/articles/22975) gives the same implication by inversion of a small root.
Thus \(m(\beta)=(d/2)\log B\ge(\log2)/8\), proving (11).
The [earlier two-circle calculation](../../ledger/Yin_L_G0462_v311.md#spread) is consistent with this argument.

For (13), the absolute mass of each summand before division is \(e^{N_i u_\gamma}-e^{-N_i u_\gamma}\le2(e^{N_i u_\gamma}-1)\).
The bound on \(h_iG_{*,i}\) keeps all supports in one compact annulus away from zero.
With \(n=N_i+l h_i\), subtracting the proposed moment leaves per occurrence the numerator
\[
 \bar\gamma^{-N_i}(\gamma^{l h_i}-\bar\gamma^{-l h_i}).
\]
Its modulus is bounded by \(2|l|h_i u_\gamma e^{|l|h_iG_{*,i}}\) also for negative \(l\).
Division by \(b_i n\) and summation give the stated error, tending to zero for each fixed \(l\).
Now \(N_i/n\to1\), and all fixed Laurent monomials are continuous on that annulus.
The first three bounds of (5) and the bounded exterior cost supply (7).
For a nonzero limit with finitely many distinct atoms on one circle of radius \(B>1\), the moments of orders zero through one less than the number of atoms cannot all vanish by Vandermonde.
This proves the claimed test with \(d_*\) the number of nonzero atoms after aggregation.
The finite atomic hypothesis here means finite support.
Bounded variation alone gives no such finite list or nonzero limit.

### Level selection, first crossing and completion (lines 320–462)

Pass simultaneously to limits \(a_i\mu_i\to v\in[u,2u]\) and \(g_i/\mu_i\to\kappa\in[\delta,1]\).
The largest modulus at \(2a_i\) tends to \(B_0=e^{2v\kappa}>1\).
Above a fixed threshold \(1<t<B_0\) there are at most \(2a_i\mu_i/\log t\) bases, contained in a common compact disk.
After fixing their count and taking limits there is at least one top point.
All others are separated below \(B_0\), including those never selected.
Counting multiplicities, \(r\log B_0\le2v\), hence \(r\le1/\kappa\le1/\delta\).

Under invariance by the \(q\)-th roots of unity all points within any one fiber of the power map have equal multiplicities.
Negation symmetry of the image therefore makes each fiber and the fiber over its negative equally populated, giving invariance by the \(2q\)-th roots.
An orbit of a nonzero point has the full group size.
Doubling must stop at \(q\le r\), and the signed top list then has a nonzero aggregate and at most \(2r/q\) distinct limiting bases.
The sign in (2) gives \(1-(-1)^n\) for the unrotated \(F_{2j_i}\) and its negative rotation.
The lower-power log maximum tends to \((\log B)/2\), where \(B=B_0^q\).
Since \(q\) is now fixed, the other powers retain a positive separation too.
One can choose \(0<\zeta<\beta=\log B\) as in the draft.

For the general crossing lemma the monic product annihilates each sequence even with repeated bases or zero aggregate coefficients.
The constant coefficient stays away from zero, so both companion matrices and inverses converge.
If there are \(s\) distinct surviving points, powers \(1,\ldots,s\) give the Vandermonde matrix multiplied by their nonzero diagonal.
Thus the initial block has a nonzero limit.
For any \(0<\varepsilon<\beta\), the fixed inverse limit has powers bounded by \(C(1+h)^m e^{-\beta h}\) by the finite binomial formula on each Jordan block.
Choose \(h_0\) with \(C(1+h_0)^m<e^{\varepsilon h_0}\).
Continuity transfers the strict norm inequality for that one power, and division by \(h_0\) gives (17) with uniform remainder factors.
There is no uniform diagonalization of the approximants assumed here.

For \(0<\tau<1\), taking \(0<\varepsilon<\beta\tau/(1+\tau)\) suffices for both strict inequalities.
The early upper bound is \(O(b_i^{1-c})\) for some \(c>0\).
At the later index the block norm is \(\gg b_i^{1+c'}\) for some \(c'>0\), by applying (17) back to the initial block.
It exceeds any fixed multiple of \(b_i(n+m)\) eventually.
The possible \(m-1\) extra indices have no effect on the asymptotic in (16).
The \(m\) entries directly preceding \(N_i\) are bounded by \(b_i N_i\), and \(m\) forward steps bound the entire crossing block at that scale.
Going backward now costs at most a constant times \((N_i/n)e^{-\beta(N_i-n)/2}\) after normalization.
The upper half sums geometrically and the lower half contributes \(O(N_i(1+\log N_i)e^{-\beta N_i/4})=o(1)\).

A normalized crossing block therefore has a convergent subsequence with first entry of limiting modulus at least one.
For each fixed integer \(l\) the new first entry comes from \(T^l\) on this same limit vector, with scalar correction \(N_i/(N_i+l)\to1\).
In a block \(\lambda I+D\) with nilpotent \(D\), the terms are \(\lambda^{l-k}\binom{l}{k}D^k\) up to the nilpotence index, also for negative \(l\).
After combining equal bases and removing zero polynomials this gives the required nonzero bilateral list.
Vanishing on all even indices, for example, would not invalidate the block argument.

The selected inverse powers cost at most \(m/(b_i n)\).
For the rest the integrated exponential over \([-u_\gamma,u_\gamma]\) costs at most \(2u_\gamma e^{nu_\gamma}\) before division by \(b_i\).
Through \(N_i+C\) the summed error is
\[
 O_m((1+\log N_i)/b_i)+O_{\beta,\zeta,C}(M_i b_i^{-\zeta/\beta+o(1)})=o(1).
\]
The bound uses total log mass with multiplicities and permits arbitrarily many lower bases.
Consequently the list \((r_{i,n})_{n\le N_i}\) has bounded absolute sum and its real even Fourier polynomial costs at most twice that sum.
Now (5) gives (7), and (18) transfers every fixed shift at step one, preserving the nonzero limit.
The exact contradiction is
\[
 d_*\log B\le(2r/q)q\log B_0\le4v\le8u<(\log2)/8.
\]
Multiplicity is essential in the mass estimate and distinctness in the pole estimate.
Equality at the upper endpoint for \(v\) is harmless.
The last strict inequality would be lost at \(u=(\log2)/64\).

### Compatible parity rows (lines 464–498) and the radial comparison

I checked [v25, lines 457–528](../../claims/Yin_C_G0917_v25.md#targets) and [v20, lines 108–472](../../claims/Yin_C_G0917_v20.md#determinant) at the integral row interface.
Write \(L_i,R_i\) for the two constant-one entries before multiplication.
Removing a common monomial from nonzero \(U,V\) preserves the four costs.
The triples \((UL_i,VR_i,W_i)\) are then nonzero at zero, and every minor is up to sign \(UV(L_1R_2-R_1L_2)\).
Its order is \(J=g_*+k\), with \(g_*\ge1\) the unmultiplied order and \(k=\operatorname{ord}_0(UV)\).
The six-entry cost is \(S_0=M+2m(U)+2m(V)+\sum_i\mathcal M(W_i)\le M+2S\).

I verified the area normalization for both the row estimate and v24.
[Ahl35, §§7 and 21, (B₁), pp. 162 and 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) uses area with multiplicity divided by base area and simple interior counts.
[Zhang v1, §1, Theorem A, (1.1)–(1.2), pp. 3–4](https://arxiv.org/pdf/2307.04623#page=3) gives area \(4\pi\) for the unit sphere.
I use this normalization independently of the extra \(\pi\) in the area display in [Lin, Chen and Zhang v2, p. 2](https://arxiv.org/pdf/2305.13526#page=2).
A nonconstant meromorphic map past a closed disk gives the required open branched map with finite fibers and finite spherical boundary length.
For either fixed triple \(0,\infty,\pm1\), writing \(n\) for its distinct count in the enlarged disk, the normalized area satisfies \(S(r)\le n+k_0 L(r)\).
The metric \(2|dw|/(1+|w|^2)\) gives \(L(r)^2\le8\pi^2rS'(r)\).
When \(S(d)>n\), integration of \(S'/(S-n)^2\) gives \(S(d)-n\le8\pi^2k_0^2/\log(1+\eta)\) at enlargement \(1+\eta\).
This also works up to exact doubling by integration from below.
A constant map has area zero.

For the three nondegenerate cross pairs, two applications pay two determinant counts.
For the third I checked the choice in [v20 (8)–(9)](../../claims/Yin_C_G0917_v20.md#local).
The two row areas on \(4E\) are bounded by \(O(1+n_0(64E))\) using \(0,\infty,-1\).
The log Euclidean norm has Riesz measure equal to normalized area plus the smaller orders at common zeros, by differentiation and factoring.
After harmonic normalization on a circle of radius between \(3d\) and \(4d\) avoiding zeros, the Green kernel is dominated on \(\tfrac14 E\) by \(\log(8d/|z-w|)\), of integral \(O(d^2)\) per source.
Thus a common point has combined loss \(O(1+n_0(64E))\).
Two entries in each triple are at least half the largest in modulus, so distinct columns can be chosen.
The radius \(2d\) Jensen disk there stays in the normalization disk and has weight at least \(\log(8/5)\) on \(E\).
This bounds one area without charging the determinant.
The disk identities agree with [the cited Riesz and Jensen formulas](../../claims/Yin_C_G0345_v904.md#area) with measure \(\Delta/(2\pi)\).

On the cylinder the common-zero weights cost \(O(S_0)\) by Jensen.
Substitution \(z\mapsto z^a\) multiplies \(J\) and divides the chosen depth by \(a\), preserving \(Js\), means and summed distinct nonzero weights.
It bounds the contribution from depths at least \(1/2\) by two per pair using the mean at \(1/4\).
The center density \((t-3s/4)/(\pi\eta^2t^2)\) gives lower factor \((1-\eta)^2/(1+\eta)^3\) on \((v-s)_+\) through depth \(1/2\).
At enlargement \(\rho\) the upper factor on \((v-s/2)_+\) is \(\rho^2(1+\rho\eta)^2/(1-\rho\eta)^3\).
These follow by containing and inscribing disks of centers of radii \(\rho\eta v/(1-\rho\eta)\) and \(\eta v/(1+\eta)\), respectively.
The determinant factor at \(\rho=1+\eta\) thus tends to one.
The fixed enlargement \(64\) is used only for row zeros.

For \(s\le1/J\) the shallow centers \(t\le16/J\) cost \(O_\eta(1+\log(1/(Js)))\).
For deeper disks remove centers near a denominator zero.
Dividing by the [common analytic majorant](../../claims/Yin_C_G0147_v199.md#separation) gives two bounded functions, including with circle zeros by reflection and the integrable linear logarithms.
For a pair whose difference or second member vanishes to order at least \(J/2\), Schwarz gives \(2e^{-(v-s)J/2}\) for the corresponding normalized quantity.
The loss at the denominator exceeds \(Jt/16\) on angular fraction at most \(\min(1,16W(s)/(Jt))\), costing \(O_\eta(1+\log(2+W(s)))\) on integration against \(dt/t\).
Here \(W\) sums the chosen pair means and the nonzero constants in the first entries have modulus at least one.
On the other disks Harnack multiplies the loss by at most three on \(2E\).
For \(\eta<1/512\), \((1-2\eta-1/16)/2-3/16>1/4\), so the quotient differs from zero or one by at most \(2e^{-Jt/4}\).
Cauchy's estimate makes the area \(O(e^{-Jt/2})\), integrable at bounded cost.

Dividing the triples at zero by a common nonvanishing column makes corresponding entries agree through order \(J-1\).
An order at least \(J/2\) transfers to both rows and the pair in each row uses just its own three entries for the three values.
An identically zero member costs nothing and uses only the other member's mean.
In either case twice the chosen maximum controls the row.
There is no determinant count in this branch, so absorbing the logarithm for each row and adding the two bounds controls the cross products.
Otherwise at most one column has positive order and the matching orders removed from each pair sum to less than \(J/2\).
Each pair now has equal nonzero integral constants.
Jensen on each difference at \(s/2\), using its nonzero integral initial coefficient, bounds the common distinct count by \(W(s/2)/3+\log2+1/2\) after averaging.
Thus \(2(1+O(\eta))/3<3/4\) for a fixed sufficiently small enlargement parameter.
Absorbing \(\log(2+W(s))\) at cost \(W(s)/8+O_\eta(1)\) leaves contraction factor less than \(6/7\).
Iteration at \(s/2^i\) is valid for each fixed tuple by finite \(W(0)\), and the geometric sum with linear loss \(i\log2\) is uniform.
Reinsertion of monomials decreases the means.

Finally \(s=\min(1/N,1/J)\) gives \(m_s(UV)\ge-ks\ge-1\).
Monotonicity and \(\log(1/(Js))=\log^+(N/J)\le\log^+(N/g_*)\) give the required bound
\[
 h_{1/N}(L_1R_2,R_1L_2)\ll1+M+S+\log^+(N/g_*).
\]
In particular it holds for \(N<g_*\) and uses no small-measure or root hypothesis.
In (19) the pair is reversed, retaining the full products.
Compatibility inverts the integral root of the correction, and the same \(G(-z)/G(z)\) supplies the remaining root.
Both the exterior list and \(M\) are unchanged.
Since \(b_i=j_i\) and \(N_i\asymp\log j_i\), the logarithmic loss is \(o(j_i)\).
Equation (3), prefix interpolation of \(r\), v25 (7) and column subtraction give (7) and the same contradiction.
No bound on \(m(X-Y)\) from the four costs is needed or obtained.

### Prime powers (lines 500–578)

Here \(j\mu\) itself is in \([u,2u)\).
The two full powers have different measures, so their torsion-corrected difference is nonzero even with degree loss.
The congruence at \(j=p^k\) gives \(R_0=F_j/F_{j/p}\in1+jz\mathbb Z[[z]]\).
The coefficients of \(-zR_0'/R_0\) are multiples of \(j\), hence so is \(na_n\) by inversion, which suffices for \(p\nmid n\).
The corrections add integral Euler entries after root extraction.
For bounded primes the smaller order \(b=j/p\) has all entries integral by the valuation calculation above.
Its correction class contains that for \(b=j\), and \(b\asymp j\to\infty\).
For primes tending to infinity take \(b=j\).
A bounded normalized cost subsequence always has a further subsequence of one of these two types.

Now \(M=(j+j/p)\mu\), the leading log modulus tends to \(v\kappa>0\), and the other power has limiting upper log modulus at most half this.
Positive top multiplicities cannot cancel.
The same crossing and error estimates work with \(m=r\), giving \(d_*\log B_0\le r\log B_0\le v\le2u<(\log2)/8\).
Full prefix integrality suffices when \(b=j/p\) in the bounded-prime case or \(2N_i<p_i\) in the growing-prime case.

For general growing primes the row substitution \((X,Y),(1,1)\), \(U=1,V=-1\), produces \(X-Y,0\).
The preceding upper estimate gives \(O(b)\) at the crossing since \(N\asymp\log b\).
Consequently \(\ell\) has a bounded representative \(\rho\) through \(N\).
The translation average selects multiples of \(p\) and uniform lifting by \(h\) sends the coefficient at \(m\) to \(hm\), zero elsewhere.
Both operations preserve reality and evenness and contract variation.
The series for \(\rho'\) costs at most \(2/(1-1/p)\le4\) times the original norm.
For \(n=p^s m\), \(p\nmid m\), terms with higher lift vanish and lower lifts are killed by the projection.
The surviving value \(p^{-s}\ell_m\) equals \(Je'\) at \(n\) because precisely the divisors containing the full \(p^s\) survive in its sum.
This restores the harmonics required by v25 (7).
Merely deleting multiples in the Fourier list would not give that identity.

Subtract the bounded initial columns of \(e'\) from the representative of \(c\).
At every undeleted index up to \(2N\) the divisors are all undeleted, so (7) holds there.
Diagonal extraction stabilizes divisibility for all fixed shifts on one subsequence.
Two eventually missing shifts would have fixed nonzero difference divisible by unbounded primes.
The density at the sole possible exception has finite norm and Fourier transform supported just at that index, also if it is zero or negative.
Its sign in the draft makes the corrected integer zero and leaves all other coefficients and the exterior limit unchanged.
This restores the entire input (12), proving (20).
The proof gives no full order-\(j\) root at the multiples and no order-\(j/p\) conclusion for unbounded primes.

### The one-quotient bound used at arbitrary endpoints

I reconstructed [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) for \(X,Y\) as in (5).
For \(D=X-Y\) the nonzero-root Jensen cost is \(Z_D=m(D)-\log|[z^{\operatorname{ord}_0 D}]D|\), between zero and \(m(D)\) for these integer inputs.
The Euclidean mean differs from \(h_s\) by at most \(\tfrac12\log2\).
The same area identity and substitution as for the rows apply with \(N\) multiplied by the substitution order.
The occupied positions are multiplied by that order with exponents unchanged.

At depth \(u\) use disks of radius \(u/100\) and integrate centers against \(du\,dx/u\).
For a point at depth \(v\), the allowed depths at enlargement \(\rho\le4\) range between \(v/(1+\rho/100)\) and \(v/(1-\rho/100)\), with angular length at most \(2\rho u/100\).
This gives upper weight \(O(v)\), and a disk of centers of radius \(v/200\) gives lower weight \(\gg v\) for \(s\le v\le1/2\).
The union of all disks charged by the local three-value estimate therefore costs \(O(M+Z_D)\) in counts, apart from the center measure.
In particular common factors are covered and the origin never enters.

Write \(T=1+t_N\) and \(W=\sum_{n\le N}|d_n|\) for the actual exponents of \(R\).
With \(B=(C_0T(1+W))^4\) in v24's notation, the initially selected depths cost \(O(T\log(2B))\).
In each of at most \(T\) gaps the next order \(J\), including the terminal \(N+1\), satisfies \(Ju>B\).
The fitted binomial product \(R_j\) leaves a difference of order at least \(J\), even if it is identically zero.
Its extra factors cost at most \(W\log2\) in the log maximum and have no zeros inside.
The normalized pair is bounded by one and its difference by \(2e^{-J(v-s)}\).
The angular mean of the denominator loss is at most \(h+W\log2\).
Centers near zeros charge the same original \(Y\) once.
For loss exceeding \(Ju/16\) the integrated center cost per gap is at most \(32\pi(h+W\log2)/B\).
Elsewhere the Harnack bound \(3Ju/16\), \(v\ge0.98u\) and \(s<u/(4B)\) give relative error at most \(2e^{-Ju/2}\).
Cauchy's estimate and comparability of \(1+|R|^2\) and \(1+|R_j|^2\) give the model area plus \(O(e^{-Ju})\) up to absolute factors.

For \(j>0\) the disks used for the model have depth at most \(\Delta=2/(Bn_j)\).
Subtracting Jensen at depths zero and \(\Delta\) gives weight \(\min(v,\Delta)\), which dominates the required truncated weight.
The squared norm of the change of a binomial logarithm is \(\tfrac12\sum_{k\ge1}(1-e^{-kn\Delta})^2/k^2\ll n\Delta\), by splitting at \(1/(n\Delta)\).
The log Euclidean norm is Lipschitz in the two individual log moduli with each partial derivative in \([0,1]\).
This costs \(O(W/\sqrt B)\) per gap, also with negative exponents.
The empty model costs zero.
In v24 (10) the \(Th/B\) term can therefore be absorbed with fixed \(C_0\) large, and \(TW/B,TW/\sqrt B\) are bounded.

For the other absorption I checked [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient).
If \(G/F=1+c z^a+O(z^{a+1})\), the coefficient at \(a\) of \(B_F B_G z(\log(G/F))'\) is \(ac\) since the two reflecting factors have constant one.
After division by \(a\) the contribution from those factors has weights \(1-2j/a\) and costs at most \(e^{M'}\) by Parseval, where \(M'\) is the scaled pair measure.
The outer term pairs twice the log difference with a Fejér mean of supremum at most \(e^{M'}\), costing \(2e^{M'}(2H-M')\) for pair mean \(H\).
Unit factors with zero base permit unequal degrees.
At \(n_j\) the scaled discrepancy has modulus at least \(e^{-1}|d_{n_j}|\), \(M'\le M\) and \(H\le h+W_{j-1}\log2\).
Thus \(1+h+W_j\le(1+4e^{1+M})(1+h+W_{j-1})\).
Taking logs gives \(T\log(2B)\ll T^2(1+M)+T\log(2+h)\).
For any fixed multiplier the last term is at most \(h/2+O(T^2)\) after adjusting the constant.
This yields the required absolute bound, including \(t_N=0\), without a loss depending on the sizes of the gaps.

### The finite interpolation input in v25

I checked [v25, lines 54–235](../../claims/Yin_C_G0917_v25.md#finite) through the finite steps of [C0147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) and [v211](../../claims/Yin_C_G0147_v211.md#inputs).
Only the following finite information is used.
For \(H=1+H_0\), choose \(L\) sufficiently large that \(H\le L^{1/4}/(\log L)^3\) and stop, if possible, at the \(t=\lfloor e^{L/32}\rfloor\)-th nonzero integer entry.
All subsequent estimates are uniform in that endpoint \(N\).

* Subtraction of the mean of the smooth cutoff of the interpolating measure gives exactly \(f=2\Re S_NE\), of norm \(O(H)\) in \(L^1\).
  Reality and evenness supply the negative frequencies.
  With \(A=\max|a_n|\), the full quadratic norm of \(Ja\) after zero extension of \(a\) is at most \(2tA\) by summing columns.
  In Möbius inversion the distinct indices \(n/d\) and \(\sum_{d>t^4}d^{-2}\le t^{-4}\) give tail at most \(2A/t\), while the rest costs \(O(HL)\).
  Thus \(A\ll HL\).
  For \(s\) occupied entries, summing dilates through \(t^4\) and then the column tails costs \(O(A\sqrt s L)\) in quadratic norm.
  This gives \(\|f\|_2\ll H\sqrt t L^2\).
  Applying the positive-frequency cutoff to the measure gives \(W_m\) of norm \(O(H)\), no negative or zero terms, and only first harmonics from the last half through \(m\).
  The earlier columns cost \(O(A\sqrt{t_{m/2}}L)\), sufficient for (4) on the whole half-line.
* For consecutive blocks of sizes \(b_j=(1+t_{m/2})\lceil L^{12}\rceil^{j+1}\) the signed averages have supremum at most one and norm \(b_j^{-1/2}\) in \(L^2\).
  Keeping the mean and doubling the negative spectrum of their absolute values gives real parts \(|P_j|\) and quadratic norms at most \(\sqrt{2/b_j}\).
  Poisson smoothing and the Lipschitz bound for \(\exp(-z)\) on the right half-plane preserve the nonpositive spectrum of the damping factors in the limit.
  The sum of damped tests has supremum at most \((1-e^{-1})^{-1}\) by telescoping.
  The main pairing loses \(O(L^{-2})\), and the damping error is bounded by \(O((A\sqrt{b_j}+L^4\sqrt{1+t_{m/2}})/\sqrt{b_{j+1}})=o(1)\) since at most \(2b_j\) occupied entries have appeared.
  The last block needs no damping.
  Frequencies above \(m\) never enter.
  Thus there are \(O(H)\) complete blocks, giving (5) after including the unfinished block and taking six integer halvings.
  This checks the adaptation of [JKS24 v2, Notation 2.7 and Lemmas 2.8–2.11, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11) independently of the phase discrepancy in Lemma 2.11(1).
* The [prime reciprocal estimate](../../claims/Yin_C_G0147_v134.md#divisibility) follows by partial summation from [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one with error exponent three.
  Thus \(\|K_Z\|_{r\to r}\ll\log(2Z)\) for \(r=1,2\).
  On the plateau Möbius cancellation retains harmonics with all prime factors above \(Z\).
  With \(Z=t^4\), cutting again by \(\chi(2n/N)\) leaves the tapered integer list at \(L^1\) cost \(O(HL)\) including an \(O(A/t)\) tail.
  Test divisibility by powers of distinct primes, each with a nonzero interior entry failing just that test.
  Random retention yields the polynomial weighted by \(v^{\#\text{failed tests}}\) on the allowed sets via contractive divisibility projections.
  Truncation above \(\lceil10\log_2(2t)\rceil\) on \([0,1/2]\) costs \(o(1)\) and preserves the derivative at zero.
  Substitution \(v=(1-\cos\theta)/4\) bounds that derivative by \(O(HL^4)\) by summing squared frequencies.
  Taking differences for arbitrary signs and using second and fourth moments bounds the number of such tests by \(O(H^2L^8)\), since a witness gives norm at least one for each single-failure polynomial.
  For the short contributing divisors \(1<d\le t^3\) a maximal coprime subfamily supplies such tests via the full prime powers in \(n\).
  The union of all their primes has size \(O(H^2L^9)\) and meets every short divisor.
  The long terms use at most \(t\) entries.
  Thus the two sieve errors through \(N/4\) are \(O(HL/t^2+H^3L^{11}/Z)\), below \(L^{-70}\) at \(Z=y=L^{100}\) and \(e^{-80X}\) at \(Z=Y=e^{100X}\), \(X=L^{1/4}\).
  No gap outside the plateau is assumed.

For the remaining finite contradiction put \(U=K_y f,\ V=K_Y f,\ M'=C_0H\log L,\ B=e^{10000X^2},\ R=e^X\), using v211's scales.
Thus \(2\|U\|_1\le M'\), \(\|U\|_2\ll M'\sqrt t L^2\), \(\|V\|_1\ll HX\).
These are the same \(f\) and sieves on the full circle.
The even extension of \(a\), zero at zero, now applies on both signs.
The interior set \(S_0\) through \(N/64\) has size \(s\) with \(\log(t/s)\ll H\log L\) and \(\log s=L/32-o(L)\).

* On \(S_0\) the coefficients of \(U\) have modulus at least \(7/8\).
  Pairing with their phases and interpolating \(L^{4/3}\) between \(L^1,L^2\) gives energy at least \(s^3/K\) with \(K=4(M')^2\max(1,\|U\|_2^2/s)+2\).
  In [v208's extraction](../../claims/Yin_C_G0147_v208.md#energy) the popular sums number at most \(2Ks\) and the graph density is at least \(\alpha=1/(2K)\).
  A random neighborhood has expected squared size at least \(\alpha^2s^2\) and expected number of pairs with fewer than \(\alpha^2s/100\) common neighbors at most \(\alpha^2s^2/100\).
  Maximizing squared size minus fifty times that count and pruning leaves \(|A|\gg s/K\), with \(\gg\alpha^5s^3\) four-edge walks per selected endpoint pair.
  The four sums specify a difference and, with one endpoint pair fixed per difference, the whole walk.
  Hence \(|A-A|\ll K^9s\).
  The minimum growth ratio under adding \(A\) among nonempty subsets of \(-A\) is \(O(K^{10})\).
  Each translate of the minimizing set added to a union of earlier translates increases the sumset by at most that ratio times the number of new points, by minimality on the overlap.
  This yields doubling \(K_1\ll K^{20}\).
  Sampling on a sufficiently large prime cyclic group keeps the sums distinct and gives Fourier algebra norm at most \(M'\) by the Riemann sums of \(|U|\), with factor \(1/p_0\).
* I checked [San20 v5](../literature/San20/Yin_U001.md#local-regularity), Lemmas 2.4, 3.5, 3.7, 3.8, 4.2 and Propositions 7.1 and 8.1.
  Write \(l=\log(2K_1)\ll M'\).
  Intersecting the small-doubling system with centered shifts of size \(<\lambda N/B^2\) adds bounded dimension and \(O(\log B)\) to the log cover by quarter-interval translates.
  The density estimate for every supported probability survives intersection.
  At \(\delta=\kappa=1/(128M')\), \(p_*=\lceil500X\rceil\), the local error and translation error are at most \(1/128\) and \(1/64\).
  The combined error is below \(1/32\).
  Including dilation, the log cover costs
  \[
     O(\log B+(M')^4(\log L)^5+X(M')^3(\log L)^3)=o(L)
  \]
  since \(M'\ll X/(\log L)^2\).
  Hence the symmetric shift set has at least \(\exp(L/32-o(L))\) elements, each of size \(<N/B^2\).
  This uses no global near-integrality theorem.
* Rounding the smoothed function on \([-N/5,N/5]\) is unambiguous by the interior error for \(U\).
  A disagreement with the shifted \(a\) has probability at most \(4^{-p_*}\) by the local moment.
  The density lower bound \(\exp(-O(l\log(2l)))>4^{-p_*}\) on a translate meeting \(A\) gives a nonzero rounded value inside \([-N/32,N/32]\).
  The translation bound preserves rounding.
  By symmetry, Bézout sums of the shifts can be reordered toward the target, with overshoot at most \(N/B^2\).
  This proves constancy modulo their positive gcd \(h\) on \([-N/8,N/8]\).
  The size bound gives \(J=\lfloor N/(100h)\rfloor\ge e^{L/40}\).
  For each progression there of step \(h\) and length at least \(N/(300Bh)\), translation loses at most \(600/B\) in relative size.
  Thus the two average errors against the nonzero integral periodic function are at most \(L^{-69}\) and \(e^{-79X}\), and its support \(S\) has size at most \(2t/J\) by disjoint progressions.
* Inverting the intervening factors by absolutely summable geometric series gives \(U=\sum D_k V/k\) over integers supported on primes in \((y,Y]\).
  For each permitted squarefree \(d\le R\) isolate **all** \(d\mid k\) before truncation, obtaining \(D_dU/d\).
  The reciprocal tail past \(B\) is \(O(e^{-100X}(\log Y)^{\exp(1)})\) by weighting with exponent \(1/\log Y\).
  Even paying \(d\|V\|_1\) gives \(o(1/d)\).
  Splitting \(dx+jh\) modulo \(k\le B\) on contributing classes yields quotient progressions of step \(h\) and length at least \(\lfloor J/k\rfloor\ge N/(300Bh)\) in \([1,N/8]\).
  For \(d\nmid k\) each primitive character sums to zero over a common period against the \(k\)-periodic replacement.
  The total errors are \(O(d e^{-79X}\log Y+L^3d^2B/J)=o(1/d)\).
  The reserved term uses the \(U\) error times mean absolute Ramanujan sum at most \((1+d/J)L^4\).
  Its complete mean gives a factor \(\varphi(d_2)/d_2\) for \(d_2=d/(d,h)\) and the commuting projections \(I-P_p\) for \(p\mid(d,h)\) by the Chinese remainder theorem.
* The order-\(p\) subgroups form a direct sum even for nonsquarefree \(h\).
  Revealing its coset and then coordinates of a uniform point of \(S\) bounds the sum of the mean log fiber sizes by \(\log|S|\le L\), since conditioning on more coordinates decreases entropy.
  At most \(L^{11}\) primes have mean log fiber size exceeding \(L^{-10}\).
  For the others above \(y\), squared projection loss relative to the squared norm is at most \(L^6(1/p+L^{-10}/\log2)\), using integrality and maximum \(L^3\).
  Summing over at most \(X/\log2\) factors gives \(o(1)\).
  The absolute sum is bounded by the squared norm for integer entries, so some representative gives the lower bound \(1/(2d)\) including for \(h=1\).
  Removing small-prime parts from the harmonic sum leaves \(\gg X/\log L\).
  Squares, exceptional primes and \(2^{\omega(d)}>L^4\) cost \(o(1)\) by \((1+X)(\sum_{n>y}n^{-2}+L^{11}/y)+(1+X)^2/L^4\).
  Removing one costs one.
  Reduced fractions are \(R^{-2}\)-separated, so at most one kernel costs one and all others together cost \(O(R^4/J)\).
  Thus \(X/\log L\ll\|U\|_1\ll H\log L\le X/(\log L)^2\), impossible for large \(L\).

This contradiction bounds the occupied count, after which the triangular inequality at each occupied index gives the absolute-sum bound \(H_0(2^t-1)\) in v25 (7).
For (9) there, truncate at \(T>C(H_0+1)\), giving preliminary weight \(W_*\le(H_0+1)2^T\) for error at most one.
The sets of bounded integer combinations grow at most polynomially in their coefficient radius, so some uniformly bounded radius has relative growth at most \(1+\delta\) over the next \(D\) steps.
The squared normalized sum gives a positive mass-one kernel, with overlap at least \(1-\delta\) for each of the first \(D\) harmonics and at most \(|Q_k|^2\) frequencies.
The residual quadratic norm on the prefix is bounded by \(2\delta W_*+W_*/\sqrt D+|Q_k|\varepsilon\), each term at most \(1/10\) by the successive choices.
Reflecting the residual costs at most \(3\sqrt2/10<1\) in variation, contradicting (7).
The bound is independent of positions and needs no continuation of the list.

### Source qualifications for the finite argument

I checked the quantitative points raised in [R1516](Yin_R_G1516_v1.md#source-checks-and-limits), [R1517](Yin_R_G1517_v1.md#finding) and [R1527](Yin_R_G1527_v1.md#finding) against San20 v5, pp. 18, 22, 25–30 and 31–37.
The following details matter for using the stated estimates.

* In Proposition 7.1 nested annihilators have disjoint new layers of relative mass \(\gg\delta\), so there are \(O(1/\delta)\) increments and the squared fractions sum to at most one.
  The dimension before dilation in (7.6) times \(O(\log(2/\delta))\) per step fits the claimed log cost at \(\kappa=\delta\).
* For Proposition 8.9 the upper bound \(K^{2r_{i+1}}\) can replace the actual growth ratio in the numerator logarithm defining \(m_i\).
  It still controls (8.5), while \(|A+S_i|/|A|\le K^{2r_i+1}\) in Proposition 8.8 yields log cost \(O(s^2r_{i+1}^3\log^3(2K))\) in Sanders's notation.
  These costs sum geometrically.
  Iterating \(\log(2L_{i+1})\le\log2+\sqrt{\log(2L_i)}\) gives bounded final logarithms for \(r\asymp\log(2\log(2K))\).
  Thus \(m\asymp sr\log(2K)\), and even \(K^{6(m^2+1)r}\) costs \(O(m^3/s)\) in the logarithm for Corollary 8.6.
* The printed threshold with \(m_G((l+1)X)\) on p. 34 does not imply the tail bound on p. 35.
  The recorded threshold \((1-\epsilon)m_G(lX)\) does, by Parseval, with factor \((1-\epsilon)^{2k-2}\).
  Lemma 5.4 then uses \((l-1)X,X\) with growth at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) suffices for (8.6).
  Taking \(k=\lceil C d^3\log(2d)\rceil\) with \(C\) large gives (8.8) by (8.7) and the half-modulus bound on the spectrum.
  Averaging the log covers over \(J+1\) scales handles \(J=0\) too.
* In the application of Lemma 8.4 the translate \(S=x+X\) need not lie in the stated smaller Bohr set.
  On p. 37 positivity gives \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\) for any such positive-mass restriction.
  The density has mass one and conjugate norm at most \(e\) for \(p=2+2\log(1/\mu(S))\), sufficient for the Hölder and support argument.
  Since \(l+1\le m\), the resulting set lies in \((2r+2)(A-A)\subseteq4r(A-A)\), sufficient for (8.1) with density at least \(K^{-(8r+1)}\).

These qualifications preserve the two required propositions at the parameters used here.
I accept their stated interfaces with those checks and make no full audit of Sanders's paper.

### The comparison with a shrinking powered measure

For the contextual use of [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) I also checked its passage from the moving radius to the finite estimates.
The surviving nontorsion divisor forces infinitely many occupied entries, since a finite Euler list would give only torsion divisors.
For \(M\le e^{-L}\) reflect the two scaled polynomials at \(0\le s\le1/N\).
Write \(H=1+b^{-1}\|\log|P/Q|\|_1\) for the scaled polynomials \(P,Q\), and suppose \(H\le\Psi(L)\) as in v25.
The product \(D\) of the two constant-one reflecting factors has supremum at most \(e^M\), \(\|D-1\|_{H^2}^2\le e^{2M}-1\) and \(\|D-1\|_{H^4}\ll M^{1/4}\).
For the outer logarithm \(g\) normalized by \(-1/b\), splitting its zero-mean real data into positive parts and using \(\Re J^{2/3}\ge |J|^{2/3}/2\) for each right-half-plane transform gives \(\|g\|_{H^{2/3}}\ll H\).
The derivative of the germ \(-b^{-1}\log(P/Q)\) multiplied by \(D\) is \(Dg'+(B_P B_Q'-B_Q B_P')/b\), analytic on the disk.
The localized derivative estimate follows by cutting the nonnegative spectra through \(2m\) before multiplying.
The symbol \(2x_+\eta(x)\) acts on the real data and \(\phi(x)e^{smx}/x\) recovers the band with uniform constants since \(sm\le1\).

For the primitive \(V\), [Pau16, Theorem 1.3, (1.1) and §5.1](https://arxiv.org/pdf/1312.0727#page=12) gives the upper estimate for \(\int UW'\) at \(W(0)=0\), \(1/q=1/p+1/r\).
The one-variable radial derivative cancels the integration divisor.
Use \((p,r,q)=(2,2/3,1/2)\) for \(D-1,g\) and the two inner terms with differentiated factors centered at one.
This gives \(O(\sqrt M H)\) in \(H^{1/2}\) for \(V-g\).
For \(D-1,E_s\), germ agreement through \(N\), \(\|E_s\|_{H^4}\ll tA\) by integrability of the fourth logarithmic power, and \((4,4,2)\) give quadratic error \(O(M^{1/4}tA)\).
Undamping the coefficients through \(N\) costs at most \(e\).
The inversion absorbs \(O(L e^{-7L/32}+1/t)\) times \(A\), so the band estimates supply v25 (4).

[PRW22, §2, Theorem A after (2.4)](https://link.springer.com/article/10.1007/s12220-022-00888-1) applies at \(p=1/2\), derivative order three, with the shifted symbol \(\chi(x-2)\) on \(z^{2N}(V-g)\).
The support is compact in \((0,\infty)\) and the monomial preserves the Hardy norm by radial monotonicity.
The exceptional measure is \(O(M^{1/4}\sqrt H)\), so the integral lost there is \(O(tA M^{1/8}H^{1/4})=o(1)\).
Elsewhere the real cutoff costs \(O(H)\) by the boundary data and the quadratic error.
The even undamping multiplier has uniformly bounded derivative variation.
Thus v25 (3) follows under the contradicted small-norm hypothesis.
The log maximum identity gives \(h_{1/N}\gg b\Psi(L)\) since \(\Psi(L)\to\infty\).
At that same endpoint v24 charges only \(t\) occupied entries, and \((1+t)^2\le4b^{1/16}\) for \(L\le\log b\), so (2) follows.
For the rotated pair \(L=\min(\log j,\log(1/(6j\mu)))\) tends to infinity if \(j\to\infty\) and \(j\mu\to0\).
At fixed \(u\) this comparison alone gives only a constant when applicable.
No smallness of this type entered the fixed-window argument.

### Arithmetic controls and extent of the implication (lines 580–612)

I checked the [v23 construction](../../claims/Yin_C_G0917_v23.md#statement) for the asserted comparisons.
For \(L=\lfloor N\log\log N/20\rfloor\) and \(\eta=3/(2N)\) the truncated zero-free seed cancels the first \(2L\) terms.
The remaining circle factor in the reciprocal completion has strictly increasing argument in its Blaschke quotient of winding \(2h-2\).
It gives \(h-1\) simple compact trace roots, with the other trace \(2\cosh\eta\).
The squared log error in (5) there tends to zero since \(4L\eta\le0.3\log\log N\).
For fixed seed and large \(r\) a multiple of \(h\), Ked07 at fixed modulus \(h\) supplies more than \(Lr\) distinct primes.
The orders of the torsion blocks are divisible by their own large primes, so they are disjoint, simple also modulo \(h\) and give a simple root modulo three using \(3\nmid s\).
Thus the trace \(Q\) is squarefree modulo \(h\) and \(Q'\not\equiv0\bmod3\).

The trace lift is unit triangular.
The mesh \(h3^{-v_0}\le h n^{-6}\) leaves choices outside the \(n\) forbidden intervals of length \(2n^{-3}\) and allows the separate fractional coefficient at \(2L+1\).
Distances of order at least a constant times \(n^{-4}\) between distinct torsion trace nodes and the \(n^{-3}\) separation from the other compact roots permit disjoint radius-\(n^{-6}\) intervals.
Inverting \(Q'\) modulo \(Q,h^2\) and using the coprime condition modulo three permits the prescribed weight with supremum at most \(6nh^2\) on the compact interval.
The perturbation after division by \(Q\) costs at most \(6h^2n^{-12}\) at the endpoints by the simple partial fractions.
It preserves the signs there.
The trace is Eisenstein at \(h\) after clearing \(3^v\), with exact denominator since \(H\equiv Q'\not\equiv0\bmod3\) in v23 (10)–(12).
A compact real embedding makes the quadratic discriminant negative, so the reciprocal lift is irreducible.
The single exterior root gives all-power degree preservation as above and \(1<N\mu<2\) by the order of choices.

For the corrected costs in v23, the integral of the one-third power of the divided perturbation is \(O(h^{2/3}n^{-16/3})\) using the two circle distances and Cauchy–Schwarz.
With \(r\) chosen after the seed, \(P/C-(1+z^{2h})\to0\) in probability.
The fixed law of \(|1+z^{2h}|\) has no atom at zero and integrable negative logarithm.
The positive log error is uniformly integrable by v23 (6), (19)–(20), and the signed mean is \(\mu\), giving the asserted \(L^1\) convergence.
Powering multiplies this error by at most \(j\) in norm, with model norm bounded by \(\gcd(2h,j)\|\log|1-z|\|_1\) and gcd at most two for \(j\le L/2\).
After division by the two torsion factors the sum costs \(O(1)+o(1)j\) uniformly there, with lower bound \(\log2\) from its constant.
Thus the indicated fixed multiples of \(N\) have cost \(o(N)\).
The gcd formula for the powered blocks gives the formal compatibility.

Over \(\mathbb Z_{(2)}\) the squaring identity still gains a digit, but \(2N/3^a\) can be arbitrarily small at the real place.
The v24 charge \(Z_D\) includes the initial coefficient, and [v22 (3)](../../claims/Yin_C_G0917_v22.md#comparison) charges denominators when the rows are cleared.
There is no global integer guarantee from the local congruence.
Agreement of \(P,C\) through \(2L\) passes to their powers through \(\lfloor2L/j\rfloor\), hence to the corrected pair through \(\lfloor L/j\rfloor\).
At \(j=N\) this is \(O(\log\log N)\), shorter than the logarithmic crossing for a single fixed expanding limit.
This specifies only guaranteed agreement.
The first later failure is unspecified, \(N\mu>1\) is outside the initial window, and the primitive integer normalization adds \(v\log3\).

For an appended binomial the multiplicity at power \(j\) is \(f=(m,j)\) at each of the \(m/f\) bases.
If \(j\nmid m\) then \((m,2j)=f\) for dyadic \(j\), and otherwise both multiplicities are divisible by \(j\).
Signed binomial expansion and rotation therefore give a quotient \(H^j\) with \(H=C/D\) a quotient of constant-one cyclotomic products.
If the two added factors in the determinant are \(T_1,T_2\), then \(D^jT_1=C^jT_2\).
Given old corrections \(A,B\), the new ones \(AD,BC\) multiply the old difference by this common measure-zero factor.
Conversely multiplying a new difference by \(D^j\) gives \(T_2\) times the old-base difference with corrections \(AC,BD\).
This verifies absorption in both directions.
For [v23's reducible control](../../claims/Yin_C_G0917_v23.md#reducible) the traces \(3-r,7-3r,47-7r\) have pairwise differences of order \(r\).
The uncorrected adjacent determinant already has linear coefficient of magnitude twice the trace difference, so its log measure grows at least as \(\log r-O(1)\) by Jensen.
The common-target comparison gives the stronger row cost there.
Removing the torsion contribution leaves the fixed quadratic and bounded corrected costs at the indicated powers.

If all fixed dyadic \(q\) have linear upper bounds along the same shrinking sequence, any subsequence with \(g/\mu\ge\delta>0\) contradicts the finite maximum theorem, separately for either cost.
An exterior count \(r_{\rm ext}\) satisfies \(r_{\rm ext}g\ge\mu\), so \(g/\mu\to0\) forces that count to infinity.
The phase selection then lacks a uniform bound from (14).
A test ratio merely unbounded gives a diverging subsequence, sufficient to obstruct a uniform linear bound.
Divergence along the entire sequence in the exterior criterion requires the stated limit there.

For the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination), removing zero roots and factoring below \(\log2\) gives a positive-measure unit factor of no larger measure by the leading and constant coefficient bounds.
In [C0231 v1, (17)–(19)](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), extensions of a given embedding of \(\mathbb Q(\alpha^n)\) give the same modulus.
Their product gives the relative norm with positive total log measure divided by the remaining field multiplicity.
Each replacement strictly lowers degree, preserves units and terminates with all powers of full degree.
Smyth supplies reciprocity for sufficiently small measures.
This is an existence reduction.
A uniform linear upper construction on a subsequence at the intermediate scales would contradict v25.
The needed upper comparison, a general diffuse-case test and both alternatives of unrestricted Lehmer remain open here.

### Evidence and limits

I compared the pertinent arguments or bindings of [R1543](Yin_R_G1543_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding) after the independent derivations.
Their v24 and v25 proof digests match those above.
After assessments were appended, I checked that the first 14,112 bytes of v24 and the first 35,016 bytes of v25 still reproduce the respective proof digests.
For the older inputs I compared [R1162](Yin_R_G1162_v1.md#finding), [R1514](Yin_R_G1514_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1523](Yin_R_G1523_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R1497](Yin_R_G1497_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding), [R1527](Yin_R_G1527_v1.md#finding) and the Sanders checks identified above at their actual scopes.
My conclusion rests on the indicated mathematical passages without assuming that older findings bind all current bytes.
The shift in [C0914 v17](../../claims/Yin_C_G0914_v17.md#profile), the exterior convention and convolution in [C0917 v18](../../claims/Yin_C_G0917_v18.md#moments), and the [prime projection](../../claims/Yin_C_G0909_v11.md#rotation) supply comparisons or elementary mechanisms checked directly here.
Their larger conclusions are unnecessary.

I find the substantive sources adequately identified for the uses reviewed.
The graph and growth steps agree with the Tao and Petridis locators in [C0147 v208](../../claims/Yin_C_G0147_v208.md#energy).
For the Ramanujan and conditional entropy identities I used the source comparisons in [R1527](Yin_R_G1527_v1.md#finding), with Tot12b and MT10 now in the bibliography.
These four arguments are established locally.
I accept the external estimates at statement, normalization and application scope with the selected proof checks above.
In particular I used the original Cantor, Smyth and Dimitrov statements, the primary inspections for the scalar Jensen and prime-count estimates, and the recorded disk potential formulas.
I did not re-audit entire external proofs, determine priority, compute effective thresholds or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v26 statement](../../claims/Yin_C_G0917_v26.md#statement) | Entire fixed statement, normalization, nonvanishing, independent infima, every parameter and quantifier in (1), Salem case, row variant and limits. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed occurrences, formal and Fourier coefficients, scaling, kernel norms, conjugation and (2)–(4) for all endpoints. |
| [Finding](#finding) | [v26 prefix](../../claims/Yin_C_G0917_v26.md#prefix) | (5)–(7), both uses of finite interpolation, dependence and order of choices, approximation, exact column removal and integrality ranges. |
| [Finding](#finding) | [v26 exterior criterion](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulation (8), cost, convolution, every weight in (9), floor, vanishing log radii and implication for corrected determinants. |
| [Finding](#finding) | [v26 shift](../../claims/Yin_C_G0917_v26.md#shift) | (10)–(12), weak limits, negative tail, atom exclusion, pole orders, bounded characteristic, rational and integral reduction, conjugates and exact lower constant. |
| [Finding](#finding) | [v26 varying step](../../claims/Yin_C_G0917_v26.md#varying-step) | Variation, compact annulus, both signs of the shift, error and normalization in (13), finite atomic limit and nonvanishing. |
| [Finding](#finding) | [v26 doublings](../../claims/Yin_C_G0917_v26.md#doublings) | Subsequence choices, top separation, multiplicities, dyadic orbits, (14)–(15), signed list, root and mass of the selected pair. |
| [Finding](#finding) | [v26 crossing](../../claims/Yin_C_G0917_v26.md#crossing) | General recurrence lemma (16)–(17), nonminimal blocks, collisions, uniform inverse estimate, first index, summability and all integer shifts. |
| [Finding](#finding) | [v26 window](../../claims/Yin_C_G0917_v26.md#window) | Summed error in (18), unbounded lower lists, prefix cost, step one, distinct poles, endpoint and complete proof of (1). |
| [Finding](#finding) | [v26 rows](../../claims/Yin_C_G0917_v26.md#rows) | Full statement and proof of (19), compatibility, common multipliers, zero sums, reversal and unrestricted radial endpoint at the crossing. |
| [Finding](#finding) | [v26 primes](../../claims/Yin_C_G0917_v26.md#primes) | Both exponent regimes in (20), arbitrary prime growth and degree loss, congruences, projection and restoration, deleted multiples and exceptional index. |
| [Finding](#finding) | [v26 controls](../../claims/Yin_C_G0917_v26.md#controls) | Rational and reducible examples, exact guaranteed lengths, torsion absorption, same-sequence implications, diffuse limit, conditional reduction and unresolved scope. |
| [Finding](#finding) | [v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | (1) at both arbitrary integral endpoints and the role of the initial coefficient in its complex variant. |
| [Finding](#finding) | [v24 area](../../claims/Yin_C_G0917_v24.md#area) | Three values, doubling, common zeros, Jensen weights and substitution. |
| [Finding](#finding) | [v24 disks](../../claims/Yin_C_G0917_v24.md#disks) | Center measure, overlap, counting and selected depths. |
| [Finding](#finding) | [v24 gaps](../../claims/Yin_C_G0917_v24.md#gaps) | Fitted products, terminal index, majorant, bad centers and relative error. |
| [Finding](#finding) | [v24 models](../../claims/Yin_C_G0917_v24.md#models) | Boundary comparison, Parseval and area for signed exponents. |
| [Finding](#finding) | [v24 conclusion](../../claims/Yin_C_G0917_v24.md#conclusion) | Scaled first coefficient and both absorptions, including no occupied index. |
| [Finding](#finding) | [v25 statement](../../claims/Yin_C_G0917_v25.md#statement) | Hypotheses, normalization and (1)–(2) as used for the dyadic comparison. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | (3)–(6), all required v210 and v211 steps, one-sided pairing and the contradiction with no tail assumptions. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Kernel bound and (7)–(8) with arbitrary mean and uniform endpoint. |
| [Finding](#finding) | [v25 approximation](../../claims/Yin_C_G0917_v25.md#approximation) | (9) including uniform growth, harmonic tails and conversion to exact interpolation. |
| [Finding](#finding) | [v25 radical](../../claims/Yin_C_G0917_v25.md#radical) | Analytic primitive, localization, two Hardy estimates and absorption for the small-measure comparison. |
| [Finding](#finding) | [v25 real cutoff](../../claims/Yin_C_G0917_v25.md#real) | Exceptional set, even multiplier and radial lower bound. |
| [Finding](#finding) | [v25 determinant](../../claims/Yin_C_G0917_v25.md#determinant) | v24 at the occupied endpoint and the additional restriction on the logarithmic parameter. |
| [Finding](#finding) | [v25 dyadic](../../claims/Yin_C_G0917_v25.md#dyadic) | Orientation and scale in (14), small versus fixed powered measure, unit descent and sufficient intermediate-scale test. |
| [Finding](#finding) | [v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) for full powers and root extraction only. |
| [Finding](#finding) | [v25 row comparison](../../claims/Yin_C_G0917_v25.md#targets) | Upper estimate (19) and its transfer through line 528 at every endpoint for distinct products, including a zero form. |
| [Finding](#finding) | [v5 first coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound in (1) for the scaled inputs of v24 with unequal degrees allowed. |
| [Finding](#finding) | [v18 exterior list](../../claims/Yin_C_G0917_v18.md#moments) | Signed exponential integral and change to the normalization in v26. |
| [Finding](#finding) | [v18 convolution](../../claims/Yin_C_G0917_v18.md#contradiction) | Variation and transform of the exponential series, with the negative sign used in v26. |
| [Finding](#finding) | [v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) | Pair means, order and normalization of the two integral triples before the variable-radius argument. |
| [Finding](#finding) | [v20 area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7) including normalization, distinct fibers and radius integration. |
| [Finding](#finding) | [v20 local choice](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), loss potentials and coefficient two on the determinant count. |
| [Finding](#finding) | [v20 radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | Assumptions of (10)–(12), precise leading factor and dependence on depth. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common orders and preservation by substitution. |
| [Finding](#finding) | [v20 averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16) and determinant enlargement. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), loss, exceptional centers and integration. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | High and low order cases, (18), contraction and zero entries for integral rows. |
| [Finding](#finding) | [v22 convention](../../claims/Yin_C_G0917_v22.md#statement) | Zero forms, four costs and the compatible torsion hypothesis. |
| [Finding](#finding) | [v22 comparison](../../claims/Yin_C_G0917_v22.md#comparison) | Scaling and arithmetic role of clearing factors in the controls. |
| [Finding](#finding) | [v22 powers](../../claims/Yin_C_G0917_v22.md#power) | Root and surviving divisor in (5) for negation, and the integral norm requirement. |
| [Finding](#finding) | [v22 Euler factors](../../claims/Yin_C_G0917_v22.md#euler) | Formal recursion and divisibility at the actual powers. |
| [Finding](#finding) | [v23 rational family](../../claims/Yin_C_G0917_v23.md#statement) | Properties 1, 2 and 4 used as controls, including the seed, trace construction, lift and choice of parameters. |
| [Finding](#finding) | [v23 powered targets](../../claims/Yin_C_G0917_v23.md#targets) | Boundary convergence, rotation costs and dyadic compatibility. |
| [Finding](#finding) | [v23 local agreement](../../claims/Yin_C_G0917_v23.md#residues) | Lines 529–545, local powers, guaranteed length and obstruction to the integral comparison. |
| [Finding](#finding) | [v23 fixed measure](../../claims/Yin_C_G0917_v23.md#reducible) | Trace discrepancies and cost comparison at powers one, two and four. |
| [Finding](#finding) | [C0147 v95](../../claims/Yin_C_G0147_v95.md#primes) | Coprime-index divisibility mechanism extended directly to the full prime power. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial Fourier coefficients, signed expansion and divisor inversion. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation and leading coefficient of the prime reciprocal sum. |
| [Finding](#finding) | [C0147 v199](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) at a scaled radius. |
| [Finding](#finding) | [C0147 v199 majorant](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic domination for the normalized pairs, with boundary zeros. |
| [Finding](#finding) | [C0147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Positive components, half moment and positive log means. |
| [Finding](#finding) | [C0147 v201 denominator](../../claims/Yin_C_G0147_v201.md#poles) | Primitive integral denominator argument at lines 70–75 only. |
| [Finding](#finding) | [C0147 v208 energy](../../claims/Yin_C_G0147_v208.md#energy) | Graph extraction and minimal-growth estimate through (3). |
| [Finding](#finding) | [C0147 v210 analytic](../../claims/Yin_C_G0147_v210.md#analytic) | Reflection, right-half-plane estimate and localized products as applied in v25. |
| [Finding](#finding) | [C0147 v210 Hardy estimates](../../claims/Yin_C_G0147_v210.md#hardy) | (8), both exponent triples and single logarithm norm. |
| [Finding](#finding) | [C0147 v210 prefix](../../claims/Yin_C_G0147_v210.md#prefix) | Harmonic truncation, shifted cutoff and first moment comparison. |
| [Finding](#finding) | [C0147 v210 occupancy](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided damping from (12) and the interior count. |
| [Finding](#finding) | [C0147 v210 witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | Taper, contractions, derivative and signed-moment bounds. |
| [Finding](#finding) | [C0147 v210 sieve](../../claims/Yin_C_G0147_v210.md#sieve) | Covering primes and errors on all interior indices. |
| [Finding](#finding) | [C0147 v211 inputs](../../claims/Yin_C_G0147_v211.md#inputs) | (2)–(3), occupancy and common underlying polynomial in the finite implication. |
| [Finding](#finding) | [C0147 v211 energy](../../claims/Yin_C_G0147_v211.md#energy) | Extraction and finite group transfer. |
| [Finding](#finding) | [C0147 v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Sanders parameters, intersection, small shifts and logarithmic costs. |
| [Finding](#finding) | [C0147 v211 period](../../claims/Yin_C_G0147_v211.md#period) | Rounding, integer gcd, progressions and support bounds. |
| [Finding](#finding) | [C0147 v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Exact regrouping in (14), errors, characters and main term in (13). |
| [Finding](#finding) | [C0147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy, exceptional primes and projection losses. |
| [Finding](#finding) | [C0147 v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | Orders, separation and final contradiction. |
| [Finding](#finding) | [C0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected linear factors and normalization only. |
| [Finding](#finding) | [C0909 v11](../../claims/Yin_C_G0909_v11.md#rotation) | Rotation average for a single prime, with restoration and the moving deletion argument verified in v26. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full power congruence and small-measure unit reduction. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one witness for prime-power roots. |
| [Finding](#finding) | [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), decreasing degree and total measure in the existence reduction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability Haar convention. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, boundary zeros and removal of the initial monomial. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Compact probability limits applied to normalized positive parts. |
| [Finding](#finding) | [Can63 convention](../literature/Can63/Yin_U001.md#bounded-characteristic) | Quotient definition and holomorphic mean criterion on p. 362. |
| [Finding](#finding) | [Can63 theorem](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 on p. 365 for the meromorphic series with integral Taylor coefficients. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold, exceptions and reciprocal minimum. |
| [Finding](#finding) | [House and Dim19](../literature/Smy08/Yin_U001.md#smy08-house) | House normalization and the degree-dependent bound in the reciprocal two-circle case. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the prime sum and fixed modulus for v23. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#local-regularity) | V5 finite regularity estimates, exact scales and selected source qualifications specified above. |
