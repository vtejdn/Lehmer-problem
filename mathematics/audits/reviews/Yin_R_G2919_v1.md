---
author: Yin
---

# Independent review of the discriminant comparison across prime power levels

## Finding

At 2026-12-30T16:53 UTC I found no mathematical gap in the full statement and argument of [C933 v241](../../claims/Yin_C_G0933_v241.md#statement) at SHA-256 `02556484A947CF57FBEFD50A297EC9B6BFC40008E0B6E3B21D0AE35EE056D72E`.
The comparison retains exactly the resultants specified in (2).
The two tests for stronger bounds give necessary conditions, and the existence of shrinking inputs remains open.

Sheng Yin is the record author.
I acted as a separate reviewing agent in a fresh context and took no part in developing the proof.
The assignment supplied the fixed candidate, the broader objective, the requested checks and background on earlier adoptions.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld.
I then checked the relevant decisions, earlier findings and local source evidence.
I used no development dialogue, drafts or author defenses.
This review covers the whole intermediate argument and its direct interfaces and makes no Task decision.

### Partition and the available deficit

The groups of roots of unity of orders dividing \(p^i\) are nested, so intersecting fibers are nested and a largest fiber exists at every nonzero root.
Galois conjugation preserves maximality and the level.
The distinct images are nontorsion algebraic units, giving monic integral \(U_i\) with unit constant term.
A full fiber among the images would increase the level.
Measure zero would force modulus one throughout a layer and bounded integral coefficient lists under every positive power, hence torsion.
Each lift divides the logarithmic modulus by the number of lifts, so the positive measures sum to \(\mu\).
For a squarefree monic polynomial \(V\) of degree \(e\) with unit constant term, multiplying absolute derivatives gives \(\log\Delta(V(X^p))=pe\log p+p\log\Delta(V)\).
Iteration preserves \(E_i\), and the ordered cross differences count each resultant twice.
The remaining degree terms give \(nH(\theta)\), proving (1).

In C933 v238 (1) the nontorsion fraction is one for \(T\) and for each \(U_i\).
Since \(\mu_i\le\mu\), the absolute additive loss is absorbed simultaneously by half the logarithmic term for large \(L\).
This gives \(c=1/200\) and settles \(M\le cL\) by nonnegativity of the resultants.
Otherwise \(E_i\ge M\eta_i^{-1/3}\), so every \(i\ne i_0\) contributes at least \((1-2^{-1/3})\theta_iE_i\) to \(F-M\), including ties for the largest mass.
The estimate \(\log p=O(L)\) absorbs the fixed depth cost in these terms, and the remaining entropy terms sum to at most \(H(\theta)\).
This proves \(D_*\ll S\) and \(D\ll M+S\) independently of the number of levels.

### Kernel and projection

Integrating the two radial functions to the smaller logarithmic radius gives \(e^{-\ell|s_z-s_w|}\).
The angular inner product gives the cosine, and \(\sum_{\ell\ge1}e^{-2\ell u}/\ell\) converges at every positive depth.
Each projected squared norm decreases weakly with depth because the frequency summands are nonnegative.
The squared modulus identity gives \(|1-r\xi|\ge e^{-u}|1-\xi|\), so the upper bound on the kernel puts the term \(-\langle v_i,v_J\rangle\) in the upper bound for the summed log resultants.
On a union of components the internal cross terms in the norm bound are nonpositive by integrality and disjointness.
With \(N_J=\sum_{j\in J}n_j\), the depth and radial terms cost at most \(N_J(1/p+2\mu)\), giving (5) also for the empty set.
For all unordered pairs together the corresponding errors divided by \(n\) equal
\[
 \frac{1-\sum_i\theta_i^2}{2p}+\mu-\sum_i\theta_i\mu_i.
\]
Every subcollection costs at most \(1/(2p)+\mu\).

The angular sum of a full fiber vanishes off the multiples of its size.
At frequency \(\ell=p^i q l\), the \(p^{2i}\) ordered lift pairs contribute the factor \(p^i/(ql)\), including over a repeated image.
The radial exponent becomes \(ql|s_x-s_y|\), the angle becomes \(ql(\phi_x-\phi_y)\) modulo \(2\pi\), and depth \(t/q\) gives damping \(e^{-2lp^it}\).
Thus the enlarged squared norm has factor \(p^i/q\) at depth \(u=p^it\) on the powered list.
C933 v232 (1) applies to the squarefree input \(U_i\) for the full exponent \(q=p^k\).
Its layer bound gives \(\sum_r\mathcal A(F_r)\le d_iE_i\) even if some layer deficits are negative.
Counting each image in every incident layer gives total degree \(d_i\) and total measure \(q\mu_i\).
Cauchy–Schwarz costs a single factor \(b\) on squared norms.
With \(ud_i=\theta_i/p\), the degree entropy costs at most \(d_i\log b\), and \(2\sum_r e_rm(F_r)\le2d_iq\mu_i\).
These factors give (6) with no injectivity assumption.

### The two exceptional tests

Put \(x_i=\log_p(\eta_i^{-4/3})\).
For \(k<K_i\) we have \(k-1<x_i\), and at \(k=K_i\) we have \(x_i\le k-1<x_i+1\).
Under the multiplicity bound this gives \(\log b\le\log B_0+(\log p)/4+\log(1/\eta_i)/3\ll E_i\).
Before the cutoff both \(b/q\) and \(b\mu_i/E_i\) are \(O(p^{-1-3(k-1)/4})\), since the latter is bounded by a constant times \(p^{(k-1)/4}\eta_i^{4/3}\mu/L\).
At the cutoff the first term is \(O(\eta_i/p)\) and the second is \(O(p^{1/4}\eta_i\mu/L)\).
Since \(p\asymp L\mu^{-2/3}\), we have \(p^{5/4}\mu/L=O(L^{1/4}\mu^{1/6})\to0\), proving (7) and (8) uniformly down to arbitrarily small \(\eta_i\).

For each fixed shorter separation the shift is injective, so Cauchy–Schwarz off \(i_0\) costs at most \(\sqrt{D_*D}\).
The possible pair starting at \(i_0\) ends elsewhere and obeys the same bound.
The norm estimate supplies the summable factor \(p^{-1/2-3(k-1)/8}\).
From \(K_i\) onward the multiplicity test uses the same \(b_{i,K_i}\) for the entire tail.
The projection fixes every vector in that tail, even when level \(i+K_i\) is unoccupied.
Using (5) once on the union and \(\sum_{i\ne i_0}\sqrt{\eta_iD_i}\le\sqrt{D_*}\) controls overlapping tails by \(O(\sqrt{DD_*/p})\), since the tail starting at \(i_0\) omits \(i_0\).
Each pair enters only once.

Evaluation of the deeper factor on the shallower lifts gives \(p^i\) copies of each \(\log|x^{p^k}-y|\), proving all three coefficients in (9).
The remaining nonexceptional pairs satisfy \(d_i\le p^{k-1}/k^2\), including equality.
The degree term sums to at most \((\log 2)\sum_{k\ge1}k^{-2}/p\), and the measure terms cost at most \(\mu=o(1/p)\).
The single pair with \(q\ge p\deg U\) already satisfies the claimed bound directly by (9).
Thus only pairs passing both strict tests remain charged in full.
The other normalized terms cost \(O(\sqrt{S(M+S)/p}+1/p)\).
The inequality \(C_2\sqrt{SM/p}\le S/4+C_2^2M/p\) and \(C_2/\sqrt p\le1/4\) for large \(p\) give (3).
A single level has \(\eta_i=\theta_i=1\), \(K_i=1\), \(S=0\) and no pairs.

### Adjacent levels and squaring

Since \(C\) is squarefree, dividing \(C(X^p)\) by \(A\) deletes exactly one lift above each root of \(C\).
Coprimality leaves the fibers over \(B\) intact, and a higher complete fiber would require a complete fiber in \(B\).
Monic division gives an integral quotient, and both degree and measure split in the ratio \((p-1):p\).
In the derivative product at the deleted roots, \(\prod_{A(x)=0}|x|^{p-1}=1\) gives \(R(A,U_0)=a\log p+\log\Delta(C)-\log\Delta(A)\).
Subtracting twice this log resultant and \(\log\Delta(A)\) from \(\log\Delta(C(X^p))\) gives the coefficients \(p-2,p-2,1\) in the formula for \(\log\Delta(U_0)\), hence the first line of (10).

Opposite roots of \(C\) are excluded, so \(CB=C^{[2]}(X^2)\) is squarefree.
Its discriminant gives \(R(C,B)/a=\log 2+E(C)-E(C^{[2]})\), with \(p-1\) copies in the retained cross term.
The entropy contributes \(2(p-1)\log 2+\epsilon_p\) after multiplication by \(2p-1\), leaving the positive sign of \(\epsilon_p\) in (10).
As a check, \(AT=C^{[2]}(X^{2p})\) and the same derivative computation gives the constant \((2p-1)\log(2p-1)-(2p-2)\log(2p)=\kappa_p+\epsilon_p\).
The bounds on the logarithm and the integrand give \(\log p-1\le\kappa_p\le\log p\) and \(0<\epsilon_p<\log 2\).

The single layers at exponents \(p\) on \(A\) and two on \(C\) give \(E(A)\ge E(C)\ge E(C^{[2]})\).
Since \(m(C)\le\mu\), eventually \(E(C)>0\) and \(E(U_0)\ge E(C)\).
The two mass fractions then sandwich \(M\) within \(O(E(C)/p)\) of \(2^{-1/3}E(C)\).
Multiplication of the proposed bound by \(2p-1\) and substitution of (10) leave exactly (11), including the term \(E(A)\).
Here \(b_{0,1}=p-1\) and \(d_0=(p-1)a>1\), so for fixed \(B_0\) this pair is eventually exceptional.

### Sixth roots and the prime scale

For shrinking strict records the norm descent in C933 v35 applies to every positive exponent.
A degree drop would give a lower-degree unit with positive measure at most the record value because all extensions above a powered conjugate have equal modulus.
Injectivity excludes a torsion quotient of distinct roots.
Consequently the six labels stay disjoint over distinct underlying roots, and \(p\equiv\pm1\bmod 6\) permutes each triple.
The product over equal underlying roots contributes \(6\cdot4\cdot3=72\) per root after multiplying the radial factors to one.
The remaining differences have nonzero integral product by Galois invariance.
This gives \(R(C,B)\ge d\log72\) and \(E(C)-E(C^{[2]})\ge(2/3)\log3\).
For \(\Delta(A)\) each fixed label contributes \(\Delta(P)\), and the cross-label ordered product again has absolute value at least one.
Thus \(F\le E(P)+\log3+\kappa_p/(2p-1)\).
The lower bound for \(F-E(T)\) tends from below to a positive constant, so the proposed estimate with \(F\) forces \(E(P)\gg p\).
The difference \(F-M\) remains available in the minimum comparison.

From \(\mu=3(2p-1)\delta\) and \(p\asymp L\mu^{-2/3}\) one obtains \(\ell=5L/3+\log L+O(1)\) and \(p^{5/3}\asymp L\delta^{-2/3}\).
Conversely, at \(p=s\delta^{-2/5}\ell^{3/5}\) one has \(L=3\ell/5-(3/5)\log\ell-\log(6s)+o(1)\) uniformly on compact positive intervals of \(s\).
Hence \(p/Z\) tends uniformly to \((5/3)6^{2/3}s^{5/3}\) there.
A closed interval of positive length fits strictly inside the required range under this limiting map.
At its scaled endpoints the prime counting errors are \(O(W/\log^2 W)\), smaller than the main difference \((s_2-s_1)W/\log W\).
This proves the conditional scale for every sufficiently small input measure with no effective threshold.

### Evidence and limits

I matched the five cited Claim bodies before their appended assessment sections to the digests recorded in [R2911](Yin_R_G2911_v1.md#finding), [R2816](Yin_R_G2816_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2904](Yin_R_G2904_v1.md#finding) and [R2098](Yin_R_G2098_v1.md#finding), respectively for C933 v238, v232, v35, v235 and C147 v272.
I used the proved decisions and those findings only for the indicated interfaces.
The kernel estimates are also derived in the candidate.
I checked the cited editions and applications through the four local source units below.
Smy08 gives the discriminant convention in degree at least two, and the degree-one empty product is a consistent local extension.
I accept Ked07 Theorem 4 at statement scope with \(q=a=1\), \(A=2\) and \(\epsilon=1\).
I found no missing source support for these uses.
I did not inspect the original source proofs or repeat the full reviews of the input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v241.md#origin) | I checked the full-fiber premise and the distinction between the two stronger estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v241.md#statement) | I checked the polynomial class, prime window, uniformity, both strict tests, the single pair and both implications. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0933_v241.md#partition) | I checked maximal fibers, positivity, (1), the small minimum case and (4). |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0933_v241.md#kernel) | I checked convergence, positivity, monotonicity, the sign in the cross term, (5) and the total errors. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v241.md#projection) | I checked the lift count, depth change, repeated powers, layer entropy and the factor in (6). |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0933_v241.md#cutoff) | I checked (7) and (8) at the ceiling and below it, the geometric sum and the common projection on each tail. |
| [Finding](#finding) | [Degree test](../../claims/Yin_C_G0933_v241.md#degree) | I checked (9), summability, the isolated pair, absorption of the square root and the exact exceptional sum in (3). |
| [Finding](#finding) | [Adjacent levels](../../claims/Yin_C_G0933_v241.md#adjacent) | I checked the two occupied levels, both measures, derivative products, cross multiplicities and both identities in (10). |
| [Finding](#finding) | [Squaring](../../claims/Yin_C_G0933_v241.md#doubling) | I checked the order of the deficits, the two bounds for the minimum, (11) and eventual exceptionality. |
| [Finding](#finding) | [Sixth roots](../../claims/Yin_C_G0933_v241.md#sixth) | I checked the power maps, both integral products, the factor 72, the loss from the average and the conditional lower bound. |
| [Finding](#finding) | [Prime scale](../../claims/Yin_C_G0933_v241.md#scale) | I checked both parameter changes, compact uniformity, prime existence and the exponents in the conditional demand. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v241.md#limits) | I checked the distinction between the minimum and the average and the need for shrinking inputs. |
| [Finding](#finding) | [C933 v238 (1)](../../claims/Yin_C_G0933_v238.md#statement) | I checked the all-nontorsion specialization and the common threshold for the full polynomial and each small-measure factor. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked the bounded-coefficient proof of positivity for the component measures. |
| [Finding](#finding) | [C933 v238 (6)](../../claims/Yin_C_G0933_v238.md#completion) | I checked the disappearance of both correction terms for a full fiber. |
| [Finding](#finding) | [C933 v238 full fibers](../../claims/Yin_C_G0933_v238.md#limits) | I checked preservation of the deficit under iteration and the substitution at prime two. |
| [Finding](#finding) | [C933 v232 (1)](../../claims/Yin_C_G0933_v232.md#statement) | I checked the arbitrary positive exponent inequality on the multiplicity layers and its two injective specializations. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict lower-degree comparison and the norm descent giving injectivity for every exponent. |
| [Finding](#finding) | [C933 v235 (5)](../../claims/Yin_C_G0933_v235.md#weights) | I checked the half-line integral, diagonal estimate and off-diagonal logarithm used at common depth. |
| [Finding](#finding) | [C147 v272 (7)](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive radial kernel and the distance identity at each frequency. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1 Section 1 for total natural logarithmic measure and the monic specialization. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked arXiv v2 Section 9 for the squared Vandermonde product and its ordered absolute form. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic evaluation convention with multiplicities in the unit for arXiv v1 Section 2. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the Spring 2007 statement of Theorem 4 on page 3 for both endpoint errors at modulus one. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the identified continuation solely as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the measure convention and the scope of the unrestricted question for comparison. |
| [Finding](#finding) | [Residue sums](../../strategies/Yin_S_G0048.md#residue-sums) | I checked the motivation concerning sums over all poles solely as context. |
