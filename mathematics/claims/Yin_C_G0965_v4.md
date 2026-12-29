---
author: Yin
---

# A derivative bound for the omitted values of two quadratic forms

<a id="question"></a>
## Can the first derivative have modulus one?

On 29 December 2026 UTC I investigated this question as a research delegate for Sheng Yin in [S52](../strategies/Yin_S_G0052.md#competitors) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question concerns the factors of [the two forms in C965 v2, (3) and (4)](Yin_C_G0965_v2.md#statement).
It assumes the omitted values directly and leaves the passage from small Mahler measures to a disk map open.

Let \(h,c,j\) be positive integers with \(j>h\) and \(h^2-4c\) positive and nonsquare.
Write \(\alpha>\beta>0\) for the roots of \(x^2-hx+c\) and \(\gamma>0>-\delta\) for the roots of \(x^2-jx-c\).
Let \(f\) be meromorphic on the open unit disk \(\mathbb D\), with \(f(0)=0\), and suppose it omits
\[
        \pm 1/\alpha,\quad \pm 1/\beta,\quad \pm 1/\gamma,\quad \pm 1/\delta.
\]
Then
\[
                            |f'(0)|<99/100.                         \tag{1}
\]
Only the omissions \(\pm1/\gamma,1/\delta\) are needed for \(j\ge5\).
For \(j=4\) we also use \(-1/\alpha\).
The coordinating researcher suggested using Hempel's bound and then omitting one point in a lift for the small case.
Choosing \(1/\delta\) as the third omission puts both relevant lifts at heights between one and two.

<a id="three"></a>
## The first three omissions

Put
\[
 R=\frac{\gamma+\delta}{\gamma-\delta}=\sqrt{1+4c/j^2}>1,
 \qquad \rho=1/R,\qquad
 W=-\rho\,\frac{1+\gamma f}{1-\gamma f}.
\]
This Möbius transformation sends \(-1/\gamma,1/\delta,1/\gamma\) to \(0,1,\infty\), respectively.
At poles of \(f\) the function \(W\) extends with value \(\rho\).
Thus \(W\) maps \(\mathbb D\) holomorphically to \(\Omega=\mathbb C\setminus\{0,1\}\), with \(W(0)=-\rho\) and \(|W'(0)|=2\rho\gamma |f'(0)|\).

I use Hempel's estimate as given in [KRS11, arXiv:0911.0758v1, §2.3, p. 6, after Corollary 2.7](https://arxiv.org/pdf/0911.0758#page=6).
For any holomorphic \(V:\mathbb D\to\Omega\) with \(V(0)=-\rho\) it gives
\[
 |V'(0)|\le 2\rho(L+\log R),\qquad L=\frac{\Gamma(1/4)^4}{4\pi^2}. \tag{2}
\]
This is the case of three omitted values, with all three order parameters infinite.
I also use the ideal triangle covering in [KRS11, §2.3, p. 5, before Theorem 2.6](https://arxiv.org/pdf/0911.0758#page=5).
I use the [triangle covering](../audits/literature/KRS11/Yin_U001.md#cover) and [derivative estimate](../audits/literature/KRS11/Yin_U001.md#hempel) at the scope of the [source check](../audits/literature/KRS11/Yin_U001.md#inspection).
For the covering lifts, Schwarz lemma and beta integral I use the classical inputs checked in [R1504](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance), respectively Hat02 §1.3, ABR01 p. 123 and Nat26 (5.12.1).

For a rational bound on \(L\), write \(a_n=(3/4)_n/n!\) using the rising factorial.
By symmetry of the beta integral and expansion of \((1-x)^{-3/4}\) on \(0\le x\le1/2\),
\[
 \frac{\Gamma(1/4)^2}{\sqrt\pi}
   =2^{3/4}S,\qquad
 S=\sum_{n\ge0}\frac{4a_n}{(4n+1)2^n}
   \le4+\frac3{10}+\frac7{48}<4.45 .
\]
Indeed \(a_n\le a_2=21/32\) for \(n\ge2\), so the tail is at most \((4/9)(21/32)\sum_{n\ge2}2^{-n}\).
It follows that \(L=S^2/(\sqrt2\,\pi)<9/2\), using \(\sqrt2>1.41\) and \(\pi>3.14\).
Since \(\gamma=j(1+R)/2\), applying (2) to \(W\) gives
\[
 |f'(0)|\le\frac{L+\log R}{\gamma}
   <\frac{2(9/2+R-1)}{j(1+R)}\le\frac9{2j}.
\]
This proves (1) for \(j\ge5\).

<a id="four"></a>
## The fourth omission in the small case

As \(h^2>4c\ge4\), the only remaining possibility is \(j=4,\ h=3\).
Then \(c=1\) since \(c=2\) would give a square discriminant.
We have
\[
 \alpha=(3+\sqrt5)/2,\qquad \gamma=2+\sqrt5,\qquad \rho=2/\sqrt5.
\]
The omitted value \(-1/\alpha\) of \(f\) gives a further omitted value of \(W\),
\[
 y=\rho\,\frac{\gamma-\alpha}{\gamma+\alpha}
     =2-\frac4{\sqrt5}\in(1/5,1/2).
\]

In the upper half-plane \(\mathbb H\), take the ideal triangle bounded by the vertical lines through \(0,1\) and the semicircle of diameter \([0,1]\).
Use the triangle covering \(P:\mathbb H\to\Omega\) from KRS11 in half-plane coordinates, mapping the triangle conformally onto \(\mathbb H\).
Choose its inverse \(\tau\) on \(\mathbb H\) to send \(0,1,\infty\) to \(\infty,0,1\), respectively, in the boundary correspondence.
Thus \(\tau\) continues across \((-\infty,0)\) and \((0,1)\) with values on the vertical sides of real parts one and zero, respectively.
The symmetries \(z\mapsto1/\bar z\) and \(z\mapsto1-\bar z\) of \(\mathbb H\) correspond under \(\tau\) to the triangle symmetries \(w\mapsto1+1/(\bar w-1)\) and \(w\mapsto1/\bar w\), respectively, by their actions on the three vertices.
Their fixed points on the indicated sides give \(\tau(-1)=1+i\) and \(\tau(1/2)=i\).
Moving along either interval toward zero increases the height by the boundary correspondence.
Consequently
\[
             \tau(-\rho)=1+it,\qquad \tau(y)=is,\qquad t,s\ge1 .
\]

To bound the heights from above, lift the two maps from the right half-plane into \(\Omega\)
\[
                   u\longmapsto -u^2,\qquad
                   u\longmapsto \frac{u^2}{1+u^2}
\]
through \(P\), taking \(u=1\) to \(1+i,i\), respectively.
By uniqueness of lifts on the positive real axis, their values at \(\sqrt\rho\) and \(\sqrt{y/(1-y)}\), respectively, are \(1+it\) and \(is\).
Applying the Schwarz lemma in disk coordinates centered at the initial points gives
\[
 \frac{t-1}{t+1}\le\frac{1-\sqrt\rho}{1+\sqrt\rho},\qquad
 \frac{s-1}{s+1}\le\frac{1-\sqrt{y/(1-y)}}{1+\sqrt{y/(1-y)}} .
\]
Thus \(t\le1/\sqrt\rho<2\) and \(s\le\sqrt{(1-y)/y}<2\).

Let \(A(w)=(w-1-it)/(w-1+it)\), which maps \(\mathbb H\) to \(\mathbb D\) and sends \(1+it\) to zero.
With \(V=P\circ A^{-1}\), lift \(W=V\circ g\) with \(g:\mathbb D\to\mathbb D\) and \(g(0)=0\).
Then \(g\) omits \(p=A(is)\), where
\[
 0<|p|^2=\frac{1+(s-t)^2}{1+(s+t)^2}\le\frac15 .
\]
Indeed \(1+s^2+t^2-3st\) is convex in each variable separately and nonpositive at the four corners of \([1,2]^2\).

The function \(B=(p-g)/(1-\bar p g)\) has no zeros and takes values in the unit disk.
A branch of \(-\log B\) takes values in the right half-plane, so the Schwarz lemma gives \(|B'(0)|/|p|\le 2\log(1/|p|)\).
With \(x=\log(1/|p|)\ge\frac12\log5\), this means
\[
 |g'(0)|\le\frac{2|p|\log(1/|p|)}{1-|p|^2}
           =\frac{x}{\sinh x}\le\frac{\sqrt5\log5}{4},
\]
since \(\sinh x/x\) increases for \(x>0\).
Applying (2) to \(V\), using \(\log R=\tfrac12\log(5/4)<1/8\), now gives
\[
 |f'(0)|\le \frac{L+\log R}{\gamma}|g'(0)|
   <\frac{37}{32}(5-2\sqrt5)\log5
   <\frac{37}{32}\cdot0.53\cdot1.61<\frac{99}{100}.
\]
Here \(\sqrt5>2.235\) by squaring and \(\log5<1.61\) by summing the exponential series at \(1.61\) through degree seven.

## Assessment history

### Decision derivative

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:26 |
| status | proved |
| reason | I accept the uniform derivative bound under the stated omissions. The passage from polynomials to this analytic test requires a separate argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative](#question) | The uniform strict bound and the reduced omissions for every stated triple and every allowable meromorphic map. |
| argument | [Three values](#three) | Transformation, normalization and beta integral estimate, including the range from five onward. |
| argument | [Fourth value](#four) | Two side lifts, omission in the disk and rational bounds in the remaining case. |
| support | [Forms](Yin_C_G0965_v2.md#statement) | Parameters of the quadratic families for comparison. |
| dependency | [Ideal triangle](../audits/literature/KRS11/Yin_U001.md#cover) | Covering and side correspondence. |
| dependency | [Hempel estimate](../audits/literature/KRS11/Yin_U001.md#hempel) | Derivative at a negative real base point. |
| support | [Reading](../audits/literature/KRS11/Yin_U001.md#inspection) | Edition and limits of the external evidence. |
| dependency | [Classical inputs](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance) | Lifting, Schwarz lemma and beta integral at the stated uses. |
| review | [R2577](../audits/reviews/Yin_R_G2577_v1.md#finding) | Isolated independent review of the derivative estimates, rational bounds, comparison and source scope. |

## Current assessment

[Selected decision](#decision-derivative)
