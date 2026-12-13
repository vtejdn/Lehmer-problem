---
author: Yin
---

# Entropy and Gaussian overlap on two lattices joined by a congruence

<a id="statement"></a>
## The entropy and overlap bounds

Let \(L_1,L_2\) be rank-\(d\) Euclidean lattices of covolume one, \(d\ge1\).
Let \(X,Y\) be [normal lattice automorphisms](Yin_C_G0926_v1.md#statement) on the respective lattices with distinct irreducible characteristic polynomials \(Q,R\) over \(\mathbb Q\).
Use the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) and put
\[
 m_1=m(Q),\qquad m_2=m(R),\qquad M_0=m_1+m_2 .
\]

**Definition.**
For \(q=p^k\) with \(p\) prime and \(k\ge1\), let \(A:L_1/qL_1\to L_2/qL_2\) be an additive isomorphism satisfying \(YA=AX\) on the quotients.
Write a bar for reduction and use the orthogonal sum metric on the [congruence lattice](Yin_C_G0926_v1.md#graph)
\[
 \Gamma=\{(x,y)\in L_1\oplus L_2:\bar y=A\bar x\}.
\]
Only the reduction of the identifying map enters this definition.
For \(s>0\), let \(P_i\) be the law modulo \(qL_i\) of the [centered discrete Gaussian](Yin_C_G0926_v5.md#gaussians) on \(L_i\) of scale \(s\).
Thus \(P_i(c)=\Theta_s(c+qL_i)/\Theta_s(L_i)\), with any representative of \(c\).
Define the Hellinger affinity in this identification by
\[
 \mathcal B_A(s)=\sum_{c\in L_1/qL_1}\sqrt{P_1(c)P_2(Ac)}.
\]
Every mass is strictly positive, and \(0<\mathcal B_A(s)\le1\) by Cauchy–Schwarz.

For any \(\Gamma\)-valued random vector \(Z\) of finite second moment, with [entropy in nats and ordinary real trace](Yin_C_G0926_v5.md#probabilities),
\[
 \boxed{\displaystyle
 H(Z)\le\sqrt{\frac{2\pi}{q}}\,e^{M_0}
                   \operatorname{tr}\sqrt{\operatorname{Cov}Z}.}      \tag{11}
\]
For every \(s>0\),
\[
 \boxed{\displaystyle
 \mathcal B_A(s)
 \le\frac{\Theta_{\sqrt{2}\,s}(\Gamma)}
         {\sqrt{\Theta_s(L_1)\Theta_s(L_2)}}
 \le\left(\frac{\exp(2s^2 e^{2M_0}/q)}s\right)^d .}                \tag{12}
\]
In particular, at \(s_*=\sqrt q/(2e^{M_0})\),
\[
 \boxed{\displaystyle
       \mathcal B_A(s_*)\le
                   \left(\frac{2e^{M_0+1/2}}{\sqrt q}\right)^d .}   \tag{13}
\]
The [lower bound from the zero residue](#sharpness) gives the same coefficient of \(\log q\) in \(d^{-1}\log\mathcal B_A(s_*)\) for bounded \(M_0\).
The [fixed-scale test](#threshold) concerns a lower bound that would contradict (12) on shrinking inputs.
The [digit estimate](#digits) limits one way of trying to obtain the requisite Gaussian mass.

<a id="gluing"></a>
## Why the least slope controls the entire congruence lattice

The map \((x,y)\mapsto\bar y-A\bar x\) is surjective, so \(\Gamma\) has index \(q^d\), covolume \(q^d\) and mean slope \(\tfrac12\log q\).
The intertwining identity and invertibility on the residue spaces make \(X\oplus Y\) an automorphism of \(\Gamma\).
It is normal with total logarithmic singular expansion \(M_0\).

Apply the [canonical filtration and crossing bound of C926 v1, (1)](Yin_C_G0926_v1.md#statement) as in its [two-summand proof](Yin_C_G0926_v1.md#graph).
Indeed the coprime polynomials yield both coordinate projections as rational polynomials in \(X\oplus Y\).
By irreducibility the only nonzero proper invariant rational subspaces are the two axes.
Their intersections with \(\Gamma\) are \(qL_1\) and \(qL_2\), respectively, since \(A\) is invertible.
Each has slope \(\log q\), while the slope from the origin to any proper nonzero vertex of the lower polygon is strictly below the mean.
Thus every proper cut has crossing rank at least one.
The slope range is at most \(M_0\), also when there are no proper vertices, and the [least slope](Yin_C_G0926_v5.md#slope) satisfies
\[
             \lambda(\Gamma)\ge\tfrac12\log q-M_0.
\]
This argument works directly on the finite identification, without selecting a graph of a rational lift.

Apply the [entropy comparison (10)](Yin_C_G0926_v5.md#entropy) to \(\Gamma\) to obtain (11) for a nonconstant law.
A constant law has both sides zero.
For the mass bound use [C926 v5, (3)](Yin_C_G0926_v5.md#slope) in rank \(2d\) with \(\gamma=\sqrt q\,e^{-M_0}\).
This gives
\[
        \log\Theta_{\sqrt{2}\,s}(\Gamma)\le 2d s^2e^{2M_0}/q .
\]

Within a matched pair of cosets, the square root of the product of their Gaussian masses is the square root of a sum of products of weights.
It is bounded by the sum of the square roots of those products.
Summing over all \(c\) counts each element of \(\Gamma\) once with weight
\(\exp(-\pi(\|x\|^2+\|y\|^2)/(2s^2))\).
All sums converge by Gaussian decay, and the summands are nonnegative.
This proves the first inequality in (12).
The second uses \(\Theta_s(L_i)\ge s^d\) from [Gaussian duality](Yin_C_G0926_v5.md#duality) and the displayed mass bound.
The exponent \(2s^2e^{2M_0}/q-\log s\) has its minimum at \(s_*\), giving (13).

<a id="sharpness"></a>
## The coefficient supplied by the common zero residue

By [C926 v1, (2)](Yin_C_G0926_v1.md#statement), each \(L_i\) has slope range at most \(m_i\) and mean zero.
Its greatest slope is therefore at most \(m_i\).
The [primitive quotient and dual bounds](Yin_C_G0926_v1.md#filtration) give \(\lambda(L_i^*)\ge-m_i\).
Indeed the volume of a primitive sublattice of the dual is the reciprocal of the volume of the quotient by its annihilator, and saturation can only decrease volume.
Thus [duality](Yin_C_G0926_v5.md#duality) and [the mass bound (3)](Yin_C_G0926_v5.md#slope) yield
\[
 \Theta_s(L_i)=s^d\Theta_{1/s}(L_i^*)
       \le s^d\exp\left(\frac{d e^{2m_i}}{2s^2}\right).
\]
Since \(\Theta_s(qL_i)\ge1\) and \(A(0)=0\),
\[
 \mathcal B_A(s)\ge\sqrt{P_1(0)P_2(0)}
 \ge s^{-d}\exp\left(-\frac{d(e^{2m_1}+e^{2m_2})}{4s^2}\right)
 \ge s^{-d}\exp\left(-\frac{d e^{2M_0}}{2s^2}\right).
\]
At \(s=s_*\) this and (13) give
\[
 -\tfrac12\log q+\log2+M_0-\frac{2e^{4M_0}}q
 \le \frac1d\log\mathcal B_A(s_*)
 \le -\tfrac12\log q+\log2+M_0+\tfrac12 .
\]
In particular the coefficient \(-1/2\) is exact along every such family with \(q\to\infty\) and bounded \(M_0\), allowing the degree to vary.
This comparison makes no claim of optimality for the additive constants or of a matching lower bound from nonzero residues.

<a id="powers"></a>
## Two powers with a common residue algebra

Let \(\alpha\) be a reciprocal nontorsion algebraic unit of degree \(d\), with \(\deg(\alpha^b)=d\) for every integer \(b\ge1\) and \(\mu=m(\alpha)>0\).
Write \(P_{[b]}\) for the monic polynomial of the full list of \(b\)-th powers of its conjugates.
For \(a=p^j\), \(j\ge0\), put
\[
 Q=P_{[a]},\qquad R=P_{[pa]},\qquad q=p^{j+1},\qquad M_0=(p+1)a\mu .
\]
Degree preservation makes these the two irreducible minima, and their different positive measures \(a\mu,pa\mu\) make them distinct.
The [power congruence of C911 v1, (3)](Yin_C_G0911_v1.md#digits) gives \(Q\equiv R\bmod q\).
In particular on the powered orders \(\mathbb Z[\alpha^a]\) and \(\mathbb Z[\alpha^{pa}]\), the power bases yield an isomorphism of the two quotient rings by sending the first generator to the second.
This follows by presenting both rings as the quotient of \((\mathbb Z/q\mathbb Z)[z]\) by the same monic polynomial.
It intertwines multiplication by the generators, and these multiplications are lattice automorphisms because the generators are units with integral inverses in their orders.
The embedding metrics make both maps normal and can be rescaled separately to covolume one.
This is the [powered-order construction of C926 v1](Yin_C_G0926_v1.md#powers), including repeated reduction modulo \(p\).
Equations (11)–(13) apply to every admissible pair of normal realizations and every intertwining isomorphism of the residue spaces, including this pair.

<a id="threshold"></a>
## A sufficient overlap at fixed powers, modulus and scale

In the preceding setting take \(p=2\), \(a=512\), \(q=1024\), \(s=16\).
These choices are independent of both \(d\) and \(\mu\).
Then \(M_0=1536\mu\) and (12) gives
\[
 \mathcal B_A(16)^{1/d}
      \le\frac1{16}\exp\left(\tfrac12 e^{3072\mu}\right)
      <\frac19\qquad(0<\mu\le1/30720).
\]
Indeed \(e^{3072\mu}\le e^{1/10}<10/9\) by the geometric series.
Also \(\log(16/9)\ge 2(16/9-1)/(16/9+1)=14/25>5/9\), by the derivative comparison in the [proof of (1)](Yin_C_G0926_v5.md#variation-proof).
Along a shrinking sequence the displayed upper bound before the strict inequality tends to \(\sqrt e/16\).

A sufficient condition for the [unrestricted positive Mahler gap](../tasks/Yin_T_G0002_v1.md#contract) is the following assertion.
On a subsequence of every sequence of reciprocal, degree-preserving nontorsion units with \(\mu\to0^+\), one can choose for each input covolume-one normal realizations of these two powers and an intertwining identification modulo \(1024\) with
\[
                       \mathcal B_A(16)\ge9^{-d}.
\]
It would suffice to use the powered orders with their power-basis identification.
Indeed [C911 v1, factor selection and degree descent](Yin_C_G0911_v1.md#digits) supplies such a sequence of units if the unrestricted gap fails.
The asserted lower bound on its subsequence contradicts the preceding strict upper bound.
The numerical threshold \(1/30720\) is a condition in the upper estimate.
The necessary construction for the lower bound is unresolved.

<a id="digits"></a>
## An obstruction for pairwise uncorrelated integer digits

Continue with the fixed choices of \(a,p,q,s\).
Set
\[
 D_Q=\frac d{|\operatorname{disc}Q|^{1/d}},\qquad
 D_R=\frac d{|\operatorname{disc}R|^{1/d}},\qquad
 D_*=\min(D_Q,D_R).
\]
For any of the allowed lattices, every nonzero \(v\in\Gamma\) satisfies \(\|v\|^2\ge D_*\).
Indeed at least one projection is nonzero and the [orbit volume calculation of C926 v1](Yin_C_G0926_v1.md#ranks) applies to that projection in its covolume-one lattice.
It uses irreducibility to obtain \(d\) independent integral iterates and normality to compute their volume by the Vandermonde determinant.

Take a finite number \(r\) of nonzero vectors \(v_i\in\Gamma\), \(z_0\in\Gamma\) and pairwise uncorrelated integer-valued random variables \(\xi_i\) of finite second moment.
Let \(Z=z_0+\sum_{i=1}^r\xi_i v_i\).
Then
\[
 H(Z)-\frac{2\pi}{q}\mathbb E\|Z\|^2
 \le r\log\Theta_1\big(\sqrt{2D_*/q}\,\mathbb Z\big)
 \le 3r e^{-2\pi D_*/q}\qquad(D_*/q\ge1),
\]
where the first inequality holds without the restriction on \(D_*/q\).

To prove this, use the [cross-entropy bound](Yin_C_G0926_v5.md#entropy-proof) on \(\mathbb Z\) with weights proportional to
\(\exp(-2\pi\|v_i\|^2(k-\mathbb E\xi_i)^2/q)\).
The cross entropy is finite, and the [centered maximum](Yin_C_G0926_v5.md#duality) gives
\[
 H(\xi_i)\le
 \frac{2\pi}{q}\|v_i\|^2\operatorname{Var}\xi_i
       +\log\Theta_1\big(\sqrt{2/q}\,\|v_i\|\mathbb Z\big).
\]
The entropy of the joint law is at most the sum of these finite entropies by the same inequality with the product of its marginals.
Grouping the joint atoms by their value of \(Z\) can only decrease entropy, since each grouped mass dominates each of its summands.
Pairwise uncorrelatedness gives
\[
 \mathbb E\|Z\|^2=\|\mathbb EZ\|^2+
                 \sum_i\operatorname{Var}(\xi_i)\|v_i\|^2 .
\]
Subtracting cancels the variance costs.
The remaining terms decrease as the lengths increase.
Finally, for \(u=2\pi D_*/q\ge2\pi\), the nonzero terms of the one-dimensional theta sum are at most \(2e^{-u}/(1-e^{-u})\le3e^{-u}\), using \(k^2\ge k\) for positive integers \(k\).
This gives the stated logarithmic bound.

The proposed overlap would require by (12)
\[
 \log\Theta_{\sqrt{q/2}}(\Gamma)\ge d\log(16/9),
\]
since \(\sqrt{2}\,s=\sqrt{q/2}\) and \(\Theta_s(L_i)\ge16^d\).
The [cross-entropy inequality](Yin_C_G0926_v5.md#entropy-proof) with comparison law \(D_{\Gamma,\sqrt{q/2}}\) gives
\[
       \log\Theta_{\sqrt{q/2}}(\Gamma)
          \ge H(Z)-(2\pi/q)\mathbb E\|Z\|^2 .
\]
A law certifying the displayed threshold by this bound would need
\(r\ge\frac13 d\log(16/9)e^{2\pi D_*/q}\) under the digit hypotheses when \(D_*/q\ge1\).
On a hypothetical shrinking sequence both fixed powered measures tend to zero.
Applying the [discriminant estimate of C219 v10](Yin_C_G0219_v10.md#bound) separately to the two irreducible minima gives \(D_*\to\infty\).
Thus even with \(r=O(d)\) arbitrary vectors, pairwise uncorrelated digits give at most \(o(d)\) in this lower estimate.
To infer an overlap lower bound from a large Gaussian mass one would still need to control the loss in the first inequality of (12).

<a id="scope"></a>
## Provenance and limits

Yin's research delegate prepared this project deduction at 2026-12-13T00:46 UTC for the [lattice strategy](../strategies/Yin_S_G0016.md#threshold).
The argument uses the earlier slope range on the full congruence lattice and the [Gaussian and entropy comparisons](Yin_C_G0926_v5.md#statement).
It limits the use of general probability laws and of the indicated digit construction before one tries to extract a rational graph.
The [one-denominator examples](Yin_C_G0910_v6.md#range) cannot give integral lattice automorphisms with their stated monic minima because the characteristic polynomial of an integral matrix is integral.
For [products with cyclotomic factors](Yin_C_G0147_v125.md#tests), the invariant rational subspaces need no longer be just the two axes.
The proof of the slope range uses that restriction.
Neither the overlap bound nor the digit obstruction settles the existence of shrinking units.

## Assessment history

### Decision gaussian-affinity-through-congruence

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:11 |
| status | proved |
| reason | The low-slope bound retains the distinct irreducible actions after gluing. The Gaussian upper bound and the zero-residue lower bound give the same leading coefficient, and a larger affinity at the indicated fixed powers would contradict the upper bound. The digit obstruction concerns one construction method only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian overlap](#statement) | (11)–(13) for every stated modulus and identification. |
| argument | [Gluing](#gluing) | Invariant subspaces, slope and Gaussian sum. |
| argument | [Sharpness](#sharpness) | Zero residue and the leading coefficient. |
| argument | [Orders](#powers) | Distinct powers and a common residue algebra. |
| argument | [Sufficient criterion](#threshold) | Numerical parameters, limit and the missing lower bound. |
| argument | [Digit obstruction](#digits) | Pairwise uncorrelated digits, entropy and the discriminant estimate. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#graph) | Slope range and the orbit-volume estimate in each summand. |
| dependency | [C926 v5](Yin_C_G0926_v5.md#slope) | Optimized Gaussian mass and entropy inequalities. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Full power congruence and reciprocal reduction. |
| dependency | [C219 v10](Yin_C_G0219_v10.md#bound) | Divergence of the two discriminant parameters. |
| review | [Independent finding](../audits/reviews/Yin_R_G1587_v1.md#finding) | Whole proof, constants and limitations. |

## Current assessment

[Selected decision](#decision-gaussian-affinity-through-congruence)
