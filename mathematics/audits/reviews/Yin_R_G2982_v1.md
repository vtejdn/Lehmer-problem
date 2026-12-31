---
author: Yin
---

# Independent review of the parameter gap on a growing set of rays

## Finding

I find the proof of C980 v17 complete for all the stated lists with $L\le D^{1/16}$ and arbitrary positive integer delays.
The absolute gap is for $\lambda$.
The upper estimate for $m(P)$ yields no positive lower bound for that measure, and this review makes no Task determination.

At 2026-12-30T23:27 UTC I reviewed the entire working file [C980 v17](../../claims/Yin_C_G0980_v17.md#statement) for Sheng Yin as an isolated Codex reviewer with no role in developing the proof.
The SHA-256 of the full file was `209C9A016C819DE4C0C5DFA11274000FF48CE4B949D2055C11FA3FA7E4BF3551`.
The delegation supplied the fixed candidate, research context, prior adoption labels and questions to test.
I received no prior verdict on v17 or proposer defense.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment sections withheld.
I then checked the applicable input decisions, earlier findings and local source records.
The bodies of C980 v16 and C1006 v1 up to the assessment history, each with a single final line feed, reproduce the reviewed file hashes in R2979 and R2978 respectively.

### The reciprocal sum and the integer moments

Conjugation invariance with multiplicities gives real $A$ of exact degree $D$, zero-free on the closed disk, with $A(0)=1$ and $A(1)>0$.
Reversing the first summand in length $N$ gives the second, so $P$ is monic reciprocal of degree $N$ with constant term one.
The sign at one gives a real root above one.
For C980 v1 take $\tau=\operatorname{arcosh}\lambda$ and the two disk maps $z^k,z^\ell A^*/A$.
Both have modulus one on the circle and vanish at zero.
The two Cauchy–Schwarz factors there are $e^{\tau/2}|1-e^{-\tau}u|$ for the respective maps $u$, and the functions inside the absolute values and $A$ have zero logarithmic means.
This verifies the stated upper bound with the full leading coefficient convention.

Failure of a uniform gap gives integral outputs with $\lambda\to1^+$.
Then $P(1)$ is a negative integer and (3) forces $A(1)\to\infty$ and $D\to\infty$.
The real coefficients, strict disk condition, common angular grid and eventually small $\lambda-1$ meet C980 v16 (2) exactly.
Its winding estimate $R\le L+2k$ for smaller $k$ and bound of seven per point for $k\ge KL^2$ use the same absolute threshold $1/K$ for $\lambda-1$.
Thus one can fix $C_0$ before choosing $B_0$, independently of $\ell$ and of repetitions.

Formal inversion of $P$ gives integral coefficients of $-zP'/P$.
The identity $\prod_{\beta^k=\lambda}(1-\beta z)=1-\lambda z^k$ gives the positive contribution $k\lambda^{j/k}$ for multiples of $k$ and zero otherwise.
Conjugation permutes the denominator factors in $A^*/A$, so the expansion with $W$ holds for the complex list.
The factor $z^\ell$ kills all errors below $\ell$.
When $\ell\le J$, the case $k>D+\ell$ would isolate $-\lambda$ at $D+\ell$.
Hence $N\le2D+2J\le3D$ eventually in precisely the range where (4) is needed.

### The product of divided derivatives

At each grid point the coefficient of order $r_\omega$ is a nonzero algebraic integer by binomial expansion.
Every automorphism of the cyclotomic field permutes these coefficients because $P$ is rational and the exact orders are preserved.
Their product is a nonzero rational integer even with order-zero factors.

Fix a permutation $\sigma$ with $a_{\sigma(i)}=\bar a_i$.
Index the reversed linear factors by $z-a_{\sigma(i)}$ at every point where the second summand is chosen.
Then $|\omega-\bar a_i|=|1-a_i\omega|$.
In a product of Taylor terms the union of the differentiated linear indices has cardinality at most $R$.
Each untouched index contributes $|1-a_i^L|=1-|a_i|^L$ across the full grid, and each touched index costs at most $2^L$.
There are at most $2^L(D+3)^R$ terms, and the nonlinear and monomial factors cost at most $4^L N^R$ by the binomial bounds.
Taking a term of maximum modulus therefore gives (4) with one exceptional set $I$.

Taking logarithms and restoring at most $R$ omitted summands gives $\sum_i |a_i|^L=O(L^3+L^2\log(2D))=o(D)$.
For at least half the indices $1-|a_i|\ge1/(2L)$ by the geometric sum.
On the quarter disk the squared modulus deficit of each corresponding disk factor is at least $(15/16)(1-|a_i|^2)/(5/4)^2$.
The rational prefactor is bounded since $|1-\lambda z^k|\ge5/8$ eventually.
The logarithmic series thus costs $O(e^{-cD/L})$ for some absolute $c>0$, and extracting the moments costs at most $J4^J$.
Since $D/L\ge D^{15/16}$, (5) follows including the exact range $\ell>J$.

### The exterior evaluation and both delay cutoffs

When $k\le B_0Ls$, the number of coefficient lists is at least $e^{s(s+1)/4}$.
At $1<X_0=\lambda^L\le2^L$ their smallest adjacent gap is at most
$$
2(s+1)\exp\big(-s^2/4+Ls\log 2\big)\le e^{-s^2/8}
$$
eventually since $L\le s/64$.
Two distinct lists give a nonzero difference polynomial even if their values agree.
Multiplication by $[X_0(1-X_0)]^s$ adds at most $2Ls\log 2$ to the logarithmic bound, leaving a value at most $e^{-s}$ in modulus.
On the interval the factor $4^{-s}$ absorbs $(s+1)e^{s/4}$ with the same margin since $\log 4-1/4>1$.
The coefficient length is bounded by $2^s(s+1)e^{s/4}\le e^{2s}$, unchanged by power substitution.

In this range $k=O(D^{1/8})$, $q=kL$ and $r\le3skL=O(D^{1/4})$.
All the exterior points map to $X_0$, and each stable point maps into $(0,1)$.
For $k>B_0Ls$ the choice $C=1$ gives $2r=4sL<k$ and permits omitting the exterior points.
In both ranges $n\le2D$ eventually, $2r\le J$, and $T$ has zero constant term and takes real nonnegative values at every listed point.
The integer formed with the $t_j$ has modulus at most $2De^{-2s}+e^{4s-c''D/L}=o(1)$.
Its vanishing bounds each square by the second term alone, giving (7).
For $\ell>J$ every square vanishes exactly, already impossible when $C=1$ in the second range.

### Recovery and separation

The leading coefficient of $Q$ has modulus at least one, so the distance to the nearest root raised to the power $r$ is at most $|Q(x)|$.
Since $Lr=O(D^{5/16})$, the exponent in (8) grows at least as a positive constant times $D^{11/16}$.
For the centered Hay59 formula one first removes the full power of $X$ dividing $Q$.
This preserves coefficient length, circle modulus and measure, leaves a nonzero center value and permits boundary zeros.
Thus $m(Q)\le\log\ell_1(Q)\le2s$.

For the first list the length $M$ and required exponent $E$ in C1006 v1 with $H=2s$ are both $O(D^{1/2})$ for its fixed absolute constant.
For the second, $Q_1=X(1-X^L)$ has the same distinct roots as $Q$, degree $L+1$ and measure zero.
With $n=D$ its length satisfies
$$
M\le400L(L+\log(D+2))+1\le20Ls<k,
$$
using $L+1\le2L$ and $\log(2D)\le2\log(D+2)$.
Here $E=O(L(L+\log(2D)))$ as well.
Both lengths are at most $J$ eventually, and both exponents are dominated by $D^{3/5}$ and $c''D/L$.
All original moduli are at most two.
The recovery theorem therefore applies to the actual lists before powering, allowing zeros among the labels and arbitrary multiplicities.
It gives (9) including full conjugate classes.
For the first list the original total measure is $\log\lambda$.
The Lipschitz argument of C1006 v1 (3) with the actual distances in (8) gives the sharper error $n\epsilon_D=o(1)$ directly.

Reversal preserves the circle mean even with a degree drop at zero.
Gauss's lemma and nonnegativity on the discarded integer factors bound the measure of the primitive squarefree part by $4s$.
Its roots include zero, the grid, every root of $Q$ and the inverses of all nonzero roots of $Q$.
For its degree $b\ge2$ the discriminant is a nonzero integer, as also follows from the integer resultant with the derivative after canceling the leading coefficient symbolically.
Keeping one squared distance and bounding all other pairs costs at most $2^{b(b-1)}e^{8(b-1)s}$ including the leading power $2b-2$.
Thus the separation exceeds $10\epsilon_D$ eventually since $b^2+bs=O(D^{1/2})$.

A stable label $y$ outside the circle would have $|y|\le1+\epsilon_D$ and $|y-1/\bar y|\le2\epsilon_D$.
Reality and reversal include the distinct second node in the same separation estimate.
For a unit label, the phase of the original parameter is a grid point within $2\epsilon_D$, forcing equality.
In the second range the explicit roots of $Q_1$ give the same conclusion since distinct grid points are at distance at least $4/L$ for $L\ge2$, and the grid for $L=1$ is a singleton.

### Exterior conjugates and the final signs

In the first range the conjugate of $b_0$ is within $2\epsilon_D$ of it, so $b_0$ is real and proximity to $\beta_0>1$ makes it positive.
For $\zeta^k=1$ the root $\zeta b_0$ of $Q$ and the label of $\zeta\beta_0$ are within $2\epsilon_D$ of one another, forcing equality.
If $b_0\le1$, comparison with the grid point one gives $b_0=1$.

If $b_0>1$, its monic irreducible factor in $F$ has positive measure at most $m(F)=o(1)$.
The algebraic integer $b_0$ differs from zero and one, so its multiplicative measure is eventually below the real root greater than one of $X^3-X-1$.
Smyth's theorem gives reciprocity, hence unit constant term and closure under inversion.
A circle conjugate would be a stable grid label and force $b_0$ itself to be torsion.
Every exterior conjugate is a rotation $\zeta b_0$, and each interior conjugate is the inverse of such a rotation.
Every embedding of the field of $b_0^k$ extends to the field of $b_0$, so the distinct conjugates of $b_0^k$ are exactly $b_0^k$ and $b_0^{-k}$.
Their sum is a rational algebraic integer strictly above two, yet it tends to two since $b_0^k\le\lambda e^{k\epsilon_D}$ and $k=O(D^{1/8})$.
This contradiction forces $b_0=1$, giving $\lambda-1\le e^{k\epsilon_D}-1\le2k\epsilon_D$ eventually.
Exact zeros for $\ell>J$ would force $\beta_0=b_0$, so both ranges now have $\ell\le J$.

After removing zeros at the origin from $F$, the absolute constant term is a positive integer at most one.
Every remaining root therefore has modulus one, also allowing the remaining polynomial to be constant.
If $v>R$, one nonzero stable label survives outside $I$ in (4), with $1-|a_i|^L\le L\epsilon_D$.
The exponential cost there has logarithm $O(L^3+L^2\log(2D))=o(D^{3/5})$, which makes the product too small.
Thus $v\le C_0L^2$ and $A(1)\le2^v(1+\epsilon_D)^D$.
With (11) this contradicts (3) in the first range.

In the second range $A_0(z)=z^D F(1/z)$ is integral of degree $v$.
Telescoping the linear factors costs at most $D\epsilon_D2^v(1+\epsilon_D)^D\le e^{-D^{3/5}/2}$ in coefficient length.
It follows from $A(1)\to\infty$ that $A_0(1)\ne0$ eventually.
Conjugation on its circle zeros acts by inversion with multiplicities, so the degree-$v$ reversal is proportional to $A_0$ and evaluation at one fixes the multiplier as $+1$, also for $v=0$.
The original reversal adds $z^{D-v}$.
Both $k>B_0Ls$ and $D-v+\ell$ exceed $v$ eventually since $s\ge64L$ and $B_0>100+C_0$.
At the smaller delay the constant coefficient of $A_0$ contributes $-\lambda$ once, or twice for equal delays.
Reversal preserves coefficient length, so the error is at most $2(1+\lambda)e^{-D^{3/5}/2}$.
The nearest integer is eventually $-1$ or $-2$ respectively, bounding $\lambda-1$ by that error in both cases.
Once again $2(\lambda-1)A(1)\to0$ contradicts (3).

### Source scope

I found the cited local source evidence sufficient for the definition, centered circle formula, content law, discriminant convention and nonreciprocal theorem used here.
I checked the statements and their applicability through those records without a fresh audit of the original publications.
The separation calculation uses the discriminant product alone.
The proof depends on the specified grid and its growth bound, and gives no such restriction for arbitrary stable factors.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0980_v17.md#origin) | I checked the comparison with the real test and the need to recover the original list. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0980_v17.md#statement) | I checked the uniform quantifiers, both delays, the total measure convention and the scope of (2). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0980_v17.md#moments) | I checked the integer series, conjugate relabeling, exceptional indices and uniform estimates (3)–(5). |
| [Finding](#finding) | [Integer test](../../claims/Yin_C_G0980_v17.md#test) | I checked the moving exterior value, both cutoffs, degrees, coefficient costs and the exact zero case in (6)–(7). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0980_v17.md#recovery) | I checked (8)–(10), both recovery lengths and tolerances, the primitive part and separation including inversion. |
| [Finding](#finding) | [Exterior points](../../claims/Yin_C_G0980_v17.md#outside) | I checked rotations, reciprocity, the conjugates of the power, the integer trace and (11). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0980_v17.md#completion) | I checked (12)–(13), the reversal sign and length, both delay coefficients and the contradictions. |
| [Finding](#finding) | [C980 v1](../../claims/Yin_C_G0980_v1.md#construction) | I checked the stable real polynomial construction and the full upper bound with positive delays. |
| [Finding](#finding) | [C980 v15 expansion](../../claims/Yin_C_G0980_v15.md#moments) | I checked the formal identity (8) and the initial range of exact moments as adapted to conjugate pairs. |
| [Finding](#finding) | [C980 v15 comparison](../../claims/Yin_C_G0980_v15.md#test) | I compared the nonnegative real test and its delay split with the new construction. |
| [Finding](#finding) | [C980 v16](../../claims/Yin_C_G0980_v16.md#statement) | I checked that (2) bounds the sum of all exact orders for this list and both delays. |
| [Finding](#finding) | [C980 v16 winding](../../claims/Yin_C_G0980_v16.md#crossing) | I checked the use of the signed count and the common threshold in the smaller delay range. |
| [Finding](#finding) | [C980 v16 tests](../../claims/Yin_C_G0980_v16.md#tests) | I checked that the two cancellations exclude high contact uniformly in the complementary range. |
| [Finding](#finding) | [C1006 v1](../../claims/Yin_C_G1006_v1.md#statement) | I checked (1)–(3) with the two choices of common polynomial, all tolerances and the actual paired distances. |
| [Finding](#finding) | [C1006 v1 interpolation](../../claims/Yin_C_G1006_v1.md#interpolation) | I checked the multiplicity constraint for every conjugate including unused nodes. |
| [Finding](#finding) | [C1006 v1 continuation](../../claims/Yin_C_G1006_v1.md#continuation) | I checked the moment range for the integer recurrence on the nonzero nodes. |
| [Finding](#finding) | [C1006 v1 powers](../../claims/Yin_C_G1006_v1.md#powers) | I checked monicity from the shifted determinant, repeated powered values and restoration of zeros. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 gives the total natural logarithm with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, corollary (1.2) applies after removing the zeros at the center and allows boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 on pages 162–163 gives the content law over the integers for the squarefree product. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 of the v2 preprint supplies the discriminant convention with the leading coefficient power. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The published theorem on page 169 applies to the monic irreducible polynomial of the exterior label. |
| [Finding](#finding) | [R2682](Yin_R_G2682_v1.md#finding) | I checked the earlier coverage of the reciprocal sum and its measure estimate. |
| [Finding](#finding) | [R2976](Yin_R_G2976_v1.md#finding) | I checked the earlier scope of the real power sum expansion and test. |
| [Finding](#finding) | [R2979](Yin_R_G2979_v1.md#finding) | I checked the adopted review of the exact multiplicity bound and its uniformity. |
| [Finding](#finding) | [R2978](Yin_R_G2978_v1.md#finding) | I checked the adopted review of recovery with increasing degree and arbitrary labels. |
