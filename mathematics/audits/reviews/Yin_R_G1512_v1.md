---
author: Yin
---

# Independent review of exact torsion exceptions and rotation products

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T19:52 UTC an independent Codex reviewer for Yin found the full [v912 statement](../../claims/Yin_C_G0345_v912.md#statement) and argument valid at the stated effective orders.
The reviewed file has SHA-256 `EE755448F98087F5B4C7E3C28516409F99AD52CA91F5A561B7058B52A81D2B64`.
The reviewer had no part in development and received the fixed candidate and review instructions without proposer discussion or a prior verdict.
I checked the identities, the general proof and the required premises before consulting source findings and the [earlier review of the residue argument](Yin_R_G0562_v341.md#cyclic-two-row-exterior-budget-review).
I found no unresolved mathematical or source obligation for this use.
This finding supports adoption of v912 and makes no assessment decision.

### The three witnesses

Write \(P=A+B\).
In all three pairs \(A(0)=1\) and \(B/z\) has nonzero constant term.
The supports give \(P(\zeta z)=A(z)+\zeta B(z)\) for every \(\zeta^n=1\), including roots of smaller order.
Rotation preserves root multiplicities and the absolute leading coefficient.

At two, \(1+2z+z^2=(1+z)^2\), and the only zero of \(B\) is excluded by \(A(0)=1\).
At three, multiplying \((1-3z+3z^2-z^3)(1+z)\) gives \(1-2z+2z^3-z^4\).
Away from zero the two rows vanish only at \(z^3=-1/2\) and \(z^3=-2\), respectively.
In both cases the coefficient of \(z\) in \(B\) has absolute value two, excluding either sign of \(zA\).

At four, using \(t\) for the row variable, I obtain
\[
 U+V=t+t^4,\qquad U+t=(1+t^3)(1+t-t^2).
\]
Thus a common zero would have to be zero or a root of \(1+t^3\), where \(U\) is respectively \(1\) or \(-t\ne0\).
Substitution by \(z^4\) and the extra \(z\) in \(B\) preserve coprimality.
In each example the unit constant of \(A\) excludes a common integer content as well.
Here \(V(0)=-1\) excludes \(V=U\), and the linear coefficient of \(V\) is one while that of \(-U\) is zero.

For the middle and last factors \(C,F\) of the displayed product in [the examples](../../claims/Yin_C_G0345_v912.md#examples), coefficient multiplication gives
\[
\begin{aligned}
 C(1-z^3)(1-z^5)&=1-z-z^{15}+z^{16},\\
 F(1+z^3)&=1+z^9,\\
 (1+z^7)CF&=1-z+z^5-z^8+z^9+z^{12}-z^{13}+z^{16}-z^{20}+z^{21}\\
 &=U(z^4)+zV(z^4).
\end{aligned}
\]
Cancellation in the divisor factorizations of \(z^k-1\) leaves \(\Phi_{15}\) for \(C\), \(\Phi_{18}\) for \(F\), and \(\Phi_2\Phi_{14}\) for \(1+z^7\).
The degrees of \(\Phi_2,\Phi_{14},\Phi_{15},\Phi_{18}\) are \(1,6,8,6\), respectively.
All three sums have unit absolute leading coefficient and only circle roots, giving total logarithmic measure zero for every required rotation.
As checks on the multiplicities, \((D,M,X)\) is \((2,4,4)\) at two and \((4,10,27)\) at three, since \(A(-1)=2\) in the first case and \(A(1)=3,\ A(-1)=-1\) in the second.
At four \(D=M=21\) and the product identities below give \(X=1\).
An independent check gives \(|\operatorname{Res}(U,V)|=|\operatorname{Res}(U,t(1+t^3))|=1\).
Indeed \(U\) has unit leading coefficient, \(V=U+V\) at its roots, and \(U\) has absolute value one at zero and at each root of \(1+t^3\).

These are exact counterexamples for every positive threshold in the corresponding lower-order versions of [v910 (1)](../../claims/Yin_C_G0345_v910.md#statement).
Only the comparison of statements is used.
The order-five implication, the discovery trials, search completeness and a gap for strictly positive measures lie outside this finding.

### Reduction and separation of roots

For coprime integral rows in distinct classes, exactly one row has a nonzero constant term, since otherwise both are divisible by \(z\).
At zero measure the nonzero constant has absolute value one by the root formula, so relabeling and an overall sign suffice for the stated normalization.
Put \(g=\gcd(d,b_0)\).
All exponents are multiples of \(g\), and removing the substitution \(z\mapsto z^g\) gives \(n=d/g,\ b=b_0/g\) with \(\gcd(b,n)=1\).
The circle mean is unchanged by this covering.
Every nonzero point has \(g\) distinct preimages with nonvanishing derivative, preserving each local multiplicity and detecting any common zero in either direction.
The first row excludes a common zero at zero.
One must use the order of the class difference, so a presentation modulo four with difference two does not give the order-four conclusion.

For the reduced sum, disjoint supports and \(b>0\) give a nonconstant integral \(P\) with \(P(0)=1\).
The root formula at \(m(P)=0\) forces \(|\operatorname{lc} P|=1\) and all roots in the closed disk.
After a possible sign change Kronecker applies, including for repeated roots.
If \(P(\alpha)=A(\alpha)=0\) then \(\alpha\ne0\) and \(\alpha^n\) is a common zero of \(U,V\).
Consequently \(X=|\operatorname{Res}(P,A)|\) is a positive integer, with no missing leading factor.
Indeed the signed product over the roots is a Galois-invariant algebraic integer.

For every root \(\alpha\) of \(P\) and \(\omega^n=1\) one has \(P(\omega\alpha)=A(\alpha)+\omega^b B(\alpha)=(1-\omega^b)A(\alpha)\).
The last expression cannot vanish for \(\omega\ne1\) since \(b\) is prime to \(n\) and \(A(\alpha)\ne0\).
Equality of two \(a\)-th powers for \(a\mid n\) would make the quotient of the roots such a rotation unless the roots coincide.
If an odd prime \(p\mid n\) divided a root order \(h\), the \(p\) distinct residues \(1+th/p\bmod h\) for \(0\le t<p\) would all be units at the other primes of \(h\).
At \(p\) none fails when \(p^2\mid h\), and exactly one fails otherwise.
At least two units remain, yielding primitive conjugates whose quotient has order \(p\), a contradiction.
For even \(n\), \(4\mid h\) would make \(1+h/2\) a unit modulo \(h\), giving the forbidden conjugate \(-\alpha\).

### Products and constants

Set \(K=M-D=\sum_\alpha r_\alpha(r_\alpha-1)\ge0\).
For any \(a>1\) dividing \(n\), the nonidentity \(a\)-th roots are permuted by the \(b\)-th power map and \(\prod_{\omega\ne1,\ \omega^a=1}(1-\omega)=a\) by evaluating the geometric sum at one.
Multiplying (3) and factoring the left side over **ordered** pairs gives
\[
 a^D X^{a-1}
 =a^M\prod_{\alpha\ne\gamma}
 \left|\frac{\alpha^a-\gamma^a}{\alpha-\gamma}\right|^{r_\alpha r_\gamma}.
\]
The diagonal contributes \(a\) per copy of a pair since \(|\alpha|=1\), accounting for \(r_\alpha^2\) copies.
Off the diagonal, removing the identity rotation from the full product divides by \(|\alpha-\gamma|\).
For \(a=p^j\) with \(p\) odd, powering permutes each primitive orbit with its constant multiplicity, so the off-diagonal product is one and \(X^{p^j-1}=p^{jK}\).

For even \(n\), taking \(a=2\) gives the off-diagonal product \(\left|\prod_{\alpha\ne\gamma}(-\alpha-\gamma)^{r_\alpha r_\gamma}\right|\).
It is nonzero by separation, and the signed product is integral over \(\mathbb Z\) and fixed by every automorphism of the splitting field over \(\mathbb Q\).
It is therefore an integer, giving \(2^K\mid X\) and \(X\ge2^K\).
For \(4\mid n\), \(b\) is odd, so \((1-i^b)(1-(-i)^b)=2\).
The two rotations give \(2^D X^2\), with pair factor \((i\alpha-\gamma)(-i\alpha-\gamma)=\alpha^2+\gamma^2\) and diagonal contribution \(2^M\) in absolute value.
The squares have odd orders since no root order is divisible by four.
Squaring the original roots is injective by separation and commutes with Galois, so it transports the multiplicities to a Galois-stable multiset.
Squaring permutes each such odd-order orbit.
Hence the products of \(|\alpha^4-\gamma^4|\) and \(|\alpha^2-\gamma^2|\) over unequal pairs with their weights coincide and are nonzero.
Their quotient gives off-diagonal contribution one, proving \(X^2=2^K\).

### Squarefreeness and both resultants

Suppose \(K>0\).
Two distinct odd prime divisors of \(n\) would each have to be the sole prime divisor of \(X>1\).
For \(p^2\mid n\) with \(p\) an odd prime, raising \(X^{p-1}=p^K\) to \(p+1\) contradicts \(X^{p^2-1}=p^{2K}\).
If \(n\) is even with an odd prime divisor, the odd-prime identity forces \(X\) odd while \(2^K\mid X\) forces it even.
For \(4\mid n\), \(2^{2K}\le X^2=2^K\) also rules out \(K>0\).
This exhausts the composite orders, including every higher power of two.
Thus each \(r_\alpha=1\), and the odd-prime or fourth-order equality gives \(X=1\).

Real coefficients and circle roots give inversion symmetry with multiplicities, hence \(P^*=\pm P\) by the endpoint units.
For \(n\ge3\), write \(b=qn+r\) with \(0<r<n\).
The second row in [v341](../../claims/Yin_C_G0345_v341.md#rows) then uses \(t^qV(t)\), still coprime to \(U\).
Reversal sends \(j\) to \(D-j\bmod n\) and preserves \(\{0,r\}\).
The option \(D\equiv0\) would require \(2r\equiv0\), impossible since \(r\) is a unit modulo \(n\).
Thus \(D\equiv r\) and \(D=\deg B\).
This uses only the residue argument, with reciprocity already established here.

On the roots of \(A\), counted with multiplicity, \(P=B\), and the equal degrees give the same leading factor \(|\operatorname{lc} A|^D\).
Consequently
\[
 X=|\operatorname{Res}(A,P)|=|\operatorname{Res}(A,B)|
   =|A(0)|^b|\operatorname{Res}(U,V)|^n .
\]
The monomial gives the first factor in the last expression.
Each root of \(U\) contributes \(n\) evaluations of \(V\) per copy, and the remaining leading factor is \(|\operatorname{lc} U|^{n\deg V}\).
This also handles constant \(V\), and constant \(A\) means \(A=U=1\).
It follows that \(X=1\) gives the claimed unit resultants, in particular for every composite effective order.

### Source scope

I checked Smyth's arXiv v2, p. 322 (1)–(2), for the complex root formula and normalized circle mean, including integrable logarithms at circle zeros.
I used the stated linear-factor form of Jensen's formula without reviewing its original proof.
I checked the finite root-squaring proof in MV226 version 1.0, README §3 at commit 25cfec788c330430968048a3f95a88e2d952f440.
Its repeated bounded integral polynomial gives a permutation of the powered roots, forcing each nonzero root to be torsion.
I checked Bell's 12 April 2017 notes, p. 3 and pp. 6–7, for divisor factorization and the statement of cyclotomic irreducibility over \(\mathbb Q\).
I accept that established statement without re-auditing its historical proof.
It ensures equal multiplicities throughout each primitive orbit for rational \(P\).
The resultant normalization agrees with the recorded JT26 convention.
No powered minimal polynomial is substituted for a multiset of conjugates, and no numerical or search evidence is needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v912.md#statement) | All three exceptions, exact proportionality threshold comparison and stated effective-order rigidity. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0345_v912.md#examples) | All coefficient, coprimality, cyclotomic, rotation, multiplicity and nonproportionality checks. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0345_v912.md#rigidity) | Reduction, hypotheses, all of (2), composite cases, squarefreeness and both resultant conclusions. |
| [Finding](#finding) | [Product proof](../../claims/Yin_C_G0345_v912.md#product) | Separation, root orders, weighted products for every indicated divisor, divisibility and exact constants. |
| [Finding](#finding) | [Two residues](../../claims/Yin_C_G0345_v341.md#rows) | Reversal of the occupied classes for a reciprocal sum with reduced order at least three. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral polynomial after sign normalization, nonzero constant and closed disk roots. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor factorization and irreducibility over the rationals for every positive order. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicities and leading coefficient for complex polynomials. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Product convention with all leading powers and multiplicities. |
