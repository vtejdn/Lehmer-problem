---
author: Yin
---

# Volumes of minimizing regions and small jumps of the gradient

<a id="statement"></a>
## The entropy carried by the actual regions

Use the [inputs of v5](Yin_C_G0927_v5.md#statement) and take \(N\ge s=D+d\).
Write \(V_U=V_{U,N}\) for the matrix of columns \(X^j\bmod U\), \(0\le j<N\), in the power basis.
Use real recurrence lifts from initial vectors \(u,z\in[0,1)^d\) of \(Y,Z\) respectively.
Put
\[
 L=T^tG^{-1},\qquad B=TV_P^t,\qquad A=LB,\qquad
 C=A^t A=B^tG^{-1}B,\qquad V_N^*=\sqrt{\det C}.
\]
In this draft \(A\) denotes a matrix after the powers have been fixed, and the real matrix \(C\) is distinct from the classes \(C_i\).
Take the lexicographically least minimizing integer \(n(u+iz)\) for the [quadratic minimum of v7](Yin_C_G0927_v7.md#derivative).
Let \(\mathcal N_m\) be the whole tuple of these integers for \(0\le i<m\).
For \(h=1\) condition on \(Z\), and for \(h=2\) take no conditioning.
Write \(S_h\) for this side information.
The regions for \(\mathcal N_m\) in the \(hd\) free initial coordinates are convex polytopes up to null sets.
For \(m\ge3\), write \(p_m\) for the volume of the realized region given \(S_h\).

There is a constant \(K\) depending only on the fixed polynomials such that
\[
 \begin{split}
 \log V_N^*&=\nu N+o(N),\qquad
 p_m\le K N^{hd/2}(V_N^*)^{-h},\\
 \#\operatorname{supp}(\mathcal N_m\mid S_h)
       &\le K\,(\det M_h)^d (|\Gamma_N|\det C)^h,\qquad
 M_1=(m),\quad M_2=\begin{pmatrix}m&\sum i\\ \sum i&\sum i^2\end{pmatrix}.
 \end{split}                                                     \tag{1}
\]
The sums use \(0\le i<m\).
Thus the support bound costs only \(O_d(\log m)\) additional nats as the number of translates increases at a given length.
On the other hand, with \(\mathcal W\) from [v8](Yin_C_G0927_v8.md#statement),
\[
             \lim_{m\to\infty}\limsup_{N\to\infty}
                N^{-1}\mathcal H(\mathcal N_m\mid\mathcal W)=0.      \tag{2}
\]
Consequently the iterated upper entropy rates given \(S_h\) agree for \(\mathcal N_m,\mathbf C,\mathcal W\), and lie in
\[
                         [h\nu,\ 2h(\nu+\sigma)] .                 \tag{3}
\]
The same holds for the iterated lower rates.
No equality between upper and lower rates is assumed.
For \(h=1\) the [wall criterion](#walls) characterizes equality of the upper rate with the lower endpoint and identifies the gradient jumps necessary for an excess.

**Provenance.**
This proof draft was developed by Yin's research delegate on 13 December 2026 UTC for the algebraic agent-S delegate's [translation question](../strategies/Yin_S_G0006.md#translated-minimizers).
It compares the [conditional volume in v7](Yin_C_G0927_v7.md#volume-test) to an individual convex region by adding real slopes and using the recovery argument of v8.
The scalar specialization alone uses the extra kernel estimate of v7.
The [phase analogy with A455](../strategies/Yin_S_G0006.md#translated-minimizers) is motivation only.

<a id="scale"></a>
## Volume at the source scale

The first \(d\) rows of \(B\) give the nonsingular matrix \(B_0\) of \(H(S)\) on real \(P\)-recurrences, by coprimality as in [v2](Yin_C_G0927_v2.md#lifting).
In particular \(A\) has full column rank since \(TL=I\).
The orthogonal projection \(LT\) has kernel \(\operatorname{im}V_H^t\) by the free real recurrence coordinates.
Stack \(V_H,V_P\) to form a matrix \(V\).
It equals \(R V_Q\) for the fixed integral matrix \(R\) of reduction modulo \(H,P\) from the power basis modulo \(Q\).
This matrix is invertible over the rationals by coprimality and the degree bound.
Projecting the last \(d\) rows orthogonally off the first \(D\) rows in the Gram determinant gives
\[
     |\Gamma_N|\det C=\det(VV^t)=(\det R)^2\det(V_Q V_Q^t).
\]
Here \(\det(V_H V_H^t)=|\Gamma_N|\) by [v6, the integral presentation](Yin_C_G0927_v6.md#presentation).
The [determinant limits of C209, A and B](Yin_C_G0209_v1.md#statement) apply to the squarefree unit polynomials \(H,Q\), of measures \(\sigma,\nu+\sigma\) in total logarithmic units.
This proves the first assertion of (1).

The [centered residual of v5](Yin_C_G0927_v5.md#gram) at time \(i\) is \(A(u+iz)+Ln_i\) and lies in the cube \([-1/2,1/2]^N\).
On one region the \(n_i\) are fixed.
Thus in coordinates \(C^{1/2}u\) the diameter for \(h=1\) is at most \(\sqrt N\) by time zero.
For \(h=2\) the same holds separately in \(C^{1/2}u,C^{1/2}(u+z)\) by times zero and one.
The volume multiplier is \((V_N^*)^h\).
This proves the volume bound, also for the one-time partition when \(h=1\).

<a id="slopes"></a>
## Counting by the sum of real slopes

On compact sets only finitely many integers can compete by positive definiteness of \(G^{-1}\).
Removing the common quadratic part leaves affine objectives, so an individual winning set is convex.
Equality on an open set means identical affine objectives, with a fixed lexicographic choice among them.
Ignore the proper comparison hyperplanes.

Let \(t_i=(1)\) for \(h=1\) or \(t_i=(1,i)^t\) for \(h=2\), so that \(M_h=\sum_i t_i t_i^t\).
The slope of the sum after removing common terms is
\[
             \xi=\sum_i t_i\otimes(B^tG^{-1}n_i).
\]
At fixed side information this slope determines the whole tuple on interiors in the lifted real space.
Indeed if two winning tuples have the same slope, their summed affine objectives differ by a constant.
Each beats or ties the other at its own start, so the constant vanishes.
The second tuple then attains every individual minimum at the first start, since each summand is bounded below by its minimum there.
On interiors all such ties are between identical individual objectives.
The sets of tied identical objectives thus coincide and the lexicographic choices agree.

All slopes lie in \(\mathcal L^h\), where
\[
               \mathcal L=\mathbb Z^d+B^tG^{-1}\mathbb Z^{N-D}.
\]
The finite group \(\mathcal L/\mathbb Z^d\) is an image of \(\Gamma_N\), since adding \(Gk\) changes the image by \(B^tk\).
Changing the free lifts by \(a\in\mathbb Z^{hd}\) changes the slope by \(-(M_h\otimes C)a\), by [the translation rule of v7](Yin_C_G0927_v7.md#derivative).
Thus \((M_h\otimes C)\mathbb Z^{hd}\subset\mathcal L^h\).
Counting its cosets by volumes gives at most
\[
                (\det M_h)^d(\det C)^h|\Gamma_N|^h .
\]
Here \(\det M_2=m^2(m^2-1)/12\).

For each such coset fix one interior start in the unit cube when there is one.
Every other start there with that coset can be translated by an integral \(a\) to have exactly the reference slope and hence the reference tuple.
There are boundedly many possible \(a\), independently of \(N,m\).
Indeed applying \(T\) to the difference of the aligned residuals at time zero bounds \(B_0\) times the aligned difference of initial \(u\)'s in maximum norm by \(|H|_1\).
For \(h=2\) use time one for \(u+z\) as well.
Invert \(B_0\) and use the bounded original cubes.
Each translation determines the original tuple from the reference tuple.
This proves the support bound of (1).

<a id="recovery"></a>
## Recovering the lifted region

Use the data in [v8, block propagation](Yin_C_G0927_v8.md#propagation) and the [final refinements there](Yin_C_G0927_v8.md#exact).
Given \(\mathcal W\), these cost at most \(NE_B(b_B+p_m^{\rm err})+o(N)\) nats in entropy with the parameters of [v8, (2)](Yin_C_G0927_v8.md#statement), writing \(p_m^{\rm err}\) for its probability bound and \(B\) there for its block length.
They give all centered residuals to error \(O_m(N^{-2})\).
It remains to resolve their input lifts.

Modulo one the two quantities \(Tz_0,T(z_1-z_0)\), with \(z_i\) the centered residuals, equal \(Bu,Bz\), respectively.
Each of \(Bu,Bz\) satisfies the real \(P\)-recurrence and has bounded initial \(d\) coordinates since \(B_0\) is fixed.
Give also the integer parts of twice these initial coordinates, at bounded cost.
For two realizations with identical data, the corresponding differences in \(Bu,Bz\) have circle norm \(O_{H,m}(N^{-2})\) everywhere.
Their centered lifts are real \(P\)-recurrences once \(N\) is large, because applying \(P(S)\) gives integers of modulus less than one.
These lifts coincide with the actual differences on the initial \(d\) coordinates by the extra half-unit intervals, hence everywhere.
Now \(n_i=Tz_i-Bu-iBz\) is integral and its ambiguity in maximum norm tends to zero at fixed \(m\).
This recovers every \(n_i\).
The parameter choices of v8 prove (2).
Since \(\mathcal N_m\) determines \(\mathbf C\) which determines \(\mathcal W\), the same entropy comparison applies given \(S_h\).
Use (1) for the two endpoints of (3).
At fixed input the outer limits exist for both inner limits by inclusion of prefixes, using the same ordered covers and rule for every \(m\).

<a id="volume"></a>
## How much of the conditional volume is due to a single region

Take \(h=1\).
Write \(\mathcal D=(D_1,\mathcal A)\) for the data of [v7, the scalar test](Yin_C_G0927_v7.md#scalar-test) and \(X\) for its scalar response vector.
Here use the reciprocal setting and assume [v7, (1)](Yin_C_G0927_v7.md#statement), with the [gcd application at its stated scope](Yin_C_G0927_v7.md#gcd).
Alternatively use \(X=\mathbf C\) with the full-class observations of [v6](Yin_C_G0927_v6.md#statement), without the gcd premise.
Use the respective lengths and prime cutoffs of those tests for the transcript bound.
Then in the order \(N\) first and \(m\) second,
\[
 -\log\frac{\operatorname{vol}(U')}{\operatorname{vol}(U)}
      =-\log p_m+\log\operatorname{vol}(U)+o_{L^1}(N).            \tag{4}
\]
Here \(o_{L^1}(N)\) means that the expected absolute error divided by \(N\) has iterated upper limit zero.

Indeed write \(I(A\mid B)\) for the negative log conditional probability at the realized value of discrete \(A\).
Since \(X\) is determined by \(\mathcal N_m\), the exact error in (4) is
\[
 I(\mathcal D\mid Z,\mathcal N_m)-I(\mathcal N_m\mid Z,\mathcal D,X).
\]
The first term costs only the choices of observed indices, even if selected using the starts.
At fixed \(m\) these have entropy \(o(N)\) by [v6, the component count](Yin_C_G0927_v6.md#presentation).
The second has expectation bounded by \(\mathcal H(\mathcal N_m\mid\mathcal W)\) plus, in the scalar case, at most \((m-2)\log I_N\) for preimages by [v7](Yin_C_G0927_v7.md#derivative).
This proves (4).

The number of possible \(\mathcal D\) at fixed \(Z\) is at most \(\exp(2\sigma(R+1)N+o(N))\) for \(R\) queries per remaining component, by [v6, small primes](Yin_C_G0927_v6.md#large-primes) and the indicated transcript bounds.
Consequently \(-\log\operatorname{vol}(U)\) exceeds \((2\sigma(R+1)+\epsilon)N\) with probability tending to zero at each fixed \(m\) for any \(\epsilon>0\), by summing the small atom probabilities.
Already the individual volume bound in (1), together with (4), now forces the exponent \(\nu-2\sigma(R+1)\) of the [volume test](Yin_C_G0927_v7.md#volume-test) as a lower bound in probability up to any fixed positive error.
This explains why taking more translates cannot establish the suggested survival from large individual regions.
The union of other regions with identical replies has negligible expected logarithmic cost, as quantified in the proof of (4).

<a id="walls"></a>
## A test on the one-time walls

Use normalized coordinates \(x=C^{1/2}u\) on the lifted one-time partition, periodic up to relabeling by \(C^{1/2}\mathbb Z^d\).
Let \(t_N\) be the Euclidean distance of the random start to the boundary of its full winning region before cutting by the initial cube.
For \(h=1\) the iterated **upper** entropy rate in (3) equals \(\nu\) if and only if
\[
          \Pr\{t_N\le e^{-\epsilon N}\}\longrightarrow0
                             \quad\text{for every }\epsilon>0.    \tag{5}
\]
If (5) fails at \(\epsilon\), along a subsequence a positive fraction of starts lie within \(e^{-\epsilon N}\) of a nearest facet whose normalized gradient jump has size at most \(e^{-\epsilon N/2}\).

First assume (5).
For fixed \(m\), every translated start is marginally uniform modulo the period lattice.
The union bound ensures that with probability tending to one all translated regions contain the ball of radius \(e^{-\epsilon N}\) about their respective starts.
The initial cube cut also retains that ball except on a set of probability tending to zero.
Indeed \(B=TA\) gives \(\|B_0 v\|_2\le |H|_1\|C^{1/2}v\|_2\) by summing the shifted terms of \(T\), so \(\|C^{-1/2}\|_2\) is bounded independently of \(N\).
On this event the realized region has probability at least \(v_d e^{-d\epsilon N}/V_N^*\), with \(v_d\) the unit ball volume.
The exceptional part contributes \(o(N)\) to the entropy by the exponential support bound in (1), conditioning first on its flag.
Taking \(\epsilon\) to zero proves the upper bound \(\nu\).

Conversely, inside any clipped one-time cell of normalized volume at least \(e^{-\epsilon N/2}\), the fraction within distance \(\rho=e^{-\epsilon N}\) of a wall tends uniformly to zero.
In fact the normalized diameter is at most \(\sqrt N\).
At a nearby supporting hyperplane a unit normal has some coordinate of modulus at least \(1/\sqrt d\).
Along that coordinate line the point is within \(\sqrt d\,\rho\) of an endpoint of the cell's interval.
Integrating the two end strips over the projection and summing over coordinates bounds their volume by \(2d\sqrt d\,\rho N^{(d-1)/2}\).
If (5) fails, a positive fraction along a subsequence therefore belongs to cells of probability at most \(e^{-\epsilon N/2}/V_N^*\).
All other cells obey (1)'s volume upper bound.
This forces a strictly positive excess over \(\nu\) in the upper entropy rate of the one-time integer, independent of \(Z\).
Every tuple refines this partition, proving the converse by (2).

To locate the small jumps, the minimum of [v7](Yin_C_G0927_v7.md#derivative) has gradient in the normalized coordinates equal to
\[
                 x+C^{-1/2}B^tG^{-1}n .
\]
Across a facet between labels \(n,n'\) it drops in the outward normal direction by
\[
               J_f=\|C^{-1/2}B^tG^{-1}(n'-n)\|_2>0.
\]
Indeed the difference of the two objectives vanishes on the facet and changes sign across it.
The sum of \(J_f\) times facet area per period, counting each interface once, is \(d V_N^*\).
To see this, integrate the divergence \(d\) cell by cell over a generically translated period parallelepiped.
For these affine gradients the boundary formula follows by integrating each coordinate derivative along parallel lines, with the corresponding normal component giving projected face area.
Opposite external faces cancel by periodicity and internal faces contribute the stated drops.
A nearest boundary point is the orthogonal foot on a closest supporting plane, since the ball of the minimum supporting distance is contained in the cell.
The volume within distance \(\rho\) with such a nearest facet having \(J_f>j\) is at most the sum of the two prisms of height \(\rho\) over those facets, counted periodically.
Its probability is at most \(2d\rho/j\).
Taking \(j=\sqrt\rho\) proves the assertion.

<a id="arithmetic"></a>
## A denominator constraint and the limitation

For a facet let \(l\) be the order of \([n'-n]\) in \(\Gamma_N\).
Then
\[
                     J_f\ge\frac{e^{-\nu(N-1)/d}}{l\sqrt N}.      \tag{6}
\]
Indeed let \(y\) be the orthogonal projection of \(L(n'-n)\) onto \(\operatorname{im}A\).
Since \(AC^{-1/2}\) has orthonormal columns, \(\|y\|_2=J_f\).
Also \(V_P y=A^t y=B^tG^{-1}(n'-n)\), since \(y\in\operatorname{im}T^t\) and projection preserves its pairings with the columns of \(A\).
Thus \(lV_Py\) is a nonzero integer vector by the definition of the order.
Read it as coefficients of a polynomial of degree less than \(d\).
At each root \(\beta\) of \(P\) its value is \(l\sum_{j<N}y_j\beta^j\), of modulus at most \(l\sqrt N J_f\max(1,|\beta|)^{N-1}\).
The product of the values is a nonzero rational integer by irreducibility and integrality.
Multiplying the bounds proves (6).

In particular a failure in (5) at \(\epsilon>2\nu/d\) requires nearest jumps of order at least \(\exp((\epsilon/2-\nu/d)N-o(N))\) on the positive fraction above.
A concrete test for an excess in (3) is the Haar mass of these thin one-time regions, with the small-jump restriction just proved.
The calculation does not bound that mass for all \(\epsilon\).
Even excluding every excess would give rate \(\nu\), already enough to preclude the proposed survival when \(R=\lfloor k/2\rfloor\) and \(k\) is large in [v7](Yin_C_G0927_v7.md#volume-test).
Neither alternative of the [unrestricted contract](../tasks/Yin_T_G0002_v1.md#contract) follows.

## Assessment history

### Decision conditional-minimizing-volume

| Field | Value |
| --- | --- |
| date | 2026-12-13T14:01 |
| status | proved |
| reason | The estimates for the lexicographic minimizing regions, the loss from grouping replies and the gradient jumps hold at fixed input in the stated limit order. The wall condition is a test whose validity on shrinking inputs remains unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [v9 statement](#statement) | Whole fixed candidate, model, lifts, lexicographic choice, both conditioning regimes, (1)–(3), wall equivalence and scope through (6). |
| argument | [v9 volume scale](#scale) | Rank from the first d readings, Gram determinants, fixed-input limit, both Jacobians, diameter and one-time bound. |
| argument | [v9 tuple count](#slopes) | Convexity, null sets, identical objectives, injectivity on interiors, lattice index, both moment determinants and uniform multiplicity in (1). |
| argument | [v9 lift recovery](#recovery) | Required v8 data, two real recurrences, bounded side data, integer uniqueness, entropy cost, prefixes and both iterated limits in (2)–(3). |
| argument | [v9 grouping](#volume) | Both tests, adaptive indices, realized masses, exact signed error, absolute expectation in (4), transcript counts, tail and survival obstruction. |
| argument | [v9 walls](#walls) | Both implications of (5), lattice period, initial cut, entropy of the exception, strip constant, subsequence excess, signed facet flux and nearest prisms. |
| argument | [v9 arithmetic](#arithmetic) | Projection, order, polynomial norm, all constants in (6), exponential necessity, sufficiency limits and the closing test. |
| dependency | [v8 report and (2)](Yin_C_G0927_v8.md#statement) | Fixed ordered covers, resolution and the parameters and entropy cost of the encoding used in v9. |
| dependency | [v8 prescribed phase](Yin_C_G0927_v8.md#fixed-constant) | Uniform local saving at fixed powers and common constant, all harmonics and the choice of t. |
| dependency | [v8 deficient blocks](Yin_C_G0927_v8.md#blocks) | Component joining, binary padding, loss estimates, expected savings and (4). |
| dependency | [v8 parameters](Yin_C_G0927_v8.md#parameters) | Spanning, Fourier thresholds, matrix bounds, two covers, refinement count, exceptional means and phase list constants. |
| dependency | [v8 block propagation](Yin_C_G0927_v8.md#propagation) | Flags and covers for both sequences, real inversion on runs and the common diameter on the whole window. |
| dependency | [v8 residual refinement](Yin_C_G0927_v8.md#exact) | Real recurrence packing, summation, centering margin (5), mean entropy of the data and parameter order. |
| dependency | [v7 scalar premise](Yin_C_G0927_v7.md#statement) | Reciprocal input, fixed nonzero integral direction, cyclic index (1) and character (2) only for the scalar specialization. |
| dependency | [v7 arithmetic input](Yin_C_G0927_v7.md#gcd) | Recurrence coprimality, finite-place normalization, kernel rate, fixed primes and prescribed growing cutoffs. |
| dependency | [v7 minimum and character](Yin_C_G0927_v7.md#derivative) | Half-quadratic, translation (6), ties, kernel order and preimage loss for (7) modulo one. |
| dependency | [v7 scalar observations](Yin_C_G0927_v7.md#scalar-test) | First increment, fixed primary projections and allowed adaptive transcripts at the specified lengths. |
| dependency | [v7 conditional volume](Yin_C_G0927_v7.md#volume-test) | Haar mass definitions, strict threshold, order of limits and shrinking-family obstruction. |
| dependency | [v6 component model](Yin_C_G0927_v6.md#statement) | Preselected primary decompositions and entire responses for the alternative full-class test. |
| dependency | [v6 presentation](Yin_C_G0927_v6.md#presentation) | Integral isomorphism, Gram order and sublinear component count. |
| dependency | [v6 prime removal](Yin_C_G0927_v6.md#large-primes) | Prescribed sets, whole valuations, density-one lengths and logarithmic cost at fixed translate count. |
| dependency | [v6 indices](Yin_C_G0927_v6.md#budget) | Sets of queried times and values, with no arbitrary extra message. |
| dependency | [v5 inputs](Yin_C_G0927_v5.md#statement) | Powers and total measures, independent Haar law, lifts, classes, first increment and conditional entropy convention. |
| dependency | [v5 Gram formula](Yin_C_G0927_v5.md#gram) | Least squares, centered residuals, lift changes, injection and the exact determination of the circle differences. |
| dependency | [v4 separation](Yin_C_G0927_v4.md#orders) | Separation of all powered roots of the general product, including the root one. |
| dependency | [v4 integer classes](Yin_C_G0927_v4.md#gram) | Correspondence of minimizers, integral triangular block and changes of representative. |
| dependency | [v2 schedule](Yin_C_G0927_v2.md#statement) | Dyadic k, powers, small-measure range and both rates in the final specialization. |
| dependency | [v2 Fourier calculation](Yin_C_G0927_v2.md#distortion) | Squared circle distance coefficients, absolute convergence and tail bound. |
| dependency | [v2 lift](Yin_C_G0927_v2.md#lifting) | Finite congruences, least norm and action of the coprime polynomial on real initial coordinates. |
| dependency | [v2 spanning](Yin_C_G0927_v2.md#span) | Stride determinants, primitive normal and local zero count at the general separated product. |
| dependency | [v1 tori](Yin_C_G0927_v1.md#torus) | Free initial coordinates, Haar probability, recurrence extension and polynomial characters. |
| dependency | [v1 window cover](Yin_C_G0927_v1.md#weights) | Separated cover of the recurrence torus used for the fixed ordered report only. |
| dependency | [C0209 A and B](Yin_C_G0209_v1.md#statement) | Gram identity and fixed-input determinant rates for H and Q. |
| dependency | [C0209 proof](Yin_C_G0209_v1.md#argument) | Monic division, unimodular kernel basis, dual Gram equality and nonnegative Toeplitz symbol. |
| dependency | [C0209 section length](Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Passage from section length to window length for fixed degree. |
| dependency | [C0924 interpolation](Yin_C_G0924_v1.md#congruences) | Division of a convergent 3-adic series at a root and offset argument as used in v6. |
| dependency | [Deninger normalization](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integral, total root product and circle zeros. |
| dependency | [Deninger Theorem 2](../audits/literature/Den09/Yin_U002.md#finite-section-determinant) | Nonnegative symbol, positive on a set of positive measure. |
| dependency | [Banaszczyk cube estimate](../audits/literature/Ban95/Yin_U001.md#cube-covering) | Dual sum norm and maximum norm covering at the strict parameters. |
| dependency | [Banaszczyk comparison](../audits/literature/Ban95/Yin_U001.md#comparison-sign) | Correct directions and strict contradiction in Lemma 1.5. |
| dependency | [Local zeros](../audits/literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and normalization of the locally proved last-index argument. |
| dependency | [Xiao normalization](../audits/literature/Xia24/Yin_U001.md#almost) | Finite valuations weighted by local degree over field degree. |
| dependency | [Xiao Lemma 4.1](../audits/literature/Xia24/Yin_U001.md#arch) | Fixed place and nondegenerate polynomial-coefficient sequence with unit bases. |
| dependency | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold for inverse conjugacy at the small-measure inputs. |
| support | [Divergence convention](../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.2), outward normals on smooth domains for comparison only. |
| review | [R1794](../audits/reviews/Yin_R_G1794_v1.md#finding) | Whole proof including polyhedral boundaries, entropy conditioning, determinant normalization and arithmetic restriction. |

## Current assessment

[Selected decision](#decision-conditional-minimizing-volume)
