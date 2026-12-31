---
author: Yin
---

# Independent review of simultaneous power orders and primitive cyclotomic factors

## Finding

At 2026-12-31T03:01 UTC I found the full argument of [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) sound under its stated hypotheses.
The fixed working file comprised 15,086 bytes and 266 lines with SHA-256 `D255385276FD919B39F49EC90DF0E7BAA9C0855B7D1B93A513D66C81D65B8E92`.
The construction proves (1)–(3) with a positive lower bound for the total measure of the selected factor.
The separate estimate (4) holds for the stated general units and gives a vanishing normalized sum on shrinking strict records.
Both proposed opposing estimates on such records remain open.
This intermediate review makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context with no role in developing or repairing the proof.
The main agent supplied the fixed locator, digest, scope, review questions and background on the ongoing work, including earlier adoption notices.
I formed my first findings from the candidate and the mathematical portions of its inputs with assessment histories withheld, without proposer dialogue or defenses.
I then checked the relevant decisions, the two older arguments placed after their assessments, the cited source evidence and the applicable review findings.
The pre-assessment proofs of C1005 v1 and C933 v35 through their final text lines match the digests in R2974 and R1890.

### The selected factor

Expanding the product of the two differences gives the root equation, and division at \(R=e^t\) gives the product of the two hyperbolic sines with coefficient four.
Both factors increase strictly for \(t>0\), and their product ranges from zero to infinity.
An exterior root satisfies the reverse triangle bound in each factor.
At the maximal possible radius both bounds must be equalities since both lower bounds are positive.
The phase then has order dividing both \(2N-1\) and \(2N+1\), whose gcd is one.
Thus only \(\alpha>1\) attains that radius.
The monic parent with constant term one makes \(\alpha\) a unit.
For every \(r\ge1\) the identity embedding of \(\mathbb Q(\alpha^r)\) has just one extension to \(\mathbb Q(\alpha)\), since every possible image of \(\alpha\) has that same radius.
Separability proves equality of the fields and distinctness of the entire powered list.

In C879 v1 set \(n=2N\) for its exponent and take \(a=X\), \(b=X^2+X+1\).
Then \(M(a)=1\), the template is \(XG_{2N}\), and removing the zero root leaves \(G_{2N}\).
The coefficient norm of this last polynomial is \(G_{2N}^2\).
The monic rational irreducible \(P\) divides this norm and has \(m(P)\ge\log\alpha>0\).
The fixed template bounds apply to this individual factor for every sufficiently large \(n\).
In particular, for \(u_i=\log|\alpha_i|\), the unit inequality of C855 v2 Part A uses the actual rational degree and gives \(d\sum_i u_i^2\ge1/10\).
The full second and third absolute moment bounds of C879 pass to \(P\) by nonnegativity.
Writing them as \(C_2/n\) and \(C_3/n^2\) gives \(d\ge n/(10C_2)\).
With \(d\le B_1n\) for a fixed \(B_1\) and \(\sum_i|u_i|=2m(P)\), Cauchy–Schwarz gives
\[
 (10B_1n)^{-2}\le\left(\sum_i u_i^2\right)^2
 \le 2m(P)\sum_i|u_i|^3\le 2m(P)C_3/n^2.
\]
Thus \(m(P)\ge1/(200B_1^2C_3)\) uniformly, and divisibility gives \(d\le4N\).
The lower bound \(\log\alpha\) alone supplies only positivity.

The specialization of \(F\) differs from the parent by a Laurent monomial, and every integral relation on \((1,2N)\) is a multiple of \((-2N,1)\).
Lawton's theorem therefore gives the limit along these composite exponents even with torus zeros.
For fixed \(x=e^{it}\) the monic quadratic in \(y\) has trace \(1+2\cos t\ge-1\).
Its Jensen contribution is positive exactly when \(\cos t>1/2\), giving the factor \(1/\pi\) in the stated integral \(I\) by symmetry.
The positive part of the logarithm is bounded on the torus, and the nonnegative fiber means bound the integrals of the negative part by those of the positive part.
This justifies integration in that order even at the boundary of the arc.
Concavity gives \(3I\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))\).
The argument is below \(27/20\) by \(\pi>31/10\) and \(\sqrt3<7/4\).
Since \((13/10)^3-13/10-1<0\), we have \(\theta_0^3=\theta_0+1>23/10\) and \(\cosh(3\log\theta_0)>(23/10+10/23)/2>27/20\).
Only the integral comparison of C345 v306 is needed.
The monic integral cofactor has nonnegative measure, so eventually \(M(P)\le M(G_{2N})<\theta_0\).
Smyth's theorem applies to this algebraic integer other than zero or one and gives exact reciprocity, hence \(P(0)=1\).

