---
author: Yin
---

# Common divisibility on simultaneous radical covers of full powers

On 2026-12-12 UTC the research delegate for Yin developed this proposed argument for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) at the coordinating agent's request to test amplification by simultaneous covers.
The starting points were the [integral radicals](Yin_C_G0858_v4.md#construction), the [scalar divisibility problem](Yin_C_G0858_v5.md#scalar) and the [joint Taylor and capacity comparison](Yin_C_G0858_v6.md#comparison).
Here the estimate uses the complete character basis of an abelian cover.
It bounds the arithmetic gain common to all maximal minors independently of the number of sheets after normalization.
The proof and its application are the delegate's deductions, submitted without an assessment or an inherited review.

<a id="cover"></a>
## The cover and the branch orbits

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(d\) with constant term one and positive total logarithmic Mahler measure \(\mu\).
Suppose every positive power of a root preserves degree \(d\).
For \(e\ge1\) put
\[
 P_e(x)=\prod_{P(\alpha)=0}(1-\alpha^e x).
\]
Each \(P_e\) is monic with constant term one and has the full simple orbit of \(\alpha^e\) as its roots, by reciprocity and the degree hypothesis.
Its coefficients are rational algebraic integers by invariance of the full product, and \(m(P_e)=e\mu\) by summing the positive logarithms over this orbit.
Indeed \(d\) is even since a reciprocal polynomial of odd degree has the root \(-1\), and the roots occur in inverse pairs.
Two intersecting orbits would agree and have equal measures \(e\mu\), so distinct indices give disjoint orbits.
This is the argument of [C858 v4](Yin_C_G0858_v4.md#construction) for arbitrary positive exponents.

Fix finitely many radicals
\[
 r_j=\prod_e P_e^{q_{je}},\qquad q_{je}\in\mathbb Q,
 \qquad r_j(0)=1,
\]
with finitely supported exponent rows, using formal powers at zero.
Choose a common positive integer denominator \(b\).
For an algebraically closed field \(k\) of characteristic zero let
\[
 L=k(x)(r_j:j),\qquad G=\operatorname{Gal}(L/k(x)),\qquad K=|G|\ge2.
\]
Here \(L\) is the field of the chosen germs inside \(k((x))\).
The group \(G\) is geometric, acting trivially on the constants.
It counts the sheets of the cover, independently of automorphisms of a coefficient field or of a list of formal choices of roots for dependent equations.
Use the action on points dual to the action on functions, so \((gf)(y)=f(g^{-1}y)\) wherever defined.

The extension is Galois since it splits the separable equations \(T^b-r_j^b=0\) and contains the roots of unity.
Its group embeds in a product of groups of \(b\)-th roots of unity by the multipliers on the generators.
The monomials \(\prod_j r_j^{a_j}\), \(0\le a_j<b\), span \(L\) over \(k(x)\), since their span is a finite dimensional domain closed under multiplication and containing the generators.
Two monomials indexed by \(a,a'\) have the same character precisely when their ratio is rational in \(x\), equivalently when \(\sum_j(a_j-a'_j)q_{je}\in\mathbb Z\) for every \(e\).
For the last equivalence, take the \(b\)-th power and compare orders at each simple orbit, and use the normalization at zero in the converse.
Distinct characters give independent eigenvectors by character orthogonality.
Thus exactly \(K\) distinct classes occur and they exhaust the characters of \(G\).
In particular these classes and the geometric degree are unchanged over \(\overline{\mathbb Q}\), \(\mathbb C\) and \(\mathbf C_p\).
For orthogonality one can sum a nontrivial character over the group and translate the sum by an element on which its value differs from one.

Choose one such monomial
\[
 f_\chi=\prod_e P_e^{q_{\chi e}}
\]
per character, with \(f_1=1\).
Nonnegative generator powers ensure integral Taylor coefficients whenever all the initial germs are integral.
The arithmetic estimate below also works without this Taylor integrality.
For \(\chi\ne1\) define
\[
 S_\chi=\prod_{q_{\chi e}\notin\mathbb Z} P_e,\qquad
 n_\chi=\deg S_\chi,\qquad
 D_\chi=|\operatorname{disc} S_\chi|,\qquad
 u=\mu\max_{\chi,e:\ q_{\chi e}\notin\mathbb Z} e .
\]
For a monic polynomial with simple roots \(a_i\) the discriminant here is \(\prod_{i<j}(a_i-a_j)^2\).
In particular \(D_\chi\) is a positive integer.
At a root \(a\) of \(P_e\) the local expression for \(f_\chi\) is \((x-a)^{q_{\chi e}}\) times a unit in \(k[[x-a]]\), since units have \(b\)-th roots there.
Thus the finite branch points of the character radical are precisely these nonintegral orbits, with \(n_\chi\ge d\).
Integer factors may have zeros or poles elsewhere.
A possible branch at infinity is unnecessary in the finite-place estimate.

<a id="interpolation"></a>
## Interpolation and the bound

Choose integers
\[
 h_e=\max(0,\max_\chi\lceil-q_{\chi e}\rceil),\qquad
 B=\prod_e P_e^{h_e},\qquad
 C=\max_\chi\left\lceil b^{-1}\deg (Bf_\chi)^b\right\rceil .
\]
All \((Bf_\chi)^b\) are monic integer polynomials with constant term one.
Let \(X\) be the smooth proper connected curve of \(L\), obtained by normalizing the projective line in \(L\), and \(\pi:X\to\mathbf P^1\) the degree-\(K\) map given by \(x\).
The pole divisor of \(Bf_\chi\) is bounded by \(C\pi^*(\infty)\).
Indeed the order of the polynomial at a point above infinity is minus its degree times the local ramification index, and the order of its root is obtained by dividing by \(b\).
Both \(B\) and \(C\) depend only on the chosen functions.

For \(m\ge1\) take any monic polynomial \(R_m\) of degree \(l_m\ge K(m+C)\) with algebraic-integer coefficients.
Its zeros must avoid the finite branch locus of the cover and the poles of the \(f_\chi\).
At each distinct zero choose one point of the cover above it and use the jets there for **all** the columns, through order one less than the multiplicity.
The choices at different zeros need not come from one analytic continuation.
Unramifiedness gives the local parameter \(x-c\) at a point over \(c\).
The jets are algebraic, for example by factoring off integral orders and taking the local series roots of the remaining units.
Use the Chinese remainder theorem over a number field \(E\) containing the data to represent each column by the unique polynomial of degree below \(l_m\) with those jets.
Let \(T_m\) be their coefficient matrix in ascending degree for
\[
                  x^j f_\chi,\qquad 0\le j<m,\quad \chi\in\widehat G .
\]
This choice of rows matters.
A matrix of separate derivatives or of untranslated jets can carry additional factors from a change of basis.
No integrality of these interpolants is assumed.
The centres, multiplicities, field \(E\), number of rows and sheets chosen at the centres may vary with \(m\).

At a finite place \(v\mid p\) of \(E\) normalize \(v(p)=1\) and put \(w_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]\).
Write \(g_v(T_m)\) for the least valuation of a maximal minor, allowing \(v(0)=+\infty\), and \(a_+=\max(a,0)\).
The proposed result is full column rank and
\[
 \begin{split}
 \limsup_{m\to\infty}
 \frac{\sum_p\sum_{v\mid p}w_v\,g_v(T_m)_+\log p}{(Km)^2}
 &\le \frac4K\sum_{\chi\ne1}\frac{\log D_\chi}{n_\chi^2}\\
 &\le \frac{4(\log d+2u)}d .
 \end{split}                                                     \tag{1}
\]
In fact \(g_v(T_m)\le0\) if \(p\nmid K\prod_{\chi\ne1}D_\chi\).
For \(R_m=x^{l_m}\) choose the initial germs at zero.
When the generators are integral, the numerator on the left of (1) is then the logarithm of the positive gcd of the integer maximal minors.
The cover and character representatives are fixed in the limit.
The last bound has no dependence on \(K\).

