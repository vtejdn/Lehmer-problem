---
author: Yin
---

# Integral radical characters at two consecutive powers of a prime

<a id="origin"></a>
## Comparing the choices over different primes of the coefficient field

On 1 January 2027 UTC I investigated the [selection of branch sets](../strategies/Yin_S_G0097.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier projection argument](Yin_C_G1032_v1.md#characters) for rational combinations of radicals at individual powered conjugates is reproduced below at its required scope.
Here I impose squarefree reduction and keep the substitution degree prime to the residue characteristic.
At every place above that prime the two layers must then pair uniquely.
Comparing these pairings gives an exact description in terms of a finite group.
It also limits how many rotations can survive even when the inverse pairs have a canonical orientation.

<a id="statement"></a>
## An exact test at a prime of squarefree reduction

Let \(P\in\mathbb Z[X]\) be a monic irreducible polynomial of degree \(d\) with constant term \(\pm1\), root set \(\Omega\), positive total logarithmic Mahler measure \(\mu=m(P)\) and full degree for every positive power of a root.
Use the [normalization of Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(\nu\), natural logarithms and
\[
 m\left(c\prod_i(X-z_i)\right)
     =\log|c|+\sum_i\log\max(1,|z_i|)
     =\int_{\mathbb T}\log\left|c\prod_i(X-z_i)\right|\,d\nu .
\]
This [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) includes multiplicity and uses [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), removing zeros at zero and including circle zeros.
Use [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so each \(x\in\Omega\) is a unit of height \(\mu/d\).

Fix a prime \(p\) for which \(\bar P\) over \(\mathbb F_p\) is squarefree.
Let \(N\ge1,\ p\nmid N,\ f\ge e\ge1\) be integers and put
\[
        L=p^e,\qquad
        Y=\{y:y^N\in\Omega\},\qquad
        S_i=\{y^{p^{f+i}}:y\in Y\}\quad(i=0,1).
\]
Each layer has \(Nd\) points, and the layers are disjoint.
Indeed raising to \(N\) first distinguishes the powered roots within a layer and heights distinguish different layers.
Within one fiber of \(y\mapsto y^N\), powering by \(p\) permutes the rotation factors.
Take a finite Galois field \(K/\mathbb Q\) containing \(Y,\boldsymbol\mu_N,\boldsymbol\mu_L\), where \(\boldsymbol\mu_j\) is the group of \(j\)-th roots of unity.
Write
\[
 \begin{split}
   G&=\operatorname{Gal}(K/\mathbb Q),\\
   \Phi&=\{\phi\in G:\phi\text{ is a lift of residue Frobenius at some prime over }p\},\\
   H&=\langle\phi\psi^{-1}:\phi,\psi\in\Phi\rangle .
 \end{split}
\]
A lift here preserves the chosen prime and acts by \(z\mapsto z^p\) in its residue field.
All lifts are allowed.
The group \(H\) is normal in \(G\), fixes \(\boldsymbol\mu_N\) pointwise and makes each member of \(\Phi\) central modulo \(H\), as proved below.
Fix one \(\phi_0\in\Phi\).

Use Taylor series with constant coefficient one for the radicals and put
\[
 \begin{split}
  \mathcal L_N&=K(X)\big((1-\gamma X)^{1/L}:\gamma\in S_0\cup S_1\big),\\
  \mathcal F_N&=\mathcal L_N\cap\operatorname{Frac}(\mathcal O_K[[X]]),\qquad
  \mathcal I_N=\mathcal L_N\cap\mathcal O_K[[X]],\\
  U_{a,b}(X)&=\prod_{y\in Y}(1-y^{p^f}X)^{a(y)/L}
                       (1-y^{p^{f+1}}X)^{b(y)/L}.
 \end{split}
\]
Here \(a,b\) take integer values in \([0,L-1]\).
The products \(U_{a,b}\) form a basis of \(\mathcal L_N\) over \(K(X)\).
Those satisfying
\[
        \boxed{\quad a\ \text{is constant on each }H\text{-orbit in }Y,
              \qquad b(y)\equiv-a(\phi_0 y)\pmod L\quad(y\in Y)\quad}    \tag{1}
\]
are precisely the integral products and form a basis of \(\mathcal F_N\).
In particular all products occurring with nonzero rational prefactor in any element of \(\mathcal I_N\) must satisfy (1).

Let \(x\in\Omega\), put \(H_x=\{\sigma\in H:\sigma x=x\}\) and write \(r\) for the order of its rotation group on \(\{y:y^N=x\}\).
Set \(m=N/r\) and \(v=|H\backslash\Omega|\).
These numbers do not depend on the chosen root.
Then
\[
          [\mathcal F_N:K(X)]=L^{mv},\qquad
          \mathcal I_N=\bigoplus_{j=0}^{r-1} X^j
                       \{g(X^r):g\in\mathcal I_m\}.                   \tag{2}
\]
Here \(\mathcal I_m\) uses the same \(K,p,f,e\), with \(m\) in place of \(N\).
The index \(m\) measures the remaining substitution after grouping by these rotations.

<a id="records"></a>
## A second bound on the remaining substitution

Now assume \(P\) is reciprocal and realizes a [strict record in the sense of C933 v35, (9)](Yin_C_G0933_v35.md#records).
Thus \(\mu\) is minimal among positive measures of integer polynomials of degree at most \(d\) and strictly less than the corresponding minimum through \(d-1\).
For \(t\ge1\) and \(\varepsilon\in\{1,-1\}\) we have
\[
       \boxed{\quad \phi_0^t x\in H x^\varepsilon
                    \quad\Longrightarrow\quad m\mid (p^t-\varepsilon) .\quad}     \tag{3}
\]

For the following assertions fix a measure bound \(M>0\), take \(\mu\le M\) and assume \(d\) sufficiently large in terms of \(M\), with \(d>2p\).
Use the [partition of the inverse pairs](Yin_C_G0345_v270.md#statement) into \(u\) blocks of size \(b_0=d/(2u)\) and the [two alternatives of C345 v274](Yin_C_G0345_v274.md#statement).
Let \(t\le u\) be the length of the cycle of the block of \(x\) under \(\phi_0\).
Then \(v\le2u\), and for at least one sign \(\varepsilon\) we have
\[
                         m\mid (p^t-\varepsilon) .
\]
If \(H x\) contains \(x^{-1}\), both signs work and \(m\mid 2\).
This always holds in the alternative of independent even inversions, where \(v\le u\).
In the oriented alternative \(m\mid b_0\) as well.

In particular for \(p=2\) and \(u=1\) the only possibilities are \(m=1,3\).
If inversions are independent then \(m=v=1\).
In this case every nonrational integral germ in \(\mathcal L_N\) has a branch point at each \(1/\gamma\) with \(\gamma\in S_0\cup S_1\).
For the usual square root take \(f=e=1\).
The squarefree and odd substitution hypotheses for this last application are essential inputs to the argument.

<a id="projection"></a>
## Projecting to a single product

We give the field and power series argument here to specify what is needed for an arbitrary rational combination.
Use the finite splitting field results of [Milne, Fields and Galois Theory, pp. 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) and [Theorem 3.17, pp. 47–48](../literature/pdf/Mil22.pdf#page=57) at statement level for the fixed fields and restriction maps.
The extension over \(K(X)\) is a splitting field of separable polynomials \(Z^L-(1-\gamma X)\).
Its Galois group acts by \(L\)-th roots of unity on the individual radicals, so is abelian.
The displayed products span a finite dimensional algebra without zero divisors over \(K(X)\).
It is a field by injectivity of multiplication by a nonzero element, so it equals \(\mathcal L_N\).
The products have distinct characters under this action.
Otherwise their quotient would be rational and its \(L\)-th power would have order divisible by \(L\) at each \(1/\gamma\).
Those orders are differences of exponents of modulus less than \(L\), giving identical products.

For each character \(\chi\) the average of \(\chi(\sigma)^{-1}\sigma\) over the group projects to that character.
Indeed the sum of a nontrivial character vanishes by translation by an element with value different from one.
This proves linear independence.
The intermediate field \(\mathcal F_N\) contains \(K(X)\) and is stable under the group since the group is abelian.
Applying the projections and dividing by nonzero rational coefficients puts every occurring product in \(\mathcal F_N\).

Any such product \(U\) in \(\mathcal F_N\) is integral as a Taylor series.
Indeed \(U^L\in\mathcal O_K[X]\), so clearing the finitely many denominators of \(U^j\) for \(0\le j<L\) gives \(0\ne D\in\mathcal O_K[[X]]\) with \(DU^j\in\mathcal O_K[[X]]\) for all integers \(j\ge0\).
The first nonzero coefficient of \(D\) times \(U(0)^j\) is integral for every \(j\), forcing \(U(0)\) integral by finite valuations.
The same \(D\) works for \((U-U(0))/X\) by the binomial theorem and the vanishing to order at least \(j\) of \(D(U-U(0))^j\).
Induction gives the assertion.
Here and below we use the [finite place conventions of BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), so an element integral at every finite place belongs to \(\mathcal O_K\).

<a id="matching"></a>
## Necessity at every place above the prime

The polynomial \(P(Z^N)\) has distinct roots modulo each prime \(\mathfrak p\mid p\), since \(p\nmid N\), \(\bar P(0)\ne0\) and \(\bar P\) is squarefree.
Thus all elements of \(Y\) have distinct reductions at that place.
The reduction of \(\boldsymbol\mu_N\) is injective as well.
By [The26b, Lemma 15.114.4, Tag 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001) over \(\mathbb Z_{(p)}\) a lift \(\phi\in\Phi\) exists there, even when \(K\) is ramified.
Each such \(\phi\) acts on \(\boldsymbol\mu_N\) by the \(p\)-th power, so \(H\) fixes this group of roots of unity.
The set \(\Phi\) is stable under conjugation by \(G\), since conjugating the residue operation transports it to that at the conjugate prime.
Thus \(H\) is normal and \(\phi\) and \(g\phi g^{-1}\) agree modulo \(H\) for every \(g\in G\).

At the selected prime, reduction matches the second layer point \(y^{p^{f+1}}\) with \((\phi y)^{p^f}\) from the first layer.
This is the unique match, since powering by \(p\) is bijective in a finite residue field.
If \(U_{a,b}\) is integral then its \(L\)-th power reduces to a polynomial in \(X^L\).
Indeed the \(p^e\)-th power of any series in characteristic \(p\) has this property as a series, and here the power is a polynomial.
Every root of that polynomial over the algebraic closure has multiplicity divisible by \(L\).
Consequently
\[
                        b(y)+a(\phi y)\equiv0\pmod L
                                    \quad(y\in Y,\ \phi\in\Phi).       \tag{4}
\]
As the entries lie in \([0,L-1]\), comparing \(\phi\) and \(\psi\) gives \(a(\phi\psi^{-1}y)=a(y)\) for every \(y\).
Conversely (1) implies (4) by the definition of \(H\).

<a id="sufficient"></a>
## Lifting the matched pairs through the ramification

Use the valuation at \(\mathfrak p\mid p\) normalized by \(\nu_{\mathfrak p}(p)=1\).
We need divisibility by \(p\) in the local ring, even if its maximal ideal is larger.
We have
\[
              P((y^p)^N)\equiv P(y^N)^p\equiv0\pmod p.
\]
Of the factors \(y^p-z\) for \(z\in Y\) only \(z=\phi y\) has positive valuation by uniqueness of the match before powering.
It follows that \(\nu_{\mathfrak p}(y^p-\phi y)\ge1\).
If two units differ by valuation at least \(j\ge1\), their \(p\)-th powers differ by valuation at least \(j+1\) by the binomial expansion.
Iteration gives
\[
            \nu_{\mathfrak p}\big(y^{p^{f+1}}-(\phi y)^{p^f}\big)
                                               \ge f+1\ge e+1.        \tag{5}
\]

Write \(A=1-(\phi y)^{p^f}X,\ B=1-y^{p^{f+1}}X\).
The matched factor of \(U_{a,b}\) is
\[
                A^{(a(\phi y)+b(y))/L}(B/A)^{b(y)/L}.
\]
The first exponent is integral by (4).
The ratio \(B/A\) has the form \(1+p^{e+1}V\) with \(V\) locally integral and of zero constant term by (5).
In its binomial expansion the \(j\)-th term after taking the power \(b(y)/L\) has coefficient valuations at least
\[
              (e+1)j-ej-\operatorname{ord}_p(j!)\ge0
\]
since \(\operatorname{ord}_p(j!)=\sum_{i\ge1}\lfloor j/p^i\rfloor\le j\).
This gives local integrality for every pair.
At every finite place away from \(p\), recursion in the equation for the \(L\)-th power divides only by the unit \(L\).
The product therefore belongs to \(\mathcal O_K[[X]]\).
Together with [the projection argument](#projection), this proves (1) and the two basis assertions.

<a id="orbits"></a>
## Counting the remaining rotations

The group \(H_x\) acts by rotations because it fixes \(\boldsymbol\mu_N\).
Its image is therefore the unique subgroup \(\boldsymbol\mu_r\) of its order in \(\boldsymbol\mu_N\).
This order is independent of \(x\) by transitivity of \(G\) on \(\Omega\) and normality of \(H\).
Over a given \(H\)-orbit of roots every lifted \(H\)-orbit in \(Y\) meets the fiber of each root of that orbit in exactly \(r\) points.
Indeed two points in one fiber are in the same \(H\)-orbit exactly when related by \(H_x\).
Thus there are \(mv\) orbits in \(Y\).
Each first layer assignment on them gives exactly one second layer assignment by (1).
The latter is constant on the same orbits by normality of \(H\).
This proves the degree assertion of (2).

In either layer the exponent list is invariant under rotation by \(\boldsymbol\mu_r\), since raising to a power of \(p\) permutes that group.
For a point \(\gamma\) of that layer the product over one such group of positions uses
\[
                \prod_{\xi\in\boldsymbol\mu_r}(1-\xi\gamma X)
                                             =1-\gamma^r X^r.
\]
The points \(\gamma^r\) are exactly those of the corresponding layer for \(m\), by taking all the \(r\)-th roots in each fiber.
The same factorization holds with common fractional exponents by the normalization at zero.
It follows that each basis product of \(\mathcal F_N\) lies in the field of series \(g(X^r)\) with \(g\in\mathcal L_m\).

Each rational prefactor in \(K(X)\) can be uniquely written \(\sum_{j=0}^{r-1} X^j R_j(X^r)\) with \(R_j\in K(X)\).
To see this multiply numerator and denominator by the product of the other rotations of the denominator, making the new denominator invariant under \(X\mapsto\xi X\) for \(\xi\in\boldsymbol\mu_r\).
Separate the numerator by the exponent modulo \(r\).
Uniqueness follows from disjoint exponent classes in Laurent series.
Thus any element of \(\mathcal I_N\) is a sum \(\sum_j X^j g_j(X^r)\) with \(g_j\in\mathcal L_m\).
The series of each \(g_j\) is integral and has no negative powers by the same separation.
Conversely all radicals at level \(m\) after substitution \(X^r\) are products of radicals at level \(N\) by the displayed factorization.
This proves the second assertion of (2).

<a id="descent"></a>
## A power forced into the field of one root

Fix \(y^N=x\) and set \(z=y^r\), so \(z^m=x\).
The stabilizer \(H_x\) fixes \(z\).
Suppose \(\phi_0^t x\in H x^\varepsilon\) as in (3).
Choose \(\tau\in H\phi_0^t\) with \(\tau x=x^\varepsilon\).
For \(g\in G\) fixing \(x\) put
\[
            gz=\zeta_g z,\qquad \tau z=\omega z^\varepsilon,
                               \qquad \zeta_g,\omega\in\boldsymbol\mu_m .
\]
The commutator \(\tau g\tau^{-1}g^{-1}\) lies in \(H\) since \(\phi_0\) is central modulo \(H\).
Both \(\tau g\) and \(g\tau\) take \(x\) to \(x^\varepsilon\), so this commutator fixes \(x^\varepsilon\), hence also \(x\).
It fixes \(g\tau z\) because this is \(z^\varepsilon\) times an element of \(\boldsymbol\mu_m\).
Consequently \(\tau g z=g\tau z\), giving
\[
             \zeta_g^{p^t}\omega=g(\omega)\zeta_g^\varepsilon,
               \qquad
             z^{p^t-\varepsilon}/\omega\in\mathbb Q(x).                \tag{6}
\]
Here \(\tau\) acts by the \(p^t\)-th power on \(\boldsymbol\mu_N\), and we used the fixed field of the full stabilizer of \(x\).

More generally, if \(z^j/\omega'\in\mathbb Q(x)\) for any root of unity \(\omega'\) and \(j>0\), then \(m\mid j\).
Indeed an integer combination of \(j,m\) equal to \(a_0=\gcd(j,m)\) gives a unit in \(\mathbb Q(x)\) equal to \(z^{a_0}\) times torsion.
Its height is \(a_0\mu/(md)>0\).
Its minimal polynomial has degree at most \(d\) and positive measure at most \(a_0\mu/m\).
The minimum property forces \(a_0=m\).
This proves (3) from (6).

<a id="blocks"></a>
## Return to an inverse pair

For the given reciprocal polynomial, full degree of all powers excludes torsion quotients between different roots.
Thus the [class product of C345 v264](Yin_C_G0345_v264.md#labels) of each root is the root itself, and the multiplicative labels are the inverse pairs.
The [permutation result of C345 v270, (1)](Yin_C_G0345_v270.md#statement) applies at degree \(d\) and measure bound \(M\).
In particular \(u\ll_M(\log(3d))^{212}\), we may take \(b_0\ge9\), and the permutation group on labels contains the product of the alternating groups on the individual blocks as its unique minimal nontrivial normal subgroup.
The restriction from \(G\) to the original splitting field is onto by the finite Galois theorem.

We show that the image of \(H\) on labels contains this product.
If its image were trivial, \(\phi_0\) would act centrally in the label group.
A central element must preserve each block, by commuting with every three-cycle on that block and hence preserving its support.
It then fixes each label by preserving all the three-element supports containing that label, whose intersection is the singleton.
Thus \(\phi_0 x=x^{\pm1}\) for every \(x\in\Omega\).
Reduction at the prime corresponding to \(\phi_0\) would give \(d\) distinct nonzero roots of the union of \(Z^{p-1}=1\) and \(Z^{p+1}=1\).
This is impossible for \(d>2p\).
The image of \(H\) is therefore nontrivial and normal, proving the assertion since any nontrivial normal subgroup of a finite group contains a minimal one.

The \(H\)-orbit of \(x\) now meets every inverse pair over its block.
In particular \(v\le2u\), and the block return at time \(t\) gives \(\phi_0^t x\in H x^\varepsilon\) for some sign.
If \(x^{-1}\in H x\), both signs work.
Then \(m\mid\gcd(p^t-1,p^t+1)\), which divides two.

In the independent inversion alternative choose a lift in \(H\) of a three-cycle on one block with the other labels fixed.
The [even flips of C345 v274](Yin_C_G0345_v274.md#statement) include a flip of one of these three labels together with a fourth in this block.
Lift this flip to \(G\) and commute it with the chosen element of \(H\).
The result belongs to \(H\) and acts on the roots by flipping the first label and its image under the cycle.
Indeed conjugation of a pure flip permutes its labels, regardless of the signs in the lift.
Thus each root can be inverted inside its \(H\)-orbit, giving \(v\le u\).

In the oriented alternative let \(B\) be the canonical half containing \(x\).
The elements of \(H\) fixing the underlying block as a set induce a group on the block containing its alternating group.
The action on the two halves has abelian image.
The subgroup fixing the halves individually therefore induces a group still containing the alternating group.
Indeed lift any three-cycle and square the lift to remove the possible interchange, obtaining the inverse cycle on the labels.
It follows that \(B\subset H x\).
The product of the members of \(B\) is torsion by [the relative norm calculation of C345 v274](Yin_C_G0345_v274.md#fields) and the strict record condition.

For \(x'\in B\) put \(z_{x'}=h z\) for \(h\in H\) with \(h x=x'\).
This is well defined since \(H_x\) fixes \(z\).
Every \(g\in G\) fixing \(x\) preserves the canonical half \(B\) and has
\[
          g z_{x'}=(g h g^{-1})(\zeta_g z)=\zeta_g z_{g x'}
\]
by normality and the action of \(H\) on roots of unity of order dividing \(N\).
Hence \(z^{b_0}/\prod_{x'\in B}z_{x'}\in\mathbb Q(x)\).
The denominator is torsion since its \(m\)-th power is the product over \(B\).
The argument following (6) gives \(m\mid b_0\).

<a id="branch"></a>
## One block at two

For \(p=2\), \(N\) odd and \(u=1\), the return has \(t=1\), so (3) gives \(m=1\) or \(m=3\).
For independent inversions the two signs give \(m=1\), and \(v=1\).
Thus \(H\) is transitive on \(Y\) and (1) requires a constant exponent in each layer, the second exponent being the negative of the first modulo \(L\).
Write
\[
           V=\left(\frac{\prod_{\gamma\in S_0}(1-\gamma X)}
                           {\prod_{\gamma\in S_1}(1-\gamma X)}\right)^{1/L}
\]
with constant term one.
The basis in (1) differs from \(1,V,\ldots,V^{L-1}\) only by nonzero rational prefactors.
At each \(1/\gamma\) for \(\gamma\in S_0\cup S_1\) the function inside the root has order \(1\) or \(-1\).
A small positive circuit there takes \(V\) to \(e^{\pm 2\pi i/L}V\), by the local power series of a holomorphic unit after removing the simple zero or pole.
Each nonconstant basis power has a multiplier different from one.
By linear independence the only combinations fixed under this continuation are in \(K(X)\).
Thus an integral germ outside \(K(X)\) cannot omit the indicated branch point, even when rational operations and cancellation between products are allowed.

This is a test of the branch sets of integral germs for the stated powers, under squarefree reduction and coprimality with \(p\).
It neither guarantees such reduction for a hypothetical shrinking sequence at two nor gives a general bound on the number of blocks.
It leaves the unrestricted measure question open.

## Assessment history

### Decision matching-and-central-frobenius

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:04 |
| status | proved |
| reason | I accept (1) through (6) and the one block conclusion after R3363 and R3366. The squarefree polynomial in the substituted variable gives divisibility by the rational prime at every relevant local ring. Taking successive powers gives the exact sufficiency test for each matched product. The common rotation subgroup fixes a powered lift, and centrality of Frobenius in the quotient forces the indicated power into the field of a single root. The minimum argument and the two actions on inverse pairs apply only at the stated record and degree scopes. Squarefree reduction at two is not supplied on arbitrary shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v2](#statement) | Exact description of integral characters at successive prime powers, and a restriction from the block return of residue Frobenius on the remaining substitution. |
| argument | [Strict records](#records) | Return time and the single block assertion. |
| argument | [Character projection](#projection) | Integrality in the intersection field. |
| argument | [Residue pairing](#matching) | Necessity for every Frobenius lift. |
| argument | [Lifting the pairing](#sufficient) | Sufficiency in ramified rings. |
| argument | [Counting rotations](#orbits) | Field degree and separation of exponent classes. |
| argument | [One root field](#descent) | Commutator and degree minimum. |
| argument | [Block action](#blocks) | Independent inversions and oriented halves. |
| argument | [One block at two](#branch) | No missing individual branch point in the independent case. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating actions on the blocks. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Two Galois alternatives. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitive action. |
| dependency | [Mil22](../literature/pdf/Mil22.pdf#page=57) | Theorem 3.17 on restrictions at statement level. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting residue Frobenius. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Definition of the labels. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#fields) | Product of a canonical half. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#characters) | Character projection argument reproduced here. |
| review | [R3363](../audits/reviews/Yin_R_G3363_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3366](../audits/reviews/Yin_R_G3366_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-matching-and-central-frobenius)