### Units in the two orders

The expansion of \((X^{2N}-1)^2-X^{2N-1}\Phi_6(X)\) gives the required three middle coefficients.
Since \(6\mid 2N\), cancellation of the nonzero \(\Phi_6(\alpha)\) gives \((\alpha^{2N}-1)H(\alpha)=\alpha^{2N-1}\) in \(\mathbb Z[\alpha]\).
Each factor of a unit in this commutative ring is a unit.
The geometric sum for every \(r\mid 2N\) gives the first assertion of (2), and the product over the embeddings gives absolute resultant one.

The monic minimal polynomial of \(\alpha^N\) has constant term \(\pm1\), so \(\alpha^{-N}\in B=\mathbb Z[\alpha^N]\).
Thus \(D=\alpha^N-\alpha^{-N}\) lies in \(B\) and is an algebraic unit by the preceding product.
Its own monic minimal polynomial has constant term \(\pm1\), so \(D^{-1}\in\mathbb Z[D]\subseteq B\).
Dividing the parent equation gives \(t=\alpha+\alpha^{-1}\in B\).
The recurrence yields \(C_{N-1}(t)=\alpha^{N-1}+\alpha^{1-N}\), hence \(t\alpha^N-C_{N-1}(t)=\alpha D\).
This proves \(\alpha\in B\), so every intermediate order for \(q\mid N\) equals \(B\).
For any two divisors the two integral recovery polynomials hold under the same embeddings.
Their polynomial divided differences give reciprocal elements in \(\mathbb Z[\alpha_i,\alpha_j]\) because neither powered difference vanishes for \(i\ne j\).
This includes equal divisors and divisors incomparable under divisibility.

### The minimum over pairs

For \(k\ge3\), \(6\mid k!\), and \(N/(a2^j)=2^{k^2-j}(k!/a)\) is integral throughout the set.
Setting \(j=0\) includes every integer from one through \(k\).
The maximum exponent in \(\mathcal Q_k\) is \(Q_k=k2^{k^2-k}\), with \(Q_k/d\le k/(c_1 2^k k!)\to0\).
Since \(\log d=k^2\log2+O(k\log k)\) and \(\log Q_k=(k^2-k)\log2+\log k\), the ratio of logarithms tends to one.

Failure of divergence gives a subsequence of bounded minima and a minimizing exponent pair from each finite set.
No attainment of an infimum over weights is needed.
The two nonzero generators have the same degree \(d\to\infty\), common field and matching full embedding list.
Their monic powered polynomials give \(h(\alpha^q)+h(\alpha^b)=(q+b)m(P)/d\le2Q_k\log\theta_0/d\to0\) uniformly.
The two separately normalized vectors and the ordered off-diagonal sum with denominator \(d^2\) agree with C1005 v1 (1).
Its general assertion (2) applies without minimality and forces \(\alpha^b=\pm\alpha^{q\ell}\) eventually, allowing the sign and integer to vary.
Squaring would force \(b=q\ell\) since \(\alpha>1\), impossible for \(0<b<q\).
For \(q=2,b=1\), distinct squares exclude opposite roots, so cancellation gives \(L_{ij}(2,1)=1/(\alpha_i+\alpha_j)\) and simplicity gives finite nonzero \(c_i\).
Both vectors \((|c_i|/B_0)_i\) have product one, so their cost is at least the diverging infimum.
This rules out the bound in C1005 v1 (11) on every infinite subsequence of this example.

### Primitive orders and strict records

The primitive roots are Galois stable, so the homogeneous product has rational algebraic integer coefficients.
Inversion permutes them and \(\prod_\zeta(-\zeta)=\Phi_s(0)=1\) for \(s>1\), proving symmetry.
At \(s=2\) the factor is \(X+Y\) directly.
The unordered product is therefore a rational algebraic integer, nonzero by preservation of degree at \(s\).
Its absolute value \(A_s\) is at least one.
Evaluation of the integral change of power basis at all conjugates gives the Vandermonde quotient with absolute determinant \(I_q\).
Factoring each difference and removing \(X-Y\) gives \(I_q=\prod_{s\mid q,\ s>1} A_s\), including the empty product for \(q=1\).
Squaring gives the powered discriminant \(\Delta I_q^2\).
Hence \(A_s=1\) for each \(s>1\) dividing \(N\) in the example.
Pairing nonreal primitive roots with their conjugates and checking \(s=2\) gives \(\Phi_s(1)>0\).
In the ordered convention the diagonal contributes \(\log\Phi_s(1)+\varphi(s)d^{-1}\sum_i\log|\alpha_i|=\log\Phi_s(1)\).
The off-diagonal contribution is \(2d^{-1}\log A_s\).

