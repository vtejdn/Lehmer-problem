---
author: Yin
---

# Relative widths after specialization at prescribed radii

<a id="origin"></a>
## Can a formula controlled by the radii produce a wide face?

A research delegate for Sheng Yin tested this question in working draft D50 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I supplied the width comparison and asked for a construction on arbitrary shrinking records.
The delegate suggested keeping extra variables in the resultant for [projected edges](Yin_C_G0954_v1.md#width).
The argument below uses the resulting [proper face bound](Yin_C_G0954_v1.md#face) for the full input polynomials.

On the reciprocal tail of a sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) of degrees \(2g\), choose the representatives \(\alpha_i\) of the inverse pairs of each record \(P\) with \(r_i=\log|\alpha_i|\ge0\).
Then \(\sum_i r_i=\mu=m(P)\to0\).
An integral polynomial formula in the coefficients of \(P\), including a determinant with such entries, becomes an integral Laurent polynomial \(H(U,X)\) on replacing \(P(z)\) by \(\prod_i(z-U_i)(z-U_i^{-1})\).
The \(X\) are the variables of the desired output.
A bound using only the radii might hold for all independent arguments of \(U_i\) at these moduli.
This is an additional hypothesis, since the actual arguments of the conjugates need not vary independently.

For such bounds, even a small error tending arbitrarily slowly to zero prevents the entire output from being irreducible with a face of fixed positive relative width.
For an extracted factor the test quantifies the necessary width of the discarded factors.
A second test with a rate but no control of large exceptional values shows when every rational irreducible output factor of support dimension at least two must come from the part of the formula independent of the input.
Both tests allow the formula and all dimensions to vary.

<a id="means"></a>
## Averaging at given radii

Use probability Haar measure and natural logarithms.
For any nonzero integral Laurent polynomial \(H(U,X)\) in \(g\) input variables \(U\) and a finite tuple \(X\) put
\[
  h_s(U)=m_X(H(e^s U,X)),\qquad
  M(s)=\int h_s(U)\,dU,\qquad
  B(s)=\int \exp(2h_s(U))\,dU ,
\]
where \(s\in\mathbb R^g\) and multiplication by \(e^s\) is coordinatewise.
Set \(m_X(0)=-\infty\).
For each fixed \(s\) the exceptional set of zero polynomials in \(X\) is null, since some nonzero coefficient polynomial in \(U\) must vanish there.
The zero set of a nonzero Laurent polynomial on a fixed torus of positive radii is null by induction on the variables using the univariate root bound.
The log modulus is integrable on each such torus by [iterated Jensen](Yin_C_G0345_v156.md#grid), which uses only nonvanishing as a polynomial and boundedness of the positive part for this step.
Thus the iterated averages agree with the joint ones, and \(0<B(s)<\infty\).

Take finitely many profiles \(s_j\) with weights \(\lambda_j>0\) of sum one and \(\sum_j\lambda_j s_j=0\).
Write
\[
   \delta=\sum_j\lambda_j M(s_j),\qquad
   B_*=\prod_j B(s_j)^{\lambda_j}.
\]
Then
\[
                        0\le m(H)=M(0)\le\delta .                     \tag{1}
\]
Indeed \(M\) is convex along every integral direction \(a\).
For any real \(t\), average also over a circle variable \(z\) by replacing \(U_i\) in \(H(e^s U,X)\) by \(U_i(e^t z)^{a_i}\).
The joint mean is \(M(s+ta)\) by rotation invariance.
For almost every fixed \(U,X\) the Laurent polynomial in this last variable is nonzero, and Jensen writes the mean as an affine function of \(t\) plus a sum of maxima of two affine functions.
This proves convexity along rational directions as well.
Along each coordinate the slopes are between the least and greatest exponents in that coordinate, giving continuity and hence convexity along all real directions.
Nonnegativity at zero follows by Jensen at any vertex with a nonzero integer coefficient.

For the reciprocal formula above one can take \(s_1=r,s_2=-r\) with equal weights, since invariance of the formula under simultaneous inversion gives \(M(-r)=M(r)\) and \(B(-r)=B(r)\).
Alternatively, for a permutation invariant formula in all the roots of a monic polynomial with constant coefficient \(\pm1\), averaging over permutations of the full vector of log radii gives barycenter zero by the product formula for the roots.
In either case an almost everywhere bound \(h_r\le\epsilon\) implies \(\delta\le\epsilon\) and \(B_*\le e^{2\epsilon}\).
One may also impose monomial relations first by substituting \(U_i=\pm V^{a_i}\) with integral vectors \(a_i\), provided the resulting Laurent polynomial is nonzero and the indicated estimates hold in the remaining independent variables \(V\).

<a id="vertices"></a>
## When every specialization preserves the projected vertices

Write \(N(G)\) for the Newton polytope of a Laurent polynomial \(G\) and \(N_X(H)\) for the projection of \(N(H)\) to the \(X\) coordinates.
If \(B_*<2\), the coefficient \(A_v(U)\) of every vertex \(v\) of \(N_X(H)\) is a signed Laurent monomial.
Indeed [Jensen in an exposing direction](Yin_C_G0901_v78.md#faces) gives \(\log|A_v(e^{s_j}U)|\le h_{s_j}(U)\) almost everywhere.
Writing \(A_v=\sum_b c_b U^b\), orthogonality gives
\[
                  \sum_b |c_b|^2 e^{2 b\cdot s_j}\le B(s_j).
\]
Hölder's inequality and the barycenter identity give \(\sum_b |c_b|^2\le B_*<2\), proving the assertion by integrality.
The threshold for this coefficient argument is sharp at \(s=0\), since \(U-1\) has logarithmic measure zero and second moment two.

The same vertex property holds for each factor in an integral Laurent factorization of \(H\).
In fact the terms maximizing a given functional in the product are the product of the corresponding initial forms, which is nonzero over this integral domain.
Thus Newton polytopes add under multiplication, including after projection, and their exposed faces add as well.
Expose a specified projected vertex of one factor by a functional generic enough also to select a single projected vertex in every other factor.
The product of the selected coefficients is a unit in the integral Laurent ring, so each selected coefficient is a unit.
Consequently all projected Newton polytopes of these factors are preserved at every specialization \(U=\alpha\) with nonzero entries.
The next argument only requires this preservation for the factors used, and one may verify it directly instead of assuming \(B_*<2\).

<a id="face"></a>
## The width lost in extracting a factor

Take \(\alpha\in(\overline{\mathbb Q}^{\,*})^g\) with \(H(\alpha,X)\ne0\).
Suppose \(F\) is a rational irreducible Laurent polynomial of support dimension at least two and \(F^k\mid H(\alpha,X)\) over \(\overline{\mathbb Q}\), with \(k\ge1\).
In the integral factorization of \(H\) into irreducibles, keep precisely those occurrences \(H_i\) for which \(H_i(\alpha,X)\) shares a nonunit geometric factor with \(F\).
Let \(K=\prod_i H_i\) over the retained occurrences and assume \(N(H_i(\alpha,X))=N_X(H_i)\) for these \(i\).
Every geometric factor of \(F^k\) occurs with sufficient multiplicity in \(K(\alpha,X)\), so \(F^k\mid K(\alpha,X)\).

Let \(Q\) be a proper face of \(N(F)\) exposed by an integral functional \(h\) and let \(u\) be integral with \(W_u(Q)>0\), where \(W_u\) denotes the range of \(u\) on the indicated polytope.
Under the [proper face estimate (16)](Yin_C_G0954_v1.md#face),
\[
 \boxed{\quad
     \delta\ \ge\
     \frac{1}{32\big(3+W_u(N_X(K))/(kW_u(Q))\big)} .
       \quad}                                                        \tag{2}
\]
This bound applies even if some of the coefficients at the specialization are merely algebraic and the actual value of \(m_X(H(\alpha,X))\) is unknown.

To verify the proper face hypothesis, normalize the geometric Laurent factors of \(F\) by translating their least exponents in each coordinate to zero and setting the first nonzero coefficient in a fixed monomial order to one.
The Galois group of a finite normal field of definition permutes them transitively, since the product over any orbit gives a rational divisor up to a unit.
Hence all have the same Newton polytope after normalization, and \(N(F)\) is a translate of a positive integral multiple of that polytope.
In particular \(h\) is nonconstant on each such geometric polytope.
Since each \(H_i(\alpha,X)\) contains at least one of these factors, \(h\) is nonconstant on \(N_X(H_i)\) and this polytope has dimension at least two.

Write \(Q_i\) for the face of \(N_X(H_i)\) exposed by \(h\), set \(q_i=W_u(Q_i)\) and \(w_i=W_u(N_X(H_i))\).
The face of the full Newton polytope of \(H_i\) exposed by \((0,h)\) is proper and projects onto \(Q_i\).
Its width in direction \((0,u)\) is \(q_i\) and the full width is \(w_i\).
By the specialization hypothesis, face addition and divisibility,
\[
                 \sum_i q_i\ge kW_u(Q),\qquad
                 \sum_i w_i=W_u(N_X(K)).
\]
Some \(i\) with \(w_i>0\) therefore has \(q_i/w_i\ge kW_u(Q)/W_u(N_X(K))>0\).
Apply (16) to that integral irreducible \(H_i\) and use \(\delta\ge m(H)\ge m(H_i)\) from (1) and nonnegativity on the other integral factors.
This proves (2).

If \(H(\alpha,X)\) is \(F^k\) up to a scalar and a monomial, \(W_u(N_X(K))=kW_u(N(F))\).
If \(W_u(Q)\ge\rho W_u(N(F))\) with fixed \(\rho>0\) and \(\delta\to0\), (2) requires
\[
           \frac{kW_u(N(F))}{W_u(N_X(K))}
                       \le \frac{128\delta}{\rho}\longrightarrow0 .
\]
Here \(kW_u(Q)\le W_u(N_X(K))\) absorbs the additive three in (2).
Multiplying the formula by extra factors whose specializations are coprime to \(F\) cannot increase this denominator, since these factors were removed before measuring it.

<a id="degree"></a>
## A test using only logarithmic averages

Let \(D\) be the largest width of \(H\) in an individual input variable \(U_i\), taking \(D=1\) if all these widths vanish.
If
\[
        \delta<\big(2\exp(16384)(\log(3D))^{48}\big)^{-1},              \tag{3}
\]
every rational irreducible factor of \(H\) involving an input variable is cyclotomic in a monomial, up to a Laurent unit.
Indeed for each \(U_i\) of positive width apply the [nonmonic alternative](Yin_C_G0345_v156.md#horizontal) with \(U_i\) as the distinguished variable and all other variables in the base.
The bound (1) rules out a nontorsion geometric component depending on \(U_i\).
The remaining components depending on it are torsion translates and combine over the rationals into cyclotomic factors as in that alternative.
After any nonzero algebraic specialization with nonzero output, each such factor is a scalar times a product of binomials in \(X\) up to a monomial.
The Galois argument above shows that any rational irreducible factor of support dimension at least two must then already divide the product of the factors independent of \(U\).
Thus the formula supplies no new factor of this kind.
If the formula preserves zero measure at almost all independent unit phases, take the single profile \(s=0\) and apply the same argument also to the \(X\) variables, since \(\delta=0\).
In that case there is no such factor at all, extending the [universal formula test](../ledger/Yin_L_G0501_v1.md#universal) to this different target without any degree restriction.

For example, suppose at least one input variable is present and a bound based on the total displacement \(\mu>0\) gives
\[
    \tfrac12\big(M(\mu e_i)+M(-\mu e_i)\big)\le\epsilon(\mu)
                           \qquad\text{for every }i
\]
with \(e_i\) a coordinate vector.
This demands control even when all displacement is concentrated in one pair.
For extreme \(U_i\) exponents \(b_+,b_-\), Jensen at the two ends gives \(M(\mu e_i)\ge\mu b_+\) and \(M(-\mu e_i)\ge-\mu b_-\), since both extreme coefficient polynomials are integral and nonzero.
Thus each width is at most \(2\epsilon(\mu)/\mu\).
If \(\epsilon(\mu)=o((\log(1/\mu))^{-48})\), then (3) follows for sufficiently small \(\mu\) using any of the two-point profiles in this display.
This includes every positive power rate and needs no uniform bound on the angular exceptional values.

<a id="scope"></a>
## What a construction would still need

The [two inexpensive rotations](Yin_C_G0345_v953.md#rotations) exploit the actual input, and the [five-value test](Yin_C_G0345_v1018.md#rotations) asks for other inexpensive values on the same pair.
The [bounded projection gap](Yin_C_G0345_v338.md#statement) already limits lifts with few occupied powers.
The obstruction (2) concerns arbitrary numbers of powers and prevents a direct deduction of a wide irreducible output from independent phase estimates alone.
It leaves open a relation specific to the actual arguments of conjugates, a loss of vertices under specialization when only logarithmic means are bounded, or arithmetic extraction from a cofactor carrying most of the width inside the contributing generic factors.
For the last possibility one would need a rule producing the factor on actual records, a proof of its small positive measure and an explanation of the required width loss.
Neither of the two tests constructs such a factor or decides the unrestricted gap.

## Assessment history

### Decision specialized-width

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:03 |
| status | proved |
| reason | I accept the width estimate for extraction with the required preservation of the projected polytopes and the distinct logarithmic test under (3). Neither estimate assumes that actual conjugates range over independent phases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Averages](#means) | Balanced profiles, including reciprocal and permutation invariant formulas. |
| argument | [Averages](#means) | Integrability and convexity from Jensen along integral directions. |
| statement | [Vertices](#vertices) | Preservation of every projected factor polytope under the second moment hypothesis. |
| argument | [Vertices](#vertices) | Orthogonality, balanced Hölder bound and leading products. |
| statement | [Extraction](#face) | Width bound (2) for relevant factors and the vanishing retained fraction. |
| argument | [Extraction](#face) | Galois conjugacy, multiplicities and addition of exposed faces. |
| statement | [Degree](#degree) | Constant input factors after the test (3) and its concentrated displacement case. |
| argument | [Degree](#degree) | Horizontal components, arbitrary specializations with nonzero output and both signs of the displacement. |
| argument | [Scope](#scope) | Constraints on the use of independent phases. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Application to reciprocal records. |
| dependency | [C345 v156](Yin_C_G0345_v156.md#grid) | Iterated Jensen for logarithmic integrability. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#faces) | Leading coefficient estimate. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#face) | Relative width of a proper face of each integral irreducible. |
| dependency | [C345 v156](Yin_C_G0345_v156.md#statement) | Constant and distinguished variable in the nonmonic alternative. |
| dependency | [C345 v156](Yin_C_G0345_v156.md#horizontal) | Torsion components and the remaining base factor. |
| support | [L501](../ledger/Yin_L_G0501_v1.md#universal) | Earlier comparison at zero measure. |
| support | [C345 v953](Yin_C_G0345_v953.md#rotations) | Original two small values. |
| support | [C345 v1018](Yin_C_G0345_v1018.md#rotations) | Five-disk obstruction. |
| support | [C345 v338](Yin_C_G0345_v338.md#statement) | Earlier projection test. |
| review | [R2438](../audits/reviews/Yin_R_G2438_v1.md#finding) | Independent review of both tests, multiplicities, specializations, applications and required inputs. |

## Current assessment

[Selected decision](#decision-specialized-width)
