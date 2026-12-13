---
author: Yin
---

# Square Hankel determinants as section lifting on a hyperelliptic curve

On 2026-12-12 UTC the research delegate for Yin developed this proposed argument for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) from the coordinating agent's question about integral radicals and the [last invariant factors of the square matrix](Yin_C_G0858_v5.md#residual).
The point is to identify exactly what survives at the shorter window, including all lifting depths at primes that may vary with the determinant index.
The divisor calculation, integral model and application below are the delegate's deductions, without a selected assessment or review.
The final lower-bound question and the canonical-height proposal remain open.

<a id="statement"></a>
## The square window

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(d\) with constant term one and positive total logarithmic Mahler measure \(\mu\).
Assume every positive power of a root has degree \(d\).
Its roots are denoted by \(\alpha_i\), and \(d\) is even because an odd-degree reciprocal polynomial has the root \(-1\).
Put
\[
 P_e(x)=\prod_i(1-\alpha_i^e x),\qquad A=P_2,\qquad B=P_4,\qquad
 f(x)=(A/B)^{1/2}=\sum_{j\ge0}a_jx^j,\quad f(0)=1.
\]
By [C858 v4, the dyadic construction](Yin_C_G0858_v4.md#construction), \(A\) and \(B\) are coprime monic squarefree integer polynomials of degree \(d\), both with constant term one.
The integrality there for \((B/A)^{1/2}\) and inversion of a series unit give \(f\in1+x\mathbb Z[[x]]\).
The simple zeros of \(A\) exclude rationality of \(f\).
For each \(m\ge1\) let
\[
             \Delta_m=\det(a_{i+j+1})_{0\le i,j<m}.
\]
The [shifted Hankel criterion in C858 v4](Yin_C_G0858_v4.md#rank-proof), applying BNZ22, Corollary 2.3 to \((f-1)/x\) at index \(m-1\), gives arbitrarily large \(m\) with \(\Delta_m\ne0\).

Call \(p\) good here if \(p\nmid 2\operatorname{disc}(AB)\).
For a monic polynomial with simple roots \(z_i\) its discriminant is \(\prod_{i<j}(z_i-z_j)^2\).
The good-prime condition ensures disjoint simple branch loci in the reduction, with \(2\) invertible.
It is sufficient for the geometric description below.

Over \(\mathbb Q\) and over every good residue field take the smooth proper model
\[
               \pi:X\longrightarrow\mathbf P^1,\qquad y^2=AB.
\]
Write \(H=\infty_++\infty_-\) for the fibre over infinity, \(Q_\pm=(0,\pm1)\), and \(D_B\) for the sum of the ramification points above \(B=0\), counting each geometric point once.
With \(g=d-1\) and \(m\ge1\) put
\[
 \eta=[D_B-(d/2)H],\qquad
 \mathcal L_m=\mathcal O_X((m-1)H+D_B-2mQ_+).
\]
The assertions about the smooth curve are
\[
 \begin{split}
 2\eta&=0,\qquad \deg\mathcal L_m=g-1,\\
 [\mathcal L_m]&=\eta+[(d/2-1)H]+m[Q_- -Q_+],\\
 \Delta_m=0\text{ in the field}
    &\quad\Longleftrightarrow\quad [\mathcal L_m]\in\Theta .
 \end{split}                                                       \tag{1}
\]
Here \(\Theta\subset\operatorname{Pic}^{g-1}(X)\) denotes the locus of degree \(g-1\) line bundles with a nonzero global section after extending to an algebraic closure, equivalently those represented by an effective divisor there.
In (1) the brackets indicate divisor or line bundle classes, and the degree-zero classes \(\eta,[Q_- -Q_+]\) act by translation.
We use this membership condition on the indicated classes only.
It does not specify a multiplicity of the theta divisor or define membership over rings with nilpotents.

At a good prime use the same smooth model and divisors over each \(R_s=\mathbb Z/p^s\mathbb Z\), \(s\ge1\).
Write \(X_s,\mathcal L_{m,s}\) for the corresponding reductions and put
\[
 b_{p,s}(m)=
 \dim_{\mathbb F_p}\operatorname{im}
 \left(H^0(X_s,\mathcal L_{m,s})\longrightarrow
                   H^0(X_1,\mathcal L_{m,1})\right).
\]
The exact lifting identity is
\[
                   v_p(\Delta_m)=\sum_{s\ge1} b_{p,s}(m),           \tag{2}
\]
with \(v_p(0)=+\infty\).
At every other prime (2) holds with the explicit kernel sheaf defined below in place of \(\mathcal L_{m,s}\).
The kernel description uses the integral series even at two.

<a id="model"></a>
## An integral model and its sections

Use the following two charts over \(\mathbb Z\) and their base changes.
On the finite chart use \(y^2=AB\), and on the other chart put
\[
 t=1/x,\quad y'=t^dy,\quad A'=t^d A(1/t),\quad B'=t^d B(1/t),
                     \qquad (y')^2=A'B' .
\]
Primes on these letters denote the transformed coordinates and polynomials.
This defines a finite locally free double cover of \(\mathbf P^1\), hence a proper model.
The two sections at infinity have \(t=0,\ y'=\pm1\).
Over the good rings the partial derivative in \(y\) or \(y'\) is a unit away from the branch points on the special fibre, and the derivative of \(AB\) in \(x\) is a unit at the branch points.
These assertions give smoothness by the hypersurface criterion, also over \(R_s\), since units lift through nilpotent ideals.
The same calculation applies over characteristic zero.
The smooth geometric fibres are connected since a polynomial with simple roots cannot be a square in the rational function field.
The direct image of the structure sheaf has basis \(1,y\) on the first chart and \(1,y'\) on the second, giving \(\mathcal O\oplus\mathcal O(-d)\).
Over either field the first cohomology has dimension \(d-1\), as seen by quotienting Laurent polynomials by the two chart spaces in this decomposition.
The second summand leaves \(x^{-1},\ldots,x^{-(d-1)}\) in the \(y\) coordinate, and the first leaves nothing.
This computes \(g\).

Define a sheaf \(\mathcal M\) on the integral model by taking the free rank-two module with basis \(1,e\) over each base chart, keeping the basis on overlaps, with the cover algebra acting by
\[
        y\cdot1=B e,\qquad y\cdot e=A,\qquad
        y'\cdot1=B'e,\qquad y'\cdot e=A'.
\]
These prescriptions satisfy the two quadratic relations and agree on overlaps.
In all characteristics \(\pi_*\mathcal M=\mathcal O^{\oplus2}\) as a module on the base.

Over the good rings and fields this sheaf is \(\mathcal O_X(D_B)\), with \(e=y/B\).
Where \(B\) is invertible the elements \(1,y/B\) form a basis of the cover algebra over the base.
Where \(A\) is invertible the divisor above \(B=0\) has equation \(y=0\) and \(y/B=A/y\).
There \(y\) is a nonzerodivisor, since \(y^2=AB\) and the monic polynomial \(AB\) is a nonzerodivisor even over \(R_s\).
The sections \(1,A/y\) form a basis of \(y^{-1}\mathcal O_X\) over the base.
The two opens cover the finite chart because the resultant is a unit at good primes.
Near infinity \(B'\) is a unit and \(y'/B'=y/B\).
These calculations identify the invertible sheaf over every \(R_s\) without having to label individual roots in that ring.
In particular \(D_B\) is a relative effective Cartier divisor of degree \(d\).

Over the same good bases,
\[
               \operatorname{div}(B)=2D_B-dH,\qquad
               \operatorname{div}(x)=Q_++Q_--H.
\]
The first identity follows from \(B=y^2/A\) near \(D_B\) and \(B=t^{-d}B'\) near infinity.
For the second, \(x=0\) splits into the two disjoint sections since \(2\) is a unit.
Thus \(2\eta=0\), and subtracting \(2mQ_+\) from \((m-1)H+D_B\) gives the class in (1), of degree \(2(m-1)+d-2m=d-2\).

<a id="jets"></a>
## The integral jet map

Twist \(\mathcal M\) by \(\pi^*\mathcal O_{\mathbf P^1}(m-1)\) to obtain \(\mathcal M(m-1)\).
Over \(\mathbb Z\), over a field and over each \(R_s\), its global sections have the same description
\[
                       U+Ve,\qquad \deg U,\deg V<m .
\]
This follows from the two copies of the base line bundle, by the polynomial description of its sections on the two charts.

In the finite chart take the closed subscheme \(Z_m\) defined by
\[
               x^{2m}=0,\qquad y=B(x)f(x)\pmod{x^{2m}} .
\]
The expression on the right is the truncated integral series.
It satisfies the cover equation since \(Bf^2=A\), and the quotient algebra is \(\mathbb Z[x]/(x^{2m})\).
The support lies over zero and does not meet the infinity chart.
There is a surjection of sheaves
\[
              \mathcal M(m-1)\longrightarrow\mathcal O_{Z_m},
              \qquad 1\longmapsto 1,\qquad e\longmapsto f(x)
\]
in the finite-chart trivialization.
The relation \(Bf^2=A\) checks compatibility with multiplication by \(y\) on \(e\), and the relation on \(1\) holds by construction.
Denote its kernel by \(\mathcal K_m\).
The target is free over the ground ring on the finite chart, so the exact sequence remains exact under every reduction modulo \(p^s\).
Write \(\mathcal K_{m,s}\) for that base change.
In particular this definition makes sense when the branch divisors meet or the sections over zero merge.

At a good prime, and in characteristic zero, the factors \(y-B f\) and \(y+B f\) of the cover equation modulo \(x^{2m}\) are comaximal, since \(2B f\) is a unit there.
Thus \(Z_m\) is exactly the order \(2m\) neighbourhood of \(Q_+\) cut out locally by \(x^{2m}\).
Indeed \(x\) generates the ideal of \(Q_+\) there, as \(y+1\) is invertible and \(y-1=(AB-1)/(y+1)\) is divisible by \(x\).
It is a nonzerodivisor since the coordinate ring of the finite chart is free over the polynomial ring in \(x\).
The map is restriction of the line bundle in its trivialization away from \(D_B\) and \(H\).
Its kernel is \(\mathcal L_m\), including on all good reductions modulo \(p^s\).
At a bad prime we use \(\mathcal K_{m,s}\) directly without an assertion of smoothness, invertibility or a theta interpretation.

<a id="lifting"></a>
## The determinant and all lifting depths

On global sections the map just constructed is
\[
             J_m:(U,V)\longmapsto U+fV\bmod x^{2m}.
\]
Order the source columns by the ascending monomials in \(U\) followed by those in \(V\), and the target by ascending powers.
The first \(m\) columns are coordinate columns.
After expanding along them the remaining block has entries \(a_{m+i-j}\), \(0\le i,j<m\).
Reversing its columns gives the shifted Hankel matrix, hence
\[
                       \det J_m=(-1)^{m(m-1)/2}\Delta_m .          \tag{3}
\]
Left exactness of global sections identifies the kernel over any of our rings with the global sections of the corresponding kernel sheaf.
Over a good field the dimension of this kernel is unchanged by extension to an algebraic closure, by the explicit matrix (3).
This proves the theta equivalence in (1), including over \(\mathbb F_p\).

For every prime \(p\) now let \(X_s\) denote the reduction of the two-chart model over \(R_s\), and use
\[
 b_{p,s}(m)=
 \dim_{\mathbb F_p}\operatorname{im}
 \left(H^0(X_s,\mathcal K_{m,s})\longrightarrow
                   H^0(X_1,\mathcal K_{m,1})\right).
\]
The identifications with \(\ker(J_m\bmod p^s)\) commute with reduction to \(\mathbb F_p\) since the two polynomial coordinates and the series defining the map reduce compatibly.
This uses no surjectivity of reduction on kernel sections.
It counts exactly those sections modulo \(p\) admitting some lift to depth \(s\).

Take Smith valuations \(e_1,\ldots,e_{2m}\) of \(J_m\) over \(\mathbb Z_p\), using \(+\infty\) for a zero diagonal entry as in [C858 v4, the shift-module argument](Yin_C_G0858_v4.md#rank-proof) and the [Hun74 invariant-factor conventions](../audits/literature/Hun74/Yin_U005.md#hun74-u005).
Both invertible basis changes reduce compatibly at every depth.
In coordinate \(i\), a lift of a nonzero residue to the kernel at depth \(s\) exists precisely if \(e_i\ge s\).
If \(e_i<s\), every kernel element has that coordinate divisible by \(p^{s-e_i}\).
It follows that
\[
                 b_{p,s}(m)=\#\{i:e_i\ge s\},\qquad
                 \sum_{s\ge1} b_{p,s}(m)=\sum_i e_i=v_p(\Delta_m).
\]
This proves (2) also at the bad primes in the indicated sheaf formulation.
If the determinant is zero, a zero Smith entry contributes at every depth.
Otherwise only finitely many pairs \((p,s)\) contribute for that \(m\).

At a good prime \(b_{p,s}(m)\le d-1\) for every \(s\).
Indeed \(\mathcal L_{m,1}\) has degree \(d-2\) on the geometric special fibre.
Evaluation on \(d-1\) distinct geometric points is injective, since a nonzero section has a zero divisor of degree \(d-2\).
This bound controls the number of directions at each depth and gives no bound independent of \(m\) on their total lifting depth.

<a id="sources"></a>
### Relation to existing descriptions

The determinant of a restriction map as a description of the theta locus is classical.
For comparison see Roy Smith and Robert Varley, [*The Pfaffian structure defining a Prym theta divisor*, the subsection “A determinantal equation for the theta divisor”, PDF p. 8](https://www.math.uga.edu/sites/default/files/inline-files/sv6pfaff.pdf#page=8).
Their discussion there uses a divisor chosen to realize a local determinantal description on the Picard variety.
The calculation here uses the particular divisor \(2mQ_+\) and only the stated section condition.
For translation in a related hyperelliptic continued-fraction setting see Andrew N. W. Hone, [*Continued fractions and Hankel determinants from hyperelliptic curves*, arXiv:1907.05204v3, §2, (2.18), p. 6](https://arxiv.org/pdf/1907.05204#page=6), where the increment is the difference of the two points at infinity.
These two passages were checked for attribution and comparison.
Neither supplies the particular integral model, the all-depth identity or a lower bound for this problem.

<a id="test"></a>
## A quantitative test for the total measure

For a fixed \(P\) define
\[
 \begin{split}
 E_2(P)&=\sum_i(\log^+|\alpha_i|)^2,\qquad
             \log^+ t=\max(0,\log t),\\
 T(P)&=\limsup_{\substack{m\to\infty\\ \Delta_m\ne0}}
       \frac1{m^2}\sum_{p\nmid 2\operatorname{disc}(AB)}
                       (\log p)\sum_{s\ge1} b_{p,s}(m).
 \end{split}
\]
The sum uses the good primes together before taking the limit superior, and the same nonzero determinant index applies to every prime.
The exact upper comparison is
\[
 \begin{split}
 0\le T(P)
 &\le \limsup_{\substack{m\to\infty\\\Delta_m\ne0}}
                         \frac{\log|\Delta_m|}{m^2}\\
 &\le 5 E_2(P)\le 5\mu^2 .
 \end{split}                                                       \tag{4}
\]
For the first upper bound, (2) with all primes gives exactly \(\log|\Delta_m|\) after weighting, because \(\Delta_m\) is a nonzero integer.
Dropping the bad primes only decreases the sum.

For the complex estimate, \(f(1/z)\) is the inverse of the unrotated square-root quotient of [C855 v2, (SC4)–(SC7)](Yin_C_G0855_v2.md#argument).
Its radicand has all zeros and poles in the closed unit disk together with the radial segments to all exterior \(\alpha_i^2,\alpha_i^4\).
The inverse is single valued and holomorphic on the same simply connected exterior, with value one at infinity, since the original quotient is nonvanishing there.
The contour proof (SC6)–(SC7) applies to the coefficients of this inverse with the shift \(i+j+1\) of (3).
Writing \(u_i=\log|\alpha_i|\), the log capacity bound at disk parameter zero is
\[
    2\sum_i\big(\log\cosh((u_i)_+) +\log\cosh(2(u_i)_+)\big)
      \le \sum_i\big((u_i)_+^2+4(u_i)_+^2\big)=5E_2(P).
\]
Here \(\log\cosh t\le t^2/2\) follows by integrating \(\tanh t\le t\) for \(t\ge0\).
Finally \(\sum_i(u_i)_+=\mu\) gives the last bound of (4).
The contour limit is for each fixed input.

**Sufficient condition, unproved.**
Suppose there is an absolute \(c>0\) such that every sequence of the indicated reciprocal minima with \(\mu\to0^+\) has a subsequence satisfying \(T(P)\ge c\mu\).
Then (4) would give \(\mu\ge c/5\) along that subsequence.
The [full-power reduction in C858 v4](Yin_C_G0858_v4.md#construction), using [C231, ordinary norm descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) and the [Smy08 nonreciprocal gap](../audits/literature/Smy08/Yin_U002.md#smy08-reciprocal-number), gives such a sequence of minima if the unrestricted infimum is zero.
Indeed after removal of zero roots a positive-measure irreducible factor of measure below \(\log2\) has unit endpoints up to sign, descent preserves positivity without increasing the total measure, and the resulting nontorsion units must be reciprocal once their measures are sufficiently small.
Thus this condition would imply the unrestricted positive gap.
It asks for a common positive constant and control of the weighted sum on actual nonzero square determinants.
Individual finiteness of the lifting sum and bounds for separate fixed primes do not supply it.

<a id="height"></a>
### A possible height comparison

One proposed test is to compare \(T(P)\) with the Néron–Tate height of \([Q_- -Q_+]\) on the Jacobian for its principal polarization, keeping a fixed height normalization as the genus varies.
Such an argument would have to account for the chosen theta translate, the omitted primes, the archimedean contribution and the restriction to indices outside the theta locus in characteristic zero.
In particular (4) already bounds \(T(P)\) by \(5\mu^2\), whereas it is an open question here whether the canonical height itself would be \(O(\mu^2)\) on hypothetical shrinking inputs.
No canonical-height formula, non-torsion assertion for that class, uniform height estimate or required lower bound is established by the lifting identity.

## Assessment history

### Decision section-lifting

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:42 |
| status | proved |
| reason | The two integral polynomial coordinates and the jet map give the exact Smith lifting counts at every prime. Smooth good fibres give the indicated line bundle and theta membership. The bound applies to each fixed input and the lower estimate remains conditional. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Square window](#statement) | Equations (1)–(4), all-depth lifting, the good-prime dimension bound and the conditional implication only. |
| argument | [Model](#model) | Two charts, the integral module and the line bundle and divisor classes on good bases. |
| argument | [Jets](#jets) | Every reduction and the separate kernel sheaf at bad reduction. |
| argument | [Lifts](#lifting) | Sign, multiplicities and the Smith valuation at each prime, including zero determinants. |
| argument | [Source comparison](#sources) | Determinantal and hyperelliptic precedents at their stated scopes. |
| argument | [Measure test](#test) | Capacity comparison for the original square map and the conditional lower bound. |
| dependency | [Integral roots](Yin_C_G0858_v4.md#construction) | First two nontrivial dyadic levels and reciprocal quotient. |
| dependency | [Hankel criterion](Yin_C_G0858_v4.md#rank-proof) | Arbitrarily large nonzero determinant indices. |
| dependency | [Slit estimate](Yin_C_G0855_v2.md#argument) | Contour and capacity estimates for the inverse quotient. |
| dependency | [Power descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Full-degree representatives in the conditional implication. |
| review | [Independent finding](../audits/reviews/Yin_R_G1521_v1.md#finding) | Whole proof, bad-ring qualifications and scope of the separate height proposal. |

## Current assessment

[Selected decision](#decision-section-lifting)
