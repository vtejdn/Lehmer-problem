---
author: Yin
---

# Three possible forms of the positive transform in the shifted case

<a id="statement"></a>
## A restriction on the interlacing witness itself

On 29 December 2026 UTC I continued the [supply test](../strategies/Yin_S_G0054.md#weights) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Consider the [second alternative of C968 v2](Yin_C_G0968_v2.md#statement) for type IV Salem outputs tending to one.
Thus
\[
  L=(z+1)Q/(z-1),\quad F=2P-L,\quad
  PU-LV=czW,\qquad c=r_P+O(1)\longrightarrow+\infty .
\]
The three integer polynomials \(U,V,W\) have constant term one and their total logarithmic Mahler measures tend to zero.
Write \(M=P/F\), \(a=2-[z]M\), and set
\[
 J_0(z)=\frac{1-z}{1+z}
       \left(2+\frac{(1-z)^2}z(1-M(z))\right).
\]
Here \(a=J_0(0)=c+O(1)\).
The functions \(J_0/a\) are relatively compact for locally uniform convergence in the open disk, disregarding finitely many indices on each compact set.
Every limit \(J\) has one of the forms
\[
      \boxed{\quad 1,\qquad 1+\epsilon z^k,\qquad
                       \frac1{1-\epsilon z^k}
           \quad(k\ge1,\ \epsilon=\pm1).\quad}                        \tag{1}
\]
Along any such convergent subsequence the Taylor series of
\[
           Z=\frac{W}{F(2V-U)}
\]
eventually agrees in each fixed degree with
\[
                 D=\frac{1+z}{(1-z)^3}J .                            \tag{2}
\]
In particular the limit of \(-M/(cz)\) on compact subannuli is a signed product of powers of binomials \(1-z^n\) with bounded sum of absolute exponents.
These assertions are necessary conditions.
They do not require a bound on the measure in [the holomorphic comparison (14)](Yin_C_G0968_v2.md#analytic).

<a id="congruence"></a>
## A congruence without a degree restriction

Write \(h_s(A,B)\) for the circular mean of \(\log\max(|A|,|B|)\) at radius \(e^{-s}\) with probability arclength.
We first show that for every fixed \(B_0\) the formal congruence
\[
        M\equiv A/B\pmod c,\qquad
        A,B\in\mathbb Z[z],\quad A(0)=B(0)=1,\quad
                         h_0(A,B)\le B_0                              \tag{3}
\]
is impossible for all sufficiently late indices, uniformly over these presentations.
The positive integer \(c\) is read from the coefficient of degree one.

Put \(H=U/V,\ Y=1/(2-H)\).
The given equation yields
\[
                    M=Y-czZ.                                         \tag{4}
\]
All three series \(H,Y,Z\) have integer coefficients and constant term one.
Hence (3) implies \(H\equiv2-B/A\pmod c\), since all the divisions are by units of the formal series ring.
Apply the [polynomial comparison (13)](Yin_C_G0968_v2.md#comparison) to \(2A-B,A\), whose pair height is at most \(B_0+\log 3\).
It gives
\[
 j=\operatorname{ord}_0(UA-V(2A-B))<\infty,\qquad
                   h_{1/j}(U,V)\ll_{B_0}1 .
\]
Thus \(h_{1/j}(UA,V(2A-B))\ll_{B_0}1\) by multiplying maxima and radial monotonicity of the second pair height.
Each individual mean logarithm is between zero and this bound by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
The [coefficient estimate (1)](Yin_C_G0917_v5.md#coefficient) after rescaling to that circle bounds the first nonzero coefficient of \(UA-V(2A-B)\) by a constant depending only on \(B_0\).
The rescaling costs the factor \(e\), and the height estimate there allows zero parameters to pad unequal degrees.
This contradicts divisibility by \(c\).

<a id="measure"></a>
## Positive measures of mass close to the growing coefficient

Use \(y=2+z+z^{-1}\), \(m_0=[z]M\), \(\lambda=2+\tau+\tau^{-1}\).
This \(M\) is precisely the trace quotient of the [positive transform of C914 v15](Yin_C_G0914_v15.md#positive), since the complete cleared polynomial there is \((z-1)F\).
Consequently
\[
  K(y)=(4-y)(M-1)+m_0=\int\frac{d\sigma(x)}{y-x},
             \qquad \sigma\ge0,\quad
             \operatorname{supp}\sigma\subset[0,4]\cup\{\lambda\}.
\]
At \(y=-s<0\) the corresponding \(z\) lies in \((-1,0)\), and \(2M-1=L/F>0\) by the [complete root lists](Yin_C_G0914_v4.md#core-moments) and the values at zero.
It follows that \(-K(-s)\le (4+s)/2-m_0\).
Letting \(s\) decrease to zero gives \(\int d\sigma(x)/x\le a\).
Complete \(d\sigma(x)/x\) by an atom of the missing mass at zero to obtain a positive measure \(\rho\) of mass \(a\).
It is a finite sum of atoms.
Now
\[
  J_0(z)=\frac{1-z}{1+z}(a+K(y))
      =\int \frac{1-z^2}{1-(x-2)z+z^2}\,d\rho(x).                    \tag{5}
\]
Indeed \(a+K(y)=\int y/(y-x)\,d\rho(x)\).

By the [annulus argument](Yin_C_G0968_v2.md#data) the functions \(H\) are bounded on a fixed neighborhood of zero eventually, so each fixed coefficient of \(Y\) is bounded as well.
Hence (4) gives \(a=c+O(1)\).
Extract any weak limit \(\rho_*\) of \(\rho/a\), using compactness on \([0,5]\) after discarding finitely many indices.
It is a probability measure supported on \([0,4]\) since \(\lambda\to4\).
The kernel in (5) is continuous and uniformly bounded for \(|z|\le r<1\) and \(0\le x\le4+\delta_r\) for sufficiently small \(\delta_r>0\).
It follows by uniform continuity that \(J_0/a\to J\) on such disks, where \(J\) uses \(\rho_*\) in (5).
Lift \(\rho_*\) symmetrically to the circle by \(x=2+w+w^{-1}\), giving a probability measure \(\nu\).
The kernel in (5) is the average of \((1+wz)/(1-wz)\) and its version with \(w\) inverted.
Therefore \(\Re J>0\) in the disk and
\[
           J=1+2\sum_{n\ge1}\widehat\nu_n z^n,\qquad
                   \widehat\nu_n=\int w^{-n}\,d\nu(w).
\]
On substituting (4) in (5), the coefficient of each fixed degree of
\[
             J_0-c\frac{(1-z)^3}{1+z}Z
\]
is bounded independently of the index of the sequence.
Thus every coefficient of \(Z\) converges to the corresponding coefficient of (2) and is eventually equal to it by integrality.
This proves in particular that \(J\) has integer coefficients.
The assertion on \(-M/(cz)\) follows from the defining formula for \(J_0\) away from zero.

Since \(1/(1+J)\) and \(J/(1+J)\) are bounded and holomorphic, [Cantor's theorem](../audits/literature/Can63/Yin_U001.md#cantor-rationality) gives rationality of \(J\).
Its Taylor coefficients lie in \(\{-2,-1,0,1,2\}\).
They are eventually periodic since they obey a fixed linear recurrence from some point on, with only finitely many possible consecutive blocks of the order of the recurrence.
Thus \(J\) has a presentation over the integers with denominator \(1-z^q\) for some \(q\ge1\).
In particular \(D=N/E\) with \(N,E\in\mathbb Z[z]\) of constant term one and \(E=(1-z)^3(1-z^q)\).

<a id="atoms"></a>
## Why a finite support is impossible

Suppose \(\rho_*\) has finite support.
Define \(T_*(y)=\int y/(y-x)\,d\rho_*(x)\), so \(T_*(y)=(1-z)^2D(z)\).
Let
\[
          G=M+czD,\qquad
          R(y)=a+K(y)-c T_*(y)=2+(4-y)(G-1).
\]
By (4) and stabilization, every fixed coefficient of \(G\) eventually equals the corresponding coefficient of \(Y\) and remains bounded.
In particular \(G(0)=1\).
It follows that each fixed coefficient at infinity of \(R(y)\) is bounded, using \(z=y^{-1}(1+z)^2\) on this branch.

Take a fixed nonzero real polynomial \(B_*(y)\) vanishing on the support of \(\rho_*\).
Dividing \(B_*^2(y)\) by \(y-x\) inside the integrals gives
\[
  B_*^2(y)R(y)=p(y)+\int\frac{d\eta(x)}{y-x},\qquad
                   d\eta(x)=xB_*^2(x)\,d\rho(x)\ge0.                \tag{6}
\]
The term from \(\rho_*\) contributes only to the polynomial \(p\).
Thus the degree of \(p\) is at most \(2\deg B_*\), its coefficients are bounded, and \(\eta\) has bounded total mass by the coefficient at \(y^{-1}\).

We claim that \(\int_{\mathbb T}\log^+|G|\,dm_{\mathbb T}\) is bounded, with \(m_{\mathbb T}\) probability arclength.
Each fixed nonzero Laurent polynomial on the circle has integrable logarithm of the modulus.
Thus in (6) and the formula for \(R\) it suffices to bound the positive logarithm of the integral in (6).
The atom at \(\lambda\) contributes a bounded weight times \(z/((1-\tau z)(1-z/\tau))\), whose positive logarithm has bounded integral by Jensen and the boundedness of both linear factors.
For the compact part put
\[
     S(z)=\frac{1-z^2}z\int_{[0,4]}\frac{d\eta(x)}{y-x}.
\]
As in (5), \(S\) has nonnegative real part in the disk and bounded value at zero.
The rational function \(1+S\) has neither zeros nor poles in the open disk.
Thus \(\log^+|S|\le\log|1+S|\) almost everywhere on the boundary and the latter mean is \(\log(1+S(0))\) by Jensen.
All sums here use \(\log^+|u+v|\le\log2+\log^+|u|+\log^+|v|\).
This proves the claim.

Finally take \(A=PE+czFN\), \(B=FE\), so \(G=A/B\).
Both polynomials have constant term one, \(m(B)=m(F)=\log\tau\), and
\[
           h_0(A,B)=m(B)+\int_{\mathbb T}\log^+|G|\,dm_{\mathbb T}.
\]
This gives the forbidden [congruence (3)](#congruence).
Hence \(\nu\) also has infinite support.

<a id="forms"></a>
## Classifying the remaining measures

Use the [periodic coefficient argument of C914 v14](Yin_C_G0914_v14.md#density).
For clarity, the eventual periodic part of \(2\widehat\nu_n\) is a finite sum of exponentials on the \(q\)-th roots of unity.
Averaging \(2w^n\widehat\nu_n\) over \(1\le n\le N\) and letting \(N\to\infty\) identifies the coefficient at any such \(w\) with \(2\nu(\{w\})\).
This follows by integrating the geometric averages, bounded by two.
Writing \(\nu_{\rm a}\) for the part on these roots, one obtains
\[
         d\nu=d\nu_{\rm a}+f(w)\,dm_{\mathbb T}(w),
     \qquad f(e^{it})=1-m+\sum_{j=1}^k b_j\cos(jt)\ge0,
             \quad m=\nu_{\rm a}(\mathbb T)<1 .
\]
Indeed the residual Fourier coefficients vanish at large indices of either sign, so uniqueness on trigonometric polynomials gives this density, continuous and nonnegative.
Periodicity implies \(2\widehat{\nu_{\rm a}}_n\in\mathbb Z\) at every index, including zero.
Thus \(m=0\) or \(1/2\), and every \(b_j\) is an integer.

For a nonconstant density take \(k\) to be its exact degree.
Averaging over the rotations by \(k\)-th roots of unity gives \(1-m+b_k\cos(kt)\ge0\), forcing \(m=0\) and \(b_k=\pm1\).
At the \(k\) distinct zeros of this average the original density must also vanish, each time to order at least two by nonnegativity.
Multiplication by \(w^k\) gives a polynomial of degree \(2k\), determined up to a scalar by those zeros.
The constant Fourier coefficient fixes the scalar, so \(f(e^{it})=1+b_k\cos(kt)\).
This gives the second form in (1).
The constant density with \(m=0\) gives the first.

Finally suppose \(m=1/2\).
Then \(f=1/2\) by the same rotation argument.
The Fourier coefficients of the probability measure \(2\nu_{\rm a}\) are real integers.
Each nonzero coefficient is \(1\) or \(-1\), which by equality in the triangle inequality means that \(w^{-n}\) is constant on its support.
The indices with this property form a subgroup of \(\mathbb Z\) containing \(q\), hence equal \(k\mathbb Z\) for some \(k\ge1\).
If the coefficient at \(k\) is \(\epsilon\), the one at \(lk\) is \(\epsilon^l\).
Summing the series gives the last form in (1).
All factors in (2) now have the asserted presentations since \(1+z^n=(1-z^{2n})/(1-z^n)\).

## Assessment history

### Decision limits

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:31 |
| status | proved |
| reason | I accept the three forms and the congruence obstruction. The positive measure forces bounded height after removing a putative finite support, contradicting the coefficient divisibility. The remaining Fourier coefficients determine the density and the atomic contribution. Existence of a shifted example is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three possible forms](#statement) | All shifted sequences, compact convergence with eventual domains, fixed-degree stabilization, the annular limit uniform exponent sum and impossibility of (3). |
| argument | [Congruence](#congruence) | Formal units, arbitrary degree, fixed height bound and uniform coefficient estimate after rescaling in (3)–(4). |
| argument | [Positive measures](#measure) | Trace normalization, endpoints, (5), compactness, lift, coefficient stabilization, bounded characteristic and periodicity. |
| argument | [Finite support](#atoms) | Fixed annihilator, bounded coefficients, positive remainder in (6), both boundary estimates and the contradictory presentation. |
| argument | [Remaining measures](#forms) | Atomic extraction, density, integrality, rotation zeros, subgroup and binomial forms. |
| dependency | [Shifted alternative](Yin_C_G0968_v2.md#statement) | Monic witness, normalized powers and scalars, integer growth and measure hypotheses. |
| dependency | [Annulus](Yin_C_G0968_v2.md#data) | Full measure of the output, escape, local bounds near zero for the shifted quotient and the linear coefficient. |
| dependency | [Polynomial comparison](Yin_C_G0968_v2.md#comparison) | Eventual noncoincidence for all presentations under the fixed bound and estimate (13) at the reciprocal of the discrepancy order. |
| dependency | [Holomorphic comparison](Yin_C_G0968_v2.md#analytic) | The extra measure bound in (14) is a comparison only. |
| dependency | [First unequal coefficient](Yin_C_G0917_v5.md#coefficient) | Height inequality (1), rescaled constant-one polynomials and zero padding for unequal degrees. |
| dependency | [Positive transform](Yin_C_G0914_v15.md#positive) | Trace coordinate, cleared polynomial, signed residues, multiplier and compact and exterior masses. |
| dependency | [Full roots](Yin_C_G0914_v4.md#core-moments) | Off-circle pairs of the inputs and output, their multiplicities and absence of zeros on the open negative radius. |
| dependency | [Periodic decomposition](Yin_C_G0914_v14.md#density) | Symmetric lift, atom extraction, positive trigonometric density and integrality at every frequency. |
| dependency | [Signed resolvent](Yin_C_G0914_v10.md#index-one) | Localization, finite partial fractions and signs in the genuine case. |
| dependency | [Orientation](Yin_C_G0904_v189.md#statement) | Reciprocity signs and exterior ordering of the monic inputs. |
| dependency | [Poles](Yin_C_G0904_v189.md#poles) | Residue signs, exterior simplicity and exclusion of a pole at four. |
| dependency | [Witness definition](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Type 2 SS conventions in Theorem 7.3 and pole signs in §2.5. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithmic measure and probability arclength. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2, centered formula (1.2), boundary zeros and the quotient application by separate polynomials. |
| dependency | [Bounded characteristic](../audits/literature/Can63/Yin_U001.md#bounded-characteristic) | Printed page 362, quotient of bounded holomorphic functions. |
| dependency | [Rationality](../audits/literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 on printed page 365 applied to the full integral Taylor series. |
| review | [R2627](../audits/reviews/Yin_R_G2627_v1.md#finding) | Isolated independent review of the congruence, the trace and circle measures, the finite support contradiction and the classification including the input scopes. |

## Current assessment

[Selected decision](#decision-limits)
