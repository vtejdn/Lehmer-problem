---
author: Yin
---

# Which powered conjugates can occur together in an integral radical?

<a id="origin"></a>
## Selecting individual branches

On 1 January 2027 UTC I proposed this test as a strategy delegate for Sheng Yin and developed the following proof draft as a project deduction for [S97](../strategies/Yin_S_G0097.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [integral square root in C855 v2](Yin_C_G0855_v2.md#argument) uses every conjugate at the second and fourth powers.
Choosing fewer factors could lower the capacity of the set of radial slits.
I allow rational operations on individual radicals, a common monomial substitution of arbitrary degree and a varying coefficient field.
The key is to apply the capacity estimate to a quotient in which all factors fixed by a suitable Galois automorphism cancel.

<a id="statement"></a>
## The restriction on the exponents and the substitution degree

Use natural logarithms and the Haar probability measure \(\nu\) on the unit circle \(\mathbb T\) as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial count roots with multiplicity and use
\[
 m\left(c_0\prod_j(X-z_j)\right)
 =\int_{\mathbb T}\log\left|c_0\prod_j(X-z_j)\right|\,d\nu
 =\log|c_0|+\sum_j\log^+|z_j|,
 \qquad \log^+s=\log\max(1,s).
\]
After removing the monomial at zero, the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Use the [absolute logarithmic height of Smy08, arXiv v2, Sections 1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so \(h(z)=m(p_z)/[\mathbb Q(z):\mathbb Q]\) for the primitive integer minimal polynomial \(p_z\) with positive leading coefficient.

Write \(\mathfrak m_j\) for the least positive total logarithmic measure in degree at most \(j\) over the integers.
Fix \(M>0\).
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with root set \(\Omega\), satisfying the [strict record condition of C933 v35, (9)](Yin_C_G0933_v35.md#records)
\[
       0<\mu=m(P)=\mathfrak m_d<\mathfrak m_{d-1},\qquad \mu\le M .
\]
Take \(d\) sufficiently large in terms of \(M\).
The \(d/2\) inverse pairs form \(u\) blocks of size \(b=d/(2u)\ge9\), with \(u\ll_M(\log(3d))^{212}\).
Use the [two alternatives of C345 v274](Yin_C_G0345_v274.md#statement).
Put \(c=2\) when the Galois group of the splitting field of \(P\) contains all even sign changes supported on each individual block.
Put \(c=b\) in the oriented case, when this group permutes the \(2u\) canonical halves, two inverse sets of roots over each block with one root from each pair in each set.
The [verification below](#blocks) also explains why hypothetical shrinking strict records eventually meet these hypotheses.

Take a finite nonempty set \(A\) of positive integers and integers \(N\ge1\) and \(\ell\ge2\).
Write \(\boldsymbol\mu_q\) for the group of \(q\)-th roots of unity and set
\[
 \Lambda_n(x,a)=\{\beta:\beta^n=x^a\},\qquad
 \Lambda_n=\bigcup_{x\in\Omega,\ a\in A}\Lambda_n(x,a)
 \qquad(n\mid N,\ n>0).
\]
Take any finite Galois extension \(K/\mathbb Q\) containing \(\Omega,\Lambda_N,\boldsymbol\mu_N,\boldsymbol\mu_\ell\).
For \(n\mid N\) the field \(K\) contains \(\Lambda_n\) by raising the elements of \(\Lambda_N\) to \(N/n\).
Inside \(K((X))\) use the radicals with constant coefficient one and put
\[
 \begin{aligned}
 L_n&=K(X)\big((1-\beta X)^{1/\ell}:\beta\in\Lambda_n\big),\\
 \mathcal I_n&=L_n\cap\mathcal O_K[[X]],\\
 U_{\mathbf r}(X)&=\prod_{\beta\in\Lambda_N}(1-\beta X)^{r_\beta/\ell},
             \qquad 0\le r_\beta<\ell,\quad r_\beta\in\mathbb Z .
 \end{aligned}
\]
The \(U_{\mathbf r}\) form a basis of \(L_N\) over \(K(X)\).
Whenever \(f=\sum_{\mathbf r}R_{\mathbf r}U_{\mathbf r}\in\mathcal I_N\) with \(R_{\mathbf r}\in K(X)\), every \(U_{\mathbf r}\) having \(R_{\mathbf r}\ne0\) belongs to \(\mathcal I_N\).

Assume
\[
                     50 |A|\mu^2\sum_{a\in A}a^2<d.                 \tag{1}
\]
For every such occurring vector \(\mathbf r\), every \(a\in A\) and every \(x\in\Omega\) one has
\[
 \boxed{\quad r_{\xi\beta}=r_\beta
 \quad\bigl(\beta\in\Lambda_N(x,a),\ \xi\in\boldsymbol\mu_{D_a}\bigr),
 \qquad D_a=\frac{N}{\gcd(N,ca)} .\quad}                             \tag{2}
\]
Index the entries on \(\Lambda_N(x,a)\) by \(\xi\in\boldsymbol\mu_N\) via \(\xi\beta\) for any chosen point \(\beta\) of the fiber.
For fixed \(a\) these lists agree up to a cyclic shift over all roots of the same block in the first case and over all roots of the same canonical half in the second.
In particular a nonzero entry forces at least \(2bD_a\) nonzero entries in that layer in the first case and at least \(bD_a\) in the second.

Put \(D=N/\gcd(N,c\operatorname{lcm}(A))\).
Then
\[
 \boxed{\displaystyle
 \mathcal I_N=
 \bigoplus_{j=0}^{D-1} X^j
          \{f_j(X^D): f_j(X)\in\mathcal I_{N/D}\}.}                  \tag{3}
\]
For \(A=\{2,4\}\) the degree \(N/D\) divides \(8\) in the first case and \(4b\) in the second.
For fixed \(A\), (1) holds eventually at bounded measure, uniformly in \(N,\ell,K\).

For the separate test at two, take any sequence of the strict records with \(\mu\to0\).
Write
\[
 P_j(X)=\prod_{x\in\Omega}(1-x^jX),\qquad
 H_x(X)=\sqrt{(1-x^2X)(1-x^4X)},\qquad T(X)=\sum_{x\in\Omega}H_x(X),
\]
again using constant coefficient one.
For each sufficiently late record, \(T\in\mathbb Q[[X]]\) and
\[
 \boxed{\displaystyle
 \prod_{x\in\Omega}H_x(X)=\sqrt{P_2(X)P_4(X)}\in\mathbb Z[[X]],
 \qquad
 \limsup_{j\to\infty}\frac{-v_2([X^j]T)}{j}=2.}                       \tag{4}
\]
Here \(v_2(2)=1\) and \(v_2(0)=+\infty\).
The limit superior is taken for each fixed polynomial.

<a id="blocks"></a>
## The Galois action on the original roots

By [C933 v35, degree descent](Yin_C_G0933_v35.md#records), failure of the unrestricted gap would supply strict records with \(d\to\infty\), \(\mu\to0\), eventually monic irreducible reciprocal unit polynomials.
For the given \(P\), reciprocity gives constant coefficient one and all roots are nontorsion units of height \(\mu/d\).
There are no fixed points of inversion.
For \(x\in\Omega\) each positive power \(x^j\) has degree \(d\).
Indeed if \(F=\mathbb Q(x^j)\) were a proper subfield of \(\mathbb Q(x)\), the extensions of any one embedding of \(F\) would give the same modulus of \(x\).
The unit \(y=\mathrm N_{\mathbb Q(x)/F}x\) would therefore satisfy
\[
 0<m(p_y)=\mu/[F:\mathbb Q(y)]\le\mu,\qquad
                   [\mathbb Q(y):\mathbb Q]<d,
\]
contradicting strict decrease.
Thus distinct roots have nontorsion quotient.
Different layers \(a\) give disjoint fibers since \(h(x^a)=a\mu/d\), and the degree of \(x^a\) separates the different roots within a layer.
Each \(\Lambda_n(x,a)\) consists of \(n\) distinct units since a point and its inverse both satisfy the monic integer polynomial \(\prod_{y\in\Omega}(X^n-y^a)\).

In [C345 v264, multiplicative labels](Yin_C_G0345_v264.md#labels) the class product of \(x\) is \(x\) itself.
The labels there are exactly the inverse pairs, since \(xy\) torsion with \(x,y\in\Omega\) forces \(y=x^{-1}\).
We may therefore apply [C345 v270, (1)](Yin_C_G0345_v270.md#statement) at the original degree \(d\) with two roots per label and the fixed bound \(M\).
It gives the stated block count and the independent alternating actions on the blocks of labels.
In particular \(b\to\infty\) with \(d\), so we impose \(b\ge9\) as well as both degree thresholds in C345 v270 and v274.
All the hypotheses for [C345 v274](Yin_C_G0345_v274.md#statement) now hold.
In its second case the product of the roots of a canonical half is a unit of degree at most \(2u<d\) and measure at most \(\mu\) by [the relative norm calculation](Yin_C_G0345_v274.md#fields).
Consequently it is torsion by the least-degree assertion there, since no algebraic number of smaller degree can have positive measure at most \(\mu\).

<a id="characters"></a>
## Recovering each radical from an integral sum

Let \(F\) be a number field containing \(\boldsymbol\mu_\ell\).
Use either \(R=\mathcal O_F\) or, for a single finite place with valuation \(v\), the local ring \(R=\{z\in F:v(z)\ge0\}\).
For a finite set \(S\) of distinct nonzero elements of \(R\) put
\[
 \mathcal L=F(X)\big((1-\gamma X)^{1/\ell}:\gamma\in S\big)
       \subset F((X)),\qquad
 \mathcal D=\operatorname{Frac}(R[[X]])\subset F((X)).
\]
Here \(F(X)\subseteq\mathcal D\), since \(F=\operatorname{Frac}(R)\).
The series for each radical is uniquely determined over \(F\) by the equation and constant coefficient one, by successive division by \(\ell\).

Use [Milne, Fields and Galois Theory, Kea Books, Theorem 3.10 and Remark 3.14, pp. 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) and [Theorem 3.17, pp. 47–48](../literature/pdf/Mil22.pdf#page=57) for finite splitting fields, conjugates, intermediate fields and restriction to a Galois subextension.
The polynomials \(Y^\ell-(1-\gamma X)\) are separable over \(F(X)\), and \(\mathcal L\) is their splitting field because all the required roots of unity are in \(F\).
Its Galois group \(G\) embeds in \(\boldsymbol\mu_\ell^S\) by the scalar actions on the chosen radicals.
In particular \(G\) is abelian.

The products \(U_{\mathbf r}\) defined using \(S\) in place of \(\Lambda_N\) span \(\mathcal L\).
Indeed their span is a finite-dimensional algebra without zero divisors over \(F(X)\), hence a field by injectivity of multiplication by each nonzero element.
For \(\sigma\in G\) write \(\sigma U_{\mathbf r}=\chi_{\mathbf r}(\sigma)U_{\mathbf r}\).
If two characters agree, the quotient of their products is fixed and hence rational over \(F\).
Its \(\ell\)-th power has order \(r_\gamma-s_\gamma\) at \(X=1/\gamma\) for the two exponent vectors \(\mathbf r,\mathbf s\).
This order is divisible by \(\ell\), so the vectors agree.
For every \(\mathbf r\) the operator
\[
          |G|^{-1}\sum_{\sigma\in G}\chi_{\mathbf r}(\sigma)^{-1}\sigma
\]
fixes \(U_{\mathbf r}\) and kills every other product.
Indeed a sum of the values of a nontrivial character vanishes by translating the sum by an element on which its value differs from one.
This proves independence.

The intermediate field \(\mathcal L\cap\mathcal D\) is \(G\)-stable since its corresponding subgroup is normal.
Applying the operator to \(f\in\mathcal L\cap\mathcal D\) and dividing by a nonzero rational prefactor thus places each occurring \(U=U_{\mathbf r}\) in \(\mathcal D\).
We claim \(U\in R[[X]]\).
Since \(U^\ell\in R[X]\), clearing the denominators of \(1,U,\ldots,U^{\ell-1}\) gives a single \(0\ne B\in R[[X]]\) with \(BU^j\in R[[X]]\) for every \(j\ge0\).
For any series \(V\in F[[X]]\) with this last property, let \(b_0\) be the first nonzero coefficient of \(B\).
Then \(b_0V(0)^j\in R\) for all \(j\), forcing \(V(0)\in R\) by the valuation inequality at every finite place under consideration.
For \(R=\mathcal O_F\) we use the [prime ideal exponents of BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), so that nonnegative exponents of the principal fractional ideal give integrality.
The same \(B\) works for \((V-V(0))/X\) by the binomial expansion and the vanishing of the first \(j\) coefficients of \(B(V-V(0))^j\).
Induction from \(V=U\) proves the claim.
Taking \(S=\Lambda_N\) gives the projection assertion, and we will use the local version with scaled points in [the test at two](#trace).

<a id="capacity"></a>
## The cost of the selected points over all embeddings

For \(\beta\in\Lambda_N(x,a)\) write \(a_\beta=a\).
Let \(U=U_{\mathbf r}\in\mathcal I_N\) have nonempty support \(S=\{\beta:r_\beta\ne0\}\).
Put
\[
  k=|S|,\qquad Q=\sum_{\beta\in S}(a_\beta/N)^2,\qquad
  E=\sum_{x\in\Omega}\log^2|x|.
\]
We prove
\[
                         kQE\ge4d.                                   \tag{5}
\]
The product \(U\) is nonrational by the order of its \(\ell\)-th power at any \(1/\beta\) with \(\beta\in S\).
For \(U=\sum_{j\ge0}u_j X^j\) use the shifted determinants
\[
                   \Delta_s=\det(u_{i+j+1})_{0\le i,j<s}.
\]
As in [C858 v1, the Hankel criterion](Yin_C_G0858_v1.md#all-place-hankel-budget), apply [Bell, Nguyen and Zannier, BNZ22, arXiv 2205.02145v3, Section 2.2, pp. 4–6, Corollary 2.3](../literature/pdf/BNZ22.pdf#page=5) to the nonzero series \((U-1)/X\) over \(K\).
Their determinant \(\Delta_{0,s-1}\) for this series is exactly \(\Delta_s\).
Eventual vanishing would make the series rational, so infinitely many \(\Delta_s\) are nonzero.
They are algebraic integers.

Fix \(t>0\) and an embedding \(\sigma:K\longrightarrow\mathbb C\).
Adjoin to the closed disk of radius \(e^{-t}\) the outgoing radial segments to all \(\sigma\beta\) outside that disk for \(\beta\in S\), obtaining \(H_\sigma\).
In the coordinate \(z=1/X\) the exterior contains infinity and is simply connected, since inversion gives a disk with inward slits and each point can be contracted radially to zero.
Each \(1-\sigma(\beta)/z\) is holomorphic and nonzero there and has value one at infinity.
It has the specified holomorphic \(\ell\)-th root there, so \(U^\sigma(1/z)\) continues throughout the exterior.

We use [C855 v2, (SC1)–(SC2) and the contour calculation (SC6)–(SC7)](Yin_C_G0855_v2.md#argument) on these particular domains.
The [capacity convention in Dimitrov, Dim19, arXiv 1912.12545v1, Section 3, pp. 12–13](../literature/pdf/Dim19.pdf#page=12) identifies transfinite diameter with logarithmic capacity and gives the leading coefficient of the normalized exterior map in the simply connected case.
For a common disk of radius \(r\), (SC1) gives capacity \(r\cosh^2(v/2)\) for one slit to radius \(re^v\), and (SC2) bounds the logarithmic increase for the union by the sum of the individual increases.
With \(w_+=\max(w,0)\), this gives
\[
 \log\operatorname{cap} H_\sigma
 \le -t+2\sum_{\beta\in S}
       \log\cosh\left(\frac{(t+\log|\sigma\beta|)_+}{2}\right)
 \le -t+\frac14\sum_{\beta\in S}(t+\log|\sigma\beta|)^2 .              \tag{6}
\]
The last step uses \(\log\cosh v\le v^2/2\), obtained by integrating \(\tanh v\le v\) for \(v\ge0\), and keeps an upper bound even for endpoints inside the disk.

For clarity, the determinant estimate applies to a single analytic germ at each embedding.
For a positively oriented analytic Jordan curve \(\Gamma\) lying outside \(H_\sigma\) and enclosing it, the moments are
\[
        \sigma u_{j+1}=\frac1{2\pi i}\int_\Gamma U^\sigma(1/z)z^j\,dz .
\]
Expanding the two Vandermonde determinants as in (SC6) gives
\[
 |\sigma\Delta_s|\le
  \frac{1}{s!}
  \left(\frac{\operatorname{length}(\Gamma)\sup_\Gamma |U^\sigma(1/z)|}{2\pi}\right)^s
  \max_{z_i\in\Gamma}\prod_{i<j}|z_i-z_j|^2
\]
with \(s\) points in the maximum.
The transfinite diameter limit bounds the limit superior of \(s^{-2}\log|\sigma\Delta_s|\) by \(\log\operatorname{cap}\Gamma\).
For the images of circles of radius \(R>1\) under the normalized map from the exterior unit disk onto the exterior of \(H_\sigma\), this capacity is \(R\operatorname{cap}H_\sigma\) by scaling the leading coefficient.
Let \(R\downarrow1\) after taking the limit superior.

Use the same nonzero indices at all embeddings.
Averaging with both members of each complex pair gives
\[
 0\le\limsup_{\substack{s\to\infty\\\Delta_s\ne0}}
    \frac{\log|\mathrm N_{K/\mathbb Q}\Delta_s|}{[K:\mathbb Q]s^2}
 \le\mathbb E_\sigma\log\operatorname{cap}H_\sigma .
\]
Indeed each indicated norm is a nonzero integer, and the number of embeddings is fixed in this limit.
For \(\beta^N=x^{a_\beta}\), we have \(\log|\sigma\beta|=(a_\beta/N)\log|\sigma x|\).
Each conjugate of \(x\) occurs equally often.
The mean logarithm is zero by the unit property and the mean square for \(\beta\) is \((a_\beta/N)^2E/d\).
Substitution in (6) gives
\[
              0\le -t+\frac{kt^2}{4}+\frac{QE}{4d}.
\]
Taking \(t=2/k\) proves (5).

<a id="support"></a>
## Automorphisms supported over at most five inverse pairs

Write \(\mathcal G=\operatorname{Gal}(K/\mathbb Q)\).
For a pair \(\{x,x^{-1}\}\) consider both roots and all the sets \(\Lambda_N(x,a),\Lambda_N(x^{-1},a)\) for \(a\in A\).
Let \(\mathcal S\) consist of those \(g\in\mathcal G\) which fix \(\boldsymbol\mu_N\) pointwise and fix all these points individually outside at most five inverse pairs.
Set \(J=\langle\mathcal S\rangle\).
Conjugation in \(\mathcal G\) permutes these families of points and preserves the condition on roots of unity, so \(J\) is normal.

Take an occurring \(U_{\mathbf r}\) and \(g\in\mathcal S\).
Act on its coefficients by \(g\), fixing \(X\).
The normalization at zero sends each radical to the chosen radical at \(g\beta\).
Both \(gU_{\mathbf r}\) and \(1/U_{\mathbf r}\) have integral series since \(U_{\mathbf r}\) is integral with constant coefficient one.
Reduce the exponents in \((gU_{\mathbf r})/U_{\mathbf r}\) modulo \(\ell\) in the numerators of the fractional powers.
This removes integral powers of \(1-\beta X\), which are units in \(\mathcal O_K[[X]]\).
The remaining integral product has exponent numerators congruent to \(r_{g^{-1}\beta}-r_\beta\) modulo \(\ell\).
If the support is nonempty, its size and weight in (5) satisfy
\[
          k\le10N|A|,\qquad
          Q\le \frac{10}{N}\sum_{a\in A}a^2 .
\]
There are at most ten original roots in the exceptional pairs and \(N\) points per root in each layer.
The union of exceptional pairs is preserved setwise because all other roots are fixed pointwise.
By reciprocity \(E=2\sum_{x\in\Omega}(\log^+|x|)^2\le2\mu^2\).
Thus (1) gives \(kQE<4d\), contradicting (5).
It follows that \(\mathbf r\) is invariant under every generator and hence under \(J\).

<a id="lifts"></a>
## Which roots are in one orbit of the subgroup?

Let \(K_0=\mathbb Q(\Omega)\) and \(G_0=\operatorname{Gal}(K_0/\mathbb Q)\), acting on the actual roots.
Every generator in \(\mathcal S\) preserves each block of inverse pairs.
Indeed each block has \(b>5\) pairs, so one pair in it is fixed pointwise and the image block intersects the original block.
In the oriented case each of the two canonical halves then contains a fixed root of that pair.
Since the halves form a partition permuted by \(G_0\), each half is preserved setwise.
These setwise stabilizers are subgroups, so their intersection contains \(J\), even for products acting on more than five pairs.

We next determine the full orbits of \(J\) on the roots.
Choose one root in each pair, following a canonical half on each block in the oriented case.
Call a lift of a permutation of the pairs pure if it carries each chosen root to the chosen root at the image pair.
On any one block \(G_0\) contains the pure three-cycles fixing all other roots.
In the oriented case this is [C345 v274, the supported lifts](Yin_C_G0345_v274.md#cycles).
In the case of independent even inversions, start with any lift in \(G_0\) of a three-cycle of labels supported on that block, available by [C345 v270, (1)](Yin_C_G0345_v270.md#statement).
Its cube acts by sign changes only, so its sixth power is trivial and its fourth power still induces the three-cycle and has order three.
On each pair outside the three selected labels the original lift acts by an inversion or the identity, so its fourth power fixes all those roots.
The three signs of the fourth power along the cycle have positive product since the fourth power has order three.
Composing with the corresponding even flips of the target pairs therefore gives the pure cycle.

With rightmost permutations acting first, write \([p,q]=pqp^{-1}q^{-1}\).
For distinct labels \(i,j,k,l,s\) in the same block,
\[
                 [(i\,j\,k),(k\,l\,s)]=(i\,l\,k).                    \tag{7}
\]
Here the cycles are pure.
This realizes every such three-cycle in \(G_0'\), the commutator subgroup of \(G_0\).
In the first case let \(e_{ij}\) flip just pairs \(i,j\).
For \(s\) outside the cycle,
\[
                     [(i\,j\,k),e_{is}]=e_{ij}.                    \tag{8}
\]
Thus all the inputs to (7) and, when available, (8) lie in \(G_0'\).

Restriction \(\mathcal G\to G_0\) is onto since \(K_0/\mathbb Q\) is Galois, and hence maps \(\mathcal G'\) onto \(G_0'\) by lifting commutators.
The action on \(\boldsymbol\mu_N\) has abelian image, so lifts in \(\mathcal G'\) fix \(\boldsymbol\mu_N\) pointwise.
Lift the two inputs of (7) or (8) in this way.
Outside the union of their supports on the original pairs they fix \(x\) and act on each fiber \(\Lambda_N(x,a)\) by rotations.
Indeed the image of one point determines the images of all its multiples by \(\boldsymbol\mu_N\).
The two rotations commute there.
Their commutator fixes every such point individually and is supported over at most five pairs in (7) and four in (8).
It therefore belongs to \(\mathcal S\).
Its restriction is the indicated pure cycle or double flip.
This extra commutator accounts for possible rotations on fibers above fixed roots of the individual lifts.

Consequently \(Jx\) consists of all \(2b\) roots over the block of \(x\) in the first case and precisely its \(b\)-element canonical half in the second.
Indeed the cycles move the chosen roots transitively and do the same for their inverses, and a double flip in the first case interchanges the choices at any given pair.
Since \(J\) fixes \(\boldsymbol\mu_N\), transport between two fibers above roots in the same orbit identifies their lists of exponents up to rotation.

<a id="descent"></a>
## The rotations forced by the degree minimum

Fix \(x\in\Omega\), \(a\in A\) and \(\beta^N=x^a\).
The stabilizer \(J_x\) acts on \(\Lambda_N(x,a)\) through the homomorphism
\[
             J_x\longrightarrow\boldsymbol\mu_N,\qquad
                          g\longmapsto g\beta/\beta .
\]
Write \(\boldsymbol\mu_r\) for its image, where \(r\mid N\).
We prove
\[
                              N\mid car .                            \tag{9}
\]
For \(y\in O=Jx\) set \(z_y=(g\beta)^r\) using any \(g\in J\) with \(gx=y\).
Two such choices differ on the right by an element of \(J_x\), so \(z_y\) is well defined.
In particular \(z_x=\beta^r\) and \(z_y^N=y^{ar}\).

Every \(\sigma\in\mathcal G\) fixing \(x\) preserves \(O\) by normality of \(J\).
Write \(\sigma\beta=\xi_\sigma\beta\) with \(\xi_\sigma\in\boldsymbol\mu_N\).
Since \(\sigma g\sigma^{-1}\in J\) fixes \(\xi_\sigma\), we have
\[
    \sigma z_y
    =\big((\sigma g\sigma^{-1})(\xi_\sigma\beta)\big)^r
    =\xi_\sigma^r z_{\sigma y}.                                      \tag{10}
\]
The scalar is the same at every \(y\in O\).

In the first case \(x^{-1}\in O\) and both \(x,x^{-1}\) are fixed by \(\sigma\).
Thus \(w=z_x/z_{x^{-1}}\) is fixed by \(\operatorname{Gal}(K/\mathbb Q(x))\) and \(w^N=x^{2ar}\).
In the oriented case take \(w=z_x^b/\prod_{y\in O}z_y\).
Since \(|O|=b\), (10) again makes \(w\) fixed by this group, and
\[
                  w^N=x^{bar}\left(\prod_{y\in O}y\right)^{-ar}.
\]
The product over \(O\) is torsion by [the block argument](#blocks).
In both cases the fixed field gives \(w\in\mathbb Q(x)\) with \(w^N=\xi x^{car}\) for a root of unity \(\xi\).
All factors used to form \(w\) are units.

Use the same degree minimum as in [C147 v315, (2)](Yin_C_G0147_v315.md#extraction), allowing this torsion factor and the exponent \(car\).
Put \(q=\gcd(N,car)\) and choose integers \(i,j\) such that \(i car+jN=q\).
Then \(v=w^i x^j\) belongs to \(\mathbb Q(x)\) and \(v^N=\xi^i x^q\).
At every embedding the root of unity has modulus one, so
\[
           h(v)=\frac{q\mu}{Nd}>0,\qquad
           \mu\le m(p_v)=[\mathbb Q(v):\mathbb Q]h(v)\le q\mu/N .
\]
The first inequality for \(m(p_v)\) uses minimality also among competitors of degree \(d\).
Thus \(q=N\), proving (9).

It follows that \(D_a\mid r\).
Invariance under \(J_x\) therefore gives (2).
The orbit \(J\beta\) projects onto \(O\) and contains at least \(D_a\) points above each element of \(O\) by transport of the rotations above \(x\).
This gives the asserted lower bounds on support.

<a id="substitution"></a>
## Separating the residue classes of powers of the variable

We have \(D=\gcd_{a\in A}D_a\), as is seen by taking the exponent of each prime.
For each occurring vector the exponents are constant on the sets \(\beta\boldsymbol\mu_D\).
The map \(\beta\mapsto\beta^D\) sends \(\Lambda_N\) onto \(\Lambda_{N/D}\) with exactly these fibers.
Since
\[
                  \prod_{\xi\in\boldsymbol\mu_D}(1-\xi\beta X)
                         =1-\beta^D X^D ,
\]
the normalization at zero writes each occurring product as \(V(X^D)\) for a product \(V\) in \(L_{N/D}\).
In particular its coefficients in the new variable are integral.

Each rational prefactor in \(K(X)\) can be written uniquely as \(\sum_{j=0}^{D-1} X^j R_j(X^D)\) with \(R_j\in K(X)\).
Indeed the span of \(1,X,\ldots,X^{D-1}\) over \(K(X^D)\) is a finite-dimensional algebra without zero divisors and contains \(X\), hence is \(K(X)\).
Independence follows by clearing denominators and separating powers modulo \(D\).
Applying this to all terms gives \(f=\sum_{j=0}^{D-1}X^j f_j(X^D)\) with \(f_j\in L_{N/D}\).
In their Laurent expansions the coefficient of \(X^i\) in \(f_j\) is the coefficient of \(X^{Di+j}\) in \(f\) for every integer \(i\).
It vanishes for negative \(i\) and belongs to \(\mathcal O_K\) otherwise.
This proves membership in \(\mathcal I_{N/D}\) and directness.
Conversely every generator at level \(N/D\) after substitution is a product of the radicals above it by the same polynomial identity, and integral Taylor coefficients remain integral.
This proves (3).

<a id="trace"></a>
## The product and the sum at two

The coefficients of \(P_j\) are algebraic integers fixed by Galois conjugation, hence rational integers.
The [congruence in C860 v2](Yin_C_G0860_v2.md#statement) gives \(P_4-P_2\in4\mathbb Z[X]\).
Indeed \(P_{2j}(X^2)=P_j(X)P_j(-X)\) first gives \(P_2\equiv P_1\bmod 2\).
Writing \(P_2=P_1+2B\), we have \(B(X)P_1(-X)+B(-X)P_1(X)\equiv0\bmod 2\), so \(P_2(X)P_2(-X)\equiv P_1(X)P_1(-X)\bmod4\).
This proves the congruence.
Writing \(P_4=P_2+4C\) gives
\[
            \prod_x H_x=P_2(1+4C/P_2)^{1/2}\in\mathbb Z[[X]],
\]
since \(C/P_2\in X\mathbb Z[[X]]\) and for \(j\ge1\)
\[
       4^j\binom{1/2}{j}
       =2(-1)^{j-1}\left(\binom{2j-2}{j-1}-\binom{2j-2}{j}\right).
\]
This is the full product used in [C855 v2, (SC9)](Yin_C_G0855_v2.md#argument).
Its support has \(k=2d\) and \(Q=20d\) for \(N=1\), so (5) gives \(dE\ge1/10\), the scale of (SC15) there.

The sum \(T\) has rational coefficients because its summands are permuted by Galois conjugation.
By [C901 v262, (1)](Yin_C_G0901_v262.md#statement), on a shrinking sequence the largest multiplicity of a root of \(P\) modulo two is \(o(d)\).
Indeed for maximum multiplicity \(m_2\ge4\) the ratio \((m_2/d)^3\) is at most \(32(\mu+(\log d)/d)/\log 2\).
Fix a record far enough along that at least two distinct residues occur.
At any place over two in a number field containing the roots, the factorization of \(P\) reduces to the full list of residue roots.
Some \(x\) then has residue different from one.

Normalize the valuation \(v\) by \(v(2)=1\) as in [BGH21, the valuation convention](../audits/literature/BGH21/Yin_U001.md#normalization).
For each \(x\) use the formal expansion
\[
 H_x(X)=\sum_{j\ge0}\binom{1/2}{j}
              (x^2-x^4)^j X^j (1-x^2X)^{1-j}.
\]
The last power has integral coefficients, and \(v(\binom{1/2}{j})=-j-v_2(j!)\) by the odd numerator factors.
For the coefficient of degree \(n\ge1\) the valuation is at least \(-n-v_2(n!)\).
If \(x\) has residue different from one, \(x^2-x^4\) is a unit at this place since the residue is nonzero and the characteristic is two.
Then the term \(j=n\) attains this bound and all earlier terms have strictly greater valuation.
Thus equality holds for that summand in every degree \(n\ge1\).
Since \(v_2(n!)=\sum_{i\ge1}\lfloor n/2^i\rfloor=n+O(\log(2n))\) by counting the factors of two, the bound for all summands gives the upper bound \(2\) in (4).

Suppose the limit superior for \(T\) is less than two.
Choose a rational \(0<\rho<2\) strictly above it, write \(\rho=p/q\) with \(p,q>0\) integers, and take \(\lambda^q=2^p\).
Use \(F=K_0(\lambda)\) and a place over two in \(F\), with valuation ring \(R\).
Then \(v(\lambda)=\rho\).
All sufficiently late coefficients of \(T(\lambda X)\) have nonnegative valuation, so multiplication by a fixed power of two clears the finitely many remaining denominators.
In particular
\[
 T(\lambda X)\in\operatorname{Frac}(R[[X]])\ \cap\
 F(X)\big((1-\gamma X)^{1/2}:
       \gamma\in\{\lambda x^2,\lambda x^4:x\in\Omega\}\big).
\]
Here \(\ell=2\), so \(F\) contains the required roots of unity, and the scaled points are distinct, nonzero and in \(R\).
The \(H_x(\lambda X)\) are distinct products in the basis for this field, each occurring with coefficient one.
The [local projection argument](#characters) puts each of them in \(R[[X]]\).
For a root with residue different from one the valuation in degree \(n\ge1\) is exactly
\[
                       n\rho-n-v_2(n!) ,
\]
which is negative for all sufficiently large \(n\).
This contradiction proves (4).

<a id="limits"></a>
## Source scope and remaining obstruction

I used the stated finite Galois theory results of Milne at statement scope and the cited normalization and root formula at their recorded scopes.
For the analytic comparison I checked the relevant passages in [Dim19, v1, pp. 12–15](../literature/pdf/Dim19.pdf#page=12) and [BNZ22, v3, pp. 4–6](../literature/pdf/BNZ22.pdf#page=4) against the slit and determinant arguments used here.
The capacity identities and the eventual vanishing criterion enter at statement and applicability scope.
I did not audit the original proofs of the classical capacity identities or perform a full proof audit of these sources.
The number field estimate (5) uses the common disk comparison and the contour argument with a norm of the same shifted determinant at every embedding.
It requires no finite approximation hypothesis from C858 v1.

Under (1), the restriction (2) is necessary for the individual products and supplies no sufficiency test for their integrality.
The oriented case retains a dependence on \(b\) in (3).
With a single exterior root one has \(E=2\mu^2\), so the estimate \(dE\ge1/10\) for the full product in (4) permits decay with \(d\).
The obstruction concerns the indicated abelian radical fields and leaves open the uniform lower bound for positive total logarithmic measure.

## Assessment history

### Decision supported-radicals-and-rotation-descent

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:55 |
| status | proved |
| reason | I accept (2) through (5) after R3357 and R3360 at the stated source scope. Projection in the abelian extension preserves the intersection with the fraction field, and a common formal denominator for all powers forces every coefficient integral. The same nonzero determinant is compared at all embeddings. A quotient supported on at most five inverse pairs has too few slits under (1), uniformly in the substitution degree. The supported lifts preserve each oriented half separately. This permits descent using its torsion product in that alternative, leaving a factor equal to the block size. The trace computation concerns the exact sum of separate radicals and retains the strict record assumption. The restrictions on rotations alone do not ensure integrality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v1](#statement) | Galois constraints on the supports of integral radicals, descent of the substitution degree and a dyadic denominator test for a sum over all individual roots. |
| argument | [Original roots](#blocks) | Block actions and the degree minimum. |
| argument | [Character projection](#characters) | Integrality of each occurring product. |
| argument | [Capacity over a number field](#capacity) | Comparison of the same determinant at all embeddings. |
| argument | [Localized action](#support) | Invariance over all but five pairs. |
| argument | [Orbits on the roots](#lifts) | Supported permutations in both alternatives. |
| argument | [Rotation group](#descent) | Use of products in the field of a root. |
| argument | [Exponent classes](#substitution) | Exact grouping of rational prefactors. |
| argument | [Trace and product](#trace) | Denominator growth at two. |
| argument | [Scope](#limits) | Remaining dependence on the block size. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitive action. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Two Galois alternatives. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Definition of the labels. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating actions on the blocks. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#fields) | Product of a canonical half. |
| dependency | [C858 v1](Yin_C_G0858_v1.md#all-place-hankel-budget) | Eventual vanishing criterion. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Supported cycles. |
| dependency | [C147 v315](Yin_C_G0147_v315.md#extraction) | Grouping rotations. |
| dependency | [C860 v2](Yin_C_G0860_v2.md#statement) | Divisibility for the two powered polynomials. |
| dependency | [C901 v262](Yin_C_G0901_v262.md#statement) | Dispersion of the reduction at two. |
| dependency | [Mil22](../literature/pdf/Mil22.pdf#page=57) | Theorem 3.17 on restrictions at statement level. |
| dependency | [Dim19](../literature/pdf/Dim19.pdf#page=12) | Capacity conventions and slit calculation, pp. 12–15 at the indicated scope. |
| dependency | [BNZ22](../literature/pdf/BNZ22.pdf#page=5) | Corollary 2.3 at statement and applicability scope. |
| review | [R3357](../audits/reviews/Yin_R_G3357_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3360](../audits/reviews/Yin_R_G3360_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-supported-radicals-and-rotation-descent)