For every eligible unit, \(A_s\le I_s\).
The Vandermonde row at \(\alpha_i^s\) has norm at most \(\sqrt d\max(1,|\alpha_i|)^{s(d-1)}\).
Multiplying the \(d\) bounds and applying Hadamard's inequality gives \(\sqrt\Delta I_s\le d^{d/2}\exp(s(d-1)\mu)\).
Taking logarithms and summing over the interval uses \(T\) integers with sum \(T(3T+1)/2\), so division by \(dT^2\) gives exactly (4), including \(T=1\).
The discriminant term has the stated minus sign.

The constant two and the coefficient bound \(2\binom ji\) at degree \(j\) and \(M\le2\) give attainment at every bounded degree.
Failure of the gap would yield infinitely many strict drops tending to zero.
Below \(\log2\), the leading coefficient has absolute value one, a zero root would be removable, and the nonzero constant coefficient has absolute value one.
A proper factorization would give a positive lower-degree competitor by additivity.
For a power degree drop put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^r)\) and \(\gamma=N_{K/L}(\alpha)\).
The extensions of each embedding of \(L\) send \(\alpha\) to numbers of the same modulus.
Consequently \(m(P)=[L:\mathbb Q(\gamma)]m(P_\gamma)\), so the lower-degree norm has positive measure at most the record value, a contradiction.
This verifies the hypotheses of (4) on the tail of every shrinking record sequence.
For \(T=\lceil\sqrt d\rceil\), \(\Delta\ge1\) gives the upper bound \((\log d)/(2T)+2\mu\to0\).
An absolute positive lower bound on this normalized sum along a subsequence of every such sequence would contradict that limit.
The constructed equalities concern divisors of \(N\) at a positive measure floor and supply no estimate of that kind on a complete interval of shrinking records.

### Source scope

