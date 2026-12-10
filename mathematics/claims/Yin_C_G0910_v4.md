---
author: Yin
---

# A circle maximum bounded by an initial trace agreement and two discriminants

<a id="upper"></a>
## An upper bound from a common trace prefix

Let \(F,G\in\mathbb Z[X]\) be monic squarefree reciprocal polynomials of the same degree \(d\), with constant coefficient one and \(X^d T(1/X)=T(X)\) for \(T=F,G\).
Write \(u_T(t)=\log|T(e^{it})|\), \(\mu_T=\int u_T=m(T)\), and \(b_T=\log\max_{T(\alpha)=0}|\alpha|\), using probability Haar measure on the circle.
Suppose that for some integer \(N\ge2\) and real \(C\ge0\),
\[
   \sum_{F(\alpha)=0}\alpha^n=\sum_{G(\beta)=0}\beta^n
       \quad(1\le n\le N),\qquad N\max(b_F,b_G)\le C.
\]
Set \(M=\lfloor N/2\rfloor\) and
\[
 D_T(M)=\frac{d\log(4M)+2(d-1)\mu_T-\log|\operatorname{disc}T|}{M}
            +\frac{d(d-1)}{3M^2}.
\]
There is a finite \(K_C\) depending only on \(C\) for which
\[
 H:=\int\max(u_F,u_G)
 \ \le\ \frac{1+K_C}{2}(\mu_F+\mu_G)
        +\frac{\exp(1)}2\{\sqrt{D_F(M)}+\sqrt{D_G(M)}\}.
\]
The polynomials may share roots.
The discriminants are those of the two separate polynomials.

<a id="low"></a>
## Recovering the common low frequencies inside the circle

Fix an even smooth real function \(\chi\) supported on \([-1,1]\), with \(0\le\chi\le1\) and \(\chi=1\) on \([-1/2,1/2]\).
Write \(U_N\) for the multiplier \(\chi(n/N)\) in the Fourier convention \(\widehat f(n)=\int f(t)e^{-int}\,dt/(2\pi)\).
At \(\rho=\exp(-(C+1)/N)\), reciprocity puts every root strictly outside the disk of radius \(\rho\).
The Taylor expansion of \(\log(T(z)/T(0))\) gives the positive Fourier coefficient of \(\log|T(\rho e^{it})|\) as \(-\rho^n\sum_\alpha\alpha^{-n}/(2n)\), and its mean is zero.
The inverse roots run through the roots of \(T\), so the two interior logarithms agree in every Fourier mode of absolute index at most \(N\).

Let \(\mathcal P_\rho\) denote Poisson convolution at radius \(\rho\), and put
\[
 J_T=\mathcal P_\rho u_T-\log|T(\rho e^{it})|.
\]
For \(|\alpha|<1\) the corresponding contribution at \(z=\rho e^{it}\) is \(\log|(1-\bar\alpha z)/(z-\alpha)|\), which is nonnegative by the disk identity.
For \(|\alpha|\ge1\) the contribution vanishes, including boundary roots by the integrable Fourier expansion of \(\log|1-e^{it}|\).
Consequently \(J_T\ge0\) and \(\|J_T\|_1=\mu_T\).

The multiplier with symbol \(k_C(n/N)=\chi(n/N)\exp((C+1)|n|/N)\) has circle \(L^1\) operator norm at most a constant \(K_C\), uniformly in \(N\).
Indeed \(\sum_n|k_C(n/N)|\ll_C N\), while \(\sum_n|\Delta^2 k_C(n/N)|\ll_C 1/N\) since the first derivative of the compactly supported, piecewise smooth function \(k_C\) has bounded variation.
Twice summing by parts bounds the convolution kernel by \(O_C(\min\{N,(Nt^2)^{-1}\})\) for \(0<|t|\le\pi\), giving the norm estimate by integration.
Applying this multiplier to \(J_F-J_G\) cancels the two interior logarithms and removes the Poisson factors on the retained modes.
Hence
\[
                   \|U_N(u_F-u_G)\|_1\le K_C(\mu_F+\mu_G).
\]

<a id="tail"></a>
## A high-frequency tail from the discriminant

