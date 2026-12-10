---
author: Yin
---

# The two input radii of a type IV Salem representation

<a id="radii"></a>
## Quantitative separation of the three exterior roots

Let \(P,Q\) be the coprime monic integer polynomials of a McKee–Smyth type IV Salem representation, with \(P\) reciprocal, \(Q\) antireciprocal, of the same degree, and \(r_P<r_Q\) their positive exterior roots.
Put \(F=2(z-1)P-(z+1)Q\), let \(\tau\) be its Salem output, and let \(\theta\) be the Pisot root of \((P-Q/(z-1))/z\).
The [exterior-root ordering](Yin_C_G0904_v189.md#statement) gives \(1<\tau<\theta<r_P<r_Q\) and \(\theta\ge\rho_0\), the plastic number.
Then, with absolute positive lower and upper bounds independent of both degrees and all radii,
\[
 \frac{r_P-\theta}{1-\tau/\theta}\asymp 1,\qquad
 \frac{r_Q-r_P}{r_P-\tau}\asymp 1.                                            \tag{1}
\]
More precisely the ratios are respectively \(1+O(1/\theta)\) as \(\theta\to\infty\) and \(1+O(1/r_P)\) as \(r_P\to\infty\), with absolute constants even when the denominators approach zero.
For every sufficiently near-one output, (1) implies \(c\le r_P-\theta\le C\) and \(1+c\le r_Q/r_P\le C\) for absolute \(c,C>0\).
If such a sequence has an unbounded smaller input tending to infinity, then \(\theta\to\infty\), \(r_P=\theta+1+O(1/\theta)\), and \(r_Q=2r_P+O(1)\).
In particular, a near-one output forces the two radii either to remain in a bounded range together or to escape together, along any subsequence where either alternative holds.

<a id="outer"></a>
## Normalized factors and two evaluations in the open disk

Use \(U=-P/F\), \(V=Q/F\).
Since \(P(0)=1\), \(Q(0)=F(0)=-1\), both functions have integral Taylor coefficients at zero and \(U(0)=V(0)=1\).
Their polynomial identity is
\[
                        2(1-z)U-(1+z)V=1.                                     \tag{2}
\]
For \(r>1\) put \(I_r(z)=(1-rz)/(1-z/r)\), so \(I_r(0)=1\), \(I_r\) has a simple zero at \(1/r\) in the open disk, and \(|I_r(e^{it})|=r\).
Write
\[
                  U=I_{r_P}O_P/I_\tau,\qquad V=I_{r_Q}O_Q/I_\tau .
\]
Each of \(P,Q,F\) has exactly one simple positive exterior pair and the rest of its roots on the circle, including the complete cyclotomic factors. [Complete factors and root multiplicities](Yin_C_G0914_v4.md#core-moments)
Thus \(O_J\), \(J=P,Q\), is holomorphic and zero-free on the open disk and equals one at zero.
More explicitly \(O_J\) is a product of \((1-z/r_J)^2/(1-z/\tau)^2\) and a quotient of circle factors \(1-z/\zeta\), \(|\zeta|=1\), normalized at zero.
Real coefficients and this normalization give \(O_J(t)>0\) for real \(0\le t<1\).

Its boundary logarithm \(L_J=\log|O_J|\) is the difference \((\log|J|-\log r_J)-(\log|F|-\log\tau)\).
It has mean zero and satisfies \(\|L_J\|_2\le C_0\) for an absolute \(C_0\) by the [complete arc comparison and radial-pair estimate](Yin_C_G0914_v7.md#input-tail), using normalized circular measure.
For the normalized analytic logarithm of \(O_J\), the real part is the Poisson extension of \(L_J\).
Indeed each numerator or denominator factor \(1-az\) here has \(|a|\le1\); its normalized analytic logarithm has coefficients \(-a^j/j\) and hence square-integrable radial boundary values, including \(|a|=1\).
Finite sums and differences give the assertion even in the presence of boundary zeros or poles.
In particular, writing \(P_z\) for the disk Poisson kernel,
\[
 \big|\log |O_J(z)|\big|\le \|P_z-1\|_2\,\|L_J\|_2
               \le \frac{\sqrt 2 C_0|z|}{\sqrt{1-|z|^2}}\quad (|z|<1).        \tag{3}
\]
On \(0\le t\le1/\rho_0\) this gives both \(O_J(t)^{\pm1}\ll1\) and \(O_J(t)^{\pm1}=1+O(t)\) with absolute constants.

At \(s=1/\theta\), the equality \(P(\theta)=Q(\theta)/(\theta-1)\) and reciprocity in degrees \(\deg P,\deg P-1\) of \(P,Q/(z-1)\) give \(P(s)=sQ(s)/(s-1)\). [Intermediate Pisot root](Yin_C_G0904_v189.md#pisot)
Here \(F(s)\ne0\) by the ordering.
Thus \(U(s)=sV(s)/(1-s)\) and (2) gives \(U(s)=-s/(1-s)^2\).
At \(t=1/r_P\), \(F(t)\ne0\) and \(U(t)=0\), so \(V(t)=-1/(1+t)\).
Inserting the normalized factors into the two evaluations gives the exact identities
\[
 \frac{r_P-\theta}{1-\tau/\theta}
  =\frac{1-s/r_P}{(1-s)^2(1-s/\tau)O_P(s)},\qquad
 \frac{r_Q-r_P}{r_P-\tau}
  =\frac{1-t/r_Q}{(1+t)(1-t/\tau)O_Q(t)} .                                   \tag{4}
\]
All factors in the right sides, and their reciprocals, are absolutely bounded since \(s,t\le1/\rho_0<1\).
They are individually \(1+O(s)\) and \(1+O(t)\), respectively.
This proves (1) with its relative estimates.
For bounded \(\tau\) and \(r_P\to\infty\), the first comparison forces \(\theta\to\infty\), and the two relative estimates give the stated additive formulas.

<a id="limits"></a>
## Arithmetic limits when the input radii stay bounded

Suppose that \(\tau_i\to1\) through type IV witnesses and at least one input radius stays bounded.
Then both radii stay bounded by (1).
Along any subsequence on which the radii converge, write \(r_{P,i}\to r\), \(r_{Q,i}\to R\).
Each of \(r,R\) is a Pisot number or a Salem number, and \(R/r\) is bounded away from one.
More precisely the limits are realized as the reciprocals of the unique open-disk zeros of rational functions \(U_*,V_*\) satisfying (2), normalized at zero and with only roots of unity as finite poles.

Indeed (3) bounds \(O_{J,i}\) and \(1/O_{J,i}\) uniformly on each compact subdisk.
Passing to a further subsequence gives zero-free, normalized holomorphic limits \(O_{P,*},O_{Q,*}\) locally uniformly.
Since \(I_{\tau_i}\to1\) locally uniformly, with the possible poles of the quotients at \(1/\tau_i\) eventually outside each fixed compact subdisk, \(U_i,V_i\) converge there to \(U_*=I_r O_{P,*}\) and \(V_*=I_R O_{Q,*}\).
Thus (2) passes to the limit and the unique open-disk zeros at \(1/r,1/R\) remain simple.
All Taylor coefficients at zero are integers since the corresponding coefficients of the original rational functions are integers and converge by Cauchy's formula.

For \(0<q<1\), Poisson convolution contracts the \(L^2\) norm on the circle of radius \(q\), giving \(\|\log|O_{J,i}(q e^{it})|\|_2\le C_0\) and the same estimate in the locally uniform limit.
Also \(|I_r|\le r\) on the open disk by the maximum principle, and likewise for \(I_R\).
It follows that the circular means of \(\log^+|U_*|\) and \(\log^+|V_*|\) stay bounded as \(q\uparrow1\).
The [holomorphic bounded-characteristic criterion](../audits/literature/Can63/Yin_U001.md#bounded-characteristic) and [Cantor's rationality theorem](../audits/literature/Can63/Yin_U001.md#cantor-rationality) therefore give rationality.
The [integral shift-lattice argument](Yin_C_G0345_v104.md#classification) shows that a rational function holomorphic in the disk with integral Taylor coefficients has only roots of unity as finite poles, with a denominator given by a cyclotomic product normalized at zero.
Multiplying \(U_*\) by such a denominator makes an integral numerator \(N\) with \(N(0)=1\).
The reverse of \(N\) is monic integral and has precisely one root outside the unit disk, the simple root \(r\).
Hence \(r\) is an algebraic integer with all its other conjugates of modulus at most one.
If one conjugate has modulus one, its inverse is also a conjugate by complex conjugation, so the minimum and its reciprocal share a root and coincide up to a nonzero constant.
Reciprocity then pairs the single exterior root with its inverse and puts all remaining conjugates on the circle, giving a Salem number.
If all other conjugates have modulus less than one, \(r\) is Pisot.
Applying the same argument to \(V_*\) classifies \(R\).
This constrains every bounded pair of limiting radii; existence of a near-one sequence in this branch remains open.

## Assessment history

### Decision input-radius-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:39 |
| status | proved |
| reason | Two exact evaluations and uniform bounds on the zero-free factors constrain both radii and their bounded limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separation of the input radii](#radii) | Separation of the input radii. |
| argument | [Normalized analytic factors and their evaluations](#outer) | Normalized analytic factors and their evaluations. |
| argument | [Arithmetic of the bounded limits](#limits) | Arithmetic of the bounded limits. |
| dependency | [Uniform centered logarithmic comparison](Yin_C_G0914_v7.md#input-tail) | Uniform centered logarithmic comparison. |
| dependency | [Intermediate Pisot root](Yin_C_G0904_v189.md#pisot) | Intermediate Pisot root. |
| dependency | [Rationality under bounded characteristic](../audits/literature/Can63/Yin_U001.md#can63-u001) | Rationality under bounded characteristic. |
| dependency | [Cyclotomic denominator](Yin_C_G0345_v104.md#classification) | Cyclotomic denominator. |
| review | [Root separation and classification of finite limits](../audits/reviews/Yin_R_G1188_v1.md#finding) | Root separation and classification of finite limits. |

## Current assessment

[Selected decision](#decision-input-radius-comparison)
