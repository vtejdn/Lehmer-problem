---
author: Yin
---

# Quadratic reciprocity for dyadic trace labels and a comparison with subgroup cliques

A quotient of two powered trace values has a simple real signature and is a square at the dyadic place.
Quadratic reciprocity recovers that signature from the primes of odd valuation in the quotient.
A uniform lower bound for their weight under the resulting signature constraint would imply a gap for positive total logarithmic Mahler measures.
For ideals over one rational prime with constant signature, the minimum weight can already be sought among complete fibers of primes, allowing the original conductor.

This candidate proof is a project deduction developed by a research delegate for Yin on 2026-12-15T10:20 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The strategic discovery agent (agent-S) for Yin proposed the quotient, the quadratic character test, the uniform bound and the use of subgroup cliques to test it.
The delegate developed the proof of the transfer from the [single-order trace labels](Yin_C_G0933_v6.md#labels), the reduction to complete fibers and the reverse comparison with cliques.
The bound for arbitrary ideals remains a hypothesis.

<a id="statement"></a>
## Angular signatures and the ideal bound

Let \(N=2^r\) with \(r\ge3\), and put
\[
 \zeta_N=\exp(2\pi i/N),\qquad t_N=\zeta_N+\zeta_N^{-1},\qquad
 K_N=\mathbb Q(t_N),\qquad D_N=[K_N:\mathbb Q]=N/4.
\]
Write \(D=D_N\), \(\mathcal O_N=\mathcal O_{K_N}\), and \(G_N=(\mathbb Z/N\mathbb Z)^\times/\{\pm1\}\).
Use representatives \(1,3,\ldots,N/2-1\) in that order for the embeddings \(\sigma_b\) sending \(t_N\) to \(\zeta_N^b+\zeta_N^{-b}\).
For \(a,b\in G_N\) set
\[
 u_{N,a}=1+\zeta_N^a+\zeta_N^{-a},\qquad
 (S_N)_{a,b}=\mathbf1_{\sigma_b(u_{N,a})<0}\in\mathbb F_2 .
\]
These elements are units and \(S_N\) is invertible.

For an odd squarefree nonzero integral ideal \(I\) of \(\mathcal O_N\) supported on prime ideals of residue degree one, define
\[
 \begin{aligned}
 (-1)^{c_N(I)_a}
   &=\prod_{\mathfrak q\mid I}\chi_{p(\mathfrak q)}
                           (u_{N,a}\bmod\mathfrak q),&
 s_N(I)&=S_N^{-1}c_N(I),\\
 w_p(I)&=\#\{\mathfrak q\mid I:\mathfrak q\mid p\},&
 \log\mathrm N I&=\sum_p w_p(I)\log p .
 \end{aligned}
\]
Here \(p(\mathfrak q)\) is the rational prime under \(\mathfrak q\), \(\chi_p\) is the quadratic character on \(\mathbb F_p^\times\), and \(\mathrm N\) denotes the absolute ideal norm.
All logarithms are natural.
Write \(J(s)\) for the number of unequal consecutive entries of \(s\) in the indicated angular order, without comparing the last entry to the first.
For an integer \(k\ge1\), let \(\mathcal I_N(k)\) consist of the above ideals \(I\ne\mathcal O_N\) satisfying
\[
 p\equiv\pm1\pmod{4N}\quad\text{whenever }w_p(I)>0,\qquad
 w_p(I)\le k\quad\text{for every }p,\qquad J(s_N(I))\le k .
\]
There is no bound on the number of distinct rational primes in \(I\).

Consider the following sufficient condition for the unrestricted Lehmer gap.
\[
 \boxed{
 \begin{gathered}
 \exists\,\delta>0\quad\forall\,k\ge1\quad
 \text{for infinitely many dyadic }N\\
 \forall\,I\in\mathcal I_N(k),\qquad \log\mathrm N I\ge\delta D_N .
 \end{gathered}}                                                       \tag{1}
\]
If (1) holds, every nonzero \(f\in\mathbb Z[z]\) with positive [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) satisfies
\[
 m(f)\ \ge\ \min\{\log 2,\log\theta_0,\delta/12\},
 \qquad \theta_0>1,\quad \theta_0^3-\theta_0-1=0 .                     \tag{2}
\]

<a id="transfer"></a>
## The ideals supplied by one polynomial

Fix a monic irreducible \(P\in\mathbb Z[z]\) of degree \(d=2g\ge2\) with \(z^dP(1/z)=P(z)\) and \(\mu=m(P)>0\).
Assume a root \(\alpha\) satisfies \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for every \(n\ge1\).
For \(e\ge1\) use the full powers and their trace coordinates
\[
 F_e(z)=\prod_{P(\beta)=0}(z-\beta^e)=z^gQ_e(z+z^{-1}).
\]
Keep the exact value \(Q_1(t_N)\) at the original degree as the arithmetic observation.
For \(D>g\) it determines all coefficients of \(P\).
For \(e=4,8\) put \(y_{e,N}=Q_e(t_N)\), and let
\[
 x_N=\frac{y_{8,N}}{y_{4,N}},\qquad
 I_N=\prod_{\substack{\mathfrak q\nmid2\\v_{\mathfrak q}(x_N)\ {\rm odd}}}
                    \mathfrak q .
\]
Here \(v_{\mathfrak q}\) is the integer order at a prime ideal of \(K_N\), with negative odd orders included and \(v_{\mathfrak q}(0)=+\infty\).

For each \(e\in\{4,8\}\) and all sufficiently large dyadic \(N\), every odd prime ideal dividing \(y_{e,N}\) has residue degree one and lies above \(p\equiv\pm1\bmod eN\).
In this range no odd prime ideal divides both values.
The quotient \(x_N\) is a unit and a square at the unique place above two, and
\[
 \boxed{
 \begin{aligned}
 s_N(I_N)_b&=\mathbf1_{\sigma_b(x_N)<0},&
 J(s_N(I_N))&\le d,\\
 I_N&\in\mathcal I_N(d),&
 \log\mathrm N I_N&=(12+o(1))D_N\mu .
 \end{aligned}}                                                       \tag{3}
\]
The limit is taken with \(P\) fixed.
The [weight calculation](#weights) gives the individual contributions of the two powers.

<a id="comparison"></a>
## Constant signatures over a single rational prime

Let \(\lambda_N(k)\) be the infimum of \((\log\mathrm N I)/D_N\) over those \(I\in\mathcal I_N(k)\) that are supported above one rational prime and satisfy \(J(s_N(I))=0\).
Both constant vectors are allowed.
For \(p\equiv1\bmod4N\) and \(M\mid N\), let \(H_M(p)\) be the subgroup of order \(M\) of \(\mathbb F_p^\times\).
It is a clique in the Paley graph if the difference of every two distinct members is a square in \(\mathbb F_p^\times\).
Put
\[
 C_N(k)=
 \inf_{\substack{h\mid N,\ 1\le h\le k,\ N/h\ge8\\
                 p\ {\rm prime},\ p\equiv1\bmod4N\\
                 H_{N/h}(p)\ {\rm a\ clique}}}
                 \frac{h\log p}{D_N}.
\]
All infima over empty sets are \(+\infty\).

Suppose \(N>32k\).
Every ideal in the definition of \(\lambda_N(k)\) has \(p\equiv1\bmod4N\).
If it has \(w\) prime factors, there are \(h\mid N\), \(h\le w\), and a prime \(\mathfrak p\) of \(K_{N/h}\) above the same \(p\) with constant \(s_{N/h}(\mathfrak p)\).
The complete fiber \(\mathfrak p\mathcal O_N\) consists of \(h\) distinct prime factors and is admissible in the same infimum.
In particular, with \(p\) running over rational primes,
\[
 \lambda_N(k)
   =\inf_{\substack{h\mid N,\ h\le k,\ p\equiv1\bmod4N\\
             \mathfrak p\mid p\ {\rm in}\ K_{N/h},\quad
             J(s_{N/h}(\mathfrak p))=0}}
                  \frac{h\log p}{D_N}.                                  \tag{4}
\]
The comparison with cliques is
\[
                \frac12 C_N(2k)\le\lambda_N(k)\le C_N(k).                \tag{5}
\]
The comparison uses the original modulus \(4N\) even at the smaller subgroup orders.

<a id="proof"></a>
## The trace field and the signature matrix

Use [C917 v42, real field calculation](Yin_C_G0917_v42.md#field) and [C917 v49, integral basis](Yin_C_G0917_v49.md#field) with their root of unity of order \(N\), so their half-conductor is \(N/2\).
In particular \(\mathcal O_N=\mathbb Z[t_N]\), the Galois group is \(G_N\), two is totally ramified and all odd primes are unramified.
The field statements here use only the conductor.
In the full cyclotomic field \(v_2(1-\zeta_N)=1/(2D)\) for \(v_2(2)=1\).
Since \(2-t_N=(1-\zeta_N)(1-\zeta_N^{-1})\) and \(D>1\), we have \(v_2(t_N)=1/D\).

Write \(\Psi_N\) for the minimal polynomial of \(t_N\).
The identity
\[
 z^D\Psi_N(z+z^{-1})=z^{N/2}+1
\]
follows by pairing the primitive roots with their inverses.
For odd \(p\), the roots on the right in \(\overline{\mathbb F}_p\) are distinct and have order \(N\).
Thus the roots of \(\Psi_N\bmod p\) are the distinct traces of these inverse pairs.
A trace lies in \(\mathbb F_p\) exactly when Frobenius fixes its pair, or equivalently \(p\equiv\pm1\bmod N\).
In that case all traces are rational and the primes of \(K_N\) over \(p\) are precisely the ideals \((p,t_N-a)\) for these \(D\) traces \(a\), using any integral lifts.
Indeed \(\mathcal O_N/p\mathcal O_N=\mathbb F_p[X]/(\Psi_N)\), so the linear factors give these distinct degree-one primes.
This is the monogenic case of [Sut21c, Theorem 6.14, p. 9](../audits/literature/Sut21c/Yin_U001.md#sut21c-u001).
The action of \(G_N\) on the primes is simply transitive, since the traces distinguish the exponent classes modulo signs.

If \(N\ge16\), the nonidentity automorphism over \(K_{N/2}\) sends \(\zeta_N^a+\zeta_N^{-a}\) to its negative for odd \(a\).
Consequently
\[
 \mathrm N_{K_N/K_{N/2}}u_{N,a}
     =1-(\zeta_N^a+\zeta_N^{-a})^2=-u_{N/2,a}.                         \tag{6}
\]
At conductor eight the two conjugates are \(1\pm\sqrt2\), of product \(-1\).
Since \(D_{N/2}\) is even for \(N\ge16\), (6) gives field norm to \(\mathbb Q\) equal to \(-1\) at every level, so the \(u_{N,a}\) are units.

For attribution, [DDK19, Proposition 3 and the following paragraph, printed p. 291, PDF p. 8](../literature/pdf/DDK19.pdf#page=8) state Weber's maximal rank theorem for the circular units at dyadic conductor and describe Hasse's argument using the conjugates of a unit of norm \(-1\).
The unit displayed there uses exponent five.
This passage identifies the method, and the calculation below proves the assertion for the particular orbit used here.
The original proofs of Weber and Hasse were not inspected.

The class of \(3\) generates \(G_N\).
Indeed \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\) by squaring from \(3^2=9\), and no power of \(3\) is \(-1\bmod8\).
Thus its order modulo signs is \(D\).
In the cyclic group algebra
\[
 R_D=\mathbb F_2[T]/(T^D-1)=\mathbb F_2[T]/((1+T)^D)
\]
a coefficient vector of odd sum is a unit, since its polynomial is nonzero at \(1\).
List the columns of \(S_N\) by \(b=3^j\).
Its first row has odd sum by the norm and the other rows are all its cyclic translates.
The translates span \(R_D\) because they are the products of a unit with \(T^i\), \(0\le i<D\).
Hence \(S_N\) is invertible and \(S_N\mathbf1=\mathbf1\), where \(\mathbf1\) denotes the all-ones vector.
In particular \(s_N(I)\) is constant exactly when \(c_N(I)\) is constant.
We return to angular order when counting changes.

<a id="support"></a>
## From the original roots to the odd prime ideals

We use the root and trace calculation of [C933 v8](Yin_C_G0933_v8.md#powers), which needs no upper bound on \(\mu\) for the following identities.
Reciprocity and monicity give \(P(0)=1\), so \(\alpha\) is a unit.
The \(d\) powered conjugates are distinct by the degree hypothesis and are all the conjugates of \(\alpha^e\).
They form inverse pairs, so \(F_e\) is the reciprocal minimal polynomial of \(\alpha^e\) and \(m(F_e)=e\mu\) by the root product.
No root is torsion, since \(P\) is irreducible and \(\mu>0\), so the \(y_{e,N}\) are nonzero.
The change from the centered reciprocal coefficients to the trace coefficients uses the monic integral polynomials \(z^j+z^{-j}\) in \(z+z^{-1}\) for \(j\ge1\), together with the constant basis element.
It is integral triangular with diagonal one, giving \(Q_e\) monic integral of degree \(g\).
For \(D>g\) the coordinates of \(Q_1(t_N)\) in the power basis give \(Q_1\) itself and hence \(P\).
The observation has rank \(g\) on the \(g\) free coefficients by [C910 v16, (2)](Yin_C_G0910_v16.md#rank) with no prefix and one primitive orbit.
No recovery from the character bits alone is assumed.

Fix \(e\in\{4,8\}\) and let an odd prime \(\mathfrak q\) above \(p\) divide \(y_{e,N}\).
Over the algebraic closure of its residue field, \(t_N\bmod\mathfrak q=z+z^{-1}\) for some \(z\) of order \(N\).
Then \(F_e(z)=0\bmod p\).
The roots of \(F_e\bmod p\), with multiplicity, are the \(e\)-th powers of the roots of \(P\bmod p\), by reducing the root product at a prime of a splitting field over \(p\).
Thus \(z=w^e\) for a root \(w\) of \(P\bmod p\).
Writing \(n=\operatorname{ord}(w)\), we have \(n/\gcd(n,e)=N\).
Since \(e,N\) are powers of two and \(N>1\), the order of \(w\) is exactly \(eN\).

In particular \(P\) and \(\Phi_{eN}(X)=X^{eN/2}+1\) have a common root modulo \(p\).
Their nonzero resultant is divisible by \(p\) and equals \(\mathrm N_{\mathbb Q(\alpha)/\mathbb Q}\Phi_{eN}(\alpha)\).
Some prime of \(\mathbb Q(\alpha)\) over \(p\) therefore gives residue order \(eN\) for \(\alpha\).
Apply [C933 v6, (1)–(2)](Yin_C_G0933_v6.md#statement) to the original \(\alpha\) with \(q=2,\ b=1\) and power parameter \(2\).
Its square has degree \(d\).
The sum of exceptional weights over the whole dyadic tower is bounded by the fixed \(\log|\operatorname{disc} F_2|\), and each exceptional ideal costs at least \(\log 2\).
For both choices of \(e\), every sufficiently large \(N\) therefore gives
\[
                         p\equiv\pm1\pmod{eN}.                         \tag{7}
\]
This passage to the order of the original root supplies the extra factor \(e\) in the modulus.
In particular \(p\) splits completely in \(K_N\) and satisfies the congruence required for \(\mathcal I_N(k)\).

The polynomials \(F_4,F_8\) are distinct irreducibles by their different measures, so \(Q_4,Q_8\) have no common root in characteristic zero.
A common odd prime ideal of the two values would give a common trace root modulo \(p\), forcing \(p\mid\operatorname{Res}(Q_4,Q_8)\).
This is impossible eventually by (7), since \(p\ge4N-1\).
This argument excludes a common prime ideal.
It leaves open the occurrence of different primes over the same \(p\) in the two values.
Such primes do not cancel in the quotient and each gets its own weight.
At most \(g\) traces over \(p\) can be zeros of either specified \(Q_e\), so together they contribute at most \(2g=d\) prime ideals over \(p\).

<a id="weights"></a>
## Total, distinct, simple and odd weights

Write \(a_{\mathfrak q}=v_{\mathfrak q}(y_{e,N})\) for the current power and define
\[
 \begin{aligned}
 L_{e,N}
   &=\log|\mathrm N_{K_N/\mathbb Q} y_{e,N}|
     =\sum_{\mathfrak q} a_{\mathfrak q}\log\mathrm N\mathfrak q,\\
 W_{e,N}
   &=\sum_{\mathfrak q\nmid2,\ a_{\mathfrak q}>0}\log\mathrm N\mathfrak q,\\
 W^{(1)}_{e,N}
   &=\sum_{\mathfrak q\nmid2,\ a_{\mathfrak q}=1}\log\mathrm N\mathfrak q,\\
 O_{e,N}
   &=\sum_{\mathfrak q\nmid2,\ a_{\mathfrak q}\ {\rm odd}}\log\mathrm N\mathfrak q .
 \end{aligned}
\]
The norm formulas here and in the passage from \(\Phi_{eN}(\alpha)\) to a prime over \(p\) use [Sut21c, Propositions 6.6–6.7, p. 4](../literature/pdf/Sut21c.pdf#page=4) and [Theorem 6.10, p. 5](../literature/pdf/Sut21c.pdf#page=5) for rings of integers over \(\mathbb Z\).
We use the statements on principal ideals, multiplicativity and prime norms at the indicated pages.

Pairing inverse primitive roots gives
\[
 2L_{e,N}=\sum_{\operatorname{ord}(z)=N}\log|F_e(z)|
         =(1+o(1))\varphi(N)e\mu
\]
by [C933 v2, (2)](Yin_C_G0933_v2.md#statement) for \(\alpha^e\).
By (7) and the trace factorization, the odd prime ideals counted by \(W_{e,N}\) correspond exactly to pairs \((p,a)\) with \(a=z+z^{-1}\in\mathbb F_p\), \(\operatorname{ord}(z)=N\) and \(F_e(z)=0\bmod p\).
Each pair gives one ideal and has weight \(\log p\).
Thus [C933 v6, (3)–(4)](Yin_C_G0933_v6.md#labels) gives \(2W_{e,N}\sim\varphi(N)e\mu\) for \(\alpha^e\) with \(q=2,\ b=1\) and power parameter \(2\).
Indeed \(\alpha^e\) and \(\alpha^{2e}\) have degree \(d\), and for both applications we may take \(\kappa=1\) since eventually \(N\ge d^2\) and \(2d=o(\varphi(N))\).
These two asymptotics use [C933 v2](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) and [C933 v6](Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) with their dependence on the [equal-field inequality](../audits/literature/Ope26u/Yin_U001.md#equal-field) at its [recorded external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
No new verification of that external theorem is used here.

For \(a_{\mathfrak q}\ge1\) we have \(\mathbf1_{a_{\mathfrak q}=1}\ge2-a_{\mathfrak q}\).
The dyadic contribution to \(L_{e,N}\) is nonnegative, so
\[
  2W_{e,N}-L_{e,N}\le W^{(1)}_{e,N}\le O_{e,N}\le W_{e,N}\le L_{e,N}.
\]
As \(\varphi(N)=2D\), each of the four weights is asymptotic to \(De\mu\).
Thus simple primes account for asymptotically all the weight in \(K_N\) without transferring a valuation-one assertion between different fields.
By disjointness of the odd prime ideals,
\[
                 \log\mathrm N I_N=O_{4,N}+O_{8,N}=(12+o(1))D\mu .    \tag{8}
\]
In particular \(I_N\) is nontrivial eventually.

<a id="dyadic"></a>
## The square at two

By [C911 v1, (3)](Yin_C_G0911_v1.md#digits) with prime \(2\) and exponent \(4\), \(F_8\equiv F_4\bmod8\) coefficientwise.
The integral triangular change of coordinates gives \(Q_8\equiv Q_4\bmod8\).
For \(D>g\), writing \(Q_4(X)=\sum_{j=0}^g b_jX^j\), the nonzero terms at \(t_N\) have valuations \(v_2(b_j)+j/D\) with distinct fractional parts.
The least valuation is unique and the leading coefficient is one, so
\[
 0\le v_2(y_{4,N})\le g/D,\qquad
 v_2(x_N-1)\ge3-g/D>2 .
\]
Thus \(x_N\) is a unit at the dyadic place, even when both trace values are divisible by the prime there.
In the completion at two, \(f(X)=X^2-x_N\) has integral coefficients and \(v_2(f(1))>2v_2(f'(1))=2\), with \(v_2(0)=+\infty\).
By [Conrad, Theorem 9.1, p. 18](../audits/literature/Con26e/Yin_U001.md#con26e-u001), the strong form of Hensel's lemma for complete non-Archimedean fields, \(x_N\) is a square there.

<a id="symbols"></a>
## The product of local symbols

Fix \(u=u_{N,a}\) and put \(x=x_N\).
Use the quadratic symbol \((u,x)_v\) at each place of \(K_N\).
The [Mil96-U002 inspection](../audits/literature/Mil96/Yin_U002.md#mil96-u002) gives the local norm criterion and global product formula.
In Milne's *Class Field Theory*, version 4.03, see Chapter III, §4, [Theorem 4.4(a), (d), pp. 113–114, PDF pp. 122–123](../literature/pdf/Mil96--v4.03.pdf#page=122), [Remark 4.8, p. 115, PDF p. 124](../literature/pdf/Mil96--v4.03.pdf#page=124), and Chapter V, §5, [Example 5.4, p. 179, PDF p. 188](../literature/pdf/Mil96--v4.03.pdf#page=188).
These statements apply with \(n=2\) since the field contains \(-1\).
We checked those passages for the indicated interfaces, without auditing the proof of class field theory.

At two the symbol is one by the square calculation.
At a real place it is negative exactly when both entries are negative, since the nontrivial extension is \(\mathbb C/\mathbb R\) and its nonzero norms are positive.
There are no complex places.

At an odd prime \(\mathfrak q\), let \(F\) be the completion, \(\pi\) a uniformizer, \(\kappa\) the residue field and \(\chi_\kappa\) its quadratic character.
The element \(u\) is a unit.
If \(\bar u\) is a square, a nonzero residue square root lifts by the same Hensel theorem, with unit derivative, so the symbol is one.
If \(\bar u\) is a nonsquare, norms of nonzero elements from \(F(\sqrt u)\) have the form \(A^2-uB^2\) with \(A,B\in F\) not both zero.
After dividing both coefficients by \(\pi^{\min(v_{\mathfrak q}(A),v_{\mathfrak q}(B))}\), the resulting norm is a unit because \(\bar u\) is a nonsquare.
Thus every norm has even valuation.

Conversely every unit \(b\in F^\times\) is a norm in this nonsquare case.
The sets \(\{X^2:X\in\kappa\}\) and \(\{\bar b+\bar u Y^2:Y\in\kappa\}\) both have size \((|\kappa|+1)/2\), since nonzero squares have exactly two square roots.
They meet, giving a residue solution to \(A^2-uB^2=b\) with at least one coordinate nonzero modulo \(\pi\).
Fix a lift of the other coordinate and lift the nonzero one by Hensel's lemma, since its partial derivative is a unit.
The norm of \(\pi^j\) is \(\pi^{2j}\) for every \(j\in\mathbb Z\), so even valuation is sufficient also for nonintegral \(x\).
The norm criterion now gives in both cases
\[
                (u,x)_{\mathfrak q}=\chi_\kappa(\bar u)^{v_{\mathfrak q}(x)} .
\]
Exactly the odd orders enter the product, and at those primes \(\kappa=\mathbb F_{p(\mathfrak q)}\) by (7).

Writing \(s_b=\mathbf1_{\sigma_b(x)<0}\), the product over all places gives
\[
           1=(-1)^{(S_Ns)_a}(-1)^{c_N(I_N)_a}
           \quad\text{for every }a\in G_N .
\]
Invertibility gives \(s=s_N(I_N)\).
The real values \(\sigma_b(t_N)=2\cos(2\pi b/N)\) strictly decrease in angular order.
The signs of the quotient at these points are the signs of \(Q_8Q_4\), which is nonzero at the points and has degree \(2g\).
Each change requires a distinct real zero in the corresponding open interval.
This gives \(J(s)\le2g\) and finishes (3) with (7)–(8) and the bound on \(w_p\).

<a id="gap"></a>
## The order of choices for the unrestricted problem

Assume (1) and fix \(P\) as in (3).
Use \(k=d\) and pass to the infinitely many \(N\) supplied by (1), discarding the finite initial range where (3) may fail.
Division by \(D_N\) and passage to the limit give \(12\mu\ge\delta\).
The required lower bound on \(N\) for (3) may depend on \(P\).

Now take any nonzero integer polynomial \(f\) with \(m(f)>0\).
If \(m(f)<\min(\log 2,\log\theta_0)\), use the [reduction in C911 v1](Yin_C_G0911_v1.md#digits).
Indeed the logarithms of the content and the measures of the primitive irreducible factors add, with multiplicities.
A scalar of absolute value at least two costs at least \(\log 2\).
A factor with leading or nonzero constant coefficient of absolute value at least two costs at least as much by the product formula for its roots.
After removing zero roots, which contribute zero, there is therefore a monic irreducible unit factor of positive measure at most \(m(f)\), up to a change of sign.
Apply [C231 v1, norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) to its root.
This gives a unit \(\alpha\) of positive total logarithmic measure at most \(m(f)\) preserving degree at every positive power.
At this endpoint [Smyth's theorem, Smy71, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies since \(\alpha\ne0,1\) and \(M(\alpha)=\exp m(\alpha)<\theta_0\).
Its minimal polynomial is reciprocal and has even degree because inversion pairs its roots without fixed points.
Applying the bound just obtained gives \(m(f)\ge\delta/12\).
Together with the complementary range this proves (2), including nonprimitive inputs and constants.

The exact negation of (1) is
\[
 \begin{gathered}
 \forall\,\varepsilon>0\quad\exists\,k\ge1\quad\exists\,N_0\quad
 \forall\,N\ge N_0\ \text{dyadic}\quad\exists\,I\in\mathcal I_N(k),\\
                         \log\mathrm N I<\varepsilon D_N .
 \end{gathered}                                                         \tag{9}
\]
Indeed the failure for a chosen threshold and \(k\) must leave only finitely many good conductors.
If the unrestricted positive gap fails, the same reduction supplies, for each \(\varepsilon\), a fixed \(P\) with \(12\mu<\varepsilon\), and (3) gives (9) with that single \(k=d\).
The converse would require additional information about realization by small-measure integer polynomials.
The ideals quantified in (9) need have no common polynomial origin.

<a id="fibers"></a>
## Reducing constant signatures to complete fibers

For the remainder of the proof \(N>32k\) and \(I\) is as in the definition of \(\lambda_N(k)\).
The argument uses the dyadic field and character calculations independently of the asymptotics for \(P\).
Let \(p\) be the rational prime under the \(w\) prime factors of \(I\), and choose one prime \(\mathfrak q\) above it.
Index all primes over \(p\) by \(\mathfrak q_i=\sigma_{3^i}\mathfrak q\), \(i\in\mathbb Z/D\mathbb Z\).
Represent character vectors in \(R_D\) by using \(a=3^j\) for the coefficient of \(T^j\).
Put
\[
 A(T)=\sum_{i:\mathfrak q_i\mid I}T^i,\qquad
 v(T)=\sum_{j=0}^{D-1} c_N(\mathfrak q)_{3^j}T^j .
\]
Reduction of \(u_{N,3^j}\) at \(\mathfrak q_i\) corresponds to reduction of \(u_{N,3^{j-i}}\) at \(\mathfrak q\), since the induced residue isomorphism fixes \(\mathbb F_p\).
Thus \(c_N(I)\) corresponds to \(Av\), and constancy is equivalent to \((1+T)Av=0\) since multiplication by \(T\) shifts the coefficient vector by one place.

Taking the product over \(j\) in the definition of \(v\) gives \((-1)^{v(1)}=\chi_p(-1)\), by the norm of the unit.
If \(p\equiv-1\bmod4N\), then \(-1\) is a nonsquare since \(4\nmid p-1\).
Thus \(v\) is invertible, so \((1+T)A=0\).
This makes all coefficients of \(A\) equal, impossible for \(0<w\le k<D\).
Hence \(p\equiv1\bmod4N\).
In this case \(-1\) is a square, since \(X^4-1\) divides \(X^{p-1}-1\), which splits into distinct linear factors in \(\mathbb F_p\).

Let \(b\) be the order of the subgroup of \(G_N\) stabilizing the set of factors of \(I\).
Its action is free, so \(b\mid w\).
Put \(M=N/b\) and \(B=D_M=D/b\).
Restriction \(G_N\to G_M\) is surjective by lifting odd representatives and its kernel is the unique subgroup of order \(b\).
The orbits of this kernel on primes over \(p\) are the fibers over primes of \(K_M\).
Indeed the action on both prime sets is simply transitive and restriction commutes with the action.
Since \(p\) is unramified, \(I=I'\mathcal O_N\) for a squarefree product \(I'\) of \(w/b\) primes of \(K_M\).
Its stabilizer in \(G_M\) is trivial, since any lift of a stabilizer element preserves the full inverse image of the support and hence belongs to the kernel.

For each prime \(\mathfrak p\) of \(K_M\) above this \(p\),
\[
 \prod_{\mathfrak q'\mid\mathfrak p}
        \chi_p(u_{N,a}\bmod\mathfrak q')
   =\chi_p\big(\mathrm N_{K_N/K_M}(u_{N,a})\bmod\mathfrak p\big)
   =\chi_p(u_{M,a}\bmod\mathfrak p).                                  \tag{10}
\]
The first equality multiplies the conjugates at any one prime in the fiber using the common residue field \(\mathbb F_p\).
The second iterates (6) and drops a possible sign because \(\chi_p(-1)=1\).
The identity also holds for \(b=1\).
Consequently \(c_N(I)\) is the pullback of \(c_M(I')\) along the surjective restriction map, so \(c_M(I')\) is constant.
Conversely a constant character vector at any such lower level gives a constant one on the complete fiber.

If \(I'\) is one prime, take \(h=b\) in (4).
Otherwise repeat the polynomial representation over \(K_M\) with \(A'\) the indicator of the factors of \(I'\) and \(v'\) the character vector at one chosen prime \(\mathfrak p_0\) over \(p\).
Write
\[
          A'=(1+T)^\nu U\quad\text{in } R_B,\qquad U\in R_B^\times .
\]
Here \(A'\ne0\) and \(\nu<B/2\).
Indeed if \(\nu\ge B/2\), multiplication by \(1+T^{B/2}=(1+T)^{B/2}\) kills \(A'\), making the support invariant under the involution.
This contradicts the trivial stabilizer.
Constancy gives \((1+T)A'v'=0\), hence \((1+T)^{\nu+1}v'=0\).
Since \(\nu+1\le B/2\),
\[
                        (1+T^{B/2})v'=0 .                              \tag{11}
\]
The left side represents the character vector of the product of \(\mathfrak p_0\) and its involution mate.
This product is the fiber over \(\mathfrak p=\mathfrak p_0\cap\mathcal O_{M/2}\), so (10) at this step gives \(c_{M/2}(\mathfrak p)=0\).
Take \(h=2b\le w\) since \(w/b\ge2\).
In both cases the replacement fiber has cost \(h\log p\le w\log p\).
Conversely every fiber in (4) has exactly \(h\le k\) factors and constant signature by (10).
This proves (4).

<a id="cliques"></a>
## Comparing the fibers with subgroup cliques

Let \(h\mid N\) with \(h\le k\), \(M=N/h\) and \(p\equiv1\bmod4N\).
Then \(M>32\).
The \(M\)-th roots of unity form the unique subgroup \(H_M(p)\) of order \(M\), since \(X^M-1\) divides \(X^{p-1}-1\) and every member of any subgroup of order \(M\) satisfies \(X^M=1\).
All members are squares because \(2M\mid p-1\) and squaring the \(2M\)-th roots has image of size \(M\).
Choose a prime \(\mathfrak p\) of \(K_M\) over \(p\) and a primitive \(M\)-th root \(z\in\mathbb F_p\) with \(t_M\bmod\mathfrak p=z+z^{-1}\).
For nonzero \(j\bmod M\) put \(f(j)=\chi_p(1-z^j)\).
Then \(f(-j)=f(j)\), since \(-1\) and \(z\) are squares.
For odd \(a\),
\[
 u_{M,a}\bmod\mathfrak p=z^{-a}\frac{1-z^{3a}}{1-z^a},\qquad
 (-1)^{c_M(\mathfrak p)_a}=\frac{f(3a)}{f(a)} .                         \tag{12}
\]
If \(H_M(p)\) is a clique, then \(f(j)=1\) throughout its domain, so (12) gives \(c_M(\mathfrak p)=0\).
The fiber in (4) gives \(\lambda_N(k)\le C_N(k)\).

Conversely suppose \(c_M(\mathfrak p)\) is constant.
Then \(f(3a)=\epsilon f(a)\) for one fixed \(\epsilon\in\{1,-1\}\) and all odd \(a\).
In \(G_M\) the class of \(1+M/2\) is the unique involution, hence equals the class of \(3^{D_M/2}\).
Since \(D_M/2\) is even and \(a(1+M/2)\equiv a+M/2\bmod M\) for odd \(a\), we have \(f(a+M/2)=f(a)\).
The identity
\[
           f(2a)=f(a)f(a+M/2)\qquad(2a\not\equiv0\bmod M)
\]
follows from \(z^{M/2}=-1\).
It gives \(f(2a)=1\) for odd \(a\), then for every \(a\) with \(2a\not\equiv0\bmod M\) by induction on the power of two dividing \(2a\).
Indeed \(a\) and \(a+M/2\) have the same dyadic valuation when \(M/2\nmid a\).
Thus the difference of distinct elements \(z^{2i},z^{2j}\) is a square, by factoring out \(z^{2i}\).
The subgroup \(H_{M/2}(p)\) is a clique.
This choice has index \(2h\le2k\) in \(H_N(p)\) and cost \(2h\log p/D_N\) in \(C_N(2k)\).
Taking infima in (4) proves (5).

<a id="limits"></a>
## What a family of small ideals would establish

The restriction of (9) to one rational prime and zero changes is equivalent to
\[
 \forall\,\varepsilon>0\quad\exists\,k\ge1\quad\exists\,N_0\quad
 \forall\,N\ge N_0\ \text{dyadic},\qquad C_N(k)<\varepsilon .           \tag{13}
\]
In one direction start with \(\lambda_N(k)<\varepsilon/2\) and use (5) with \(2k\) as the new bound on the index.
In the other use \(\lambda_N(k)\le C_N(k)\).
The strict inequalities for the infima give actual witnesses, with \(k\) fixed before \(N\) in each direction.
The prime and the index may depend on \(N\), but an unbounded index for one fixed threshold or witnesses only at sporadic conductors would not suffice.
The cost at level \(N/h\) is exactly \(\log p/D_{N/h}=h\log p/D_N\).

This comparison proves no existence or exclusion of the clique families in (13).
Character vectors contributed by different rational primes can enter the same sum over \(\mathbb F_2\), and (11) uses constancy of a single product of translates.
It gives no such reduction for a sum over several rational primes or for general signatures with \(1\le J\le k\).
Proving the restricted lower bound alone would leave (1) open.
A family satisfying (13) would disprove (1) through (9), while the existence of integer polynomials with positive total logarithmic measures tending to zero would still require a separate argument.

## Assessment history

### Decision dyadic-signatures

| Field | Value |
| --- | --- |
| date | 2026-12-15T10:39 |
| status | proved |
| reason | The fixed polynomial supplies the prescribed ideal weight and a dyadic local square, so the real signature follows by quadratic reciprocity. The lower bound (1) would yield the stated unrestricted gap and remains unproved. The complete-fiber comparison treats only constant signatures above one rational prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angular signatures](#statement) | The signature matrix and conditional gap, [ideal transfer and weight](#transfer), [one-prime comparison](#comparison) and the stated negations. Condition (1) is a hypothesis. |
| argument | [Field and signature matrix](#proof) | Conductor convention, integral basis, ramification, trace primes, norm sign (6), generator and invertibility. |
| argument | [Odd support](#support) | Full-power identities, rank, original order, both resultant arguments, (7) and number of ideals per prime. |
| argument | [Four weights](#weights) | Norm factors, rational labels of each powered polynomial, both limits, simple and odd valuations and (8). |
| argument | [Square at two](#dyadic) | Three coefficient digits, valuation fractions, unit and strict Hensel inequality. |
| argument | [Local product](#symbols) | All places, norm test, negative orders, sign orientation and angular changes without wraparound. |
| argument | [Gap and exact negation](#gap) | Order of choices, all integer polynomials, existence descent, strict thresholds, (2) and (9). |
| argument | [Complete fibers](#fibers) | Translation action, two residue classes, stabilizer, norm signs, (10)–(11) and both directions of (4). |
| argument | [Subgroup cliques](#cliques) | Character ratio (12), involution, induction, retained prime modulus and index change in (5). |
| argument | [Scope of (13)](#limits) | Tail quantifiers, strict witnesses, threshold loss, cost and limits of the restricted equivalence. |
| dependency | [C917 v42 field](Yin_C_G0917_v42.md#field) | Full and real fields, power basis, ramification, valuation and Galois action. |
| dependency | [C917 v49 basis](Yin_C_G0917_v49.md#field) | Integral real trace basis and degree, independent of the later class-number argument. |
| dependency | [C933 v8 traces](Yin_C_G0933_v8.md#powers) | First paragraph on inverse pairs, degree, total measure, trace polynomial and distinct powers only. |
| dependency | [C933 v6 exceptions](Yin_C_G0933_v6.md#statement) | Dyadic specialization of (1)–(2) at the shifted original orders. |
| dependency | [C933 v6 labels](Yin_C_G0933_v6.md#labels) | Inverse pairs with rational trace and (3)–(4) for each fixed powered unit at the original conductor. |
| dependency | [C933 v2 estimates](Yin_C_G0933_v2.md#statement) | Degree normalization and (1)–(2) at each fixed powered unit. |
| dependency | [C911 v1 digits and reduction](Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponent four, integer factor reduction and endpoint selection. |
| dependency | [C231 v1 norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree drop, positive total measure, preservation of units and existence only. |
| dependency | [Sut21c factorization](../audits/literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic hypothesis and prime ideals of the real trace field. |
| dependency | [Sut21c principal ideals](../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, p. 4, compatibility with field norm and multiplicativity. |
| dependency | [Sut21c prime norms](../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, p. 5, residue degrees and extension. |
| dependency | [Con26e Hensel criterion](../audits/literature/Con26e/Yin_U001.md#con26e-u001) | Strong inequality and simple residue-root form in complete extensions. |
| dependency | [Mil96 Hilbert symbol](../audits/literature/Mil96/Yin_U002.md#mil96-u002) | Order of arguments, real place and global product with quadratic roots of unity. |
| dependency | [Mil96 real place](../literature/pdf/Mil96--v4.03.pdf#page=124) | Chapter III, Remark 4.8, p. 115, real quadratic symbol. |
| dependency | [Mil96 product](../literature/pdf/Mil96--v4.03.pdf#page=188) | Chapter V, Example 5.4, p. 179, Kummer hypothesis and product over all places. |
| dependency | [Smy71 threshold](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic minimal polynomial, strict inequality, excluded roots and reciprocal equality. |
| dependency | [Equal-field theorem](../audits/literature/Ope26u/Yin_U001.md#equal-field) | Triple case, relative degree one, no exceptional equation, zero charge and constant before the field. |
| dependency | [C910 v16 rank](Yin_C_G0910_v16.md#rank) | Equation (2) with one orbit and no prefix, triangularity and exact reconstruction. |
| support | [C910 v16 observations](Yin_C_G0910_v16.md#observations) | Rational rank on the free coefficient space counting all coordinates. |
| support | [Resultant convention](Yin_C_G0919_v1.md#finite-quotient) | Multiplication determinant for monic coprime polynomials and the common-root test, as a cross-check. |
| support | [DDK19 attribution](../literature/pdf/DDK19.pdf#page=8) | Proposition 3 and following paragraph, p. 291, Weber's rank theorem and Hasse's exponent-five example only. |
| support | [Ope26u acceptance](../audits/literature/Ope26u/Yin_U001.md#evidence) | Immediate interfaces, recorded external verification and its limitations. |
| review | [R1848](../audits/reviews/Yin_R_G1848_v1.md#finding) | Independent whole-proof verification of the transfer, all place contributions, the degree and order quantifiers, external scope and both subgroup comparisons. |

## Current assessment

[Selected decision](#decision-dyadic-signatures)