For the roots \(\alpha_i\) of \(T\), put \(a_i=\max(1,|\alpha_i|)\), \(w_i=\alpha_i/a_i^2\), and \(S_n=\sum_i w_i^n\).
For \(n>0\) the positive Fourier coefficient of \(u_T\) is \(-\overline{S_n}/(2n)\), by applying the power series for \(\log(1-z)\) to each factor and taking its \(L^2\) boundary value.
The [disk reflection inequality](Yin_C_G0345_v280.md#reflection) also controls this Fourier energy.
For roots on the same side of the unit circle, \(|\alpha_i-\alpha_j|/(a_i a_j)=|w_i-w_j|\le|1-w_i\bar w_j|\).
For roots on opposite sides the left-hand side equals \(|1-w_i\bar w_j|\).
Either assignment of boundary roots is valid.
For \(|z|\le1\) and \(0<R<1\) the identity
\[
          |1-Rz|^2-R|1-z|^2=(1-R)(1-R|z|^2)
\]
gives \(|1-Rz|\ge\sqrt R\,|1-z|\).
For \(i=j\) one has \(|1-Rw_i\bar w_i|\ge1-R\).
Multiplying over the ordered distinct pairs and using \(\prod_i a_i=\exp(\mu_T)\) and \(\prod_{i\ne j}|\alpha_i-\alpha_j|=|\operatorname{disc}T|\) yields
\[
\begin{split}
 \sum_{n\ge1}\frac{R^n}{n}|S_n|^2
  &=-\sum_{i,j}\log|1-Rw_i\bar w_j|\\
  &\le d\log\frac1{1-R}+2(d-1)\mu_T-\log|\operatorname{disc}T|
                       +\frac{d(d-1)}2\log\frac1R.
\end{split}
\]
For an integer \(L\ge1\) choose \(R=\exp(-1/L)\).
On \(L\le n<2L\) we have \(R^n\ge\exp(-2)\) and \(1/(1-R)\le2L\).
The sum of \(|S_n|^2/n^2\) over this block is thus at most
\[
  \frac{\exp(2)}L\left(d\log(2L)+2(d-1)\mu_T
                -\log|\operatorname{disc}T|+\frac{d(d-1)}{2L}\right).
\]
Summing over \(L=2^jM\), \(j\ge0\), gives \(\sum_{n\ge M}|S_n|^2/n^2\le2\exp(2)D_T(M)\).
Both signs of the frequencies in Parseval's identity contribute, yielding \(\|(I-U_N)u_T\|_2\le\exp(1)\sqrt{D_T(M)}\).
The identity \(2H=\mu_F+\mu_G+\|u_F-u_G\|_1\), the low-frequency bound and \(\|h\|_1\le\|h\|_2\) now prove the asserted inequality.

<a id="range"></a>
## The degree-scale regime and the restriction on deep powers

Fix \(0<\eta\le1\) and \(v\ge0\).
If \(\eta d\le N\le d\), \(N\max(b_F,b_G)\le C\) and \(\max(\mu_F,\mu_G)\le v\), then
\[
 H\ll_{C,v,\eta} 1+\sqrt{\max_{T=F,G}
               \left(\log d-\frac1d\log|\operatorname{disc}T|\right)_+}.
\]
Indeed \(M\ge N/3\) and \(4M\le2d\), so the preceding displayed upper bound gives this estimate term by term.
It bounds \(H\) uniformly whenever both discriminants are at least \(d^d\exp(-Bd)\) with fixed \(B\).
Integrality and squarefreeness alone give \(|\operatorname{disc}T|\ge1\), which here yields \(H\ll_{C,v,\eta}1+\sqrt{\log d}\).

For consecutive powers \(F=P_{[a]}\), \(G=P_{[pa]}\) of a noncyclotomic irreducible monic reciprocal integral seed \(P\) of degree \(d>1\), \(P_{[s]}\) denotes the monic polynomial on the \(s\)-th powers of its roots.
Assume these powers retain degree \(d\) as minimal polynomials.
The [first unequal trace criterion](Yin_C_G0910_v3.md#cutoff) supplies one means of verifying a common prefix.
In the degree-scale regime, however, the [Dimitrov house lower bound](../audits/literature/Smy08/Yin_U001.md#smy08-house) gives \(N b_G\ge\eta p a\log(2)/4\).
Thus a fixed \(C,\eta\) in that regime bounds \(a\).
For \(N=o(d)\) the first inequality still applies, with its explicit degree losses in the two \(D_T(M)\).

## Assessment history

### Decision trace-prefix-upper-bound

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | An exact trace prefix controls the low frequencies, and the two discriminants bound the remaining Fourier energy in the stated ranges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Boundary upper estimate](#upper) | Boundary upper estimate. |
| argument | [Low-frequency control from equal traces](#low) | Low-frequency control from equal traces. |
| argument | [Reflected-root energy above the cutoff](#tail) | Reflected-root energy above the cutoff. |
| argument | [Degree-scale consequences and scope](#range) | Degree-scale consequences and scope. |
| dependency | [Disk reflection and discriminant](Yin_C_G0345_v280.md#reflection) | Disk reflection and discriminant. |
| dependency | [A first-trace cutoff](Yin_C_G0910_v3.md#cutoff) | A first-trace cutoff. |
| dependency | [House bound at statement scope](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | House bound at statement scope. |
| review | [Independent review](../audits/reviews/Yin_R_G1167_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-trace-prefix-upper-bound)
