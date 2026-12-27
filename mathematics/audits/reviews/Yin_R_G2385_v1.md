---
author: Yin
---

# Independent review of phase removal and the rational graph on two powers

## Finding

I found no mathematical gap in (1)–(3) of [C345 v1011](../../claims/Yin_C_G0345_v1011.md#statement) at the cited input scopes.
The phase removal holds on the tail at every degree satisfying $2N<D$, even along a sequence of unbounded degrees.
The full parameter estimates in (3) use a fixed upper bound for $N$.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T21:01 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0345_v1011.md` at SHA-256 `86F7445611DE4ADDB43A31C104744916E88C88226C9B3D9DF67A0058D581A0A6`.
I received the fixed candidate, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and prior review conclusions withheld.
I then compared the fixed input decisions, applicable review findings and local source evidence with the uses below.

### Conjugacy and the rotation

For a coprime integral pair $A,B$ presenting $R_0$, the cleared polynomial at a zero of $B$ has value $\operatorname{lc}(P_{\alpha^b})A^{\deg P_{\alpha^b}}\ne0$.
Away from poles its vanishing is exactly the conjugacy condition.
Removing content preserves the zeros, and primitivity of $P_{\alpha^a}$ gives integral divisibility by Gauss's lemma.
This calculation also covers a nonmonic source before the tail.
Eventually both extreme coefficients of $P_\alpha$ have absolute value one since they are nonzero integers bounded by $\exp\mu<2$.
Smyth's strict threshold gives conjugacy to the inverse, so all positive powers are units in distinct inverse pairs and meet the pullback convention of v919.

In v1005 (1) I took the input and target exponents to be $a,b$ respectively.
For common class size $f$ the class products have height $fh(\alpha)$ and degree $[\mathbb Q(\alpha):\mathbb Q]/f$, preserving total measure.
Their degree tends to infinity by bounded-degree finiteness and positive measure tending to zero.
The independent alternating actions of v270 therefore have at least five letters left in a different label's block after omitting the original label if present.
The stabilizer of the original label acts solvably on its roots by the possible class swap, the action on the cyclic ratio group and the translations in the kernel.
A sufficiently deep derived subgroup of the preimage of the indicated perfect alternating group fixes those roots and still surjects onto that group.
Moving the label of a conjugate $u$ realizing the image would move $u^b$, since equal powers imply torsion quotient.
Rationality fixes the value under the stabilizer of $\alpha$, which excludes that possibility for every $a,b,N$ simultaneously.

If $R_0(\alpha^a)=\eta\alpha^{\epsilon b}$, raising to $\epsilon$ gives phase $\zeta=\eta^\epsilon$.
Inversion preserves conjugacy here, and an embedding realizing the oriented value on $\alpha^b$ extends to an automorphism $\sigma$ of the splitting field.
Thus $\xi=\sigma(\alpha)/\alpha$ satisfies $\xi^b=\zeta$ and is torsion.
Conjugating the return and taking the ratio gives $(\sigma^2\alpha/\sigma\alpha)^b=(\sigma\xi)^b$.
Both evaluations are finite and nonzero.
The rotations $\xi^a$ and $(\sigma\xi)^b$ lie in $\mathcal A$, so the cross product for (4) has coefficients there, degree at most $2N$ and a root of degree at least $D$ over that field.
The strict inequality forces the identity.

A monomial would have rational unit coefficient and force $as=b$ for an integer $s$.
Thus a zero or pole in $\overline{\mathbb Q}^{\times}$ has an orbit of exactly $r=\operatorname{ord}(\xi^a)$ points of the same kind, giving $1\le r\le N$.
Iteration yields $\sigma(\zeta^r)=1$, so $\zeta^r=1$.
In the residue basis over $\mathbb Q(Z^r)$ the rotation acts after scalar extension with eigenvalues $(\xi^a)^i$ for $0\le i<r$.
Only the constant component of $R_1^r$ survives, with coefficient already in $\mathbb Q(Z^r)$.
Taking powers of the two entries and substituting $Z^r$ each preserve coprimality, so $r\deg S=rN$ and evaluation gives (1), including $r=1$.

### Orientation and the two rows

The inverse conjugate gives the reciprocal identity for $S$ since clearing the Laurent powers gives degree at most $2N$ and $\alpha^{ra}$ still has degree at least $D$.
The orders at zero and infinity are $s$ and $-s$.
Removing $Z^s$ divides the numerator for $s>0$ and the denominator for $s<0$, leaving both endpoints finite and nonzero.
The new map is nonconstant since a monomial $S$ would again force $as=b$ by (1).
The exponent $b-sa$ cannot vanish.
Keep the map for $b-sa>0$ and invert it for $b-sa<0$, giving the positive exponent $r|b-sa|$ in both cases.

A nonconstant common factor after extracting $c_0$ would give a nonconstant common factor of the original pair upon substituting $Z^{c_0}$.
Injectivity of substitution preserves reciprocity, and the endpoints give nonzero constants and equal positive degrees $n\le N$ after joint normalization.
Now $a_1=ra c_0$ cannot divide $b_1=r|b-sa|$ since that would imply $a\mid b$.
After dividing by $g$ we have $j/q=|b/a-s|/c_0\le1+N$.
This step allows either ordering of $j,q$.
The field of $y$ contains $x=R(y)$, so Bézout's identity for $j,q$ recovers $\beta$ from these two nonzero elements.

### The dependence and the logarithmic derivative

The rows are disjoint modulo $a_1$, with extreme exponents $0,W=n a_1+b_1$.
All differences are multiples of $g$.
Both constants occur, so the differences include $b_1$ and their integer span contains $a_1$ since the combined positive exponents of $U,V$ have gcd one.
Their gcd is exactly $g$.
Write any rational relation on these positions as $A(y)-xB(y)=0$ with both degrees at most $n$.
Then $(AV-BU)(y)=0$, and $y=\alpha^{a_1}$ has rational degree at least $D>2n$.
Thus $AV=BU$, and coprimality and the degree caps force a common scalar multiple, including the zero pair.
The original vector has full support, excluding every nonempty proper zero subsum.
Coprimality persists over the algebraic closure, so linearity in $X$ gives absolute irreducibility.
The operator $T\,d/dT$ on $F(T^j,T^q)$ gives precisely $jXF_X+qYF_Y$ on substitution.
Its coefficient at zero vanishes and its top coefficient is $-(nq+j)V_n\ne0$, where $V_n$ is the leading coefficient of $V$.
Vanishing at $\beta$ would therefore give a second independent rational relation on the original powers.

### Span, height and slope

Choose a fixed integer $B$ bounding the varying degrees $N$.
Apply C944 v6 and v7 at $\alpha$ with term cap $2B+2$ and coefficient ratio degree one over $\mathcal A$.
The actual nonzero terms satisfy the subsum hypothesis of v7, and joint primitivity makes their projective height $L$.
Thus $nq+j=W/g=o(D^{1+\delta})$ for each fixed $\delta>0$ and $L\gg_B\log D\to\infty$.
The fixed term cap enters both estimates.
The degree comparison in (4) uses neither estimate.

For the $t$ terms the rational coordinate matrix has rank $t-1$, preserved by the invertible power basis evaluation matrix.
Over a splitting field each selected row has local maximum $\max(1,|\sigma\alpha|_v)^W$ and height $Wh(\alpha)$.
The maximal minors represent the original projective vector and cost a factor $(t-1)!$ only at infinity.
This gives $L\le(t-1)Wh(\alpha)+\log((t-1)!)$.
For each successive gap $m$ the translated upper sum is a nonzero algebraic integer.
The upper terms bound it by $t e^L$ at modulus at most one, and the opposite lower sum gives the extra factor $|\sigma\alpha|^{-m}$ outside.
Its nonzero integral norm gives $mh(\alpha)\le L+\log t$.
Summing gives $Wh(\alpha)\le(t-1)(L+\log t)$.
These arguments extend the comparisons in C901 v622 using the rank proved here for arbitrary bounded $t$.

Since $Wh(\alpha)=(nq+j)h(\beta)$ and $1\le n+j/q\le 2B+1$, both $qh(\beta)=a_1h(\alpha)$ and $Wh(\alpha)$ are comparable to $L$.
Dimitrov's bound applies to the original noncyclotomic monic irreducible of degree $d_1\ge D>1$.
The highest exponent in the shifted row exceeds every other exponent in that row by at least $a_1$ and every exponent in the other row by at least $b_1$.
At the house embedding its coefficient has modulus at least one, so $\min(a_1,b_1)\log 2/(4d_1)\le L+\log t$.
Dividing by $a_1$ gives $\min(1,j/q)\ll_B d_1 h(\alpha)=\mu$.
This forces $j<q$ eventually and then $jh(\beta)=O_B(\mu L)=o(L)$.

### The power field

Choose $i$ attaining $D$ and put $E=\mathcal A(\alpha^i)$.
Since $E$ contains all $i$th roots of unity, the extension $\mathcal A(\alpha)/E$ is Galois and the ratios $\sigma(\alpha)/\alpha$ for its automorphisms form a cyclic group of order $l$.
This group fixes $z=\alpha^l$, which generates $E$ over $\mathcal A$ since $l$ divides $i$.
Base extension gives the lower bound $l$ on the ordinary relative degree of $\alpha$ over $\mathbb Q(z)$ and the power equation gives the upper bound.
Hence $m(P_z)=\mu$ and $d_z=eD$ with $e=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q]$.
The abelian height estimate in v6 forces $D\to\infty$ and $e\ll(\log D)^4$.

Each residue class modulo $l$ separately sums to zero by the relative power basis.
The subsum test leaves just the class of zero, so $l\mid g$ and $K\subseteq\mathbb Q(z)$.
The unit $\beta$ has infinite order, and extending scalars to $\mathcal A$ bounds the rational degree of every $\beta^m$ from below by $D$ for $m\ge1$.
The upper bound is $d$ by inclusion.
The specialized polynomial gives $d\le nq+j\le(B+1)q$ on the tail.
Together with $q\le nq+j=o(D^{1+\delta})$ for every fixed $\delta>0$ and $D\le d\le d_z$, this yields $\log q/\log d\to1$ and $\log d=O_B(L)$.

The relative discriminant norm is at least one, so $\delta_K\le\delta_{\mathbb Q(z)}$.
The squared modulus of the embedding determinant of the integral power basis of the order $\mathbb Z[z]$ equals the absolute field discriminant times the squared index.
The row lengths are at most $\sqrt{d_z}\max(1,|\sigma z|)^{d_z-1}$, giving $\delta_{\mathbb Q(z)}\le\log d_z+2(d_z-1)h(z)\le\log d_z+2\mu$.
Finally $\log d_z\le\log q+\log(B+1)+O(\log\log D)$, with the added terms and $2\mu$ absorbed by $o(L)$.
This uses the total measure of $z$ and allows further degree loss at $\beta$.

### Source evidence and limits

I found the direct source identifications sufficient for these uses.
I used Den09 v1 for total logarithmic measure and Smy08 v2 for absolute height with the degree divisor.
I accepted Dim19 v1, Theorem 1, at the statement depth recorded in Smy08 U001.
I checked the reciprocal threshold through Smy71 and the rational-base qualification of AD07, Theorem 1.3, which obtains an absolute constant using a fixed quadratic auxiliary base.

The mathematical prefixes of C345 v1005, C944 v6, C944 v7 and C901 v622 match the respective digests in R2348, R2359, R2365 and R2375.
I checked the pullback definition directly in v919.
I used the two height arguments and the tower comparison from v622 without assuming its five-term hypothesis for this graph.
For the lower estimate I checked the separate support for the varying-field degree estimate, geometric construction and relative ramification used by v6.
The fixed-field estimate in ND26 alone would be insufficient.
For the upper estimate v7 applies C933 v53 (2) to a fixed number of units on a subsequence, with the degrees of their fields allowed to vary under the stated height and discriminant condition.

I retained the statement and applicability scope of the Ope26u Jacobian inequality at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The external comparison of the final theorem supplies no separate challenge comparison for that declaration.
The ND26 input at Hexagon 2612.05226v1 retains the Ser26 Witt specialization at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, including the mathematical transcription, release correspondence and reported external checks.
The export traversal supplies no type check.
I used the local source inspections and checked the cited applications without reauditing the transitive proofs or replaying formal verification.
The reductions assume an actual return and make no claim of preserving cofactor cost or excluding the resulting graphs.
This review makes no adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0345_v1011.md#origin) | I checked the distinction between conjugate and prescribed targets. |
| [Finding](#finding) | [Two reductions](../../claims/Yin_C_G0345_v1011.md#statement) | I checked the varying inputs, strict threshold, all of (1)–(3) and dependence on the degree bound. |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_G0345_v1011.md#rotation) | I checked the pullback test, orientation, automorphism, degree, orbit, phase order and rational descent. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0345_v1011.md#rows) | I checked reciprocity, both signs of the order and return exponent, exponent extraction and field recovery. |
| [Finding](#finding) | [Dependence](../../claims/Yin_C_G0345_v1011.md#minimal) | I checked disjointness, width, gcd, rank, subsums, both height comparisons, irreducibility and the derivative. |
| [Finding](#finding) | [Slope](../../claims/Yin_C_G0345_v1011.md#scales) | I checked the original house embedding, the last gap in both orders and the eventual slope. |
| [Finding](#finding) | [Power field](../../claims/Yin_C_G0345_v1011.md#field) | I checked the residue classes, all power degrees, the exponent scale and the normalized discriminant error. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1011.md#limits) | I checked the fixed term cap, source qualifications and limits on what the normalization implies. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the reduced pair, joint content and primitive pullback definition. |
| [Finding](#finding) | [C345 v1005 (1)](../../claims/Yin_C_G0345_v1005.md#statement) | I checked uniformity of the image label for varying exponents and unrestricted map degrees. |
| [Finding](#finding) | [C345 v1005 labels](../../claims/Yin_C_G0345_v1005.md#labels) | I checked reciprocal units, class products, stabilizer actions and the surviving image with possible degree loss. |
| [Finding](#finding) | [C944 v6 (1)](../../claims/Yin_C_G0944_v6.md#statement) | I checked the fixed term cap, rational ratios and the lower bound for projective coefficient height. |
| [Finding](#finding) | [C944 v6 (3)](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing power, exact relative degree, total measure, growth of $D$ and degree of the compressed field. |
| [Finding](#finding) | [C944 v7 (1)](../../claims/Yin_C_G0944_v7.md#statement) | I checked the proper subsum condition and the upper bound for the original width divided by its gcd. |
| [Finding](#finding) | [C944 v7 unit sums](../../claims/Yin_C_G0944_v7.md#units) | I checked the distinction between fixed summand count and varying field degree. |
| [Finding](#finding) | [C901 v622 hypotheses](../../claims/Yin_C_G0901_v622.md#statement) | I checked the five-term restriction to delimit the use of the two arguments below. |
| [Finding](#finding) | [C901 v622 heights](../../claims/Yin_C_G0901_v622.md#compression) | I checked the minor and norm calculations with the rank and number of terms proved here. |
| [Finding](#finding) | [C901 v622 discriminant](../../claims/Yin_C_G0901_v622.md#field) | I checked the index, determinant and tower argument for the actual subfield. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked the class product degree and height and the equivalence of the two label descriptions. |
| [Finding](#finding) | [C345 v270 (1)](../../claims/Yin_C_G0345_v270.md#statement) | I checked that the alternating factors act independently and that the block size tends to infinity. |
| [Finding](#finding) | [C345 v775 (3)](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic power calculation behind the equality of total measures. |
| [Finding](#finding) | [C933 v53 (2)](../../claims/Yin_C_G0933_v53.md#statement) | I checked the subsum and field cost assumptions used for signed unit products in v7. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability normalization and leading coefficient. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the rational degree and invariance under field extension. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded Dim19 v1 theorem, the degree condition and the constant in the logarithmic bound. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict nonreciprocal threshold used in the label argument. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#rational-base) | I checked the abelian specialization and the positive lower bound at bounded relative degree. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the discriminant tower direction and normalization used in the field comparison. |
| [Finding](#finding) | [Ope26u U001 inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the fixed rate and varying degree condition behind the unit estimate. |
| [Finding](#finding) | [Ope26u U001 evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the recorded depth of acceptance of the Jacobian declaration. |
| [Finding](#finding) | [ND26 source scope](../literature/ND26/readme.md#independent) | I checked the cited boundaries of the factorization inputs to the lower estimate. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the reported Witt verification and the limitation of the export traversal. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I matched the reviewed text and the coverage of the stabilizer and phase conclusion. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I matched the compression and coefficient estimates and identified the inputs reviewed separately. |
| [Finding](#finding) | [R2365](Yin_R_G2365_v1.md#finding) | I matched the upper span estimate and its fixed sum and source qualifications. |
| [Finding](#finding) | [R2375](Yin_R_G2375_v1.md#finding) | I compared the prior height and field checks at their original five-term scope. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I checked coverage of the varying-field degree estimate in C944 v2 used by v6. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked coverage of the width and plane construction of C944 v4 used by v6. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked the scope of relative ramification in C944 v5 and its reliance on the separately reviewed steps of v1. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | I checked coverage of the fixed sum inequality and its Jacobian input. |
