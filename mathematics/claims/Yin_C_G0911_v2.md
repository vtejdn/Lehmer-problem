---
author: Yin
---

# Upper bounds for Frobenius resultants of Salem completions with moving Pisot seeds

The [positive-interval criterion](Yin_C_G0911_v1.md#window) asks for a uniform per-degree bound on a complete Frobenius resultant.
This estimate covers an explicit range of seed degrees and delays in that criterion.

<a id="moving-pisot-seeds"></a>
## A bounded range for Salem completions with a changing Pisot seed

Let \(f\in\mathbb Z[X]\) be the monic irreducible polynomial of a Pisot number \(\tau>1\), of degree \(k\ge1\), and assume \(f\) is not proportional to its reciprocal \(f^*(X)=X^kf(1/X)\).
Thus \(f(0)\ne0\), its only exterior root is \(\tau\), and all its remaining roots have modulus strictly less than one.
Let \(g=\epsilon f^*\), with \(\epsilon\in\{1,-1\}\), and take \(n\ge1\).
Suppose there is an actual factorization
\[
          T(X)=X^nf(X)-g(X)=P(X)C(X),\qquad D=\deg T=n+k,
\]
where \(P\) is the irreducible minimal polynomial of a Salem number \(\sigma>1\), and \(C\) is a monic product of cyclotomic polynomials, with multiplicities allowed.
The two real roots of \(P\) are \(\sigma,\sigma^{-1}\).
Write \(d=\deg P\), \(m(R)=\log M(R)\), and \(D_p(P)=\prod_{P(z)=0}P(z^p)\).
The seed and the resulting Salem polynomial may both vary.
For every fixed prime \(p\) and finite \(B>0\), whenever \(m(P)\le B\), \(n\ge2\), and \(n\ge4(8+\log n)\), one has
\[
 \frac{\log|D_p(P)|}{d}
 \le \log 2+(p+1)m(P)
   +O_{p,B}\!\left(\frac{1+\log n}{n}
             +\frac{k}{d}+\sqrt{\frac{k}{d}}\log(2D)\right).                 \tag{M1}
\]
The constants are independent of \(f,n,P,C\).
In particular, along such completions with \(n\to\infty\), the condition \(k\log^2(2D)=O(d)\) gives a degree-independent upper bound.
When \(k\log^2(2D)=o(d)\), the error on the right of (M1) tends to zero.
The bound is simultaneous for a fixed finite set of primes by taking the maximum of their constants.
The factorization hypothesis concerns the full completion at the chosen delay.
This estimate does not supply boundedness on the whole class of irreducible units in a positive measure interval.

<a id="moving-seed-cofactor"></a>
### The degree taken by the cyclotomic factors

The rational function \(h=g/f\) is in lowest terms since \(f\) is irreducible and is not proportional to \(f^*\).
It has no pole on the circle and has a pole at \(\tau\), with no pole at \(-\tau\).
Suppose a primitive \(a\)-th root \(\zeta\) of unity is a zero of \(T\), so \(h(\zeta)=\zeta^n\).
The following tests use rational coefficients and conjugates within that same primitive order, as in the [cubic conductor calculation](Yin_C_G0345_v131.md#torsion).

- For odd \(a\), the exponent \(2\) is a unit modulo \(a\), giving \(h(\zeta^2)=h(\zeta)^2\).
- For \(4\mid a\), \(1+a/2\) is coprime to \(a\) and sends \(\zeta\) to \(-\zeta\), giving \(h(-\zeta)=(-1)^n h(\zeta)\).
- For \(a\equiv2\bmod4\), \(2+a/2\) is coprime to \(a\) and sends \(\zeta\) to \(-\zeta^2\), giving \(h(-\zeta^2)=(-1)^n h(\zeta)^2\).

The first and last tests include \(a=1\) and \(a=2\), respectively.
For fixed \(n\), clearing denominators in the three tests gives polynomials of degrees at most \(4k,2k,4k\), respectively.
The middle identity would force a pole at \(-\tau\), whereas the only exterior pole of \(h\) is \(\tau\).
An identity \(h(\pm X^2)=c\,h(X)^2\) with \(c=\pm1\) would identify the set of nonzero finite poles of \(h\) with its full inverse image under \(X\mapsto\pm X^2\).
This finite nonempty set would then have twice its own cardinality.
Thus the three test polynomials are nonzero, and \(T\) has at most \(10k\) distinct roots of unity.

Every root of \(T\) is nonzero and is a zero of neither \(f\) nor \(g\).
At a root of multiplicity \(e\), \(X^n f/g-1=T/g\) has the same multiplicity, so its derivative vanishes there to order \(e-1\).
After multiplication by \(g^2/X^{n-1}\), that derivative is
\[
                 W=nfg+X(f'g-fg'),\qquad \deg W\le2k .
\]
It is nonzero since \(X^n f/g\) is nonconstant, having a zero at the origin and being nonzero as a rational function.
All multiplicities in excess of one, summed over distinct roots of \(T\), therefore total at most \(2k\).
It follows that
\[
                 D-d=\deg C\le12k,\qquad 1\le D/d\le1+12k/d.                 \tag{M2}
\]

<a id="moving-seed-energy"></a>
### A finite mixed estimate on the original root labels

For \(R=P\) or \(f\), let \(a=\deg R\) and reflect each of its roots \(z_j\) into the closed unit disk, setting \(b_j=z_j\) for \(|z_j|\le1\) and \(b_j=1/\overline{z_j}\) otherwise.
For \(0<r<1\) put
\[
 E_R(r)=\sum_{\ell\ge1}\frac{r^\ell}{\ell}
          \left|\sum_j b_j^\ell\right|^2,\qquad L(r)=-\log(1-r).
\]
The proof of the [reflected discriminant estimate](Yin_C_G0345_v108.md#phases), equation (3), gives the following inequality on replacing its weight \(\rho^2\) by \(r\).
\[
 E_R(r)\le 2(a-1)m(R)+\frac{a(a-1)}2\log(1/r)+a L(r).                       \tag{M3}
\]
For the stated generality, including a Pisot seed with nonunit constant coefficient, this follows directly from the same comparison.
Indeed,
\[
 \frac{|z_i-z_j|}{\max(1,|z_i|)\max(1,|z_j|)}
     \le |1-b_i\overline b_j|\le r^{-1/2}|1-r b_i\overline b_j|.
\]
The first inequality is equality for a pair on opposite sides of the circle and follows on the same side from \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\).
The second follows from \(|1-rw|^2-r|1-w|^2=(1-r)(1-r|w|^2)\ge0\) on the disk.
The series for \(E_R(r)\) sums to \(-\sum_{i,j}\log|1-r b_i\overline b_j|\).
For the distinct pairs use the displayed comparison and \(\sum_{i\ne j}\log|z_i-z_j|=\log|\operatorname{disc} R|\ge0\), since \(R\) is separable, monic and integral.
Each diagonal term is at most \(L(r)\).
This proves (M3) for both original polynomials.

Set \(r=e^{-1/D}\), and write \(S_\ell^\circ=\sum_{P(u)=0,\ |u|=1}u^\ell\).
The two real roots of \(P\) both have reflected value \(\sigma^{-1}\), so \(S_\ell^\circ=\sum_{P(z_j)=0}b_j^\ell-2\sigma^{-\ell}\).
The triangle inequality in the weighted square sum and the subseries of multiples of \(p\) give
\[
 \left(\sum_{\ell\ge1}\frac{r^\ell}{\ell}|S_{p\ell}^\circ|^2\right)^{1/2}
 \le\sqrt p\left(\sqrt{E_P(r^{1/p})}+2\sqrt{L(r^{1/p})}\right).             \tag{M4}
\]
In particular the two real roots removed in (M4) belong to the selected Salem polynomial.

Write \(c_j\) for the reflected roots of \(f\).
For \(|u|=1\) the factorwise absolute values give
\[
 \log|f(u^p)|=m(f)+\sum_{j=1}^k\log|1-u^p\overline c_j|.
\]
Each last logarithm is at most \(\log|1-r u^p\overline c_j|+1/(2D)\).
The logarithm series for the smoothed terms is absolutely convergent.
Summing over the \(d-2\) circle roots \(u\) of \(P\) and applying Cauchy–Schwarz with (M4) bounds their total by
\[
 \sum_{P(u)=0,\ |u|=1}\log|f(u^p)|
 \le (d-2)\left(m(f)+\frac{k}{2D}\right)+
       \sqrt p\left(\sqrt{E_P(r^{1/p})}+2\sqrt{L(r^{1/p})}\right)\sqrt{E_f(r)}.
                                                                                \tag{M5}
\]

The factor \(C\) has only roots of unity and no \(z_i^p\) is a root of unity for a root \(z_i\) of \(P\).
Therefore \(\prod_i C(z_i^p)\) is a nonzero integer, and \(|D_p(P)|\le\prod_i|T(z_i^p)|\).
The mixed resultant \(D_p(P)\) is nonzero by the [irreducible nontorsion noncollision argument](Yin_C_G0217_v2.md#argument).
On the circle \(|T(u^p)|\le2|f(u^p)|\), because \(|g|=|f|\) there.
For the real roots, \(|T(\sigma^{p})|\le\|T\|_1\sigma^{pD}\) and \(|T(\sigma^{-p})|\le\|T\|_1\), where \(\|\cdot\|_1\) is the sum of absolute coefficients.
Consequently there is the finite estimate
\[
\begin{split}
 \log |D_p(P)|\le{}&
 (d-2)\left(\log2+m(f)+\frac{k}{2D}\right)+2\log\|T\|_1+pD\,m(P)\\
 &+\sqrt p\left(\sqrt{E_P(r^{1/p})}+2\sqrt{L(r^{1/p})}\right)\sqrt{E_f(r)} .
\end{split}                                                                     \tag{M6}
\]
This includes every ordered root label and pays for the whole degree \(D\) at the exterior Salem root.

<a id="moving-seed-cost"></a>
### Dependence on the degree of the seed

The full completion satisfies \(m(T)=m(P)\), since its other factor is cyclotomic.
In the [one-sided Salem–Boyd measure estimate](Yin_C_G0345_v3.md#statement), equation (2), the number of exterior roots of \(f\) is one.
Taking its delay to be \(n\), its sign to be \(-\epsilon\), and its parameter \(v=\log n\), under \(n\ge2,\ n\ge4(8+\log n)\) gives
\[
 m(f)\le m(P)+\frac{4(8+\log n)}{n}-\log(1-1/n).                            \tag{M7}
\]
Thus an upper bound \(B\) on \(m(P)\) supplies an upper bound on the seed measure even when its degree changes.
Also \(\|T\|_1\le2\|f\|_1\le2^{k+1}\exp m(f)\) by the coefficient bound from the product of the linear factors of \(f\).
Since \(k,d\le D\), (M3) and \(L(e^{-1/t})\le\log(2t)\) for \(t\ge1\) give
\[
       E_P(r^{1/p})\ll_{p,B} d\log(2D),
       \qquad E_f(r)\ll_B k\log(2D).
\]
Dividing (M6) by \(d\), the last term is \(O_{p,B}(\sqrt{k/d}\log(2D))\).
The coefficient term is \(O_B(k/d)\), and (M2) bounds \(p(D/d)m(P)\) by \(pm(P)+O_{p,B}(k/d)\).
Substitution of (M7) proves (M1).
For a sequence with \(n\to\infty\), bounded \(m(P)\), and unbounded normalized resultant at a fixed \(p\), this leaves a subsequence on which \(k\log^2(2D)/d\) is unbounded.
The estimate does not produce any such sequence.

<a id="moving-seed-existing-family"></a>
### The two-stage family approaching the golden ratio

The [two-stage construction with its exact cofactor](Yin_C_G0345_v132.md#cofactor) provides a more direct estimate on its selected exponents.
There \(H_b=X^b(X^2-X-1)+1\) and \(G_{b,N}=X^N H_b-H_b^*=(X^2-1)P_{b,N}\) for \(b\equiv2\bmod6,\ b\ge2\) and all sufficiently large outer exponents on the chosen progression for \(b\).
In particular \(\|G_{b,N}\|_1\le8\) and \(\deg G_{b,N}=\deg P_{b,N}+2=d+2\).
For each root \(z_i\) of \(P_{b,N}\), \(|G_{b,N}(z_i^p)|\le8\max(1,|z_i|)^{p(d+2)}\).
The product of the extra factors \(z_i^{2p}-1\) is a nonzero integer.
Thus \(d^{-1}\log|D_p(P_{b,N})|\le\log8+p(1+2/d)m(P_{b,N})\), independently of the ratio of the two delays wherever the stated factorization holds.

The finite cofactor and energy estimates were derived for Yin on 2026-12-10.
The three cyclotomic tests reuse the conjugation method in the [fixed-seed conductor calculation](Yin_C_G0345_v131.md#torsion).
The finite estimate uses the [reflected discriminant comparison](Yin_C_G0345_v108.md#phases) and the [full-completion lower bound](Yin_C_G0345_v3.md#statement) at their stated scopes.

## Assessment history

### Decision moving-seed-bound

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:46 |
| status | proved |
| reason | The cyclotomic degree loss, mixed discriminant estimate, changing-seed constants and two-stage example passed independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moving Pisot seeds](#moving-pisot-seeds) | Full completion, Salem factor and uniform seed-degree range. |
| argument | [Cyclotomic cofactor](#moving-seed-cofactor) | Degree and multiplicities. |
| argument | [Reflected energy](#moving-seed-energy) | Actual root labels and both exceptional real roots. |
| argument | [Seed cost](#moving-seed-cost) | Uniformity and the rate in the delay and seed degree. |
| argument | [Two-stage example](#moving-seed-existing-family) | Bound using its exact cofactor. |
| dependency | [Full polynomial measure](Yin_C_G0345_v3.md#statement) | Control of the seed measure at a growing delay. |
| dependency | [Reflected discriminant](Yin_C_G0345_v108.md#phases) | Disk comparison for the discriminant estimate. |
| dependency | [Golden-ratio family](Yin_C_G0345_v132.md#cofactor) | Existing two-stage factorization. |
| review | [Independent examination](../audits/reviews/Yin_R_G1128_v1.md#finding) | All five mathematical sections. |

## Current assessment

[Selected decision](#decision-moving-seed-bound)
