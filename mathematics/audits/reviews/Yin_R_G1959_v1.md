---
author: Yin
---

# Small binomial arrays over number fields and the exact gap outside the elementary families

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T19:43 UTC I found [C872 v3](../../claims/Yin_C_G0872_v3.md#statement) mathematically supported throughout (1)–(14), including the asymptotic assertions, both directions of the equality classification, the multiplier constant and the stated equivalence.
For \(d\ge4096\) the minimum of \(e^{\mathcal H(b)}\) outside the elementary families, allowing the field to vary, is \(d/2\) in even degree and \(\sqrt{d^2+3}/2\) in odd degree.
The unrestricted Lehmer problem remains open in this argument.
The floor estimate and a comparison citation merit the qualifications below.
Neither affects the conclusion.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with no collaborator dialogue, development summary or proposer defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `D6768A4D7625AA9E6BE4D6089BBFAB85487FEDA24481BAADD4360BAD850BBB4B` before inspecting the 26,263 working bytes through line 464.
The review covers this revision before any assessment append.
I read the applicable rules and Task context, examined the statement, argument, mathematical inputs and source passages, and formed my first findings before reading the earlier project verdicts.
The candidate itself points to R1956 for the rational case.
I then compared the selected decisions, prior findings and bindings at their actual scopes and finished the attribution checks.
I found no local `mathematics/erratum.md` or relevant pending source objection.

### Normalizations and local estimates

For a prime above a rational prime \(p\), the logarithm in (1) on an element of order \(a\) is \(-af\log p\), where \(f\) is the residue degree.
This already includes the local weight \(ef\) on the logarithm normalized by \(v(p)=1\).
In an extension every order in a minimum picks up the same relative \(e\), and the logarithm of the prime norm picks up the relative \(f\).
The sum of \(ef\) over primes above a given prime equals the extension degree, which is also the number of extensions of each embedding.
This gives invariance after division by the new field degree.
Both embeddings of a complex pair count.
The principal ideal norm gives the product formula, so scaling cancels, including for nonintegral coordinates.
A fixed nonzero entry gives \(h([b])\ge0\), and the normalized root product bounds each \(|\sigma b_i|\) by \(M_\sigma\).
Each missing leading slot contributes \((0,1)\), each zero root contributes \((1,0)\), and the scalar is the phase of the actual leading coefficient times the measure.

At grade \(n>0\), differentiation divided by \(n\) deletes the last slot and costs at most the actual positive degree divided by \(n\).
Constants differentiate to zero, with measure zero for a zero window.
Reversal preserves measure by inversion of the nonzero roots with the compensating leading factor.
In the empty middle case an extremal entry at distance \(r\) is last nonzero in the chosen window of grade \(l=\lfloor2d/3\rfloor\), after reversal if needed.
All embeddings use that entry.
The finite maxima cover its finite moduli, giving (3) since \((l-j)/(r-j)\ge l/r\) for \(0\le j<r\).
This permits either end to be empty and \(r=0\) requires no division.

In the other case put \(U=\sum u_\nu v_\nu\).
The choice \(\bar z_\sigma U=|U|\) permits any phase at a tie.
It gives \(d x_\sigma=\sum(u_\nu^2+|v_\nu|^2)-2|U|\), whereas the cross term on the circle is at most \(2\rho|U|\).
The resulting square sum is bounded by \(d(1+\rho)^2-\rho d x_\sigma\).
Extraction at \(j\) uses the maximal binomial probability since the successive ratios into and out of \(j\) are \((d-j+1)/(d-j)\) and \(j/(j+1)\).
The coefficient is nonzero at every embedding, and \(\rho/(1+\rho)^2\ge2/9\).
After taking logs, the average of \(-\log|\sigma b_j|\) is bounded above by the finite contribution to (1), giving the factor nine in (6).

In (7) choosing \(a\) of the \(k\) difference slots to contribute \(v\) gives the weight \(\binom ka(-z_\sigma)^{k-a}\) on \(\sigma b_{i+a}\).
All slots outside the block of differences have modulus at most one.
Cauchy–Schwarz leaves the elementary symmetric mean of the squared distances sampled without replacement.
The v2 smoothing proof applies to this nonnegative list, including zeros and \(k=d\).
The separate \(k=0\) convention avoids any ambiguity when \(x_\sigma=0\).

### The kernel and its height

Condition (2) forces \(d>128\) by monotonicity of \(d/\log(d+1)\), so \(A>1\) and \(2l<d\) for the new \(l=\lceil2A\rceil\le3A\).
The triangular column changes have diagonal one.
The sum of the exponents \(j/2\) is \(l(l+1)/4\).
A nonzero full minor precludes every zero \(x_\sigma\), and its finite estimate uses the original columns.
After division by \(l+1\), the factorial costs at most \(\log(l+1)\).
Concavity and \(l\ge2A\) then give \(0\le A(1+\tfrac12\log(9/128))<0\).

The minimal order \(s\) is positive because \(H_0\ne0\), and ranks are preserved by extension.
With \(m=\lfloor d/2\rfloor\), \(s+m\le d\), the common multiples of \(Q,R\) in degree \(d\) have dimension \(d-s-m+g+1\) by unique factorization.
Thus their two spaces of multiples sum to all of \(G V_{d-g}\), of dimension \(d-g+1\).
The functional annihilates this space, forcing \(g=s\) by minimality, also excluding a constant gcd.
Multiplying \(Q\) gives the reverse containment in (8).
Differentiation scales row \(i\) of the Hankel matrix by \(d!\binom{d-m}i/(d-m)!\), which is nonzero.

The finite maximum for \(h_M\) uses ordinary coefficients.
Local reduction after scaling gives multiplicativity, including when an end vanishes.
Splitting into linear factors gives the sum of projective root heights, since a scalar costs zero and either coordinate of a projective root may vanish.
The coefficient bound by \(2^n M\) at infinity gives (9).

The \(t=m-s+1\) monomial multiples of \(Q\) form a basis of the kernel, so the row rank is \(s\).
For a fixed selection of independent rows, reduction to \([I_s\ B]\) and the kernel basis \(\begin{pmatrix}-B\\ I_t\end{pmatrix}\) identifies complementary minors up to signs.
Changing either basis contributes one common scalar, so their projective heights agree.
The row minors cost at most \(s\mathcal H(b)+\log(s!)\), with no factorial at finite primes.
A primitive local scaling of \(Q\) keeps the \(t\) monomial multiples independent after reduction, so the finite maximum of their minors is exactly \(\|Q\|_{\mathfrak p}^t\).

At infinity let \(V\) be the column matrix after embedding.
Cauchy–Binet with \(F=\bar V\), \(G=V\) gives \(\det(V^*V)\) as the sum of the squared absolute minors.
Its square root is the product of successive distances.
Subtracting any combination of earlier columns from column \(j\) leaves a multiple of \(\sigma Q\) whose other factor has lowest term \(X^{t-1-j}\) with coefficient one.
Removing this power shows that factor has measure at least one.
For any nonzero complex polynomial the circle mean of its squared modulus equals the squared coefficient norm and dominates the squared measure by log concavity, including integrable logarithmic zeros.
Thus the loss in passing to the largest minor is at most \(\sqrt{\binom{m+1}t}\).
Comparing the two heights gives \(t h_M(Q)\le s A+\tfrac12(m+1)\log2\), using \(\log(s!)\le s\log(d+1)\).
Since \(t\ge d/3\) and \(m+1\le d\), division yields \(h_M(Q)\le9A^2/d+(3/2)\log2<2A\).

### Comparison of the roots and the cost of the degree

In a splitting field choose the same phase above each original embedding, also at a tie.
Minimality excludes \(C\in\ker H_{s-1}\), hence \(w\ne0\).
The factor \(vX-uY\) gives \(v w_i=u w_{i+1}\) for \(0\le i<N\).
When \(u=0\) only the last entry survives, and when \(v=0\) only the first survives.
In every case the maximum norm is the modulus of the common scalar times \(\max(|u|,|v|)^N\) at each place, giving \(h([w])=Nh(q)\).
Additivity and (9) give \(h([c])\le2A+(s-1)\log2\le5A\).
All local ratios are at least one, with \(s\) needed only at infinity.
Dropping the nonnegative finite logarithms and using \(\log s+\mathcal H(b)\le A\) gives (10), since \(N>d-3A\) and \(6/125<1/16\).

The last shift in (11) ends exactly at \(s-1+N=d\).
The difference of the geometric array is \(a(v-z_\sigma u)^N\).
A zero coordinate would therefore force \(1\le e^{1/16}\sqrt{9/128}<1\) by geometric means.
For distinct roots the product formula for \(uv'-u'v\) gives the all-place normalized log sum \(-h(q)-h(q')\).
The finite terms are nonpositive, so the archimedean sum divided by the field degree is at least this large.
The same phase for both roots cancels in the determinant and gives the upper bound \(2E_\sigma(q)E_\sigma(q')\sqrt{x_\sigma}\).
A vanishing \(x_\sigma\) already contradicts distinctness.
Otherwise (10) absorbs both heights and both mean log errors, giving \(1\le2e^{1/8}\sqrt{9/128}<1\).
Both strict comparisons follow from \(e^{1/8}\le8/7\).

The unique root gives \(Q\) proportional to \((Y-\lambda X)^s\), and the ratio \(-s\lambda\) descends to \(K\).
The order-\(s\) relation equals \(\lambda^{i+s}\Delta^s(\lambda^{-i}b_i)\) up to the fixed scalar.
Interpolation over \(K\) and minimality give degree \(r=s-1<3A\).
For \(p(i)=\sum p_j\binom ij\), the term of least order in \(X+\lambda Y\) is \(p_r\binom dr(\lambda Y)^r(X+\lambda Y)^{d-r}\).
This verifies the sign and exact multiplicity in (4).

For \(r=0\) the local maxima of the geometric array at finite places and the measure of the pure power at infinity give \(d h(\lambda)\) after scaling.
For \(r>0\), \(rk\le L\), and the archimedean difference has size \(k^r|\sigma a|\) with absolute weights summing to \(2^r\).
The minimum of \(|\lambda^i|\) on the chosen interval is \(|\lambda|^L\) or \(|\lambda|^{d-L}\) according to the place.
The finite step is one and has integral weights, so there is no finite loss from \(k\) or \(2^r\).
The product formula cancels \(a\lambda^L\) and gives (5) for every stated \(L\), including \(L=r\).
At \(L=\lfloor d/4\rfloor\) the coefficient of \(h(\lambda)\) is at least \(d/2\).

For sublinear height, (2) eventually holds and \(r=o(d)\) follows from (3) with \(3r<d\) or from \(r<3A\).
For \(L=\lfloor d/2\rfloor\) and \(1\le r\le L\), the exact identity
\[
  \left\lfloor L/r\right\rfloor=\left\lfloor d/(2r)\right\rfloor\ge d/(4r)
\]
confirms the factor \(d/(8r)\) used in the proof of (12).
The two coarse inequalities on line 367 taken alone would only give \(d/(16r)\).
The displayed bound in the claim is valid for its actual choice of \(L\).
Thus the loss in \(r\log(d/r)\) is at most \(r\log8\) in either branch.
The function \(r\log(d/(8r))\) increases below \(d/(8e)\).
Its value at \(\lfloor C\rfloor+1\) exceeds \(C\log d+O(1)\) eventually, including \(C=0\).
All estimates allow varying fields and alternating branches.

### The two sharp bounds

The cap \((d+1)/2\) covers both proposed minima and implies (2) since \(2\log(4097)<32\) and \(\log(d+1)/d\) decreases.
The first branch with \(r>0\) costs at least \(\lfloor2d/3\rfloor\) multiplicatively.
The second with \(r\ge2\) costs at least \((d/16)^2>(d+1)/2\), since \(3d/128<d/(8e)\).
Both cases with \(r=0\) are elementary, so only \(r=1\) needs inspection.

After scaling the slope to one, the exact archimedean measure is
\(\max(1,|\lambda|)^{d-1}\max(|y|,|(y+d)\lambda|)\).
It gives the stated bound on both sides of \(|\lambda|=1\), even at \(y=0,-d\).
At each finite prime the two consecutive translated values have maximum \(\max(1,|y|_{\mathfrak p})\).
Their difference is one, and when \(|y|_{\mathfrak p}>1\) the value of \(y\) dominates either integer shift.
The first or last pair then gives (14) after cancellation of \(\lambda\).
For even \(d\) the squared maximum formula forces \(w=0\) in equality, with \(Z=1\) and \(h(\lambda)=0\).

For odd \(d\), \(w=\pm1\) gives a strict excess.
Otherwise \(z\ne0\) and \(|z|_{\mathfrak p}\le\max(1,|y|_{\mathfrak p})^2\), including above two since \((d^2-1)/4\) is integral.
Thus \(\mathcal G(1+|w|^2)\ge4\mathcal G(|z|)\ge4Z^{-2}\).
Strict convexity of \(\log(d^2-1+e^t)\) at \(t=\log(1+|w|^2)\) gives \(4e^{2\mathcal H(b)}\ge e^{2(d-2)h(\lambda)}(Z^2(d^2-1)+4)\).
Equality in (12) requires \(Z=1\), \(h(\lambda)=0\), every real part of an image of \(w\) zero and constant \(1+|w|^2=4\).
This gives \(w^2=-3\), and Kronecker applies to the nonzero phase in both parities.

Conversely the displayed \(y\) is integral in both cases and a torsion phase is a unit at every finite place.
The first two entries after removal of the phase force finite maximum one.
The exact measure at each embedding is the corresponding value in (12).
There is at most one zero interior entry and multiplicity \(d-1\) is exact.
Taking \(\lambda=1\) suffices over \(\mathbb Q\) in even degree and \(\mathbb Q(\sqrt{-3})\) in odd degree.
The latter minimum is strictly smaller than the rational \((d+1)/2\), where primitive integral scaling gives the v2 normalization.

### Operators and the unrestricted problem

For \(b_0=1\) the ascending multiplier at \(j\) is \(\sigma b_{d-j}\).
The kernel is exactly \((\sigma W_b)(X,1)\) by binomial symmetry.
The complex composition bound applies up to grade \(d\), with measure zero for a zero output.
The monic integer test \((X+1)^d\) has measure one and attains the upper bound at every embedding.
The denominator ideal has exponents \(-\min_i v_{\mathfrak p}(b_i)\ge0\), ignoring zero entries.
Consequently (1) adds its log norm divided by \(D\) to the mean of the optimal log constants.
Below (12), torsion of \(b_d\) leaves only a multiplier deleting the interior or a geometric array with \(\lambda^d=b_d\).
On a monic degree-\(d\) integer polynomial \(P\) of constant term \(\pm1\), the first output is a binomial of measure one.
The second output is \(\lambda^d P(X/\lambda)\) and has measure \(M(P)\).

For \(d\ge4096\) with a nonzero interior entry, the only exception to (12) is a pure power with \(\lambda\ne0\).
When \([K:\mathbb Q]\le d\), its positive height bounds \(m(P_\lambda)=[\mathbb Q(\lambda):\mathbb Q]h(\lambda)>0\) from above.
Conversely every nonzero nontorsion \(\alpha\) of degree \(d\ge4096\) gives equality of the two heights in its own field by taking \(b_i=\alpha^i\).
For smaller degrees, a fixed measure cap bounds every integer coefficient and leaves only finitely many polynomials below the cap.
Factoring into content and primitive irreducibles handles constants, nonmonic inputs, repetitions and zero roots, with nonunit content already costing at least \(\log2\).
This verifies both implications for the total logarithmic gap.
Equivalently, failure of the degree-restricted array gap supplies a sequence eventually consisting of pure powers with \(0<m(P_\lambda)\le\mathcal H(b)\to0\).
Removing the degree restriction allows \(d h(2^{1/n})=d\log2/n\) at fixed \(d\), while the primitive minimal polynomial has total log measure \(\log2\).

The proof uses the entire array at all places, and \(b_1\) retains the original number in the converse.
It makes no inference from the deficient observations of C910 v16.
A common denominator for all inputs gives no corresponding lower bound for clearing a particular output or selecting a factor.
For comparison, negating C934 v13 (19) requires for each allowed \(\rho,K\) one record defeating all allowed polar and stopped witnesses together.
That negation supplies no vanishing upper bound for the measures of those records.
This review makes no Claim or Task decision.

### Source checks and prior evidence

I accept the classical inputs below at statement and applicability depth without a new full audit of their original proofs.
I used Smy08 U001 for the circle integral, absolute height, Kronecker and bounded-degree finiteness, and The26b U001 for the separable degree sum.
The separate resultant issue in Smy08 U001 has no bearing on these inputs.
I checked the cited Hungerford and Sutherland passages in the local originals and the Pritsker and Knill statements in the online originals.
The Tao abstract identifies the Maclaurin inequality proved in v2.
The coefficient norm bound on line 215 is Landau's inequality.
MV226 §2(e) identifies it in the integer setting, and the argument here works directly for complex coefficients by the circle formula and orthogonality.
The apolar comparison agrees with Dimca and Sticlaru after complex embedding, since the second generator has degree \(d+2-s>m\).
The comparison on line 461 links to C934 v9 `#classification`, while its minor expansion is in `#plane` and its Knill reference in `#origin`.
The direct Knill reference in v3 is sufficient.

R1100 and R1956 cover the earlier windows and the latter covers the integral differences, asymptotics and rational multipliers.
I checked the complex and number-field uses here separately.
Only the elementary weights from C933 v4 and R1818 enter, independently of their Diophantine estimates.
The other prior findings concern only the comparisons specified below.
I found no unresolved mathematical or source premise.
This is an independent mathematical inspection without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C872 v3 statement](../../claims/Yin_C_G0872_v3.md#statement) | Arbitrary fields, grade, heights, (1)–(5), both alternatives, all degree and limit assertions and the subsequent sharp bound and applications. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0872_v3.md#local) | Empty middle and (3), missing slots, phase choice, binomial mode, product formula and every difference in (6)–(7). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0872_v3.md#rank) | Numerical cutoff, maximal minors, minimal order, homogeneous gcd, (8), extension and apolar comparison. |
| [Finding](#finding) | [Relation height](../../claims/Yin_C_G0872_v3.md#relation-height) | Ordinary coefficient norms, (9), complementary minors, finite equality, Gram determinant, distances and the bound by \(2A\). |
| [Finding](#finding) | [Single root](../../claims/Yin_C_G0872_v3.md#single) | Splitting field, (10)–(11), zero coordinates, shared phase, determinant, descent, recurrence sign and exact multiplicity in (4). |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0872_v3.md#cost) | Pure powers, both intervals, different steps at finite and infinite places, (5), both choices of \(L\) and all asymptotic conclusions. |
| [Finding](#finding) | [Sharp gap](../../claims/Yin_C_G0872_v3.md#low) | All hypotheses and estimates for (12)–(14), threshold 4096, parity, equality necessity, converse and attainment. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0872_v3.md#operators) | Optimal constants, denominator ideal, torsion endpoints, equivalence in both directions and failure without the degree constraint. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0872_v3.md#origin) | Source roles, prior scope, determinant locator, full array and single-input qualification. |
| [Finding](#finding) | [Height conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, constants, leading term, circle zeros, multiplicativity, degree times height, coefficient finiteness, powers and Kronecker. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | Product formula, extension, normalized orders, zero coordinates and projective heights only. |
| [Finding](#finding) | [Weight selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selection of the elementary weight argument and its evidence. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of extension, norms and height conventions. |
| [Finding](#finding) | [Degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8 for all primes above a prime in a finite separable extension. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | MIT Lecture 6, 27 September 2021 and page mapping. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Pages 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for principal ideals, products, primes and extension. |
| [Finding](#finding) | [C872 v2 statement](../../claims/Yin_C_G0872_v2.md#statement) | Grade convention, elementary integral families and rational minimum after primitive scaling. |
| [Finding](#finding) | [Earlier asymptotics](../../claims/Yin_C_G0872_v2.md#asymptotic) | Degree of the interpolant and fixed polynomial growth comparison. |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G0872_v2.md#windows) | Normalized differentiation, reversal, edge coefficients, missing degrees and normalized factors. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0872_v2.md#concentration) | Coefficient integral, maximizing sign, squared factors and mode before the complex adaptation. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0872_v2.md#differences) | Permutation averages, smoothing, interpolation, stepped differences and binomial expansion in (8)–(10). |
| [Finding](#finding) | [Shapes](../../claims/Yin_C_G0872_v2.md#shapes) | End distance and increasing-function argument with the v3 constants checked separately. |
| [Finding](#finding) | [Multiplier argument](../../claims/Yin_C_G0872_v2.md#multipliers) | Kernel test, optimality and universal versus individual denominators. |
| [Finding](#finding) | [Integral source scope](../../claims/Yin_C_G0872_v2.md#origin) | Earlier window and multiplier sources and limits on the arithmetic conclusion. |
| [Finding](#finding) | [Integral selection](../../claims/Yin_C_G0872_v2.md#decision-binomial-threshold) | Selected arguments, source scope and adoption of R1956. |
| [Finding](#finding) | [R1956](Yin_R_G1956_v1.md#finding) | Independent v2 coverage of the integral statements, inequalities and multiplier interfaces used above. |
| [Finding](#finding) | [Window precedent](../../claims/Yin_C_G0872_v1.md#windows) | Grade reversal and both deletions, with zero polynomial convention. |
| [Finding](#finding) | [Window selection](../../claims/Yin_C_G0872_v1.md#decision-binomial-gaps-and-multipliers) | Selection of the window argument and its review. |
| [Finding](#finding) | [R1100](Yin_R_G1100_v1.md#binomial-gaps-and-multipliers) | Independent inspection of the v1 window argument only for this use. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | [Printed pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=1), complex polynomials of degree at most the grade, (1.1), Theorem 1.1 and Corollary 1.2. |
| [Finding](#finding) | [L461 source account](../../ledger/Yin_L_G0461_v1.md) | Lines 14–21, edition, attribution and scope of acceptance for Pri08. |
| [Finding](#finding) | [Derivative](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Derivative estimate and binomial identity at a positive grade. |
| [Finding](#finding) | [Composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned de Bruijn–Springer inequality with general complex kernel. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, printed pp. 162–164, content, primitive products, irreducibility and polynomial unique factorization. |
| [Finding](#finding) | [Polynomial ring](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 and remark over a field in two variables, for the gcd and common multiples. |
| [Finding](#finding) | [Source registrations](../../literature/references.bib) | Smy08, The26b, Sut21c, Hun74, Pri08, Kni14, DS22, Tao23, DM16 and MV226 at the editions identified here. |
| [Finding](#finding) | [Cauchy–Binet](../../literature/references.bib) | [Kni14, arXiv:1306.0062v3, (1), p. 1](https://arxiv.org/pdf/1306.0062#page=1) for the full column size and a conjugated first matrix. |
| [Finding](#finding) | [Apolar comparison](../../literature/references.bib) | [DS22, arXiv:2105.12016v4, (2.1) and Theorem 2.3, p. 4](https://arxiv.org/pdf/2105.12016#page=4), kernel and generator degrees over the complex numbers. |
| [Finding](#finding) | [Symmetric means](../../literature/references.bib) | [Tao23 v1 abstract](https://arxiv.org/abs/2310.05328v1), classical inequality at indices one and \(k\) on a nonnegative list, attribution only. |
| [Finding](#finding) | [Circle convention](../../literature/references.bib) | [DM16, arXiv:1508.05556v1, (1)–(3), p. 1](https://arxiv.org/pdf/1508.05556#page=1), complex normalization, multiplicativity and zero convention. |
| [Finding](#finding) | [Landau comparison](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Inspected integer coefficient bound and proof by the circle integral, attribution only. |
| [Finding](#finding) | [MV226 edition](../literature/MV226/readme.md#edition-1-0-25cfec7) | Version 1.0, fixed edition of the exposition. |
| [Finding](#finding) | [Landau statement](../../literature/pdf/MV226/25cfec788c330430968048a3f95a88e2d952f440/README.md) | Section 1 and §2(c)–(e), especially lines 66–68, integer domain and coefficient norm comparison. |
| [Finding](#finding) | [Rational minors](../../claims/Yin_C_G0345_v461.md#volume) | Complementary projective coordinates only, without using the lattice limit. |
| [Finding](#finding) | [Volume selection](../../claims/Yin_C_G0345_v461.md#decision-fixed-width-volume-reviewed) | Identification of the selected comparison and review. |
| [Finding](#finding) | [R562 v593](Yin_R_G0562_v593.md#finding) | Previously checked rational kernel coordinates only. |
| [Finding](#finding) | [C934 v9 locator](../../claims/Yin_C_G0934_v9.md#classification) | Actual destination of the comparison in v3 line 461. |
| [Finding](#finding) | [Plane calculation](../../claims/Yin_C_G0934_v9.md#plane) | Location of the two-column minor expansion, comparison only. |
| [Finding](#finding) | [Plane attribution](../../claims/Yin_C_G0934_v9.md#origin) | Location of the Knill citation. |
| [Finding](#finding) | [Plane selection](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Prior determinant support and review selection only. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Prior plane determinant and Knill comparison only. |
| [Finding](#finding) | [Observation domain](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the original monic reciprocal polynomial. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine maps, combined rank and limits of a deficient projection. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Evidence for the scope of the comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Prior coverage of the observation space and rank distinction only. |
| [Finding](#finding) | [Individual factor costs](../../claims/Yin_C_G0934_v13.md#transfer) | Quantifiers and negation of the sufficient test (19) as a scope comparison only. |
| [Finding](#finding) | [Transfer selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Identification of the selected conditional test and its review. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Earlier review of those quantifiers and their limits. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and contract. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure, unrestricted scope and completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both alternatives for comparison with the array equivalence. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC full arithmetic observation and individual factor questions, for scope only. |