I found the cited evidence sufficient for these uses.
I checked the polynomial in Hir10, arXiv:0909.4517v2, (4) and Proposition 3.1, at the primitive pair \((1,2N)\), and the full specialization statement in Den09, arXiv:0905.0604v1, Theorem 14, against the local PDFs.
The Hironaka reference identifies the polynomial only.
I used the recorded Smy08 height conventions and the Smy71 inspection of the strict threshold on printed page 169.
I accepted Lawton's theorem and the one-dimensional Bilu theorem underlying C1005 v1 at statement and applicability depth.
I reused the reviewed unit inequality of C855 v2 at its stated scope.
I did not re-audit its capacity proof or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1005 v2 context](../../claims/Yin_C_G1005_v2.md#origin) | I checked the scope of the earlier examples and the new simultaneous comparison. |
| [Finding](#finding) | [C1005 v2 statement](../../claims/Yin_C_G1005_v2.md#statement) | I checked all hypotheses and quantifiers in (1)–(4), including the separate general unit domain. |
| [Finding](#finding) | [C1005 v2 root](../../claims/Yin_C_G1005_v2.md#root) | I checked uniqueness at maximal modulus and extension counts for every power. |
| [Finding](#finding) | [C1005 v2 measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked both factor bounds, the limiting integral and strict reciprocity threshold. |
| [Finding](#finding) | [C1005 v2 order equalities](../../claims/Yin_C_G1005_v2.md#orders) | I checked cancellation, the resultant, inversion inside the smaller order and two integral divided differences. |
| [Finding](#finding) | [C1005 v2 exponent pairs](../../claims/Yin_C_G1005_v2.md#scales) | I checked the exponent range, uniform small heights, subsequence argument and residue weights. |
| [Finding](#finding) | [C1005 v2 primitive factors](../../claims/Yin_C_G1005_v2.md#primitive) | I checked integrality, the index product, diagonal multiplicity and the exact sum in (4). |
| [Finding](#finding) | [C1005 v2 strict records](../../claims/Yin_C_G1005_v2.md#limits) | I checked the record hypotheses, vanishing limit and proposed subsequence obstruction. |
| [Finding](#finding) | [T1 v1](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The individual continuation identifies the scope of the delegated work. |
| [Finding](#finding) | [T2 v1](../../tasks/Yin_T_G0002_v1.md#contract) | The original question includes all nonzero integer polynomials and the leading coefficient. |
| [Finding](#finding) | [C1005 v1 example](../../claims/Yin_C_G1005_v1.md#control) | The earlier example with a positive measure floor concerns a root and its square. |
| [Finding](#finding) | [C905 v8 square order](../../claims/Yin_C_G0905_v8.md#square) | The odd middle exponent in that family recovers the root from its square. |
| [Finding](#finding) | [C905 v8 signs](../../claims/Yin_C_G0905_v8.md#signs) | Changing sign leaves the order at a fixed exponent unchanged. |
| [Finding](#finding) | [C904 v65](../../claims/Yin_C_G0904_v65.md#ten) | The five-term parent is the displayed polynomial at index \(2N\). |
| [Finding](#finding) | [C926 v54](../../claims/Yin_C_G0926_v54.md#counterfamily) | I checked the adaptation of the maximal modulus argument to two coprime exponents. |
| [Finding](#finding) | [Hir10 p. 8](../../literature/pdf/Hir10--arxiv-v2.pdf#page=8) | I checked equation (4) and the definition of the primitive parameter domain on the same page. |
| [Finding](#finding) | [Hir10 p. 9](../../literature/pdf/Hir10--arxiv-v2.pdf#page=9) | Proposition 3.1 displays the specialization with the required signs. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked natural logarithms, the primitive leading coefficient, Jensen normalization and absolute height. |
| [Finding](#finding) | [C879 v1 statement](../../claims/Yin_C_G0879_v1.md#statement) | The rational factor conclusion holds at every sufficiently large exponent for the fixed pair. |
| [Finding](#finding) | [C879 v1 normalization](../../claims/Yin_C_G0879_v1.md#root-moments) | Removing the zero root leaves a constant endpoint and no pole directions. |
| [Finding](#finding) | [C879 v1 moments](../../claims/Yin_C_G0879_v1.md#angular-count) | The unnormalized second and third moment bounds include multiplicities in the coefficient norm. |
| [Finding](#finding) | [C879 v1 factor bounds](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked the rational degree in the square bound and the uniform floor for each positive factor. |
| [Finding](#finding) | [R1104 v1](Yin_R_G1104_v1.md#fixed-template-whole) | The independent finding covers both factor bounds for this fixed template. |
| [Finding](#finding) | [C855 v2 statement](../../claims/Yin_C_G0855_v2.md#statement) | Part A supplies the degree-weighted square sum for the nontorsion unit with every embedding counted. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I confirmed prior independent coverage of that unit inequality. |
| [Finding](#finding) | [Den09 p. 12](../../literature/pdf/Den09.pdf#page=12) | Theorem 14 states the Laurent polynomial limit in the maximum norm of the shortest relation. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#den09-u002) | I checked applicability with torus zeros and the stated scope of the source inspection. |
| [Finding](#finding) | [C345 v306](../../claims/Yin_C_G0345_v306.md#limit) | I checked the integral and strict comparison independently of primality. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | The earlier finding covers the Jensen calculation and concavity estimate. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold gives equality with the reciprocal polynomial. |
| [Finding](#finding) | [C1005 v1 statement](../../claims/Yin_C_G1005_v1.md#statement) | I checked (1) and the general rigidity implication (2) for common fields, two independent rescalings and vanishing heights. |
| [Finding](#finding) | [C1005 v1 residue estimate](../../claims/Yin_C_G1005_v1.md#inversion) | I matched the positive geometric mean and exact off-diagonal bound proposed in (11). |
| [Finding](#finding) | [R2974 v1](Yin_R_G2974_v1.md#finding) | I checked prior coverage of general rigidity, the positive measure example and the open estimate. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | The underlying dimension-one statement uses the full orbit probability and bounded continuous phase tests. |
| [Finding](#finding) | [C975 v2](../../claims/Yin_C_G0975_v2.md#integer) | Only the homogeneous product convention is used, with order two checked directly. |
| [Finding](#finding) | [C231 v1 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked (2)–(3) for the two full-rank monogenic orders and their discriminants. |
| [Finding](#finding) | [C910 v14](../../claims/Yin_C_G0910_v14.md#products) | Equation (1) includes all ordered diagonal terms at primitive orders greater than one. |
| [Finding](#finding) | [C236 v1](../../claims/Yin_C_G0236_v1.md#adjoint-normalized-target-boundary) | I checked (20) directly from the powered Vandermonde rows in degree \(d\). |
| [Finding](#finding) | [R517 v1](Yin_R_G0517_v1.md#current-integral-adjoint-finding) | The earlier self-review covers the finite Vandermonde comparison. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decrease and preservation of every power degree. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I verified the norm multiplicity and positive lower-degree competitor used in the descent. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | The earlier self-review covers the coordinate determinant and the norm identity. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | The independent review covers the reduction from the unrestricted question to strict records. |
