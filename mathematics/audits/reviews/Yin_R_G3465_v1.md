---
author: Yin
---

# Independent review of positive weights at the first nonzero power sum

## Finding

At 2027-01-01T21:38 UTC I found no mathematical gap in (1)–(3) or either strict-record consequence of [C1039 v7](../../claims/Yin_C_G1039_v7.md#statement) with conjugate weights understood as the images of one labelled tuple under the embeddings used for the nodes.
The common embedding matters for (3), as the example below shows.
The analytic estimates allow the full stated variation of the weights.
This finding covers the complete intermediate argument and makes no Task decision.

I reviewed the working file `mathematics/claims/Yin_C_G1039_v7.md` with SHA-256 `4D850B65B647FC48E6CB195670EE0D0C9E150D753A387F8D56FE66CC2CF2491B`.
The digest identifies the entire candidate file at review, including the introductory comparison.
I was the isolated reviewing agent for Sheng Yin and had no role in developing the proof.
I formed my initial findings from the assignment, the candidate and the necessary mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence, earlier findings on those inputs and the norm calculation located after the history in C231 v1.
I received no proof-development dialogue or author defense.
The review covers the indicated interfaces of the earlier results.

### Positive moments and the excess mass

The ordinary transpose gives $a_{j-k}$, so every entry below the diagonal vanishes and the diagonal is $a_0=1$.
The entries above the diagonal require no condition on the negative moments.
This forces rank $N$ even after deleting zero columns, hence at least $N$ positive labels.
For example, take $x_1=\xi$, $x_2=-2\xi$ with $\xi=e^{\pi i/4}$ and weights $2/3,1/3$.
Here $\Delta=\log 2$, $a_1=0$, $a_{-1}=\bar\xi/2$ and $a_2=2i$.
The determinant at $N=2$ is still one.

For an $N$-subset $I$ the inverse scaling of the product of its two minors is exactly
$$
 \exp\left(N\sum_{i\in I}\bigl|\log |x_i|\bigr|+t\,\#(I\cap J)\right).
$$
Taking absolute values term by term before applying the uniform bound removes any dependence on cancellation.
Cauchy–Schwarz on the two lists of scaled minors and Cauchy–Binet with adjoints give the two square roots of Gram determinants.
Indeed expansion by multilinearity kills repeated columns and summing the orders of each surviving subset produces the second determinant, also over the complex numbers.
Conjugation in the Gram products thus gives squared moduli.
For $0\le j<N$ each scaled power or inverse power has modulus at most one before the weight and the tilt.
Orthogonalization gives (5) with row bounds $1-p+pe^{-2t}$ and $1$ for squared norms.
The first bound is strictly positive for finite $t$.
Taking logs and using $1-e^{-2t}\ge 2t-2t^2$ yields
$$
 t(p-\#J/N)\le\Delta+pt^2\le\Delta+t^2.
$$
This gives $2\sqrt\Delta$ at $t=\sqrt\Delta>0$ and zero by division and passage to the limit at $\Delta=0$.
The proof permits repeated nodes and $N=1$.

### Reflected coefficients and truncation

For an exterior node put $q_i=1/x_i$.
Then $u_i=\bar q_i$ and $F_i=-x_i(z-q_i)/(1-\bar q_i z)$, including for nonreal $x_i$.
Its modulus on the circle is $|x_i|$, and direct differentiation there gives
$$
 zF_i'/F_i=(1-|q_i|^2)/|z-q_i|^2.
$$
The two geometric expansions give integral $(1-|q_i|^2)\sum_{j\ge0}|q_i|^{2j}=1$ with probability arclength.
For every subset $S$ of exterior labels the constant coefficient of $F_S$ is one, so
$$
 \|F_S-1\|_2^2=\prod_{i\in S}|x_i|^2-1\le(e^2-1)\Delta.
$$
The inequality uses convexity on $0\le\Delta\le1$.

The average $1+2U$ has positive real part in the disk and its Cayley transform $W$ has modulus at most one.
Since $W$ is rational and bounded in the open disk, it has no boundary pole after cancellation.
Logarithmic differentiation at zero gives $-zF_i'/F_i=\sum_{j\ge1}(x_i^j-u_i^j)z^j$.
Substitution of $U=T+\sum p_i zF_i'/F_i$ in $W=(1-W)U$ verifies both signs in (6), with the sum over exterior labels.
Every quotient in $E$ cancels against its own factor of $F$, even for coincident labels.
Only the germ of $T$ enters coefficient extraction.

Write $D=\sqrt{e^2-1}$.
For (7) the first term costs at most $D\sqrt\Delta$ and the excess weights cost at most $2e\cdot2\sqrt\Delta$ by the kernel integral.
At each level $y$ the product rule gives exactly $F_{\mathcal J\setminus S_y}zF_{S_y}'$ before multiplication by $1-W$.
The coefficient norm through degree $N$ of the differentiated factor is bounded by $ND\sqrt\Delta$, since its constant term vanishes and each retained coefficient is multiplied by its own index.
Both multipliers have only nonnegative frequencies, so discarding the input above $N$ leaves every tested coefficient unchanged.
Their joint supremum is at most $2e$, and the test polynomial has two-norm at most one.
The level sets change only finitely many times, and integrating over $[0,1/N]$ cancels the factor $N$.
Thus (7) holds with $C=(1+2e)D+4e$ independently of the list and the index.

The multiplier $F(1-W)$ has constant coefficient one.
Consequently the test $z^N$ gives $|W_N-a_N|\le C\sqrt\Delta$ and the coefficients of $E$ below $N$ equal those of $W$.
Expanding the squared geometric sum divided by $N$ gives a nonnegative kernel of mass one with multipliers $(1-|j|/N)_+$.
Convolution preserves the supremum bound, and pairing with this mean of $W$ gives $\sum_{0\le j<N}(1-j/N)|W_j|^2\le C\sqrt\Delta$.
This also works for $N=1$, when the test is zero.
For $\epsilon=r^N$ the chord bound is $r^{2j}\le 1-j/N+(j/N)\epsilon^2$ up to $N$.
The rest costs at most $\epsilon^2$ times the remaining squared norm, giving $\int |W(rz)|^2\,d\nu\le C\sqrt\Delta+\epsilon^2$ since $\sum_j|W_j|^2\le1$.

For $A=U-W=W^2/(1-W)$ one has $|A|\le2|W|^2$ on $|W|\le1/2$ and $\Re A\ge-3/2\ge-6|W|^2$ elsewhere.
The zero mean of $\Re A$ on each smaller circle doubles the bound for its negative part.
The Fourier coefficient of $\Re A(rz)$ at $N>0$ is $r^N(v_N-W_N)/2$, since the conjugate series has only nonpositive frequencies.
Thus $\epsilon|v_N-W_N|\le24(C\sqrt\Delta+\epsilon^2)$.
For $0<\Delta\le1$ the choice $\epsilon=\Delta^{1/4}/2$ yields $|a_N-v_N|\le(49C+12)\Delta^{1/4}$.
At $\Delta=0$ the nodes already equal their reflections.
These estimates use neither nonvanishing of $a_N$ nor any uniform bound on the unreflected powers.

### Groups and the common exponent

Monicity and the unit constant term give $\sum\log|x|=0$ on the roots, so $\Delta=2\mu\le1$ at every embedding, including the additional torsion labels.
For $z=(\sigma x)^N$ put $w(z)=z/\max(1,|z|)^2$.
Then $w(z)=u_x^N$, with the phase preserved.
For $z,z'$ both inside or both outside the circle, allowing equality, the disk inequality
$$
 |1-a\bar c|^2-|a-c|^2=(1-|a|^2)(1-|c|^2)
$$
applied to $a=w(z)$ and $c=w(z')$ bounds $|1-a\bar c|$ below by the reflected distance.
For two exterior points this distance is $|z-z'|/(|z||z'|)$.
For opposite sides the kernel modulus itself equals $|z-z'|/(\max(1,|z|)\max(1,|z'|))$.
With $q=w(z)\overline{w(z')}$ the further identity
$$
 |1-r^2q|^2-r^2|1-q|^2=(1-r^2)(1-r^2|q|^2)\ge0
$$
gives exactly the required factor $r$.
This checks the inequality even if two reflections coincide.

The logarithmic series converges absolutely for $r=e^{-1/b}<1$.
Summing the real parts over ordered pairs gives the squared modulus at each frequency.
For a fixed original group and the same $N$ at all embeddings, the product of the ordered differences $x^N-y^N$ is one nonzero algebraic integer by monicity and the quotient hypothesis.
Its absolute norm is at least one, so the negative logarithm contributes at most zero on average.
This step would fail to identify one norm if either the group or the power were reselected after applying the embedding.
Each of the $b(b-1)$ off-diagonal terms costs $1/b$ from smoothing, and each exterior logarithm occurs $2(b-1)$ times with multiplier $N$.
The diagonal contributes at most $b\log(1/(1-r^2))$.
Keeping frequency one gives the factor $r^2b^2$ on the left.
Since $r^{-2}\le e^2$ and $1-r^2\ge(1-e^{-2})/b$, the estimate includes $b=1$ with empty difference product.
Summing before bounding the exterior terms gives $\sum_B M_B(\sigma)=\mu$ by permutation of the full root set.
This proves (9) with an absolute constant and a single $N\mu/b$ term.

For $R\ge N$, $|v_N|\le1$ and (1) suffice.
For $R<N$, capping only the original weights costs at most $2\sqrt{2\mu}$.
Replacing an exceptional capped value by another in $[0,1/N]$ costs at most $1/N$, so the stated $2R/N$ allows slack even for groups consisting entirely of exceptions.
The replacement masses satisfy $\sum_B c_B\le1+R/N\le2$ and $c_B\le\min(2,b/N)$.
Pointwise weighted Cauchy–Schwarz bounds the square of the remaining modulus by $2\min(2,b/N)\sum_B |V_B|^2$.
After averaging, the cap $2$ gives the contribution $O(d\log(2b)/b^2)$ to this square and the cap $b/N$ gives $O(\mu)$.
This avoids any independence assumption on the masses and works for $N$ arbitrarily large compared with $b$.
Taking the square root, adding the unchanged extra mass in mean and absorbing $\sqrt\mu$ into $\mu^{1/4}$ proves (2).

### Height and strict records

For $p_i(\sigma)=\sigma(p_i)$ on the labelled list, $a_N(\sigma)=\sigma(a)$ with $a=\sum_i p_i x_i^N$ in the common field $K$.
For $a\ne0$, factoring the principal fractional ideal gives
$$
 \mathbb E_\sigma\log|\sigma a|
 =\frac{\log|\mathrm N_{K/\mathbb Q}a|}{[K:\mathbb Q]}
 =\frac{\sum_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(a)\log\mathrm N\mathfrak p}{[K:\mathbb Q]}
 \ge-h_f(a).
$$
Both members of every complex pair count.
In an extension the negative part of each order scales by the relative ramification index while the log norm scales by the relative residue degree.
The products of the relative indices and residue degrees sum to the extension degree over the primes above a given prime, proving field invariance after division.
The arithmetic-geometric mean inequality now gives (3).

The following boundary example tests what happens when each label receives its conjugates in a different order.
Take $P=X-1$ with three extra labels so the list is $1,-1,1,-1$ in $K=\mathbb Q(\sqrt2,i)$.
Index its four embeddings by $\sigma(\sqrt2)=s\sqrt2$ and $\sigma(i)=ti$ for $s,t\in\{1,-1\}$.
Give the first pair the weights $(1\pm3s\sqrt2/8)/4$ in order and the second pair $(1\pm5t\sqrt2/8)/4$.
All weights are positive and sum to one, and every label separately receives the full multiset of its conjugate values.
Yet $a_1=(3s+5t)\sqrt2/16$ is always nonzero and has mean modulus $5\sqrt2/16$.
At the identity the value is $1/\sqrt2$, and the ideal generated by $\sqrt2$ has norm $4$ in this quartic field.
Thus $e^{-h_f(1/\sqrt2)}=4^{-1/4}=1/\sqrt2$.
The smaller mean rules out extending (3) to independently permuted conjugates.
These weights fail simultaneous conjugacy, and (2) still applies.

For shrinking strict records the bounded-degree coefficient bound forces $d\to\infty$.
Removing a zero root or extracting a positive-measure proper factor would contradict strict decrease.
Eventually $e^\mu<2$ forces a unit constant term and $e^\mu<\theta_0$ gives reciprocity by Smyth for the irreducible monic polynomial.
The positive measure and irreducibility exclude torsion roots, so inversion has no fixed points.
If $L=\mathbb Q(x^n)$ were proper in $\mathbb Q(x)$, all extensions of an embedding of $L$ would give $x$ the same modulus.
The product of these images is the corresponding image of the relative norm $\gamma$.
Counting the extensions from $\mathbb Q(\gamma)$ to $L$ gives $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease even at equality.
Separability and full degree for every power exclude torsion quotients.
The labels are therefore uncompressed inverse pairs.

The canonical partition supplies $u$ blocks of pairs and each choice in C995 v1 gives $2u$ groups of size $b=d/(2u)$, including the two intrinsic halves in the oriented case.
In that case two lifts of a three-cycle supported on its own pairs differ by a kernel sign constant on each block and supported on at most three pairs, hence agree for $b>3$.
These intrinsic lifts have two orbits in the orientation of C345 v274, one on the selected representatives and one on their inverses.
Only their sizes and fixed membership are used.
I checked the quantitative bound in C901 v150 (2) on this same degree.
Different labels give independent conjugates by equality of positive heights and exclusion of torsion products and quotients.
Their joint degree is at most $v=2d(b-1)$ since fixing one root preserves its block.
There are $\binom{n+2}{2}>v$ monomials through degree $n=\lceil\sqrt{2v}\rceil$, so their values satisfy a nontrivial rational relation.
Choosing an irreducible rational factor that vanishes at the pair gives a plane curve with degree of definition at most $n$ by homogenization.
Independence excludes every proper torsion coset through it.
The projective height is at most $2\mu/d$, and AV12 in dimensions two and one gives the lower bound $1/(n(29920\log(4n))^{18})$.
Using $n\le2\sqrt v\le2d$ gives $u<d/(2(b-1))\le16\mu^2(29920\log(8d))^{36}$.
Hence $b\ge d^{2/3}$ eventually and the group error is at most a constant times $d^{-1/6}\sqrt{\log(2d)}$.

A first nonzero moment of positive index exists since vanishing through the number of labels would contradict the rank bound at the next index.
Simultaneous conjugacy makes that index common.
When $R/N\to0$, (2) and (3) give $e^{-h_f(a_N)}\le\vartheta+o(1)$.
Thus $\vartheta\to0$ forces $h_f(a_N)\to\infty$, and integrality of this nonzero coefficient forces $1-\vartheta\to0$ because $h_f(a_N)=0$ and $0\le\vartheta\le1$.
The existence of a weight system with the specified behavior on such a sequence is outside the conclusion.

### Source evidence and limits

I found the local source evidence adequate for these uses.
I relied on the local edition and passage checks without consulting the original publications or re-auditing their proofs.
Equation (1) and Corollary 8 of Knill, arXiv v3, supply the transpose convention.
The expansion above checks its complex use directly.
Tao, Exercise 26 of 6 April 2009, identifies the Fejér mean, and the finite kernel expansion suffices here.
Den09 supplies the normalized circle integral and the Den09 audit deduces the root formula from the centered Jensen formula in Hay59, including boundary zeros, multiplicities and the leading coefficient.
BGH21 supplies the valuation convention.
I accept Smyth's strict threshold and the Amoroso–Viada height theorem at the recorded scopes for the record consequences.
I used the reviewed partition and orientation results at their fixed interfaces without repeating the underlying permutation group classification.
I checked the rank-one comparison only for a mixed original root with the determinant hypotheses of C904 v288, where the lower bound on finite cost excludes full integrality eventually.
This comparison supplies no step of (1)–(3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 v7 statement](../../claims/Yin_C_G1039_v7.md#statement) | I checked all hypotheses and quantifiers in (1)–(3) and both strict-record consequences. |
| [Finding](#finding) | [Scope of the question](../../claims/Yin_C_G1039_v7.md#origin) | I checked the distinction between the first coefficient and the whole determinant. |
| [Finding](#finding) | [Triangular determinant](../../claims/Yin_C_G1039_v7.md#mass) | I checked the one-sided vanishing, rank, two scalings, complex minors and excess constant. |
| [Finding](#finding) | [Subset derivatives](../../claims/Yin_C_G1039_v7.md#weights) | I checked (6) and (7), the Poisson kernel, truncation and integration of capped weights. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G1039_v7.md#transfer) | I checked the test polynomials, radial bound, real part and fourth-root exponent. |
| [Finding](#finding) | [Group estimates](../../claims/Yin_C_G1039_v7.md#groups) | I checked the common power, ordered differences, summed exterior costs and variable exceptional weights in (9) and (2). |
| [Finding](#finding) | [Arithmetic conclusion](../../claims/Yin_C_G1039_v7.md#denominator) | I checked field invariance, (3), the role of simultaneous conjugacy and the two limits. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#unrestricted) | I checked the fixed-rank mixed-root comparison with arbitrary torsion padding. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used the total logarithmic root formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease in (9), algebraic units, reciprocity and preservation of degree. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the inverse-pair blocks, representative choices and eventual lower bound on the half size. |
| [Finding](#finding) | [Knill v3](../literature/Kni14/readme.md#edition) | I checked the transpose and adjoint conventions in (1) on page 1 and Corollary 8 on page 16. |
| [Finding](#finding) | [C904 v329 comparison](../../claims/Yin_C_G0904_v329.md#transfer) | I checked the analytic transform and the real-part argument of (10)–(12) at the weighted interface. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the geometric expansions and unit mass at the reciprocal exterior point. |
| [Finding](#finding) | [Tao 2009](../literature/Tao09/readme.md#fejer) | I checked the indexing and probability normalization of Exercise 26 in the notes dated 6 April 2009. |
| [Finding](#finding) | [C904 v329 reflection](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the single-power discriminant estimate of (6) with the actual group cost retained. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the product formula with the full set of complex embeddings and relative local degrees. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithms in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen after removing any monomial at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and boundary treatment in the TIFR edition, Part I, pages 3–4. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer orders and absolute prime norms of arXiv v5, Section 2, page 4. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the norm and denominator calculation at (16). |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the field extension factors and the quotient of integral norms. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained inspection scope on pages 169–175 and the unused endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the hypotheses and strict multiplicative inequality on printed page 169. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm and embedding multiplicities in (17)–(18). |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked trivial compression, inverse labels and pairwise independence across labels. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the partition theorem at measure ceiling one and full degree. |
| [Finding](#finding) | [Canonical partition](../../claims/Yin_C_G0345_v270.md#partition) | I used the unique system of minimal nontrivial blocks and its equal sizes. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the hypotheses and the size of each inverse selection. |
| [Finding](#finding) | [Oriented halves](../../claims/Yin_C_G0345_v274.md#cycles) | I checked how the supported lifts identify the two intrinsic halves in the oriented case. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#action) | I checked which representative choices are permitted in each case. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted block count in (2) for two roots per label. |
| [Finding](#finding) | [Block count proof](../../claims/Yin_C_G0901_v150.md#curve) | I checked the joint degree, plane curve, exclusion of torsion cosets and numerical constants. |
| [Finding](#finding) | [AV12 U001](../literature/AV12/Yin_U001.md#av12-u001) | I used the published Theorem 1.1 on page 357 at ambient dimension two and curve dimension one. |
| [Finding](#finding) | [AV12 degree](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the setwise degree convention of Definition 2.1(iii) on page 360. |
| [Finding](#finding) | [R2226](Yin_R_G2226_v1.md#finding) | I checked the scope of the earlier mixed-root and unrestricted torsion comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of strict records and the all-power norm argument. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the prior application to two roots per label and the two selection conventions. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I used the reviewed block action at its bounded-measure hypotheses. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the prior coverage of localized cycles and the canonical orbits. |
| [Finding](#finding) | [R562 v1210](Yin_R_G0562_v1210.md#finding) | I checked the prior coverage of the AV12 substitution for arbitrary blocks. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked its treatment of the total measure and centered Jensen formula. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the attribution of the formula and the boundary-zero qualification. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review on the relative norm identity. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | I checked the earlier coverage of the Poisson probability convention. |
| [Finding](#finding) | [R2899](Yin_R_G2899_v1.md#finding) | I checked the prior scope of the reflected series and real-part estimates. |
| [Finding](#finding) | [R3408](Yin_R_G3408_v1.md#finding) | I checked the prior coverage of log norms and embedding counts. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I checked the extension and product formula conventions at the same fixed input. |
