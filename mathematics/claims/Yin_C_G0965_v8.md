---
author: Yin
---

# A uniform gap for proportional changes of the two parity parts

<a id="origin"></a>
## Can both sides tend to measure one?

I studied the [infinite families and isolated changes](../strategies/Yin_S_G0052.md#families) for Sheng Yin on 29 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The classification [in C965 v2](Yin_C_G0965_v2.md#statement) leaves open the simultaneous size of the two logarithmic measures when the input has circle roots.
A research delegate pointed out that isolated changes can also exchange the roles of the two quadratic forms, with square or zero discriminant on the output side.
Here I include both directions and allow common factors throughout.

<a id="statement"></a>
## A gap independent of degree, weight and common factors

Let \(T=E+O,\ U=E'+O'\) be monic integral polynomials of the same degree \(g\) in \(t\), with \(E,E'\) containing the powers congruent to \(g\) modulo two and \(O,O'\) the other powers.
For a monic polynomial \(V\) of degree \(n\), write \(V^\sharp=z^n V(z+z^{-1})\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).

There is an absolute \(\epsilon>0\) such that
\[
 \left.
 \begin{array}{c}
 E^2+\lambda O^2=E'^2+\lambda O'^2,\quad \lambda>0,\quad O'\ne\pm O,\\
 \dim_{\mathbb Q}\langle O,O'\rangle=1
 \end{array}\right\}
 \quad\Longrightarrow\quad
 \boxed{\max\{m(T^\sharp),m(U^\sharp)\}\ge\epsilon.}                 \tag{1}
\]
This covers one zero part as well.
It requires neither irreducibility nor strict minimality.
In particular, for inputs of logarithmic measure below \(\epsilon\), all the outputs of the [infinite families (4)](Yin_C_G0965_v2.md#statement) have logarithmic measure at least \(\epsilon\).

<a id="pencils"></a>
## Two quadratic forms in an integral pair

First let \(A_0,B_0\in\mathbb Z[z]\) satisfy \(A_0(0)=1,\ B_0(0)=0,\ B_0\ne0\).
For integers \(h,c\) put
\[
       M(h,c)=\max_{\pm} m(A_0^2\pm h A_0 B_0+c B_0^2).
\]
There are absolute positive lower bounds
\[
 \begin{aligned}
 M(j,-c)&\gg1 &&(c\ge1,\ j\ge5),\\
 \max\{M(h,c),M(j,-c)\}&\gg1
                   &&(c\ge1,\ j>h\ge0,\ h^2\ge4c),
 \end{aligned}                                                       \tag{2}
\]
where \(j\) also is an integer.

Suppose along a sequence that the relevant maximum tends to zero.
Let \(\gamma>0>-\delta\) solve \(x^2-jx-c=0\).
Then \(m(A_0-yB_0)\to0\) for each of the four choices \(y=\pm\gamma,\pm\delta\).
Indeed the corresponding factors occur in the two products for \(M(j,-c)\) and each has constant term one, hence nonnegative measure.

The [three parameter bound (9)](Yin_C_G0345_v991.md#triple) for \(-\gamma,\gamma,\delta\) bounds \(2\gamma\) absolutely since the minimum separation is \(j\ge1\).
To apply it, remove the common factor of \(A_0,B_0\) normalized at zero, which is integral with nonnegative measure and preserves the order and initial coefficient of \(B_0\) on division.
After a simultaneous change of sign of \(B_0\) and of the three parameters if needed, this initial coefficient is a positive integer.
The bound uses just these three complex parameters, without a condition on the other fibers.
Thus \(j=\gamma-\delta\) and \(c=\gamma\delta\) are bounded.
Pass to a subsequence on which the integer parameters are fixed.

By the [first coefficient theorem](Yin_C_G0965_v5.md#statement), there must be a meromorphic disk map \(f\) with \(f(0)=0,\ |f'(0)|\ge1\) omitting the reciprocals of all parameters giving the indicated small measures.
Indeed take the normalized universal covering and use the nonzero integer initial coefficient of \(B_0\).
For \(j\ge5\) this contradicts the [three omission calculation](Yin_C_G0965_v4.md#three).
That calculation gives \(|f'(0)|<9/(2j)\) using just \(j,c\) and the omissions \(\pm1/\gamma,1/\delta\).
This proves the first assertion and handles the same range in the second.

For the remaining cases the roots \(\alpha\ge\beta>0\) of \(x^2-hx+c=0\) give the additional parameters \(\pm\alpha,\pm\beta\) by the same reasoning.
Use the union of the distinct parameters in applying the first coefficient theorem.
Since \(h\ge2\), for \(j=3\) we must have \(h=2,c=1\).
Here \(\alpha=\beta=1\) and \(\gamma=1/\delta=(3+\sqrt{13})/2\), so the [six omission bound](Yin_C_G0965_v7.md#question) gives a contradiction.

<a id="four"></a>
## The coefficient four with a square discriminant

For \(j=4\), the possibility \(h=3,c=1\) is [already excluded](Yin_C_G0965_v4.md#question).
The remaining pairs \((h,c)\) are \((2,1),(3,2)\), with \(\alpha=1,2\), respectively.
Apply the [fourth omission argument](Yin_C_G0965_v4.md#four) with
\[
 R_1=\sqrt{1+4c/j^2},\qquad \rho=1/R_1,\qquad
 W=-\rho\,\frac{1+\gamma f}{1-\gamma f},\qquad
 y=\rho\,\frac{\gamma-\alpha}{\gamma+\alpha}.
\]
Thus \(W\) omits \(0,1,\infty,y\) and takes value \(-\rho\) at zero.
Substituting \(\gamma=2+\sqrt{4+c}\) gives \(1/5<y<3/5\) in both cases.
In fact \(0.89<\rho<0.90,\ 4.23<\gamma<4.24\) in the first case and \(0.81<\rho<0.82,\ 4.44<\gamma<4.45\) in the second.

For the same inverse triangle branch let \(\tau(-\rho)=1+it,\ \tau(y)=is\).
The two right half-plane lifts there give
\[
         1\le t\le1/\sqrt\rho<6/5,\qquad
      \frac{|s-1|}{s+1}\le
      \frac{|1-\sqrt{y/(1-y)}|}{1+\sqrt{y/(1-y)}} .
\]
The second inequality uses the Schwarz lemma also when \(y>1/2\).
By monotonicity on the side, \(s\) lies between \(1\) and \(\sqrt{(1-y)/y}\), so \(4/5<s<2\).
The omitted lift \(p\) now satisfies
\[
                |p|^2=\frac{1+(s-t)^2}{1+(s+t)^2}\le\frac14 .
\]
Indeed \(3+3s^2+3t^2-10st\) is separately convex and negative at all four corners of \([4/5,2]\times[1,6/5]\).

Use the [bound \(L<4.4\)](Yin_C_G0965_v7.md#numbers) for Hempel's constant.
Combining the [three omission estimate](Yin_C_G0965_v4.md#three) with the punctured disk bound from the fourth omission gives
\[
 |f'(0)|\le \frac{L+\log R_1}{\gamma}
             \frac{\log(1/|p|)}{\sinh(\log(1/|p|))}
   <\max\left(\frac{4.4+1/8}{4.23},\frac{4.4+1/4}{4.44}\right)
                 \frac43\cdot0.7<1 .
\]
Here \(\log R_1=\tfrac12\log(1+c/4)<c/8\) and \(\log2<0.7\) by the exponential series through degree three.
This final contradiction proves (2).

<a id="reduction"></a>
## Reduction of a proportional change

In (1) interchange the two sides if needed to have \(O'\ne0\) and \(O=k O'\) with \(k\in\mathbb Q,\ |k|<1\).
Then
\[
                        E^2-E'^2=\lambda(1-k^2)O'^2 .              \tag{3}
\]
Remove \(K=\gcd(E,O')\), taken monic.
It is integral by Gauss's lemma.
It divides \(O\) and, by (3), divides \(E'\) as well, including all multiplicities.
The quotients are integral by monic division.
The roots of the gcd are stable under negation with multiplicity, so \(K(-t)=(-1)^{\deg K}K(t)\).
The quotients thus have the prescribed parities in their new degree.
Both lifted measures decrease by the same nonnegative \(m(K^\sharp)\).
It suffices to work after this division, keeping the notation with \(\gcd(E,O')=1\).

The [square factorization](Yin_C_G0965_v2.md#forms) applies with \(O'\) as the nonzero part on the right of (3).
Indeed \(E\) cannot have a real zero by positivity and coprimality, so the new degree is even, say \(2n\).
The factors \(E+E'\) and \(E-E'\) are coprime since a common root would annihilate \(E,O'\).
Their product is a positive constant times a square.
With \(A\) monic rational of degree \(n\), \(B\) primitive integral of smaller degree, and \(c>0\) rational, we get
\[
               E+E'=2A^2,\qquad E-E'=2cB^2.
\]
Writing \(A\) as a primitive integral polynomial divided by a positive integer shows that the square of this integer divides two.
Thus \(A\) is integral and \(E-A^2=cB^2\) makes \(c\) integral by primitivity.
Each square is even as a function of \(t\), and \(AB\) is proportional to the odd polynomial \(O'\).
Hence \(A,B\) have opposite parities.
Primitivity of \(AB\) gives integers \(h_0,j_0\) with
\[
           T=A^2+h_0 AB+cB^2,\qquad U=A^2+j_0 AB-cB^2,\qquad
                   h=|h_0|<|j_0|=j .
\]

If \(h^2<4c\), the [sum of squares argument](Yin_C_G0965_v2.md#records) gives \(m(T^\sharp)\ge\log(3/2)\).
It uses only this strict inequality and the integral polynomials \(A,B\) of distinct degrees.
For \(h=0\) apply the two-square argument directly to \(A^2+cB^2\).

Otherwise put
\[
    A_0=z^n A(z+z^{-1}),\qquad B_0=z^n B(z+z^{-1}).
\]
These satisfy the hypotheses for (2).
Changing \(z\) to \(-z\) reverses the sign of the mixed term, so \(m(T^\sharp)=M(h,c)\) and \(m(U^\sharp)=M(j,-c)\).
The second bound of (2) proves (1).

<a id="scope"></a>
## What remains of the comparison

For a sequence of [strict records](Yin_C_G0933_v35.md#records) with \(\mu=m(T^\sharp)\to0\), a nontrivial proportional change cannot have \(m(U^\sharp)\le k\mu\) with \(k=o(1/\mu)\).
In particular, the [comparison by positive factors](Yin_C_G0965_v1.md#comparison) cannot yield a contradiction from such a change with a bounded number of positive factors.
The result permits a large output with many positive factors.
It also leaves the changes with linearly independent \(O,O'\), even when their measures are both small.

## Assessment history

### Decision gap

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:41 |
| status | proved |
| reason | I accept the uniform gap including the reverse changes, common factors and the case of one zero part. The proof gives existence without a numerical value and does not address linearly independent parts. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Mathematical motivation, directions of exchange and scope of the earlier classification. |
| statement | [Gap](#statement) | Uniform lower bound on the larger measure, both estimates for quadratic forms in (2), and the consequences for the infinite families and comparison by positive factors. |
| argument | [Pencils](#pencils) | Both bounds in (2), uniformity, fixed parameters and all omission cases. |
| argument | [Coefficient four](#four) | Both new triples, side branches, heights, lift and exact numerical margins. |
| argument | [Reduction](#reduction) | Interchange, gcd, integrality, parity, discriminants and lifted measures. |
| argument | [Scope](#scope) | Asymptotic obstruction, strict records and remaining comparisons. |
| dependency | [Classification](Yin_C_G0965_v2.md#statement) | Scope and forms (3)–(4) in both directions. |
| dependency | [Factorization](Yin_C_G0965_v2.md#forms) | Positive scalar times the square of the larger part after division. |
| dependency | [Squares](Yin_C_G0965_v2.md#records) | Negative discriminant estimates without irreducibility, extended to zero multiplier. |
| dependency | [Triple](Yin_C_G0345_v991.md#triple) | Absolute (9) for just three complex parameters, with separation \(j\). |
| dependency | [First coefficient](Yin_C_G0965_v5.md#statement) | Fixed distinct finite parameters, arbitrary order, integral coefficient and attained extremum. |
| dependency | [Derivative](Yin_C_G0965_v4.md#question) | Positive nonsquare discriminant at \((3,1,4)\). |
| dependency | [Three omissions](Yin_C_G0965_v4.md#three) | Bound for \(j\ge5\) independent of \(h\) and base derivative estimate at four. |
| dependency | [Fourth omission](Yin_C_G0965_v4.md#four) | Two half-plane lifts, side orientation and punctured disk estimate. |
| dependency | [Six values](Yin_C_G0965_v7.md#question) | Exact set at \(j=3\) and derivative conclusion. |
| dependency | [Numbers](Yin_C_G0965_v7.md#numbers) | Rational and series checks, including \(L<4.4\) used at four. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Definition (9) and smaller positive competitors only. |
| dependency | [Comparison](Yin_C_G0965_v1.md#comparison) | Positive factor count, multiplicity and strictness for reducible outputs. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, additivity and roots on the circle. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Nonnegative means for fibers with constant term one. |
| dependency | [Gauss's lemma](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 on monic rational divisors, also after reversal. |
| review | [R2581](../audits/reviews/Yin_R_G2581_v1.md#finding) | Isolated independent review of both statements, the whole argument, numerical margins and the stated comparison. |

## Current assessment

[Selected decision](#decision-gap)