<a id="geometry"></a>
## A bound on the oscillation over the Gauss point

Work over \(\mathbf C_p\) with the extension of \(v_p\), normalized by \(v_p(p)=1\), also denoted by \(v\).
Let \(\xi\) be the unit Gauss point of the base, so the value of a polynomial there is the minimum coefficient valuation.
Use the valuation scale for path lengths, dividing natural logarithmic lengths and negative logarithms of absolute values by \(\log p\).
For a nonzero rational function \(Y\) on the covering curve \(X\) with pole divisor of degree at most \(H\), write
\[
 \Delta=\max_{y\mid\xi}v_y(Y)-\min_{y\mid\xi}v_y(Y),\qquad
 A_p=\sum_{\chi\ne1}\frac{v_p(D_\chi)}{n_\chi^2}.
\]
We will prove
\[
                         \Delta\le \frac{8H}{K}A_p .              \tag{2}
\]

### Geometric inputs and the graph

The following source uses are at the indicated statements and their applicability, without independent audits of the source proofs.
For the finite morphism \(X\to\mathbf P^1\) of smooth proper connected curves over the algebraically closed complete nonarchimedean field \(\mathbf C_p\), mark the images of every zero and pole of \(Y\) and its translates, the branch points, infinity and an ordinary value, with all their inverse images marked upstairs.
Choose compatible skeleta including \(\xi\) and the finitely many type-2 disc points specified below on the base.
This uses Amini, Baker, Brugallé and Rabinoff, [*Lifting harmonic morphisms I*, arXiv:1303.4812v3, Proposition 3.12(3)–(5), pp. 14–15](https://arxiv.org/pdf/1303.4812#page=15), [Corollary 4.18, p. 24](https://arxiv.org/pdf/1303.4812#page=24) and [Theorem 4.23, Corollary 4.26 and §4.27, pp. 25–26](https://arxiv.org/pdf/1303.4812#page=25).
Enlarge the base skeleton as in Corollary 4.18 and subdivide as in the proof of Corollary 4.26.
The source skeleton is its full inverse image and is invariant under the deck group, which acts by isometries.
Edges map with positive integral slope, and the sum of the slopes over any open base edge is \(K\).
Indeed the harmonic degree is constant by [Definition 2.6, p. 8](https://arxiv.org/pdf/1303.4812#page=8), and it is \(K\) on the rays above the ordinary marked value by Theorem 4.23(3).
This direction from a given morphism to graphs allows residue characteristic dividing \(K\).

The fibre over each nonclassical point of the base skeleton is a single \(G\)-orbit.
For clarity, the valuation there on the base function field extends by embedding \(L\) in an algebraic closure of the completed base field.
Conversely any extension gives such an embedding by taking the compositum with the base completion in the completed valued extension.
The resulting compositum is finite over the base completion.
All the embeddings differ by the Galois action, and the absolute value on every finite extension of the completion is unique by [Brian Conrad, *Some basics concerning absolute values*, Math 248A handout, Lemma 6.1 and Theorem 6.4, pp. 10–11](https://virtualmath1.stanford.edu/~conrad/248APage/handouts/ostrowski.pdf#page=10).
In particular if a function in \(L\) is fixed by the stabilizer of one of these lifts, its image lies in the completed base field.
Indeed all automorphisms of the algebraic closure over that completion restrict on the embedded Galois extension to stabilizer elements, and the completion has characteristic zero.

<a id="energy"></a>
### Energy on the covering graph

Clip \(U(y)=v_y(Y)\) to the interval between its minimum and maximum on the fibre over \(\xi\), obtaining \(V\).
For a continuous function \(W\) absolutely continuous on compact edge segments write \(\mathcal E(W)=\int |W'|^2\,ds\), counting each edge once.
By Baker, Payne and Rabinoff, [*On the structure of nonarchimedean analytic curves*, arXiv:1404.0279v1, Theorem 5.15, p. 21](https://arxiv.org/pdf/1404.0279#page=21), \(U\) is harmonic at finite vertices, affine on edges and has outgoing terminal slopes equal to the orders at the marked points.
Here one applies the theorem to the complement of the marks, where \(Y\) is a unit.
The simultaneous change of length and function scale preserves the slopes.

Write \(a=\min_{y\mid\xi}U(y)\).
Truncate the rays beyond all changes of the clipped function.
Integration by parts edge by edge gives
\[
 \mathcal E(V)=\int U'V'\,ds
       =\sum_{z\ {\rm marked}}\operatorname{ord}_z(Y)
                          (V(z_{\rm end})-a)\le H\Delta .           \tag{3}
\]
Here \(z_{\rm end}\) is the truncation point on the ray to \(z\).
The interior contributions cancel by harmonicity, the negative orders contribute nonpositively and the positive orders sum to the pole degree.

Identify the finite roots of unity used for character labels with complex roots of unity and set
\[
 V_\chi(y)=K^{-1}\sum_{g\in G}\overline{\chi(g)}V(gy).
\]
These projections sum to \(V\) and satisfy \(V_\chi(hy)=\chi(h)V_\chi(y)\).
Orthogonality on the derivatives along an edge gives \(\sum_\chi |V_\chi'|^2=K^{-1}\sum_g |(V\circ g)'|^2\) almost everywhere.
Length invariance then gives \(\sum_\chi\mathcal E(V_\chi)=\mathcal E(V)\).
The absolute value \(|V_\chi|\) descends to a function \(w_\chi\) on the base by transitivity.
Since taking absolute values does not increase the derivative norm,
\[
                     K\mathcal E(w_\chi)\le\mathcal E(V_\chi).      \tag{4}
\]
Indeed an upstairs edge of slope \(e\) contributes \(e\) times the base integral for the pullback of \(w_\chi\), by the change of length variable.
One may take derivatives almost everywhere on these edges.

<a id="paths"></a>
### Where a nontrivial character must vanish

Fix \(\chi\ne1\) of order \(b_\chi\) and write \(a_i\) for the \(n_\chi\) roots of \(S_\chi\), all units.
Let \(\rho_{ij}=v(a_i-a_j)\) for \(i\ne j\) and \(t_i=\max_{j\ne i}\rho_{ij}\).
Use the base paths from \(\xi\) to the closed discs about \(a_i\) of depth \(t_i+\epsilon\), with one positive rational \(\epsilon\) for all characters.
Their endpoints are type-2 points.
Their lengths are \(t_i+\epsilon\), with common initial length \(\rho_{ij}\) for the paths indexed by \(i,j\).
These lengths follow from the nested-disc metric of [Baker, Payne and Rabinoff, Remark 5.4 and Proposition 5.5, p. 19](https://arxiv.org/pdf/1404.0279#page=19).
The base skeleton is a tree and contains those paths.

At any such endpoint \(w_\chi=0\).
Indeed if \(\chi\) were trivial on the stabilizer of a lift, \(f_\chi\) would lie in the completed base field there.
Divide off the rational factors to leave a function whose \(b_\chi\)-th power is a product of \((x-a_j)^{c_j}\) up to a nonzero constant, with \(0<c_j<b_\chi\).
This follows since \(f_\chi^{b_\chi}\) is invariant and the fractional orders determine \(S_\chi\).
In the coordinate \(Z=(x-a_i)/\beta\), \(v(\beta)=t_i+\epsilon\), all factors other than the \(i\)-th reduce to constants after normalization.
The base completion has residue field \(\overline{\mathbb F}_p(Z)\), by reduction of Gauss-unit rational functions and density before completion.
Normalize by constants in \(\mathbf C_p\), which contains their \(b_\chi\)-th roots.
An element in that completion would give a rational function whose \(b_\chi\)-th power is a nonzero constant times \(Z^{c_i}\) in the residue field.
Its order at zero rules this out even when \(p\mid b_\chi\).
Thus the stabilizer contains an element on which \(\chi\) is nontrivial, forcing the character projection to vanish at the lift.

Orient the base paths \(I_i\) away from \(\xi\) and put \(\psi=n_\chi^{-1}\sum_i\mathbf 1_{I_i}\).
Averaging the differences from the initial point to the endpoints gives \(w_\chi(\xi)=-\int\psi w_\chi'\,ds\).
Expanding \(\int\psi^2\,ds\) gives the average of all pairwise common lengths, including the full individual lengths on the diagonal.
Cauchy–Schwarz and (4) consequently give
\[
 |V_\chi(y)|^2
 \le \frac{\mathcal E(V_\chi)}{K n_\chi^2}
       \left(\sum_i(t_i+\epsilon)+\sum_{i\ne j}\rho_{ij}\right),
                  \qquad y\mid\xi .
\]
We have \(\sum_i t_i\le\sum_{i\ne j}\rho_{ij}=v_p(D_\chi)\).
The trivial projection is constant on the fibre.
Taking the difference at a maximum and a minimum of \(V\) and using Cauchy–Schwarz over the remaining characters yields
\[
 \Delta^2\le
 \frac4K\left(2A_p+\epsilon\sum_{\chi\ne1}n_\chi^{-1}\right)
                 \mathcal E(V).
\]
Use (3) before letting \(\epsilon\downarrow0\), so the argument needs no fixed skeleton as the endpoints move.
This proves (2), including the case \(\Delta=0\).

<a id="local"></a>
## From the Gauss fibre to interpolation

Fix \(1\le j\le m\) and a primitive vector over the valuation ring of \(E_v\) supported on the \(Kj\) columns with powers below \(j\).
Its polynomials \(Q_\chi\) have degrees below \(j\), with at least one unit coefficient among them.
After embedding in \(\mathbf C_p\) put
\[
 Y=B\sum_\chi Q_\chi f_\chi,\qquad
 W_j=j-1+C,\qquad H_j=K W_j .
\]
This is nonzero by independence, and its pole divisor is bounded by \(W_j\pi^*(\infty)\).
Each \(Bf_\chi\) has valuation zero everywhere above \(\xi\), since its \(b\)-th power has integral coefficients and constant term one.
Choose a primitive \(Q_\chi\).
The identity
\[
               KQ_\chi Bf_\chi=\sum_{g\in G}\chi(g)^{-1}gY
\]
uses the algebraic roots of unity in the valued field.
It gives \(\min_{y\mid\xi}v_y(Y)\le v_p(K)\).
Together with (2) this gives
\[
             M:=\max_{y\mid\xi}v_y(Y)\le v_p(K)+8W_j A_p .         \tag{5}
\]

Suppose the output coefficient vector has minimum valuation at least \(s\).
Multiply its polynomial by \(B\) and reduce modulo \(R_m\), calling the result \(E_0\).
Monic division by an integral polynomial preserves coefficient divisibility, so \(v_G(E_0)\ge s\), where \(v_G\) denotes the Gauss valuation on the base.
Form the polynomial
\[
                    \prod_{g\in G}(T-gY)=\sum_{i=0}^K c_i(x)T^i .
\]
The \(c_i\) are invariant, have no finite poles and have degrees at most \((K-i)W_j\) by the pole bound.
In particular \(c_0\ne0\) and \(\deg c_0\le H_j<l_m\).
At any lift of \(\xi\) each summand in \(c_i\) omits \(i\) factors from the full product.
Therefore
\[
              v_G(c_i)\ge v_G(c_0)-iM,\qquad
              \sum_{i=0}^K c_i E_0^i\equiv0\pmod{R_m}.             \tag{6}
\]
The congruence follows by evaluating the identity on the chosen sheet to the prescribed order at each centre.
It is here that each centre needs one compatible sheet for the entire combination.

If \(s>M\), every term with \(i>0\) has valuation strictly greater than \(v_G(c_0)\) even after reduction modulo \(R_m\).
The constant term is unchanged by reduction.
This contradicts (6).
Thus \(s\le M\), without an integrality hypothesis on any separate jet.
A kernel vector over \(E_v\) would yield unbounded \(s\) after primitive scaling, so the matrix has full column rank.

<a id="sum"></a>
### Summing the invariant factors

Order the \(Km\) Smith valuations of \(T_m\) nondecreasingly as \(\lambda_i\).
A common scalar first clears denominators over the discrete valuation ring and its valuation is then subtracted from every exponent.
Use the invariant-factor convention of [Hun74, §IV.6, pp. 218–226](../audits/literature/Hun74/Yin_U005.md#hun74-u005) and the [dimension argument of C858 v5](Yin_C_G0858_v5.md#smith).
The last \(Km-Kj+1\) Smith input directions meet the specified \(Kj\)-column subspace nontrivially.
A primitive vector there has output valuation at least \(\lambda_{Kj}\), since both changes of basis are integral and invertible.
Consequently
\[
 \lambda_{Kj}\le v_p(K)+8W_j A_p,\qquad
 g_v(T_m)_+\le \sum_i(\lambda_i)_+
       \le Km\,v_p(K)+8K\left(\frac{m(m-1)}2+mC\right)A_p .        \tag{7}
\]
Here \(g_v=\sum_i\lambda_i\) follows by expanding the minors under the invertible transformations in both directions.
This proves the assertion outside the finite set of primes indicated after (1).
The weights over each \(p\) sum to one even for varying \(E\).
Sum (7) with the logarithmic weights, divide by \((Km)^2\) and take the limit superior to obtain the first bound of (1).

The [monic discriminant estimate in C858 v5, (2)](Yin_C_G0858_v5.md#scalar), attributed there to Mahler, Mah64, Lemma 1 and Theorem 1, gives
\[
 \log D_\chi\le n_\chi\log n_\chi+2(n_\chi-1)m(S_\chi).
\]
Here \(m(S_\chi)\) denotes total logarithmic Mahler measure, whereas the integer \(m\) indexes the columns.
Each included orbit has degree \(d\) and measure at most \(u\), so \(m(S_\chi)/n_\chi\le u/d\).
For \(d\ge3\), \((\log n_\chi)/n_\chi\le(\log d)/d\) by monotonicity.
For \(d=2\), \(n_\chi\) is even and \((\log4)/4=(\log2)/2\), giving the same conclusion.
This proves (1).

<a id="shape"></a>
### Dependence on the interpolation polynomial

The shape of the monic integral polynomial is unrestricted in (1).
If the data instead use a monic polynomial with arbitrary algebraic coefficients, a local version of (7) has an explicit additional cost.
Put \(h_v=\max(0,-v_G(R_m))\).
For these data one can replace the bound on \(\lambda_{Kj}\) in (7) by
\[
          v_p(K)+8W_j A_p+(l_m-1+\deg B-W_j)h_v.                 \tag{8}
\]
Indeed use the output polynomial \(E_1\) before multiplication by \(B\), and substitute \(BE_1\) in (6) without first reducing it.
Then \(\deg(BE_1)\le l_m-1+\deg B\).
Reduction of a polynomial of degree at most \(r\) costs at most \((r-l_m+1)_+ h_v\) in valuation, by successive leading-term divisions.
The \(i\)-th term has degree at most
\[
 (K-i)W_j+i(l_m-1+\deg B)
     \le l_m-1+i(l_m-1+\deg B-W_j).
\]
Since \(v_G(B)=0\), taking \(s>M+(l_m-1+\deg B-W_j)h_v\) again makes every reduced term with \(i>0\) have valuation strictly greater than \(v_G(c_0)\).
This proves (8) by the same primitive-vector argument.
No uniform smallness of this added cost is asserted for rational centres of unbounded denominator.

<a id="powers"></a>
## Many simultaneous powers

For instance, take any \(t\ge1\) distinct positive odd integers \(a\), including \(a=1\), and the \(t\) germs
\[
                       \left(P_{2a}/P_{4a}\right)^{1/2}.
\]
Each is integral by [C858 v4, (1)–(2)](Yin_C_G0858_v4.md#construction) applied to \(P_a\) and inversion of a series unit.
Indeed positive powers of \(\alpha^a\) still have degree \(d\).
The \(2t\) orbits are distinct, since \(2a\) and \(4a\) have different dyadic orders for odd \(a\).
Each nonempty subproduct has a nonintegral order at a private orbit.
Thus \(K=2^t\) and the subproducts are a complete basis.
The estimate also applies to the integral higher roots and overlapping levels of C858 v4, using the actual character classes after all relations have been taken into account.

<a id="cut"></a>
## Comparison with the ordinary common cut on Salem inputs

Take the integral Taylor specialization at zero with \(l_m=K(m+C)\), or more generally with \(l_m\ge K(m+C)\) and \(l_m-Km=O(1)\) for the fixed data.
Require that the chosen representatives include \(\sqrt{P_2/P_4}\) with value one at zero.
Let \(\mathcal K\) be a compact cut such that every \(f_\chi(1/z)\) is single valued and holomorphic on the unbounded component of the complement.
Write \(G_m\) for the positive gcd of the maximal minors.
Write \(\operatorname{cap}\) for logarithmic capacity in the transfinite-diameter normalization.
For \(I\) ranging over sets of \(Km\) row indices, the estimate of [C858 v6, (10) and the row-selection argument](Yin_C_G0858_v6.md#contour) gives on these same rows
\[
 \limsup_m\frac{\log G_m}{(Km)^2}
 \le \limsup_m\frac{\log\max_I|\det (T_m)_I|}{(Km)^2}
 \le \frac{K-1}{2K}\log\operatorname{cap}\mathcal K.              \tag{9}
\]
To specify the row change, expand along the \(m\) columns for \(1\), which force the first \(m\) rows.
The remaining \((K-1)m\) distinct row exponents are below \((K-1)m+(l_m-Km)\).
In the polynomial remainder estimate of that argument at most \(l_m-Km\) rows cost an exponential in \(m\) on a fixed contour.
Their total logarithmic cost is \(O(m)\).
The ordinary Vandermonde and \(K-1\) within-group Vandermondes contribute \(((K-1)^2+(K-1))/(2K^2)\) times the logarithmic capacity after normalization, giving (9) by the same compact approximation.
This argument uses the analytic calculation there, independently of its arithmetic rank proof and its particular row count.

Consider a hypothetical sequence of Salem numbers \(\lambda=e^\mu\) with \(\mu\to0^+\) and degrees \(d\).
The remaining conjugates consist of \(\lambda^{-1}\) and \(d-2\) unit-circle points.
The degree hypothesis and the full orbits follow as in [C858 v6, the Salem argument](Yin_C_G0858_v6.md#salem), by moving a colliding pair to the unique expanding conjugate.
Degrees tend to infinity by finiteness of bounded-degree integer polynomials with bounded roots.
After the fixed-cover limits, the right side of (1) is
\[
                 o\!\left(\frac{K-1}{2K}\log\operatorname{cap}\mathcal K\right)
                                                                    \tag{10}
\]
uniformly over the stated choices of covers and cuts.
The number and size of powers may grow without a prescribed cutoff.

Indeed if \(u\le2\log(32/\mu)\), apply [C858 v6, (11)](Yin_C_G0858_v6.md#salem) to the original two orbits only, with their combined measure \(6\mu\le1\) eventually.
The chosen quotient has no zero on the exterior domain since its square has only simple zeros and a square of a holomorphic function has even orders.
Hence \(\sqrt{P_4(1/z)/P_2(1/z)}\), the quotient used in that result, is holomorphic on the same domain, with largest logarithmic radius \(4\mu\).
It gives \(\log\operatorname{cap}\mathcal K\gg\mu^2/(1+\log(1/\mu))\).
The numerical lower bound \(\mu\ge(\log\log d/\log d)^3/2400\) for \(d\ge55\) used there comes from [Smy08, §4.2, (11), at the retained scope](Yin_C_G0147_v5.md#reuse-and-source-scope).
Thus \((\log d+2u)/d=O(\log d/d)\) is of strictly smaller order.

If \(u>2\log(32/\mu)\), choose a character attaining the maximum active exponent.
The point \(e^u\) is a branch point of its exterior function, and every other finite branch point has modulus at most \(e^{u-\mu}\), including a possible point at zero.
For \(0<\mu\le1\) the separation is at least \(e^u\mu/2\).
Use the filled compact set and decreasing finite unions of squares of [C858 v6, the path construction](Yin_C_G0858_v6.md#salem).
A component containing this point must contain another branch point.
Otherwise a surrounding boundary chain has winding one there, so the change of argument of the rational \(b_\chi\)-th power has order nonzero modulo \(b_\chi\), contrary to single valuedness.
Integral orders at other sites contribute multiples of \(b_\chi\), and the chain can avoid the finitely many zeros and poles.
A path to another branch point can therefore be stopped at distance \(e^u\mu/8\) in every such square union.
Projection onto the line through the endpoints covers an interval of that length.
The [interval trial measure of C855 v4](Yin_C_G0855_v4.md#disconnected-cut-capacity) and continuity along these decreasing compact sets give
\[
           \log\operatorname{cap}\mathcal K
                 \ge u-\log(32/\mu)>u/2 .
\]
This proves (10) also in the second range, since \((K-1)/(2K)\ge1/4\).

<a id="limits"></a>
## Scope of the obstruction

Equations (1) and (10) exclude a contradiction obtained by making the common rectangular divisibility exceed the ordinary absolute Vandermonde bound (9) on this hypothetical Salem sequence.
They do not give a lower bound for any particular minor, nor an upper bound for the extra divisibility of a selected nonzero square determinant.
They leave open cancellation within the contour integral, other bases or incomplete character systems, and the complex estimate needed for general interpolation away from zero.
For general interpolation the proposed bound concerns the finite places alone.
In this argument the full-orbit property ensures that \(n_\chi\ge d\) counts distinct finite branch sites.
The formal degree of a full power polynomial still counts \(d\) entries when powers collide.
A genuine denominator prime can destroy the unit-root geometry and the nonnegative separation sum used in (2), and added torsion factors need not provide full private orbits of size \(d\).
No shrinking sequence or unrestricted positive gap follows.

## Assessment history

### Decision character-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:48 |
| status | proved |
| reason | Character projections distribute the clipped graph energy among the actual branch orbits. The local norm argument permits nonintegral branch values at the interpolation centres. The qualified comparison uses complete rectangular systems only and counts distinct branch sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous interpolation](#interpolation) | Full system, interpolation shapes and the stated common-divisibility and capacity comparisons (1)–(10). |
| argument | [Cover](#cover) | Geometric characters, branch sites, independence and discriminants. |
| argument | [Gauss fibre](#geometry) | Compatible skeleta, decomposition groups and total degree. |
| argument | [Energy](#energy) | Clipping, projection and slope normalization. |
| argument | [Paths](#paths) | Branch-site obstruction including wild primes, overlaps and the oscillation estimate. |
| argument | [Local divisibility](#local) | Interpolated remainders, norms and rank. |
| argument | [Sum](#sum) | Fractional Smith valuations, prefix intersection and all places. |
| argument | [Shape](#shape) | Denominator costs for nonintegral interpolation. |
| argument | [Powers](#powers) | Actual simultaneous choices and hypotheses. |
| argument | [Cut](#cut) | Rectangular comparison in both ranges of the largest active exponent. |
| argument | [Limits](#limits) | The distinction between distinct branch sites and formal degree and the exclusions for square determinants. |
| dependency | [Discriminant bound](Yin_C_G0858_v5.md#scalar) | Mahler's inequality for the complete character orbits. |
| dependency | [Contour](Yin_C_G0858_v6.md#contour) | The absolute Vandermonde estimate at the stated row and column limits. |
| dependency | [Disconnected cuts](Yin_C_G0855_v4.md#disconnected-cut-capacity) | Projected intervals and local energy tests on the Salem comparison. |
| review | [Independent finding](../audits/reviews/Yin_R_G1520_v1.md#finding) | Whole argument, geometric and arithmetic inputs, external sources and branch-count qualification. |

## Current assessment

[Selected decision](#decision-character-interpolation)
