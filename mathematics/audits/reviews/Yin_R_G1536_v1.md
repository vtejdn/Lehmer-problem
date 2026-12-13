---
author: Yin
---

# Independent review of the local Hankel energy in C0858 v14

<a id="finding"></a>
## Finding on the whole proof

At 2026-12-12T21:55 UTC I completed this review for Yin of [C0858 v14](../../claims/Yin_C_G0858_v14.md#statement), lines 1–516, SHA-256 `C41723D77B1441D16D0D06095BE185D0258F3ADA4D41D205E30530E6FEC487E5`.
I was the independent reviewing agent in a separate context and took no part in development or repair.
I received the fixed input and the requested checks without proposer discussion, defense or a prior verdict on it.
I worked through the statements, proofs and necessary mathematical premises before consulting the project review findings on those premises.

**I recommend a proved assessment of the whole mathematical candidate, including (1)–(15), the second pair argument and both controls.**
I found no unresolved proof dependency or failed constant.
There are attribution additions for the responsible author [below](#sources), with the relevant passages checked here.
This finding makes no adoption.
It concerns each fixed input and each fixed finite place, with the finite bounds at every indicated size.
It gives no convergence rate uniform in the input or prime and no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Inputs and normalization

Reciprocity in odd degree would force the factor \(X+1\), excluded by irreducibility and positive measure.
The powered lists at 2 and 4 are full orbits of distinct units, stable under inversion, so the polynomials have the asserted endpoints and are separable.
An intersection would identify the two orbits, whose total logarithmic measures are \(2\mu\) and \(4\mu\) by [the one-variable convention](../literature/Den09/Yin_U001.md#mahler-measure).
The two orbits remain disjoint in every characteristic-zero splitting field.
The identity \(U_{t+1}(x^2)=U_t(x)U_t(-x)\) in v4 gives signed coefficient squares plus even cross terms.
The operation fixes integral coefficients modulo two and takes congruence modulo two to congruence modulo four.
Hence \(A\equiv B\bmod4\) and \(S\equiv B^{*2}\bmod4\).
The constant-one ratio belongs to \(1+4x\mathbb Z[[x]]\).
For \(a>0\), \(v_2(4^a\binom{1/2}{a})=a-v_2(a!)\ge1\), and at odd primes coefficient recursion divides by a unit.
Thus \(f\) and its inverse are integral, with simple branch orders excluding rationality even locally.
In the exterior coordinate the choice \(\sqrt S=B^*f(1/z)\) is monic at infinity and has integral Laurent coefficients.
Inversion divides a difference by a unit up to sign, so the two discriminant valuations agree.

### Scaled fields, splitting and stopping

For each finite argument one may enlarge the local constant field \(K\) to contain the roots and any required scale \(\lambda\), since a rational depth \(h/e\) is realized by a root of \(X^e-p^h\).
In \(z=c+\lambda T\), scaling polynomials to primitive ones reduces multiplication to that in the domain \(\kappa_K[T]\).
Translations by integral elements in this coordinate and their inverses preserve the valuation.
After common scaling, quotients of equal value reduce to rational functions, and every nonzero rational residue lifts.
Density gives the same residue field \(\kappa_K(T)\) after completion, since an approximation with error of positive valuation preserves a unit's residue.
The obstructions below survive every extension of the residue constants.
There is no assumption that the splitting field is unramified or that the residue of a prospective square root is constant.

For a cluster of size \(2k\), subtracting the monic polynomial part leaves order \(O(z^{-1})\) in the root, so \(0\ne R_C\) has degree \(<k\) by simplicity and multiplication by the sum.
Affine change of variable preserves this Laurent decomposition after dividing the root by \(\lambda^k\).
The scaled branch polynomial is integral through the splitting depth.
In (4) put \(D=Q-H\).
At degree \(k+j\) the only new coefficient is \(2D_j\), since \(\deg D<k\) and every index of \(D\) in any other contribution exceeds \(j\).
The old linear terms have valuation at least \(2\varepsilon+\delta\), and products of old coefficients at least \(2\varepsilon+2\delta\).
The top \(k\) coefficients of \(Q^2\) below its leading term agree with those of \(S_0\).
Dividing by two in descending induction costs \(\varepsilon\) in the bound for \(D\).
The identity for \(2HD+D^2\) then gives the full remainder bound.
This also handles \(\delta=0\) and initializes the root at \(t=0\) with \(H=B^*\) in the original coordinate.

At odd primes the scaled reduction at \(s_C\) records the child sizes as root multiplicities.
With \(H=T^k\), (4) gives integrality.
Even multiplicities give a monic square lift modulo the maximal ideal and hence a strictly positive remainder valuation by (4).
An odd multiplicity precludes a rational square by its order, so the scaled remainder has value zero and the branch factor is nonsquare in the completion.

At two the scaled remainder valuation is
\[
 g_C(t)=\min_{j:R_{C,j}\ne0}\big(v(R_{C,j})-(2k-j)t\big).
\]
Its slopes are at most \(-(k+1)\), and \(g_C(t_0)\ge2\).
If \(g_C\) reaches two by \(s_C\), it first does so at the minimum in (1).
Equality at \(s_C\) is a stop.
Only the values through \(s_C\) are needed for center independence.
If \(g_C(s_C)>2\), the scaled \(Q^2\) and therefore \(Q\) are integral.
The residue factors of \(S_0\) are even powers and match those of \(Q^2\).
Grouping the integral roots of \(Q\) by residue is legitimate even with multiple roots.
Each difference \(S'_j-H_j^2\) has positive valuation by the matching reductions and degree smaller than \(\deg S'_j\) by monicity.
If the least such valuation were \(a\le2\), division by a scalar of valuation \(a>0\) would kill all products of two or more errors on reduction.
Reduction of the remaining sum modulo each full child factor kills every term except its own times a unit in the quotient ring.
The degree bounds then force all reduced errors to vanish, contradicting attainment of \(a\).
This works with repeated residue roots and fractional valuations.
Applying (4) separately with a positive excess over two and translating in the parent coordinate proves \(g_{\rm child}(s_C)>2\).

At a dyadic stop \(v_G(S_0-Q^2)=2\).
If \(Y^2=S_0\) and \(v_G(Y-Q)<1\), the two factors \(Y\pm Q\) would have equal valuation below one, contradicting the product valuation.
Thus any such root gives an integral \((Y-Q)/2\) whose residue solves (5).
A pole at any finite irreducible factor persists in the square with twice its order, forcing a polynomial solution.
Degree above \(k\) is impossible, degree \(k\) requires leading coefficient one and allows addition of \(\overline Q\), and degree \(j<k\) for a nonzero solution gives degree \(k+j\).
Zero also fails because \(\overline R_0\ne0\).
This proves nonsquareness in the full completed field.
Scaling back multiplies by a square.

### Separation, unit square roots and energy

Each split strictly decreases sizes and leaves only even children.
Their splitting depths strictly increase, and the dyadic strict starting inequality puts every child stop strictly beyond the preceding split.
Thus \(q\le d\), the disks separate strictly, and a terminal at depth zero stands alone.
Every root of \(q_j\) lies in its disk by monic integrality after scaling.
This gives \(w_i(q_j)=k_j M_{ij}\), including the diagonal.
Off the diagonal, the excess over \(2\varepsilon\) in the valuation of each term of \(R_j/q_j^2\) is at least \((2k_j-l)(t_j-M_{ij})>0\).
On the diagonal equality in (6) follows from the stopping test.
For \(a>0\) the binomial coefficient has dyadic valuation \(-a-v_2(a!)\ge-2a\), and the odd-prime values are nonnegative.
For \(w_i(W)>2\varepsilon\) the terms have valuations tending to infinity, so the binomial series squares to \(1+W\) in the completion.
Every other factor splits, leaving \(S\) nonsquare at disk \(i\).
At equality the later finite truncations require only bounded terms.

Expanding the squares on edges gives exactly the common path matrix (7).
With positive child costs \(h_j=l_j+R'_j\), the minimizing split is \(I_j=Ih_j^{-1}/\sum_l h_l^{-1}\), of cost \(I^2/\sum_l h_l^{-1}\).
The common edge adds its length, a zero initial edge contracts, and the one-terminal answer is its depth even at zero.
All edge lengths, effective resistances and minimizing unit currents are rational, and the unit flow is positive on every terminal.
First variation and averaging give \(M\omega=E\mathbf1\).
For any real \(x\) of sum \(m\), the difference from \(m^2E\) is the nonnegative energy of \(x-m\omega\).
For (8), a nonintegral root contributes its valuation unchanged.
For an integral root \(\beta\), the maximal truncated distance at index \(i\) bounds every other truncated distance from above.
The ultrametric inequality then bounds the latter by \(M_{ij}\).
If \(\beta\) lies in disk \(i\), its truncated distances in valuation are exactly \(t_i\) there and \(M_{ij}\) at every \(j\ne i\).
The scalar cancels in computing increments over \(v_G\), giving exactly \(dE\) for each monic branch polynomial.

### Residues and arbitrary minors

At infinity the factor \(q_i(1+R_i/q_i^2)^{1/2}\) has the prescribed leading term.
Each omitted tail after factoring out \(q_i\) starts at order at least \((N+1)(k_i+1)\) in \(1/z\), and \(\prod q_i/B^*\) has order zero.
One \(N\) thus suffices for every index of a given minor, with exact coefficient agreement.
Poles can occur only at roots of \(B^*\) and \(q_i\).
Each truncated sum has nonnegative disk valuation by (6), and \(k_j-\#B_j=b_j\), where \(\#B_j\) counts roots of \(B^*\) in \(C_j\).
This gives \(w_i(F_N)\ge(Mb)_i\), including negative right sides.

The sum of finite residues of \(z^jF_N\,dz\) is the Laurent coefficient at \(z^{-1}\), hence \(a_{j+1}\) at the required indices.
For the partial fractions of \((z-c_i)^lF_N\) take \(t<t_i\) above every \(M_{ij}\) with \(j\ne i\).
For an inside pole \(\beta\), the expansion of \((z-\beta)^{-h}\) in \(z-c_i\) starts at degree \(-h\) and descends.
Only the simple fraction at that pole contributes to degree \(-1\).
An outside pole contributes nonnegative degrees.
The strict inequalities give convergent scaled Laurent series with coefficients tending to zero at both ends.
Reduction of the finitely many minimal terms gives the Gauss valuation, so the coefficient at \(-1\) has valuation at least \(lt+w_{c_i,t}(F_N)+t\).
Continuity of rational valuations as differences of finite minima gives (9), also from negative \(t\) for the lone disk at zero.
There is no assertion of a convergent expansion on a circle through a pole.

In (10) absorbing each permutation from the first determinant in the second cancels its sign and gives \(m!\) copies of the minor.
The argument uses identical polynomial functionals over a characteristic-zero splitting field.
The two alternants have integral symmetric quotients by the Vandermonde because their distinct prime differences divide each separately.
Permuting assignments gives \(m!/\prod n_i!\) equal terms.
Within each block, translating to \(y=z-c_i\) leaves the differences unchanged.
The identity monomial from one Vandermonde gives the same signed evaluation as each permuted term, since the remaining internal Vandermonde is alternating and the cross factors are squared.
Hence each residual factorial cancels exactly, including for \(p\le m\), with empty blocks harmless.

The two internal factors have degree \(n_i(n_i-1)\) together.
The cross factors cost at least \(2n_i n_jM_{ij}\), the translated symmetric quotients have integral coefficients, and (9) contributes a further \(n_i(t_i+(Mb)_i)\) on top of the monomial weights.
The valuation for each occupancy is therefore at least \(n^{\mathsf T}Mn+n^{\mathsf T}Mb\).
Taking the minimum gives a lower bound for all minors, including vanishing ones.
Completing the square translates by \(b/2\) of sum zero and subtracts \(b^{\mathsf T}Mb/4\).
The real-vector inequality applies even with negative translated coordinates.
On each edge \((\sum_{I_a} b_i)^2\le N_a^2/4\le N_a(N_a-1)/2\) since \(N_a\ge2\).
The discriminant counts ordered distinct pairs at least up to their common tree lengths, so \(b^{\mathsf T}Mb\le v_p(D_*)/2\).
Both losses in (2) follow with the stated factors.

### Primitive relations and the rank identity

The coefficient of \(x^{r+1+i}\) in \(fV\) equals \(\sum_j a_{i+j+1}u_j\).
The first unit coefficient survives multiplication by \(f\) and truncation through \(r\), even if \(V(0)=0\).
Thus \(U,V\) and their reversals of length \(r+1\) are primitive.
The defect \(BW(W+2U)\) has valuation at least \(\min(2s,s+\varepsilon)=s+\varepsilon\) through degree \(L+r\).
This includes the entire polynomial of degree at most \(2r+d\), even for \(L=r+d\) and \(r=0\).
Reversing preserves the coefficient bound and simple branch orders forbid zero defect.
Nonnegative disk depths and integral centers give \(v_G(N)\le w_i(N)\).

If the two terms of \(N\) have different valuations there is no cancellation.
Otherwise a gain strictly exceeding \(2\varepsilon\) would make
\[
 \frac{A^*\widetilde V^2}{B^*\widetilde U^2}
\]
a square in that disk's completed field by the convergent binomial series.
Multiplying by \((B^*\widetilde U/\widetilde V)^2\) contradicts the local obstruction for \(S\).
This proves (11), including the possible equality at the threshold.
Bounding its minimum by the first entry and averaging gives \(s+\varepsilon\le dE+2rE+2\varepsilon\), exactly (3).

I checked v4's rank argument with \(a_1\) as initial term.
Reversing a monic recurrence of length \(r\) gives numerator and denominator degrees at most \(r\), including a possible polynomial part, and conversely.
For an integral rational series the reduced denominator normalized at zero has no zero of absolute value below one by convergence and coprimality, so its coefficients and the numerator are integral.
Lifting a recurrence and initial values modulo \(p^s\) gives the converse approximation.
Thus a finite minimum \(r_s\le r\) supplies a primitive reversed denominator for every row count.
Counting \(s\) for each \(0\le r<m\) bounds the sum by
\[
 E\sum_{r=0}^{m-1}(2r+d)+m\varepsilon
 =m(m+d-1)E+m\varepsilon .
\]
This counts positive integer precisions even for fractional right sides and omits infinite ranks.

For the transfer, at finite rank the minimal generator count of the shift module is the dimension modulo its own \(p\)-multiple.
The first independent shifts in this quotient span by shift invariance of the first dependence and lift by nilpotence.
Their number equals the least monic recurrence degree.
At \(h=r_s<\infty\), projection to \(h\) coordinates detects all shifts at every precision \(t\le s\) by that recurrence.
The Smith counts below \(t\) are therefore \(r_t\), all exponents are below \(s\), and \(v_p(\Delta_h)=B_f(h)\) in v4 notation.
At general size approximants give the lower bound \(v_p(\Delta_h)\ge B_f(h)\).
The field criterion extends a nonsingular size \(k\) to \(j+1\) by the first nonzero moment against a monic orthogonal polynomial of degree \(k\).
In the new block of size \(j-k+1\) all entries before the antidiagonal vanish and the antidiagonal entries equal that moment.
Nonrationality thus gives arbitrarily large nonzero indices.
If all ranks are finite they are unbounded, and the ratio of each linear piece of \(B_f(h)\) to \(h^2\) has its minimum at an endpoint.
If \(s\) is the first infinite rank, for \(s=1\) the field criterion gives unit determinants along an unbounded sequence.
For \(s>1\) the squared lifted recurrence applied to the shifted sequence and divided by \(p^{s-1}\) is nonrational modulo \(p\), since a recurrence there would give one at precision \(s\).
The two mixed blocks have depth at least \(s-1\) and the inverse leading block loses at most \(s-2\), giving correction depth at least \(s\), or zero correction for an empty leading block.
The residual field criterion gives only linear cost along unbounded sizes.
These checks justify both cases of v4 (4).
Together (12) and the minor bound prove equality of the all-index lower limit with \(E\).

### Why the full limit follows

For v11 (1) the same \(P,A,B,f\), shift, normalization and nonzero set are used.
I checked the following chain at its required scope.
Over characteristic zero the two charts of v8 give genus \(d-1\), direct image basis \(1,y/B\) for \(\mathcal O(D_B)\), and \(\operatorname{div}x=Q_++Q_--H\).
Eliminating the polynomial columns and reversing the others gives sign \((-1)^{m(m-1)/2}\) and precisely the shifted minor.
Thus \(mZ\) misses the theta translate exactly at the required indices.
The locus defined by \(h^0(\mathcal O(D_B-H)+W)>0\) is symmetric by duality since \(2(D_B-H)\) is canonical up to equivalence.
The direct image of \(\mathcal O(D_B-H)\) is \(\mathcal O(-1)^{\oplus2}\), excluding the origin.
The effective locus gives an irreducible ample divisor, including in genus one.

With \(k=d\) the high twist of degree \(g-1+2k\) still has vanishing first cohomology after subtracting one point.
The two affine charts give base change by the flat difference sequence with vanishing cokernel on fibres and finite cokernel before reduction.
The rank is \(2k\), both evaluations are onto, and rigidification away from \(Q_\pm\) removes the base twist in translation.
The kernels agree because \(L-Q_-=-Q_+\) in v11 notation.
The complementary minor in v10 (4) is the same \(\pm\Delta_m\), and eliminating the two constant coordinates at adjacent indices has determinant \(-2\), with no division by a square minor.
On compact clopen frame pieces the evaluation contractions and kernel identifications have bounded valuation.
The point generators \(x^m,x^{-m}\) give sums of locally constant increments with a common period along the multiples by compactness.
Consequently \(b_{m+1}-b_m=s_m^+-s_{m+1}^-+v_p(2)+O(1)\) in v11 notation, yielding the coefficient \((\overline u_+-\overline u_-)/2\) with linear accumulated error, even across zeros.

Restriction to \(kH\) leaves exactly the degree \(g-1\) bundle.
The moving simple zero in v9 still prevents a kernel lift over the dual numbers, so the determinant divisor has multiplicity one.
The local equation differs in valuation from the normalized local height by a bounded amount on each compact piece.
The thickened target costs at most linearly many bounded determinant changes, and its two jets have raw determinant \(\pm2^k\).
This proves the required decomposition even at bad primes.
Torsion gives bounded heights off the divisor.
Otherwise the multiples are distinct, and the fixed-place approximation theorem with a quadratic ample height and the lower bound for an effective divisor gives \(o(m^2)\) along all admissible multiples.
This argument permits \(Z\) itself on theta.
Thus v11 supplies the full limit, while excluded zeros have valuation \(+\infty\).
Neither a limit exchange over primes nor the complex capacity assertion is needed.

### Matching, content and pairs

The definition in v13 at \(e=1\) uses the same units, with place changes permuting the matching set.
Pairing inside the even terminal clusters gives \(b_p\ge t_{\min}\).
A matching strictly above \(t_{\min}+2\varepsilon\) would pair a least-depth cluster internally.
After scaling, replacing one monic linear factor in each pair by its mate changes each pair product by an error of valuation strictly above \(2\varepsilon\).
Telescoping integral products retains that strict bound.
The resulting square has Gauss valuation zero, so dividing by it would split the cluster's factor by the binomial argument.
This proves the upper bound.
Testing a least diagonal entry gives \(E\le t_{\min}\).
Nonnegative off-diagonal entries give \(E\ge t_{\min}\sum_i\omega_i^2\ge t_{\min}/q\ge t_{\min}/d\), proving (13) including the positive part.

For the global monic polynomial part \(Q\), (4) gives \(4\mid S-Q^2\) and simplicity makes its content after division nonzero.
Hence \(v_G(S-Q^2)=2\varepsilon+v_p(c(P))\) for every \(p\).
A gain above \(2\varepsilon\) over \(w_i(S)\) in \(w_i(S-Q^2)\) would force \(w_i(Q^2)=w_i(S)\) and make the quotient square.
Averaging therefore gives \(2\varepsilon+v_p(c(P))\le2dE+2\varepsilon\).
Conversely, \(l\le k_i-1\) in (6) gives \(v_G(R_i)\ge2\varepsilon+(k_i+1)t_i\).
Each \(q_i\) has integral coefficients because its roots are integral.
Telescoping the product gives error valuation at least \(2\varepsilon+2t_{\min}\), retained by (4) at the root.
Thus \(2E\le v_p(c(P))\le2dE\), including at two.
For the negative Laurent coefficients, \([S-Q^2]_{\ge0}=2[Q(\sqrt S-Q)]_{\ge0}\).
The first \(d\) tail coefficients map in descending polynomial order by an integral unit triangular matrix before the factor two.
This verifies the gcd divided by two and both directions of the support criterion.

For separate odd-prime pairs the matrix is diagonal with entries \(r_i\), giving \(E=(\sum_i1/r_i)^{-1}\).
At equal depths \(v_p(D_*)=2dr\), and v11's upper bound \(2v_p(D_*)/(2d)^2\) is \(r/d\).
Replacing separation at zero by a common depth \(0<a<r\) gives \(M=a\mathbf1\mathbf1^{\mathsf T}+(r-a)I\), proving (15).
At two a pair reached by the algorithm has remainder \(-(a_1-a_2)^2/4\) of valuation \(2r-2\), so (1) gives \(r-2\).
A separate pair at depth two precludes a split at zero by strict propagation, whereas all depths above two force a split by (13).
For squarefree reduction the distinct unit residues are permuted by squaring and the level congruence gives matched depths at least two by simple lifting.
These are exactly v4's \(\lambda_\xi\), with \(a_\xi=\lambda_\xi-2\) at \(J=j=1,T=2,\delta=0\).
The reciprocal germ has the same ranks because every congruent approximant has unit constant and inversion preserves precision and maximum reduced degree in both directions.
Only the coefficient comparison with v4 (6)–(7) is needed here.

For the separate odd-prime proof both formal roots are integral and \(4uv_0=D_1-D_2\).
For \(N=2k+2\) the sum of powers has only even exponents in both roots, and their difference has only odd exponents in both.
Removing \(\sqrt{D_1D_2}\) in the latter gives degrees at most \(k+1,k\) respectively for the two polynomials and constants one, also at \(k=0\).
The difference numerator \(2v_0^N\) has depth at least \(Nr\).
Even \(N\) ensures invariance under interchanging members.
Galois permutes residue pairs, so the products descend to integral polynomials over \(\mathbb Z_p\).
Division by \(B\) costs \(d\) denominator degrees and preserves precision, irrespective of how the orbits are paired.
Taking \(k+1=\lceil s/(2r)\rceil\) bounds \(r_s\) by \(ds/(2r)+d\).
Summing \((m-d-ds/(2r))_+\) over positive integers gives at least \((r/d)m^2-O_{d,r}(m+1)\).

I checked the independent upper estimate used here back to v5 with \(n=2d\), exponent two, residues \(\pm1\) and total approximant degree at most \(2r'\) for rank bound \(r'\).
In v5 notation the logarithmic derivative residue \(2k_i-c_i\) at each single-root circle is odd and of absolute size at most \(1+4r'\).
For the individual centers of v5, \(\sum_i\max_{j\ne i}v(\alpha_i-\alpha_j)\le\sum_{i\ne j}v(\alpha_i-\alpha_j)=v_p(D_*)\), where the \(\alpha_i\) here denote its \(n\) branch roots.
Thus the uniform trial energy there is at most \(2v_p(D_*)/n^2\).
The derivative defect has degree at most \(2r'+n-1\), covered by \(r'+n\) rows after the derivative loss.
Averaging gives slope \(4v_p(D_*)/n^2\) in \(r'\) with at most constant and logarithmic terms.
The good-discriminant case has only the logarithmic bound.
Intersecting the last Smith directions with the first \(r'+1\) columns and summing over \(0\le r'<m\) halves the slope.
The rectangular Smith sum bounds the rank budget from above, and v4 transfers the normalized lower limit of that budget to the square determinant.
This recovers precisely the bound used in the second proof without invoking the new tree formula.

### Quadratic controls and finite checks

For \(a=11,6\) the discriminants \(117,32\) are positive nonsquares.
The positive reciprocal roots lie on opposite sides of one and all powers remain distinct, giving positive measure and full degree.
At \((a,p)=(11,3)\) the two simple square roots of \(13\) modulo three lift, so the local splitting requires no extension.
The traces \(119,14159\) give constants \(-13,-1573\) and linear coefficients \(-39,-4719\) after the stated substitution and division.
Both reduce to \(T^2-1\).
The cross evaluation has depth three since \(14040=27\cdot520\), of which the opposite direction costs one.
The diagonal depths are two, the common length is one and (15) gives \(3/2\).

At \((a,p)=(6,2)\) the traces are \(34,1154\).
Writing \(J=w^2-592(w+1)\) gives \(S=J^2-560^2(w+1)^2\) and \(Q=J-560^2/2\).
Subtraction yields exactly the displayed remainder since \(J-(w+1)^2=-594w-593\).
The constant in parentheses after subtracting \(560^2/4\) is odd and \(v_2(594)=1\), giving valuations eight and nine.
The two root depths about 1 are \(5/2,7/2\) because \(v_2(32)=5\) and \(v_2(1152)=7\).
Cross distances attain \(5/2\), so changing to center 1 is legitimate through that depth.
The minimum of \(6/4,7/3\) is \(3/2\), before splitting.

As a check, writing \(u=a^2-2,\ v=u^2-2,\ D=v-u\) just here, direct expansion gives
\[
 c(P)=\frac{D^2}{16}\gcd\left(\frac{u+v}{2},1-\frac{D^2}{16}\right),\qquad
 \Delta_1=D/2,\qquad \Delta_2=D^2(D^2-16)/64.
\]
Indeed \(S=(z^2-(u+v)z/2+1)^2-D^2z^2/4\), and the root's polynomial part subtracts \(D^2/8\) from the first quadratic.
The determinant formulas follow from the first three nonconstant coefficients of \(f^2=A/B\).
Both examples have \(v_p(c(P))=6\), with determinant valuation pairs \((3,6)\) and \((4,8)\).
For \(a=6\) the vector \((1)\) attains (3) at \(r=0,L=2,s=4\), since \(a_2=Dv/2-D^2/8\) has dyadic valuation five.

I also made exact finite checks in memory, separate from the proof.
For \((a,p)=(11,3),(6,2),(3,2),(3,3),(6,5),(3,7),(3,11)\) I used respectively the two trees above, three two-leaf trees with unit diagonal and zero cross length, and two single stops at zero.
Only \((3,3)\) has nonzero \(b\), equal to \((1,-1)\) up to order.
For \(a=3\) the two powered discriminants are \(45,45\cdot49\) and the trace difference is 40, giving those cases by reduction and factoring the cross values.
At \((6,5)\) the trace difference has depth one and the common reduction is simple.
I computed \(A/B\) by formal division and solved \(f^2=A/B\) coefficient by coefficient.
I used fraction-free elimination on every nonempty minor of the leading \(7\times7\) block (3,431 per case) and all leading sizes through 16.
Each satisfied the integer occupancy bound.
Independently generating coefficients from \(2AB f'=(A'B-AB')f\) and clearing a least-valuation pivot recursively over the rationals gave largest Smith valuations satisfying (3) for \(L=r+2,\ 0\le r\le9\).
For \(r=0,1,2,3\) the largest valuations in the two controls were respectively \(3,3,9,9\) and \(4,4,10,10\).
These finite tests supply no asymptotic premise.

<a id="sources"></a>
### Source findings and limits of reliance

I checked [GP24 v2, pp. 23–25](https://arxiv.org/pdf/2404.14214v2#page=24), including the valuation convention, Definition 3.1.3, Lemma 3.1.5 and Proposition 3.1.7.
The square approximation test concerns Laurent polynomials of Gauss valuation zero with \(v(2)=1\) and improvement past two by changing the approximating root by \(2\ell\).
The [converse on p. 25](https://arxiv.org/html/2404.14214v2#S3.SS1) starts with \(t+t^2\), dropping the coefficient \([h]\) of \(t\) present in the statement and the next line.
The expansion \(4(\ell^2+h\ell)\) verifies the statement with that coefficient.
The candidate retains it and proves the necessary implication for rational residues directly.
No converse from the source or stable reduction theorem is a premise.

The attribution in v14 should also identify [GP24 v2, §3.6, Definition 3.6.1 and Propositions 3.6.2–3.6.3, pp. 33–34](https://arxiv.org/pdf/2404.14214v2#page=33).
I checked the statements and truncation argument, including the hypothesis \(w(f)\ge2\) in the [HTML text](https://arxiv.org/html/2404.14214v2#S3.SS6).
In a scaled disk one can translate integrally to avoid a root at zero, then reverse the degree \(2k\) polynomial.
It has unit constant one, and the reversed monic polynomial part is exactly the truncation through degree \(k\).
A monic degree-\(k\) square-root approximation of precision at least two supplies the hypothesis after extension of constants.
Their optimality convention distinguishes equality at two from improvement beyond it.
It does not specify the quantitative preservation of every excess \(\delta\) in (4).
Their Lemma 3.6.9 on p. 36 has additional assumptions including \(w(f)<2\), so its scaling assertion is only a comparison.

For lines 222–242 I found no explicit attribution to Thomson's principle or the series and parallel laws.
I checked the title and [Levin and Peres, LP17, second edition, §9.4, printed pp. 120, 122–123, PDF pp. 136, 138–139](../../literature/pdf/LP17.pdf#page=136), including [Theorem 9.10, (9.21) and Remark 9.11](../../literature/pdf/LP17.pdf#page=138).
Identifying the equal-potential terminals gives a finite connected network with positive resistances after contracting the zero initial edge.
The one-vertex case is direct.
Each edge is counted once, with no factor \(1/2\).
The positive split in v14 shows that restricting terminal currents to probabilities leaves the minimum unchanged.
This is a new passage check of the local copy, beyond the [earlier partial access](../literature/LP17/readme.md#finite-conditional-resampling-attribution).
I also checked [Doyle and Snell, DS84, 5 July 2006 version, §1.3.5, pp. 52–54](../../literature/pdf/DS84.pdf#page=54) for the equivalent ordered-edge convention and the minimizing principle.

For (10) I verified [For19, arXiv:1806.10411v1, (1.7), p. 2](https://arxiv.org/pdf/1806.10411#page=2) and the [permutation proof in §2.2, p. 4](https://arxiv.org/pdf/1806.10411#page=4).
Only multilinearity and permutation invariance transfer from integration.
For lines 304–306 a further precise attribution is [Tao05, arXiv:math/0308286v6, proof of Lemma 1.3, (2), pp. 3–4](../../literature/pdf/Tao05--arxiv-v6.pdf#page=3).
I checked the integral factorization there.
Transposing and choosing an auxiliary prime larger than all the exponents matches that polynomial identity up to sign.
Symmetry follows from the two signs.
No Fourier nonvanishing assertion enters.
For the second pair proof I checked [Kou11 v2, Lemma 2.1(a), p. 3](../../literature/pdf/Kou11--arxiv-v2.pdf#page=3) and [Corollary 2.3 and its proof, pp. 4–5](../../literature/pdf/Kou11--arxiv-v2.pdf#page=5).
With \(z=1-D_2/D_1\) the quotient is \(D_1 V_{N-1}(z)\).
This is a formal algebraic identity.
Neither analytic convergence nor the two erroneous iteration displays in [the source notes](../literature/Kou11/readme.md) are used.

For local field background I checked [B. Conrad, Con26h, Theorem 6.4, p. 11](https://virtualmath1.stanford.edu/~conrad/248APage/handouts/ostrowski.pdf#page=11) for unique extension from the complete nontrivially valued \(\mathbb Q_p\), hence invariance under the local Galois group.
The [strong Hensel criterion, Con26e, Theorem 9.1, p. 18](../literature/Con26e/Yin_U001.md#con26e-u001) identifies the square-root step at \(1\) for \(X^2-(1+W)\) in the complete Gauss field when \(w_i(W)>2\varepsilon\), and simple lifting for \(X^2-13\) at three.
These locators would clarify lines 26, 218, 478 and 492.
The binomial proof also controls truncations at the endpoint where that criterion is unavailable.

I checked the mod-four statement in [Dim19 v1, Lemma 2.1, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3), the field and indexing of [BNZ22 v3, §2.2 and Corollary 2.3, pp. 4–6](../../literature/pdf/BNZ22.pdf#page=4), and the [formal rank](../literature/BR10/Yin_U002.md#formal-hankel-rank) and [PID conventions](../literature/Hun74/Yin_U005.md#hun74-u005).
I accept the established geometric and height inputs at statement and application depth.
For the smooth pointed characteristic-zero curve I used the [general Riemann–Roch and duality statement](../literature/The26b/Yin_U006.md#the26b-u006), [affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD) and the [pointed family](../literature/Mil86/Yin_U001.md#jacobian) and [polarization](../literature/Mil86/Yin_U001.md#polarization) evidence, checking also Milne's 12 June 2021 revision, Theorems 1.1, 5.1(a), 6.6 and 8.1.
For the abelian variety over \(\mathbb Q\) I checked [Sil24, Theorem 7.1(a)–(d), p. 38](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38) for continuity, additivity and principal divisors with the local logarithm rescaled to \(v_p(p)=1\).
I used [dJM14's normalization](../literature/dJM14/Yin_U001.md#normalization) and checked [Theorem 4.1 on p. 5 of v1](../../literature/pdf/dJM14--arxiv-v1.pdf#page=5) for arbitrary fixed places and rational points avoiding the divisor.
Theorem 4.2 alone has an extra restriction on the initial point.
I did not re-audit the original general theorems, establish priority or perform proof-assistant verification.

The additional attributions above have existing bibliography keys.
The responsible author can carry the missing references into the claim without changing the mathematics.
I found no missing inspection that leaves a theorem invocation unsupported.
The review index, source records and any changes to the candidate remain outside this single-file assignment.

### Dependency review comparison

After forming my findings I compared the relevant arguments and bindings of [R1497](Yin_R_G1497_v1.md#finding), [R1498](Yin_R_G1498_v1.md#finding), [R1521](Yin_R_G1521_v1.md#finding), [R1524](Yin_R_G1524_v1.md#finding), [R1525](Yin_R_G1525_v1.md#finding) and [R1528](Yin_R_G1528_v1.md#finding).
The v8, v10 and v11 bodies through the last proof sentence with one final LF match their review hashes.
The analogous v4, v5 and v9 bodies differ from the earlier hashes.
My scope for those inputs rests on the present arguments checked above, without presuming byte identity or extending an old finding to a change.
R1528's qualification on a strict discrepancy example concerns a different assertion from v11 (1).
The matching definition, contour permutation and C0860 comparisons are consistent with the relevant scopes of [R1535](Yin_R_G1535_v1.md#finding), [R1499](Yin_R_G1499_v1.md#finding), [R1076 v4](Yin_R_G1076_v4.md#pade-minimum-rank-whole) and [R1076 v7](Yin_R_G1076_v7.md#coprime-block-profile-whole).
None supplies the new stopping rule, minor bound or energy equality.
I found no circular dependence.
This finding covers no subsequent consumer or revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local formula](../../claims/Yin_C_G0858_v14.md#statement) | Entire fixed statement, hypotheses, conventions, algorithm, all primes, (1)–(3) and stated consequences. |
| [Finding](#finding) | [Stopping proof](../../claims/Yin_C_G0858_v14.md#disks) | All scaled valuations and completions, (4), propagation, strictness, (5) and both nonsquare tests. |
| [Finding](#finding) | [Separation and energy](../../claims/Yin_C_G0858_v14.md#boundary) | Termination, (6)–(8), all constants, signed masses, equality on branch roots and degeneracies. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0858_v14.md#residues) | Exact finite truncation, pole support, coefficient sign, all radii and (9). |
| [Finding](#finding) | [Arbitrary minors](../../claims/Yin_C_G0858_v14.md#minors) | (10), integral quotients, factorial cancellation, all occupancies and every finite loss in (2). |
| [Finding](#finding) | [Opposite estimate](../../claims/Yin_C_G0858_v14.md#norm) | Primitive truncation, degree cutoff, (11), (3), (12), both rank cases and full limit in (2). |
| [Finding](#finding) | [Best matching](../../claims/Yin_C_G0858_v14.md#matching) | Every inequality of (13), including the dyadic loss and zero case. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0858_v14.md#content) | (14), both support directions, divisibility, positivity and triangular gcd formula. |
| [Finding](#finding) | [Pair formulas](../../claims/Yin_C_G0858_v14.md#twins) | Odd and dyadic cases, (15), common depth, reciprocal ranks, second proof, descent and discriminant constant. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0858_v14.md#controls) | Both exact calculations, input checks, competing distances and fixed-input limits. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Same input, branch sign, primitive integer data, index set and determinant convention. |
| [Finding](#finding) | [Integral extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one square root with mod-four witness. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_G0858_v4.md#construction) | Dyadic levels one and two, congruence, full orbits, integral inverse and simple orders. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Only (3) at \(p=a=2\). |
| [Finding](#finding) | [Fixed-prime identity](../../claims/Yin_C_G0858_v4.md#hankel) | Definition and all inequalities and lower limits in (4) for this shifted germ. |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Normalized approximants, minimal recurrences, Smith counts, field criterion and both lower-limit arguments. |
| [Finding](#finding) | [Profile comparison](../../claims/Yin_C_G0858_v4.md#dyadic-profile) | Only (5)–(7) for the coefficient at the first two levels and shift zero. |
| [Finding](#finding) | [Matched residues](../../claims/Yin_C_G0858_v4.md#local-factors) | Squarefree lifting and depth identification for the comparison. |
| [Finding](#finding) | [Simple lifts](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Simple-root uniqueness and isometric residue permutation in the squarefree comparison. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0858_v5.md#scalar) | Fixed-prime square part of (1) with exponent two and degree twice the input degree. |
| [Finding](#finding) | [Gauss calculations](../../claims/Yin_C_G0858_v5.md#local) | Laurent valuation and averaging, including the individual-root estimate for the second pair proof. |
| [Finding](#finding) | [Derivative defect](../../claims/Yin_C_G0858_v5.md#finite) | Degree, precision and first-line slope of (6) for the fixed-prime upper bound. |
| [Finding](#finding) | [Rectangular sum](../../claims/Yin_C_G0858_v5.md#smith) | Only the fixed-prime Smith sum and transfer through the rank budget. |
| [Finding](#finding) | [Double cover](../../claims/Yin_C_G0858_v8.md#model) | Characteristic-zero charts, genus, direct images, divisors and sections for v11. |
| [Finding](#finding) | [Jet map](../../claims/Yin_C_G0858_v8.md#jets) | Restriction at the positive section in characteristic zero. |
| [Finding](#finding) | [Square projection](../../claims/Yin_C_G0858_v8.md#lifting) | Sign and shift of (3) and characteristic-zero theta membership. |
| [Finding](#finding) | [Theta translate](../../claims/Yin_C_G0858_v9.md#translate) | Symmetry, ampleness, exclusion of the origin and class at the multiples. |
| [Finding](#finding) | [Restriction in families](../../claims/Yin_C_G0858_v9.md#family) | Characteristic-zero base change and extension to the large twist used in v11. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Dual-number test for the degree-\((g-1)\) bundle, including genus one. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0858_v9.md#local) | Normalization at zero only. |
| [Finding](#finding) | [Fixed-place approximation](../../claims/Yin_C_G0858_v9.md#limit) | Torsion and nontorsion multiples off theta for each fixed place. |
| [Finding](#finding) | [Exterior identities](../../claims/Yin_C_G0858_v10.md#spaces) | Rational realization of (3)–(5), complementary minor and adjacent contractions. |
| [Finding](#finding) | [Full limit](../../claims/Yin_C_G0858_v11.md#statement) | Only (1) for the nonzero-index limit and discriminant bound at each fixed prime. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0858_v11.md#bundles) | Rigidification, evaluations and adjacent kernels. |
| [Finding](#finding) | [Finite-place frames](../../claims/Yin_C_G0858_v11.md#charts) | Compact pieces, periodic increments and (4). |
| [Finding](#finding) | [Determinant line](../../claims/Yin_C_G0858_v11.md#volume) | Recursion (5) through vanishing indices and quadratic coefficient. |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0858_v11.md#theta) | Restriction multiplicity, (6), jet factor and linear error. |
| [Finding](#finding) | [Individual limits](../../claims/Yin_C_G0858_v11.md#bounds) | Lines 174–179, fixed-place decay, infinite set, lower limit and bound. |
| [Finding](#finding) | [Matching convention](../../claims/Yin_C_G0858_v13.md#statement) | Definition at exponent one and place independence only. |
| [Finding](#finding) | [Contour comparison](../../claims/Yin_C_G0858_v6.md#contour) | Only the shifted evaluation and within-group permutation argument. |
| [Finding](#finding) | [Lifting comparison](../../claims/Yin_C_G0860_v8.md#argument) | Only the coprime-factor argument at (CB10)–(CB11). |
| [Finding](#finding) | [Cayley comparison](../../claims/Yin_C_G0860_v5.md#pade-integrality) | Only the power separation and error identities (P8)–(P9). |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithmic convention. |
| [Finding](#finding) | [Rank](../literature/BR10/Yin_U002.md#formal-hankel-rank) | One-letter field convention after shifting. |
| [Finding](#finding) | [PID invariants](../literature/Hun74/Yin_U005.md#hun74-u005) | Divisibility order of nonunit invariant factors. |
| [Finding](#finding) | [Hensel criterion](../literature/Con26e/Yin_U001.md#con26e-u001) | Complete field and strict derivative inequality for comparison. |
| [Finding](#finding) | [Duality](../literature/The26b/Yin_U006.md#the26b-u006) | Riemann–Roch and vanishing for the smooth characteristic-zero curve. |
| [Finding](#finding) | [Jacobian](../literature/Mil86/Yin_U001.md#jacobian) | Pointed universal family up to base twist. |
| [Finding](#finding) | [Polarization](../literature/Mil86/Yin_U001.md#polarization) | Effective divisor locus, irreducibility and ampleness. |
| [Finding](#finding) | [Height normalization](../literature/dJM14/Yin_U001.md#normalization) | One symmetric divisor and finite-place valuation scale. |
| [Finding](#finding) | [Approximation](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 at an arbitrary fixed finite place. |
