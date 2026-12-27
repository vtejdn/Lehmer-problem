---
author: Yin
---

# Independent review of the reciprocal factors and prime powers in C345 v1001

## Finding

At 2026-12-27T17:40 UTC I found no mathematical gap in the full working text of [C345 v1001](../../claims/Yin_C_G0345_v1001.md#statement) with SHA-256 `C1CD72534753B3607951C1F19E5720776C2514BBF74F69BFDD70C79967DA66D0`.
The finding covers (1)–(13), the application after cancellation, both reversal signs and the two dyadic scales.
The prime-power estimate requires the derivative congruence.
The larger dyadic test remains unresolved.
This intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I worked in a separate Codex context and took no part in proof development.
I received the fixed file, its digest, the review scope and the requested points to test.
I first read the mathematics of the candidate and the relevant Claim sections with assessment histories and selectors withheld.
I formed my initial findings before checking the selected input decisions, the relevant earlier reviews and the local source inspections.
I used no development dialogue, author defense or ND26 input.

### Reciprocal degree and measure

For strict records below \(\log 2\), the leading and nonzero constant coefficients have modulus one.
Removing a zero root or passing to a proper factor of positive measure would contradict strict minimality.
If \(L=\mathbb Q(\alpha^j)\) were a proper subfield, all extensions of a given embedding of \(L\) would agree on the modulus of \(\alpha\).
The norm \(\gamma=N_{\mathbb Q(\alpha)/L}(\alpha)\) would therefore give a lower degree unit with positive measure \(\mu/[L:\mathbb Q(\gamma)]\le\mu\).
This checks the power hypothesis for every positive \(j\).

Every factor removed from \(S\) costs at least \(\log 2\) if nonmonic and at least the logarithm of Smyth's constant otherwise.
The latter use excludes zero by the constant coefficient and excludes \(1\) since \(z-1\) is reciprocal here.
Hence only boundedly many factors are removed and \(P\) remains on a tail.
For each removed primitive \(Q\), irreducibility and nonreciprocity give coprimality with its reversal, and their equal boundary moduli give pair height \(m(Q)\).
The reduced numerator in C934 v13 is \(Q\) up to sign, even with nonunit leading coefficient.
The correcting cyclotomic product accounts for the whole torsion divisor since \(Q\) has no torsion root.
Each rotated binomial or its inverse in C147 v126 has the same integral of the absolute logarithm as \(1-z\) by invariance of circle probability.
Together with \(2J(C_Q Q)-m(C_Q Q)\le 2\log\ell(C_Q Q)\), this bounds the integral of the absolute logarithm of each removed factor and gives \(J(R)\ll_K1\).

The pair height of \(R,1\) equals \(J(R)\), so C147 v199 gives \(U=RV\) with both lengths bounded.
A connected group of \(h\) occupied intervals has width at most \(hr\), and no term from another group can affect its coefficients.
Thus \(RV_0\) is a nonzero annihilator with effective support at most \(\ell(U)\) and width at most \(r\ell(V)\).
C345 v186 yields \(r h_0\gg_K1\).
Since \(Th_0\to\lambda>0\), this retains a positive fraction of \(T\).

A match can be transported to the given root by conjugation and its torsion multiplier killed by a further power.
Each resulting group has rank one because its quotient by the cyclic group is torsion.
The union of the \(d\) groups removes \(O_K(d)\) roots in total by (3).
Simplicity, \(d/T=\mu/(Th_0)\to0\) and the torsion degree assumption give \(N\asymp T\).
Summing the absolute heights over complete orbits gives \(m(E)=(1+o(1))Nh_0\), including the contributions of nonmonic factors.
Distinct primitive factors divide \(H\) together by minimality and Gauss's lemma.

### Multiplicities and distinct roots

For \(p>K\), the endpoint coefficients of \(E\) are units at \(p\) by the root formula for both orientations and \(m(E)\le\log K\).
All terms of \(S\) survive, and the exponent gcd forces at least two occupied residue classes.
Each occupied class gives a proper integral subsum \(A\) coprime to \(E\) in characteristic zero.
At a nonzero residue root, factoring out the least order \(pm\) leaves only constant coefficients multiplying \(z^r\) modulo \((z-\xi)^p\), since \(z^p-\xi^p=(z-\xi)^p\).
At least one such coefficient survives.
The first \(l\) Euler derivatives starting at order zero have coefficient matrix \((r^j)\) on the \(l\) nonzero values \(u_r\xi^r\).
Distinct residues make this matrix invertible, so the remaining order is at most \(l-1<p\).
For a root of multiplicity \(h\) in \(\bar E\), the contribution to the gcd is therefore at least \(\max(0,h-k+1)\).
Summing over distinct roots gives (7), with no separability assumption on \(\bar E\).

The power basis over \(\mathbb Z_{(p)}\) exists because the leading coefficient is a unit.
Evaluation over characteristic zero gives the determinant \(\operatorname{Res}(E,A)/\operatorname{lc}(E)^{\deg A}\).
In the residue algebra, cancellation of the gcd shows that the kernel is the ideal generated by \(\bar E/\gcd(\bar E,\bar A)\).
Its dimension is the gcd degree even for repeated roots.
A lifted basis change has unit determinant and gives that many columns divisible by \(p\).
This gives the lower bound in (8) for the nonzero integral resultant, and the leading factor together with the root bounds gives the upper bound \(N\log K+\deg(A)m(E)\).
Since \(\deg A\le T\ll_{K,\lambda}N\), a single prime threshold gives \(b_p\ge N/(2(k-1))\).
Every nonzero reduced multiple retains those nonzero roots even if its own degree drops.

For (5) take a prime divisor \(p\) of \(D\) above the enlarged threshold \(p_0>e^M\) so the leading coefficient of \(H\) survives.
At \(\xi\ne0\) away from \(\bar P=0\), a multiplicity \(j\) prime to \(p\) gives a nonzero term of order \(j-1\) from \(z\bar H'\) that the centering term cannot cancel.
The right side of (5) would then have order \(j-1\) and the left side order at least \(j\).
Hence every nonzero root of \(\bar H\) outside the zeros of \(\bar P\) has multiplicity divisible by \(p\).
At most \(d=o(T)\) exceptions lie on \(\bar P=0\), proving \(n\gg pT\) simultaneously for the indicated primes.

### The field over which the towers start

Bounded measure gives finitely many primitive polynomials in bounded degree, and \(h(\beta)\le2h_0\to0\) excludes every such nontorsion root uniformly.
Voutier applies to both degrees once they are at least two.
It gives \(T\ll d\Lambda^3\) and \(n_\beta h_0>1/\log^3(3n_\beta)\), whence \(n_\beta\gg T/\Lambda^3\) since \(n_\beta\le T\).
A class of size \(f\) gives a product of height \(f h(\beta)\) and degree \(n_\beta/f\) by C345 v264.
Here \(f\le K\) by the rank zero case of (3), and for \(\alpha\) the class is a singleton by (1).
The common total measure ceiling \(1+\log K\) therefore works before and after compression.
At most two conjugates per label and C345 v270 give \(b_\beta\gg T/\Lambda^{3+212}\) and \(u_\alpha\ll\Lambda^{212}\).
Both compressed degrees exceed any required fixed threshold on a common tail.

For C901 v106 take the external field \(\mathbb Q\), input \(\alpha\) alone and target \(\beta\).
Its \(A\) is \(\mathcal B_\alpha\) and its \(C\) is the full \(L_\alpha\).
The input alternating action fixes the blocks individually and acts nontrivially on the labels.
The target is unmatched, and \(b_\beta>u_\alpha+2\) eventually gives
\[
 [\mathcal P_\beta:\mathbb Q]\ge b_\beta!/2>u_\alpha!\ge[\mathcal B_\alpha:\mathbb Q].
\]
This excludes the block field alternative.
The supported target alternating product in the threshold argument survives passage to the original splitting field because the extension from labels has solvable kernel.
A step of degree at most \(b_\beta-1\) has normal closure group of order at most \((b_\beta-1)!<b_\beta!/2\).
Neither such a group nor a solvable group has \(A_{b_\beta}\) as a section.
For a subgroup mapping onto \(A_{b_\beta}\), the image of its intersection with a normal kernel is normal in the simple target.
Thus the section would occur in the kernel or the quotient, proving that exclusion persists under extensions.
It also persists under subgroups, quotients and finite products, covering normal closures and composita of the permitted towers.
The compositum of all these towers is normal over \(\mathbb Q\), so containing \(\beta\) would force it to contain the entire target label field, contradicting the surviving action.
This includes the solvable closure, and choosing \(c\) below the uniform block bound gives the claimed strict step range.

### Periodicity and the loss of precision

Removing all matches leaves \((1+o(1))T\) points.
Any earlier rotation vanishing at a newly assigned \(x\) would put that earlier image in the same unmatched set because torsion multiplication preserves matching and nontorsion.
Thus \(S_i(x)\ne0\) for \(i<j\) on \(X_j\).
Distinct rotations through one point give distinct members of its rank zero translate.
Consequently \(s\ge qT/(2K)\) and \(n+qd\le qT/(4K)\le s/2\), uniformly even when \(q\) grows.
All rotations preserve the height, giving \(T h(x)=O(1)\).

A negative reversal sign for \(P\) would force \(P(1)=0\), so \(P(0)=1\).
Subtracting the right side of (5) from the left gives \(P^2(c_0 f-zf')\), with \(c_0=b/2-g\).
The integral series \(P^2\) is invertible, giving the coefficient condition in both directions, including at \(p=2\).
If \(p^t\mid l-c_0\), the multiplier \(1-\xi_j^{l-c_0}\) vanishes, including at equality.
Otherwise the valuation of \(l-c_0\) is at most \(t-1\).
This gives (11) with the inverse phase and exponent \(a-t+1\) for \(a\ge t\).
For \(e\le0\), including \(a<t\), one has \(a\log p\le M+(t-1)\log p<M+\log q\) by the content bound and minimality of \(t\).

For \(e>0\), division of the polynomial difference in (11) by \(p^{a-t+1}\) and multiplication by \(\prod_{i\ne j}P_i\) gives an integral \(R_j\) of degree at most \(n+qd\).
On \(X_j\) the second term vanishes by \(H_j(x)=0\), giving exactly \(J(x)=p^eR_j(x)\) with one polynomial per group.
At every place above \(p\) some coefficient of \(H/p^\rho\) is a unit and each \(P_i\) has constant term one, so the reduction of \(J\) is nonzero.

### Local determinants and the global product

At each \(v\mid p\), a normalized pair has integral coordinates and nonzero second coordinate even for \(|x|_v>1\).
Its pairwise bracket has modulus \(\delta_v\).
The homogeneous Vandermonde therefore contains each distance once.
Independence of the new columns modulo the maximal ideal is checked in the space of forms before evaluation.
Multiplication by the nonzero reduction of \(J^{[r]}\) is injective there even if the affine degree drops.
Completing by monomials gives a change of determinant norm one.

After division of \(s-r\) columns by \(p^e\), homogenized (12) gives integral forms on each row group.
For each minor the proportional-row substitution after inverting \(w_x\) gives divisibility by the bracket.
Primitivity in \(u_y\) and coprimality with \(w_x\) give the divisibility before inversion.
The distinct brackets are nonassociate primes over the local field, so their product divides the minor.
The product has coefficient norm one, and multiplicativity by reduction gives an integral quotient, with a zero minor harmless.
Thus the ultrametric bound on the expansion retains all within-group distances, also for singleton or empty groups.
Restoring the columns contributes \(p^{-e(s-r)}\) since \(|p|_v=p^{-1}\) even at ramified places.
All within-group distances are nonzero and cancel, giving (13).

At every finite place the coefficient norm of \(S_i\) equals the modulus of its leading coefficient times the product of \(M_v(y)\) over all roots with multiplicity.
This verifies the normalized evaluation identity also for nonintegral roots and primes dividing the leading coefficient.
The norm is at most one, and dropping factors outside \(X_i\) can only increase the bound.
The product \(Z_0\) has no zero factor.
After discarding the extra factors, the upper bound uses each cross-group pair once even when the original rotated sets overlap.
At infinity each conjugated rotation has modulus one, so the normalized cost per evaluation is at most \(K\).
The local weights sum to one above \(p\) and separately at infinity, and the normalization costs exactly \(T h(x)\) per evaluation.
The product formula gives \(e(s-r)\log p\ll qs\), hence \(e\log p\ll q\).
Restoring the content and \(t-1\) costs at most \(M+\log q\).
Since \(q\ll_K 1+n/T\) and \(n\ge N\gg T\), this proves the second bound of (6) at every prime.
A bounded subsequence of \(n/T\) bounds all prime powers dividing \(D\) there, so \(D\) divides a fixed least common multiple on that subsequence.

### Extraction from C345 v999 and the signed lifts

For \(B=PH\), the joint bound implies \(m(H)\le M-\mu\), and \(P\nmid A\) preserves the pole.
The cancellation argument of v999 selects a single irreducible Laurent factor through \(\alpha\) after removing the common divisor.
The surviving numerator has no common nontorsion zero with that factor on the subsequence.
The inclusion of the lattice of support differences preserves distinct monomials, and each fixed nonzero character in the new coordinates maps to a nonzero old character.
The support spans the new space, giving positive limiting width.
Translation and primitive normalization preserve the nonzero zeros, and the specialized terms are eventually distinct.
The v997 conclusions used in v999 give simplicity, torsion degree \(o(T)\) with multiplicity and uniform \(Th(\beta)\to m(F)\), including at \(\alpha\).
The presence of \(\alpha\) excludes \(m(F)=0\), so division by \(Th_0\) gives the required relative limit.

The finitely many proper subsums are coprime to \(F\) by the coordinate widths and term count, giving simultaneous nondegeneracy.
Dividing exponents by their gcd gives a bounded length relation at that power of \(\alpha\), and (1) allows v208 to bound the entire gcd.
For a translate the tuple is the image of one rank \(r\) group, with fibers bounded by this gcd.
The uniform nondegenerate solution bound therefore gives one \(K\) for all ranks and translates, enlarged to cover the fixed coefficient length.
Every additional pole is a zero of \(H\).
For a putative failure sequence with thresholds \(j\), lower constants \(1/j\), upper constants \(j\) and \(\mu<1/j\), the fixed subsequence has \(T/(d/\mu)\to m(F)>0\).
Its constants work eventually for all the requested prime and tower ranges at once, contradicting failure.
This gives existence of uniform constants for fixed \(M,\epsilon\) without an effective threshold.

The signed numerator has \(DA(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0\).
Opposite reversals give \(|Z|^2=|H|^2+|Y/D|^2\) almost everywhere, including \(Y=0\).
The upper comparison of v999 uses \(D\ge g\) and gives the required joint bound.
For even \(b\), reversal conjugates \(z\,d/dz-b/2\) to its negative, giving the required opposite sign for either \(\sigma\).
For \(H=z^uH_0\) with \(H_0(0)\ne0\) and \(\deg H_0=l\), reversal gives \(2u+l=b\).
Consequently \(Y/H=zH_0'/H_0-l/2\), zero for \(l=0\).
For \(l>0\) the quotient is purely imaginary on the regular circle.
For both \(|y|\le1\) and \(|y|>1\), the imaginary part of \(z/(z-y)\) equals minus that of \(1/(1-\overline{w_y}z)\).
Counting multiplicities gives \(\Im(Y/H)=-(l/2)\Im K_0\).
Thus the stated bound for \(|Z/H|\) follows from \(\Re K_0\ge0\) there.
Centered Jensen on numerator and denominator of \(1+K_0\) gives mean logarithm \(\log 2\) since it is regular and zero-free inside, with value two at zero and integrable boundary singularities.

Bounded \(m(H)\) and \(b=O(D)\) now bound \(m(Z)\) for the derivative choice.
At \(D=2^a\asymp d/\mu\) the grade \(d+2D\) bounds \(n/(d/\mu)\), contradicting its lower bound proportional to \(\log D\).
The larger scale \(D=2^a\asymp(d/\mu)\log(d/\mu)\) permits that growth.
There \(c_0=D\), so the coefficient condition is exactly \(D\mid j f_j\) also at \(j=0\).
The general signed congruence alone supplies no corresponding coefficient identity for the rotations.

### Evidence and limits

I checked the cited Claim inputs at their selected proved versions and the external statements at the scope of the local source inspections.
For v999 the mathematical body before the assessment appendix with one final newline reproduces the digest in [R2342](Yin_R_G2342_v1.md#finding).
I also checked the tower coverage in [R562 v1166](Yin_R_G0562_v1166.md#finding).
I accepted the source interfaces recorded below and checked the substitutions in this argument.
This review does not repeat the underlying literature proofs or give a new full-chain review of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the argument](../../claims/Yin_C_G0345_v1001.md#origin) | I checked the role of the common sparse polynomial in the two applications. |
| [Finding](#finding) | [C345 v1001](../../claims/Yin_C_G0345_v1001.md#statement) | I checked (1)–(6), the choices of constants, all prime ranges and the hypotheses on multiples. |
| [Finding](#finding) | [Reciprocal degree](../../claims/Yin_C_G0345_v1001.md#reciprocity) | I checked the cost of each deletion, the width argument, the matching count, measure and integral divisibility. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v1001.md#reduction) | I checked the orders in each residue class, the kernel dimension and the uniform threshold in (7)–(8). |
| [Finding](#finding) | [Splitting fields](../../claims/Yin_C_G0345_v1001.md#fields) | I checked (9), both degree thresholds, the normal base and the exclusion of towers. |
| [Finding](#finding) | [Derivative at a root](../../claims/Yin_C_G0345_v1001.md#derivative) | I checked the multiplicity constraint and the exceptions from the reduction of the original polynomial. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v1001.md#rotations) | I checked (10)–(12), including first occurrences, the phase, content and the case of insufficient precision. |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0345_v1001.md#determinant) | I checked the homogeneous basis change, divisibility of the minors and cancellation in (13). |
| [Finding](#finding) | [Product formula](../../claims/Yin_C_G0345_v1001.md#product) | I checked the coefficient norms, finite and infinite weights, restoration of precision and divergence conclusion. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0345_v1001.md#application) | I checked actual poles, the subsequence argument, uniformity, the signed numerator and the derivative specialization. |
| [Finding](#finding) | [Dyadic tests](../../claims/Yin_C_G0345_v1001.md#precision) | I checked removal of the monomial, the boundary bound, both scales and the exact series condition. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record implication, including the norm to a power subfield. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#proof) | I checked (5) for a primitive numerator and its coprime reversal, allowing nonmonic inputs. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the full torsion divisor and the bounded signed binomial count with multiplicities. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked the pair estimate (2) for the retained factor paired with one and for the presentation in v999. |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | I checked the unit hypothesis and the effective support substitution in (1). |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked the class product degree, its measure and the two possible label sizes. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the common ceiling, block count and independently supported alternating groups in (1). |
| [Finding](#finding) | [Canonical blocks](../../claims/Yin_C_G0345_v270.md#partition) | I checked the kernel of the block action and the minimal normal subgroup used in the field comparison. |
| [Finding](#finding) | [C901 v106](../../claims/Yin_C_G0901_v106.md#statement) | I checked the singleton input, the unmatched target, the base fields and the large compressed degrees. |
| [Finding](#finding) | [Alternating products](../../claims/Yin_C_G0901_v106.md#independence) | I checked the supported factor used by the enlarged family in the tower argument. |
| [Finding](#finding) | [Tower threshold](../../claims/Yin_C_G0901_v106.md#threshold) | I checked the block field alternative, normal closure, solvable steps and the strict bound on individual degrees. |
| [Finding](#finding) | [C345 v997](../../claims/Yin_C_G0345_v997.md#places) | I checked the absolute values, weights, product formula and all places in the height. |
| [Finding](#finding) | [C345 v999](../../claims/Yin_C_G0345_v999.md#statement) | I checked the pole hypotheses, common height window and subsequence quantifiers. |
| [Finding](#finding) | [Surviving denominator](../../claims/Yin_C_G0345_v999.md#cancellation) | I checked the fixed factor through the original root and survival of every nontorsion zero. |
| [Finding](#finding) | [Heights of the roots](../../claims/Yin_C_G0345_v999.md#heights) | I checked the support lattice, projected width, simplicity, torsion degree and the positive limit in (8). |
| [Finding](#finding) | [Coset bounds](../../claims/Yin_C_G0345_v999.md#cosets) | I checked proper subsums, the exponent gcd and uniformity over all finite ranks in (9). |
| [Finding](#finding) | [Signed lifts](../../claims/Yin_C_G0345_v999.md#congruence) | I checked (4)–(5) for the two reversal signs, the grade and the modulus. |
| [Finding](#finding) | [Boundary comparison](../../claims/Yin_C_G0345_v999.md#boundary) | I checked the simple pole, the comparison from above and the root kernel calculation reused for the derivative. |
| [Finding](#finding) | [Specialization used in v999](../../claims/Yin_C_G0345_v997.md#statement) | I checked the hypotheses for the individual height limit, simplicity and torsion degree. |
| [Finding](#finding) | [Subsum exclusion used in v999](../../claims/Yin_C_G0345_v997.md#generic) | I checked the fixed character condition for the finitely many proper subsums. |
| [Finding](#finding) | [C345 v208 used in v999](../../claims/Yin_C_G0345_v208.md#statement) | I checked the entire exponent bound at the degree-preserving power. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and the root formula with leading coefficient and boundary roots. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the degree of the primitive polynomial, including finite contributions. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the nonreciprocal gap for monic irreducible factors and the exceptional roots. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the order of the resultant arguments and the exponent of the leading coefficient. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for both nontorsion numbers in degrees at least two, including nonintegral targets. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with zeros on the bounding circle. |
| [Finding](#finding) | [AAS25 used in v999](../literature/AAS25/Yin_U001.md#number-field) | I checked the fixed coprime residual pairs and avoidance of bounded orthogonal characters. |
| [Finding](#finding) | [ESS02 used in v999](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | I checked nondegeneracy and the rank of the image group for Theorem 1.1. |
| [Finding](#finding) | [R2342](Yin_R_G2342_v1.md#finding) | I checked the reviewed v999 body and the recorded scope for the extracted inputs. |
| [Finding](#finding) | [R562 v1166](Yin_R_G0562_v1166.md#finding) | I checked the prior coverage of the tower threshold in v106. |
