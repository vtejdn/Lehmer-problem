---
author: Yin
---

# Logarithmic growth in the disk for integral products with fractional exponents

<a id="statement"></a>
## Area and the analytic logarithm

**Definition.**
Use normalized area \(dA\) in the unit disk and probability arclength on its boundary.
Let
\[
           F(z)=\prod_{\lambda\in\Lambda}(1-\lambda z)^{w_\lambda}
                          \in 1+z\mathbb Z[[z]],                     \tag{1}
\]
as a germ at zero, with \(\Lambda\) a finite set of distinct nonzero complex numbers and \(w_\lambda\in\mathbb C^\times\).
Take the powers with constant term one, using logarithms zero at zero.
The only integrality hypothesis on this representation is the displayed integrality of **all** Taylor coefficients.
Put
\[
   \mu=\sum_{\lambda\in\Lambda}\log^+|\lambda|,\qquad
   B=\max_{|\lambda|>1}|w_\lambda|,\qquad
   \mathcal L F(z)=zF'(z)/F(z).
\]
Here \(\log^+ x=\max(0,\log x)\) for \(x>0\), and an empty maximum for \(B\) is zero.
The rational logarithmic derivative is single-valued.
For the analytic part let
\[
     g(z)=-\sum_{\lambda\in\Lambda}w_\lambda\log(1-\lambda' z),
   \qquad
     \lambda'=
     \begin{cases}
       \lambda,&|\lambda|\le1,\\
       1/\bar\lambda,&|\lambda|>1.
     \end{cases}
\]
This is the [reflected factorization](Yin_C_G0147_v210.md#analytic) applied to the individual factors.
In this statement \(\mu\) counts the exterior bases once each.
For a monic integer unit minimum it equals the total logarithmic [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A repeated zero, a nonzero fractional order and a pole at the same location in different examples make the same contribution to \(\mu\).

Assume the [formal Euler exponents](Yin_C_G0147_v198.md#gap) of \(F\) have infinite support.
In particular this holds if \(\Lambda\) contains any nontorsion element.
For \(s>0\) sufficiently small set
\[
                    H(s)=\frac{\log(1/s)}{\log\log(1/s)}.
\]
Then \(\mu>0\) and, for all sufficiently small \(\mu\),
\[
                  \boxed{\quad \|g\|_{H^1}+B\sqrt\mu\gg H(\mu).\quad} \tag{2}
\]
For \(r\ge0\), integers \(k_j\ge2\) and arbitrary complex scalars \(c_j\) with
\[
       q=\sum_{j=1}^r |c_j|/k_j<1,\qquad s=(r+1)\mu,
\]
we have for all sufficiently small \(s>0\)
\[
 \boxed{
   \int_{\mathbb D}\left|\mathcal L F(z)-
            \sum_{j=1}^r c_j(\mathcal L F)(z^{k_j})\right|\,dA(z)
                    \gg (1-q)H(s).}                                \tag{3}
\]
There is no loss from \(B\) in (3).
All thresholds and implied constants here are absolute.
In particular \(r=0\) measures one logarithmic derivative, and \(r=1,\ c_1=1\) measures [the differential used in the first test](Yin_C_G0925_v1.md#test) when \(k_1\) is a prime.
The estimate is uniform over the prime, even if it is much larger than the degrees of the rational inputs.
Further [applications](#applications) concern arbitrary signed cyclotomic corrections and dyadic radicals.

The main research agent for Yin developed this proof on 2026-12-12 UTC for the [area test](../strategies/Yin_S_G0011.md#staged-roadmap).
The derivative in (3) has at most simple poles and hence finite area integral.
The proof retains the integer series before clearing its logarithmic poles.
It uses [the analytic estimate for an initial list](Yin_C_G0147_v212.md#statement), including its requirement on every shorter prefix.
The [unrestricted objective](../tasks/Yin_T_G0002_v1.md#contract) concerns an absolute gap for total measure.
The estimates here give necessary lower bounds on two further quantities.

<a id="analytic"></a>
## Removing logarithmic poles while retaining the coefficients

Put \(\ell=-\log F\) near zero and write
\[
    \ell(z)=-\sum_{n\ge1}a_n\log(1-z^n)
\]
as a formal series.
Here \(a_n\in\mathbb Z\) by successive matching in (1), and the logarithm takes products to sums in the formal ring over \(\mathbb C\).
If the list were finite, \(F\) would agree near zero with a finite product of binomials to integer powers.
Its logarithmic derivative would then have poles only at roots of unity.
The derivative \(F'/F\) from (1) has a genuine simple pole of residue \(w_\lambda\ne0\) at each distinct \(1/\lambda\).
Equality of rational logarithmic derivatives proves the nontorsion assertion.

Define
\[
 D_0(z)=\prod_{|\lambda|>1}
             \frac{1-\lambda z}{1-z/\bar\lambda},\qquad
 D(z)=D_0(z)\prod_{j=1}^r D_0(z^{k_j}),\qquad
 (\mathcal T h)(z)=h(z)-\sum_{j=1}^r c_j h(z^{k_j})/k_j .
\]
The product \(D\) has value one at zero, is holomorphic on the closed disk and has constant boundary modulus \(e^s\).
The derivative \((\mathcal T\ell)'\) is rational.
Each pole in the disk is canceled by a zero of \(D\), including in the case of coincident poles of several terms.
Thus there is an analytic primitive
\[
                V(0)=0,\qquad V'=D(\mathcal T\ell)'                 \tag{4}
\]
on the open disk.
For \(0\le s\le1\), maximum modulus and Parseval give
\[
  \|D\|_\infty\le e^s,\qquad
  \|D-1\|_{H^2}^2=e^{2s}-1,\qquad
  \|D-1\|_{H^4}\ll s^{1/4}.                                        \tag{5}
\]
The Hardy norms are radial means as in [C147 v210, (4)](Yin_C_G0147_v210.md#analytic).

On \(H^1\), and separately on each initial sequence norm \(\ell^2[1,m]\) for coefficients, \(I-\mathcal T\) has norm at most \(q\).
Indeed each dilation contracts the indicated norm.
Hence \(\mathcal T^{-1}\) has norm at most \(1/(1-q)\) by the geometric series.
On coefficients of zero-constant series these inverses agree under every truncation, since \(I-\mathcal T\) sends a series of order \(j\ge1\) to one of order at least \(2j\).
In particular the analytic inverse on \(H^1\) agrees with the formal one.

The area on the left side of (3) is that of \(|z(\mathcal T\ell)'|\).
For any analytic primitive with \(V(0)=0\), write \(m_1(a)=\int_{\mathbb T}|V'(a e(x))|\,dx\), using \(e(x)=\exp(2\pi i x)\).
Radial integration gives
\[
       \|V\|_{H^1}\le\int_0^1m_1(a)\,da
        \le2\int_{1/2}^1m_1(a)\,da
        \le4\int_{\mathbb D}|zV'(z)|\,dA(z) .                       \tag{6}
\]
Here \(m_1\) is nondecreasing by subharmonicity and the final area integral equals \(2\int_0^1a^2m_1(a)\,da\).
Consequently \(V\in H^1\), with norm bounded by four times \(e^s\) times the area in (3).
Put \(W=\mathcal T^{-1}V\).

<a id="prefix"></a>
## The relative error for every earlier index

Choose any \(t\ge1\) and let \(N\) be the index of the \(t\)-th nonzero Euler exponent.
For each \(1\le m\le N\), set \(E_m=-\sum_{n\le m}a_n\log(1-z^n)\).
Then \(\ell-E_m=O(z^{m+1})\) as germs.
By (4), \(V-\mathcal T E_m\) agrees through order \(m\) with the primitive, zero at zero, of \((D-1)(\mathcal T E_m)'\).
Since all dilations preserve the \(H^4\) norm,
\[
 \|\mathcal T E_m\|_{H^4}\le(1+q)\|E_m\|_{H^4}
       \ll\sum_{n\le m}|a_n|\le \sqrt{t}\,\|a\|_{\ell^2[1,m]} .
\]
The logarithm has bounded fourth moment by [the single factor calculation](Yin_C_G0147_v210.md#hardy).
Use [Pau16, the upper bound (8)](Yin_C_G0147_v210.md#hardy) at \((p,s_{\rm Hardy},q_{\rm Hardy})=(4,4,2)\) with (5).
Parseval and inversion on the first \(m\) coefficients give
\[
  \left(\sum_{n=1}^m|[z^n]W-(Ja)_n|^2\right)^{1/2}
       \le \frac{C s^{1/4}\sqrt{t}}{1-q}
                                   \|a\|_{\ell^2[1,m]} .            \tag{7}
\]
Here \(Ja(n)=\sum_{j\mid n}a_{n/j}/j=[z^n]E_m\) at \(n\le m\).
The denominator in (7) would restrict how close \(q\) can be to one if used unchanged.

If \(\mu=0\), take \(r=0\) in (4)–(7).
For every \(t\), (7) gives exact agreement, so [C147 v212, (2)](Yin_C_G0147_v212.md#statement) forces \(\|V\|_{H^1}\) to be infinite, contradicting (6).
Thus \(\mu>0\).

For small \(s>0\) write \(L=\log(1/s)\).
If \(1-q\le1/L\) use the first occupied coefficient alone.
Indeed the first nonzero coefficient of \(\ell\) equals that first \(a_n\).
Neither \(\mathcal T\) nor the primitive operation with \(D(0)=1\) in (4) changes that coefficient.
Cauchy's formula gives \(\|V\|_{H^1}\ge1\ge(1-q)H(s)\) for \(L\) large.

Otherwise take \(t=\lfloor\exp(L/4)\rfloor\).
The factor in (7) is at most \(C L\exp(-L/8)\), so (1) of [the analytic estimate](Yin_C_G0147_v212.md#statement) holds at every prefix for sufficiently large \(L\).
Since \(\log(2+t)\asymp L\),
\[
                \|V\|_{H^1}\ge (1-q)\|W\|_{H^1}
                                \gg (1-q)H(s).                      \tag{8}
\]
The lower bound on \(\|V\|_{H^1}\) holds in both ranges of \(q\).
Equation (6) and \(|D|\le e^s\) prove (3).

<a id="outer"></a>
## Recovering the analytic logarithm

For (2) take \(r=0\), so \(D=D_0,\ s=\mu\).
For a bounded analytic \(U\) and an analytic \(h\) put \(I(U,h)(z)=\int_0^z U(w)h'(w)\,dw\).
We use
\[
  \|I(U,h)\|_{H^1}\ll\|U\|_\infty\|h\|_{H^1},
       \qquad
  \|I(U,h)\|_{H^2}\le\|U\|_\infty\|h-h(0)\|_{H^2}.                  \tag{9}
\]
For the first bound compare the companion operator estimate in [Aleman, Cascante, Fàbrega, Pascuas and Peláez, Theorem 1.1(a)](https://arxiv.org/pdf/2311.05972v1#page=4) with \(\alpha=-1,\ p=1,\ (\ell,m,n)=(0,1,0)\).
We verify it here by first replacing \(h\) by \(h(\xi z)\) on radii \(0<\xi<1\) with no boundary zeros, excluding the trivial zero function.
Write \(h(\xi z)=ab\) with \(\|a\|_{H^2}\|b\|_{H^2}=\|h(\xi\,\cdot)\|_{H^1}\).
In fact divide out the finite product of the disk factors \((z-v)/(1-\bar v z)\) at the interior zeros \(v\), with multiplicity.
Take a holomorphic square root of the remaining zero-free function on the closed disk, assign it to \(a\), and multiply it by that finite product to form \(b\).
Equality follows from the boundary moduli.
Now \(U(ab)'=Ua\,b'+Ub\,a'\).
The [primitive bound of Pau16](Yin_C_G0147_v210.md#hardy) at \((2,2,1)\) applies to both terms, after subtracting the constant from each differentiated factor, which cannot increase its \(H^2\) norm.
Let \(\xi\uparrow1\) along the allowed radii, using compact convergence on each smaller circle and then taking the supremum.
For the second inequality of (9) use the [Littlewood–Paley identity in the normalization of Qian, (1.2)](https://arxiv.org/pdf/1912.09655v1#page=4)
\[
   \|h-h(0)\|_{H^2}^2
       =2\int_{\mathbb D}|h'(z)|^2\log(1/|z|)\,dA(z).
\]
Indeed each positive Taylor order \(n\) gives the weight
\(4n^2\int_0^1 a^{2n-1}\log(1/a)\,da=1\) by Parseval and radial integration.

For each exterior base let \(D_\lambda=(1-\lambda z)/(1-z/\bar\lambda)\).
Then
\[
         V'=D g'-\sum_{|\lambda|>1}
                     w_\lambda(D/D_\lambda)D_\lambda'.
\]
For any subset \(S\) of the exterior bases put \(D_S=\prod_{\lambda\in S}D_\lambda\).
The primitive of the unweighted sum over \(S\) is \(I(D/D_S,D_S)\).
By (5) for this subproduct and the second part of (9), its \(H^2\) norm is \(O(\sqrt\mu)\) since \(\|D/D_S\|_\infty\le e^\mu\).
For each nonnegative real weight \(v_\lambda\le B\) write
\(v_\lambda=\int_0^B{\bf1}_{v_\lambda>u}\,du\).
Apply this separately to the positive and negative parts of the real and imaginary parts of \(w_\lambda\).
These integrals use only finitely many distinct subsets.
The resulting primitive of the weighted sum has \(H^2\) norm \(O(B\sqrt\mu)\).
As \(H^2\) dominates \(H^1\), the first part of (9) gives
\[
                 \|V\|_{H^1}\ll \|g\|_{H^1}+B\sqrt\mu .
\]
This proves (2) by (8).
The logarithms defining \(g\) have finite fourth moments on the circle, so all these norms are finite at a fixed input.

<a id="applications"></a>
## Signed corrections and powers

Let \(P,Q\in\mathbb Z[z]\) have constant term one and assume a nontorsion zero or pole survives in \(P/Q\).
Let \(C,D\) be arbitrary constant-one signed normalizations of cyclotomic products and \(b\ge1\) an integer with \((P/Q)^{1/b}\) integral as a formal Taylor series.
The germ
\[
                        F=(P/Q)^{1/b} C/D
\]
satisfies (1) after collecting the factors and discarding zero weights.
In particular \(F\) need not be rational.
Its \(\mu\) is at most \(M=m(P)+m(Q)\) by the root formula with constant terms one.
For any integer \(p\ge2\) write
\[
               F_p(R;z)=\mathcal L R(z)-(\mathcal L R)(z^p).
\]
By linearity of the logarithmic derivative, for sufficiently small \(M>0\),
\[
   \inf_{C,D}\int_{\mathbb D}
         |F_p(PC^b/(QD^b);z)|\,dA(z)
       \gg b\,\frac{\log(1/M)}{\log\log(1/M)} .                      \tag{10}
\]
Indeed use (3) with \(r=1,\ k_1=p,\ c_1=1\) and then \(H(2\mu)\ge H(2M)\asymp H(M)\).
One also obtains the same lower order with the plain derivative \(\mathcal L\).
For \(b=1,\ Q=1\), the bound in (10) holds for the entire [optimized area test](Yin_C_G0925_v1.md#test) on integral minima, with the same lower bound for each term before averaging.
Arbitrary appended torsion factors may be absorbed into the corrections.
The finite pole cost of that test remains zero on integral inputs.

For example take a monic nontorsion unit minimum \(P_0\) of total measure \(u\) and use the full powers \(P_j(z)=\prod_{P_0(\alpha)=0}(1-\alpha^j z)\).
For dyadic \(b\) take \(P=P_b,\ Q=P_{2b}\).
Their [formal root is integral](Yin_C_G0917_v22.md#power), and \(M=3bu\).
The congruence uses an integral matrix with the full multiplicities and does not require distinct powers.
A nontorsion divisor survives since the two total measures differ and both polynomials have constant term one.
Thus (10) applies whenever \(bu\) is sufficiently small.
It forces a factor tending to infinity beyond \(b\) when \(bu\to0\).
For any input preserving degree the exterior weights in the normalized quotient are bounded by \(1/b\), so (2) also gives the corresponding bound for the \(H^1\) norm of the reflected logarithm after taking the \(b\)-th power.

A purely real boundary logarithm sees only the real part of \(g\) up to a constant for real weights.
The implication from (2) to a lower bound of this order on that real part is not justified by a general \(L^1\) projection bound.
See the discussion of the endpoint in [Melentijević and Marković, p. 1](https://arxiv.org/pdf/1912.08944v4#page=1).
The proof gives neither a uniform upper estimate for the actual areas nor a positive measure floor for [all integral polynomials](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision area-prefix

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:59 |
| status | proved |
| reason | Pole removal precedes inversion on each finite coefficient list. The resulting relative error allows the same analytic estimate at every earlier index. Near unit operator cost the first occupied coefficient gives the necessary bound on the primitive directly. The signed and dyadic applications keep all multiplicities in the measure budget. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Area and analytic norm](#statement) | Positivity, (2), (3), (10) and the stated applications, with no bound on dilation size. |
| argument | [Primitive](#analytic) | Real or complex weights, formal nontermination, area bound and compatible inverses. |
| argument | [Earlier indices](#prefix) | All prefixes, small total cost, separate case near one and positivity. |
| argument | [Reflected logarithm](#outer) | Hardy factorization, companion operator, quadratic identity and integration of subset bounds. |
| argument | [Corrections](#applications) | Arbitrary torsion factors, optimized test, dyadic roots and the distinction from a real-part estimate. |
| dependency | [Analytic list bound](Yin_C_G0147_v212.md#statement) | Every prefix of the integer Euler list, positive frequencies only. |
| dependency | [Primitive estimates](Yin_C_G0147_v210.md#hardy) | Pau16 at the two triples used here and the fourth moment of a logarithm. |
| dependency | [Euler expansion](Yin_C_G0147_v198.md#gap) | Unit constant term and integer recursion. |
| dependency | [Area test](Yin_C_G0925_v1.md#test) | Original normalization, pole cost and removal of appended torsion. |
| dependency | [Formal root](Yin_C_G0917_v22.md#power) | Full dyadic coefficients without requiring degree preservation. |
| review | [Independent finding](../audits/reviews/Yin_R_G1539_v1.md#finding) | Whole proof at the stated scope. The bound on the primitive in both cases and the checked attributions are now explicit. |

## Current assessment

[Selected decision](#decision-area-prefix)
