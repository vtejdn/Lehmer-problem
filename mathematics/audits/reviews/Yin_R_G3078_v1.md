---
author: Yin
---

# Optimal rates for Laurent tests on two classes of unit tuples

## Finding

At 2026-12-31T08:09 UTC I completed an independent review for Sheng Yin of the entire working version of [C1010 v9](../../claims/Yin_C_G1010_v9.md#statement), including both suprema, strictness, the equivalence and the final finite test.
The SHA-256 of the full file was `3E683012C5A7278C06180D7FE9B5D02BD35ABF65ED0066D4B1B826075F4AF4E5`.
I found no mathematical gap in (1), (2) or the stated consequences of (15).
The proof gives a test for each dimension and each rate strictly below the corresponding minimum.
It leaves the existence of a uniform positive rate open.

I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment identified the fixed input versions, their reported adoption and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories excluded.
I then checked the cited decisions, input reviews and recorded source evidence at the interfaces below.
I consulted no other review of v9, proposer discussion or defense.

### The two classes and the upper bound

The roots of the monic trace polynomial determine the unordered list of traces, and each quadratic $X^2-tX+1$ determines an inverse pair, including a double root at $t=\pm2$.
Thus every labeling over a given vector lies in the same signed permutation orbit.
Pairing opposite powers after division by $X^b$ gives an integral monic trace polynomial by the stated recurrence, and the reverse lift has leading and constant coefficients one.
These facts apply to reducible lifts as well.

Every signed collision gives the nonzero relation vector $n(\epsilon e_i-\epsilon'e_j)$, including $\pm2ne_i$ when the indices agree.
Torsion forces a collision of the two signs.
As a check on the converse, put $x=(3+\sqrt5)/2$ and take $(x,x^2,\ldots,x^b)$.
This tuple has integral traces by the recurrence at $x+x^{-1}=3$, and all the signed exponents remain distinct under every common power.
It has the relation $z_1=z_0^2$.
This separates the two tuple conditions even at integral coefficient vectors.

I checked the density step for an arbitrary prescribed class modulo $p^k$, including $p=2$ and classes giving multiple roots.
At four other primes greater than $4b$ the specified squarefree trace reductions avoid both branch values.
A generator in the field of size $q^e$ has orbit length $e$, and the split and nonsplit trace counts $(q-3)/2$ and $(q-1)/2$ suffice for the fourth prescription.
The congruences leave $c_1$ free in an infinite progression.
The lifted residue Frobenius permutes the separated reductions exactly as prescribed in the finite Galois splitting field.
The two long cycles imply double transitivity on pairs, so conjugates of the projected transposition generate the symmetric group.
The fourth element flips one pair, giving every individual flip by conjugation and hence the whole signed group.
Transitivity gives irreducibility, and $|c_1|>2b$ rules out torsion by conjugacy and the root sum.
Flipping one coordinate of a relation gives $z_i^{2a_i}=1$, proving independence and nonemptiness for both minima.

In the powered product each pair contributes $X^2-C_n(t)X+1$.
Separate trace degrees at most $n$ give integral coefficient polynomials of total degree at most $n$ by symmetric leading term subtraction.
Keeping all multiplicities multiplies the measure by $n$ even at collisions.
Each root subproduct has modulus at most $e^{nm(P_c)}$, and reflection of each exterior root preserves the circle modulus while giving leading modulus $e^{nm(P_c)}$.
Orthogonality then gives the lower squared coefficient bound in (3).
At zero measure the integral powered polynomials range over a finite set, forcing torsion for each nonzero root.
At $n=1$ the same coefficient bounds give finiteness below the measure of any eligible example, proving positive attainment.

The orbit product is nonzero in the Laurent domain and descends over the rationals by inversion and permutation invariance.
On the dense inputs condition 1 makes every factor integral, and the product is rational because the trace coefficients are integers.
Continuity at each prime therefore gives integral values on the entire integer lattice, including minimizing vectors outside the full group family.
All factors are nonzero at a minimizer by condition 2.
For a trace monomial the successive differences of its leading Laurent vector recover its exponents, and the first entry is its ordinary degree.
Consequently the largest such vector survives, so the exact degree equals the largest absolute Laurent exponent.
Independent choices on the unit circles fill the trace box $[-2,2]^b$, whose coefficient image is $K_b$, giving the norm identity.

Writing $s=|W_b|$ and $l=\deg D_*$ gives $l\le sL(H)$ and $\|D_*\|_{K_b}\le\|H\|_{\mathbb T^b}^s$.
For $l>0$ start with an exterior representative at the minimizer and replace it by $w^{-1}$ in the pullback, multiplying by $w^l$.
The resulting polynomial is nonzero at the interior evaluation point and satisfies $G(w)=w^{2l}G(1/w)$, excluding a nonzero constant.
The first disk bound is strict and the remaining bounds preserve it, with total cost $e^{l\lambda}$.
Thus $1\le |D_*(c)|<e^{sL(H)\lambda}\|H\|_{\mathbb T^b}^s$.
When $l=0$ the product is a nonzero integer constant, giving rate at most zero.
Conversely every admissible trace test pulls back with unchanged degree and norm and meets condition 1 by the integral trace representation.

### Common zeros and the finite exceptions

I checked the volume estimate using the scaled binomial basis, including integer values at negative arguments.
The absolute determinant of the triangular basis matrix is $\prod_{|\beta|\le k}\frac{R^{|\beta|}}{\beta!}$.
The slack coordinate gives average $k/(r+1)$ in each position, so convexity applied to $\log(a!)\ge a\log a-a$ bounds the geometric mean of the diagonal by $(e(r+1)R/k)^{kr/(r+1)}$.
A cube of side twice the $d_r$-th root of the determinant has mean translate count $2^{d_r}>1$.
A difference of two points of one translated lattice and the sum over $d_r$ monomials give precisely (4).

The $b$ original and $2b+1$ powered scalars all have modulus at most $4^b$ on $K_b$.
Each separate restriction therefore costs at most $Nk$ in degree and has norm at most $\delta$.
The list has $(3b+1)M^{2r}$ entries with repetitions, and a zero restriction causes no problem.
For fixed $b,\rho,r$, both $\log M/N$ and $\log(M+1)/N$ tend to $\rho$, while $\log(2d_r)/(Nk)$ tends to zero.
Choosing $\tau<\rho<\lambda$ and then $r$ with $r\rho/(r+1)>\tau$ leaves strict room for both inequalities in (5) at one sufficiently large $N$.

Outside the primes at most $M$, the divisors of $C$ and the prime divisors of the content of $CQ$, reduction of $Q$ is defined and nonzero.
For each scalar separately, simultaneous vanishing of the list gives vanishing on the full product of its digit sets because the digit vectors range independently.
If the scalar had $k+1$ distinct digit sums, successive univariate interpolation would contradict the separate degree bound.
For $p<M^2$ a collision already follows from counting.
The second digits of a colliding pair differ by a nonzero integer of absolute value below $M$, since equal second digits would force equal first digits.
Dividing, changing sign if necessary and reducing the fraction gives (7), with denominator invertible modulo $p$.

Any nonintegral representative for an original coefficient supplies a vanishing factor modulo $p$ which cannot vanish at an algebraic integer.
This branch works even if the same residue admits another representation.
Otherwise all original coefficients admit integral representatives in the finite box, giving one vector $c^0$.
The powered coefficients specialize modulo $p$ at this same vector because their polynomial coefficients are integral.
There are only finitely many triples of a box vector, a powered coefficient index and a reduced fraction in (7).
Excluding prime divisors of every nonzero difference $d a_{N,j}(c^0)-u$ over these triples forces every required congruence to be an equality.
Zero differences require no exclusion.
The integral powered values thus all have absolute value below $M$.

It is enough to treat every box vector satisfying these bounds, even if some never occur as common zeros.
The squared coefficient bound gives $e^{2Nm(P_{c^0})}\le(2b+1)M^2$, hence (8).
Every labeling over this vector consists of units and fails the chosen condition by minimality.
For $\mathcal D_b$ the proof chooses a signed collision so the relation excludes exactly the required type of equality.
For $\mathcal M_b$ any nonzero relation suffices.
The orbit product of the relation factors is nonzero as a formal Laurent polynomial and vanishes at $c^0$ by the identity labeling.
Grouping inverse powers and subtracting leading symmetric terms descends it over the integers, so it vanishes on the whole residue class modulo $p$.
Since every signed permutation preserves the chosen class, each relation factor is nonzero at every permitted tuple.
This proves both clauses of (6) with a single finite product and a single finite exceptional set.

### Division, nonvanishing and rate

After adjoining $q\nmid C$ to $S$, the moduli $q$ and the positive prime powers in $D_\ell$ are pairwise coprime.
Only primes up to $\ell+1$ can contribute.
Since $B_p(0)=1$, recursion gives its formal inverse over the integers.
Truncating below $h$ gives $A_p\equiv1$ through degree $h-1$, with degree at most $J\ell+h-1$ since $(p-1)e_p\le\ell$.
Thus coefficientwise congruences are compatible with the prescribed low terms of $A$.
Reduction of the combined residues modulo $qD_\ell$ gives the asserted coefficient bound even when the prime product is empty.

At an arbitrary integer vector a nonzero residue of one $G_i$ makes its factor in $B_p$ divisible by $p^{e_p}$ by the permutation of nonzero residues.
The truncated inverse evaluates integrally there and the coefficient congruence transfers this divisibility to $A(G)$.
At a common zero (6) supplies $p\mid U$ and $e_p\le\ell$ suffices.
These alternatives may vary with both the vector and the prime, so they prove divisibility of the full numerator at every vector.
For any algebraic unit tuple the $CG_i(c(z))$ are algebraic integers.
In every nonconstant term of $C^d A(G)$ the remaining power of $C$ is nonnegative and the coefficient contains $q$.
A zero would make $-C^d/q$ an algebraic integer, impossible since $q\nmid C$.
The same expansion over the integral Laurent ring gives constant nonzero reduction and content prime to $q$.
Only the factor $U$ requires the chosen tuple condition.

The factorial valuation sum is at most $\lfloor\ell/(p-1)\rfloor$, which is at most $\lfloor 2\ell/p\rfloor$.
Thus $\ell!$ loses at most $\ell\sum_{p\in S}\log p/(p-1)$ in the lower logarithmic bound for $D_\ell$, and $D_\ell$ divides $(2\ell)!$.
Even a very large fixed $S$ leaves $\log D_\ell/\ell$ tending to infinity.
The product costs at most $\ell[u+(K+J)d_0]$ in degree and $V^\ell$ from $U$, with $V>0$ by injectivity and the torus norm identity.
After division the constant term of $A$ costs $D_\ell^{-1}$ and every other term costs at most $q\delta^{K\ell}$.
The count $\binom{(K+J)\ell+J}{J}$ is polynomial in $\ell$ for fixed $J,K$.

In particular one can first fix the entire grid, $C,U,S,q$ and then choose an integer $K$ with
$$
K\bigl(\log(1/\delta)-\tau d_0\bigr)>\log V+\tau(u+Jd_0).
$$
The coefficient of $K$ is positive by (5).
Only now does one take $\ell$ large enough for $D_\ell^{-1}\le\delta^{K\ell}$ and for the logarithm of one plus $q$ times the monomial count to be smaller than $\ell$ times the strict margin.
This proves the required strict rate against the full degree upper bound.
Nonvanishing on a nonempty class excludes the zero polynomial, and integer values together with norm below one exclude a constant.
Each such test works simultaneously for the entire class, proving the lower bounds for both suprema.

### Passing to the full polynomial question

A positive gap applies to both minima since all competitors have positive total measure.
If the infimum is zero, the constant two and the coefficient bounds at measure at most $\log 2$ give attained minima through each degree and infinitely many strict decreases tending to zero.
Below $\log 2$ a minimizer has leading coefficient of modulus one and may be made monic.
Strict decrease rules out a removable zero root.
The nonzero constant term has modulus at most the multiplicative measure, hence modulus one.
Additivity rules out a proper factorization by producing a smaller positive competitor.
Smyth's strict threshold applies eventually to the monic irreducible minimizers, giving reciprocity and even degree since neither fixed point of inversion is possible.

If $L=\mathbb Q(\alpha^n)$ were properly contained in $F=\mathbb Q(\alpha)$, all extensions of each embedding of $L$ would give the same modulus on $\alpha$.
For $\gamma=N_{F/L}\alpha$ and each embedding $\eta$ of $L$, this gives $\sum_{\sigma\mid\eta}\log^+|\sigma\alpha|=\log^+|\eta\gamma|$.
Each embedding of $\mathbb Q(\gamma)$ occurs $[L:\mathbb Q(\gamma)]$ times.
The lower-degree unit $\gamma$ would therefore have positive total measure $m(P)/[L:\mathbb Q(\gamma)]\le m(P)$, contradicting strict decrease even at equality.
The powers of the $2b$ roots exhaust the conjugates of $\alpha^n$, so degree preservation forces distinctness for every common exponent and gives $\mathcal D_b$.
Minimality against all integer competitors gives equality with $\lambda_b(\mathcal D_b)$ along these dimensions.
This subsequence suffices to contradict a positive lower limit in (2).
Inclusion gives $R_b(\mathcal M_b)\ge R_b(\mathcal D_b)$ and leaves open the stronger independence requirement on shrinking records.

For (15), absence of a collision gives positivity and the coefficient bound gives $m(P_c)\le\sigma+\log(2b+1)/(2n_b)<2\sigma$ since $n_b\sigma\ge4b$.
At fixed $b,\sigma$ the original coefficients thus range over a finite box.
A gap exceeding $2\sigma$ rules out every such exception.
Conversely $b\log 4<2b\le n_b\sigma/2$ puts each shrinking record below $\sigma/2$ inside (15), with no collision in arbitrarily large dimensions.
The need for $\rho<\lambda$ in (8) remains essential to this construction.
Vanishing of the first unit class's rates in growing dimension would imply failure of the gap by (2).

### Source evidence and scope

The cited local evidence is sufficient at the uses checked.
Den09 supplies the Haar probability convention and its audit derives the root formula using Hay59 (1.2) after removing zeros at the origin.
Boundary zeros give integrable logarithms and zero correction, and the leading coefficient and multiplicities survive, including the empty root list.
I used the recorded finite field, splitting field, residue lift and Smyth statements at their indicated editions and hypotheses.
The symmetric polynomial, disk, coefficient and strict volume arguments are also supplied locally.
I did not re-audit the original publications or the unrelated parts of the input claims.
This finding covers the intermediate proof only and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v9 question](../../claims/Yin_C_G1010_v9.md#origin) | I checked the change in the domain of nonvanishing and the stated purpose of each factor. |
| [Finding](#finding) | [C1010 v9 statement](../../claims/Yin_C_G1010_v9.md#statement) | I checked the two classes, both universal conditions, both equalities in (1), strictness and (2). |
| [Finding](#finding) | [C1010 v9 minimum](../../claims/Yin_C_G1010_v9.md#minimum) | I checked the integral lifts, existence, power estimates and positive attainment. |
| [Finding](#finding) | [C1010 v9 upper bound](../../claims/Yin_C_G1010_v9.md#upper) | I checked the orbit product on every lattice vector, the constant case and strictness. |
| [Finding](#finding) | [C1010 v9 grid](../../claims/Yin_C_G1010_v9.md#grid) | I checked the scalar list, lattice estimate, ordinary degrees and both choices in (5). |
| [Finding](#finding) | [C1010 v9 residues](../../claims/Yin_C_G1010_v9.md#residues) | I checked the reduction of the entire grid, division by digit differences and both finite exclusions. |
| [Finding](#finding) | [C1010 v9 relations](../../claims/Yin_C_G1010_v9.md#relations) | I checked (8), both choices of relation, descent over the integers and specialization of (6). |
| [Finding](#finding) | [C1010 v9 divisor](../../claims/Yin_C_G1010_v9.md#divisor) | I checked truncation, coefficient congruences and pointwise divisibility for all integer vectors. |
| [Finding](#finding) | [C1010 v9 extra prime](../../claims/Yin_C_G1010_v9.md#units) | I checked clearing denominators on all unit tuples and the reduction after removing content. |
| [Finding](#finding) | [C1010 v9 rate](../../claims/Yin_C_G1010_v9.md#rate) | I checked the factorial bounds, all degree and norm costs, positivity of degree and the order in (11) through (14). |
| [Finding](#finding) | [C1010 v9 records](../../claims/Yin_C_G1010_v9.md#records) | I checked both implications in (2), subsequence sufficiency and the one-sided comparison of classes. |
| [Finding](#finding) | [C1010 v9 limits](../../claims/Yin_C_G1010_v9.md#limits) | I checked the separation used in (8), the finite test (15) and its uniform consequences. |
| [Finding](#finding) | [G0002 v1 common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and both alternatives on the unrestricted domain. |
| [Finding](#finding) | [G0001 v1 delegation context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I verified the locator for the continuation identified in the assignment. |
| [Finding](#finding) | [S74 question locator](../../strategies/Yin_S_G0074.md#independence) | I checked only the heading identifying the question cited in the opening of v9. |
| [Finding](#finding) | [C1010 v8 Laurent tests](../../claims/Yin_C_G1010_v8.md#statement) | I compared condition 1 and the rate with the earlier nonvanishing domain allowing nonunits. |
| [Finding](#finding) | [C1010 v8 specialization](../../claims/Yin_C_G1010_v8.md#specialization) | I checked that the use of rational units at one prime allows nonunits over the integers. |
| [Finding](#finding) | [C1010 v8 density](../../claims/Yin_C_G1010_v8.md#density) | I checked the four auxiliary primes, full group, independence and (3) using only condition 1. |
| [Finding](#finding) | [C1010 v8 adoption](../../claims/Yin_C_G1010_v8.md#decision-independent-coordinates) | I verified the selection of the density argument and the scope of the comparison. |
| [Finding](#finding) | [R3070 density evidence](Yin_R_G3070_v1.md#finding) | I checked the input review for the residue prescriptions and local integrality. |
| [Finding](#finding) | [C1010 v2 conventions](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace variables, ordinary degree and the powered sums in (6). |
| [Finding](#finding) | [C1010 v2 trace degree](../../claims/Yin_C_G1010_v2.md#roots) | I checked leading vectors, integral subtraction, torus norms and the strict disk estimate (8). |
| [Finding](#finding) | [C1010 v2 powering](../../claims/Yin_C_G1010_v2.md#powers) | I checked separate degrees, multiplicities and both coefficient estimates for real inputs. |
| [Finding](#finding) | [C1010 v2 lattice](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the binomial lattice, determinant average and strict volume estimate (10). |
| [Finding](#finding) | [C1010 v2 substitutions](../../claims/Yin_C_G1010_v2.md#grid) | I checked the individual affine restrictions and product grid before taking any sum of squares. |
| [Finding](#finding) | [C1010 v2 adoption](../../claims/Yin_C_G1010_v2.md#decision-optimal-rate) | I verified the selected arguments and the scope of the threshold used in v2. |
| [Finding](#finding) | [R3034 trace evidence](Yin_R_G3034_v1.md#finding) | I checked the prior coverage of (6), (8), (10) and the affine grid. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, the strict reciprocal threshold and power descent. |
| [Finding](#finding) | [C933 v35 adoption](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I verified inclusion of the record reduction in the selected decision. |
| [Finding](#finding) | [R1890 record evidence](Yin_R_G1890_v1.md#finding) | I checked the portion on strict decreases, reciprocity and the embedding count. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | The recorded v1 convention uses natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The audit derives the root sum after removing zero roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and the treatment of boundary zeros for the electronic edition. |
| [Finding](#finding) | [Mil22 symmetry](../literature/Mil22/readme.md#symmetric) | Theorem 5.36 covers both coefficient rings and the recorded leading term step. |
| [Finding](#finding) | [Mil22 conjugacy](../literature/Mil22/readme.md#finite-splitting-field) | The recorded characteristic zero statements identify the root orbit with the conjugates. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the field sizes, generator argument and Frobenius action used in the prescriptions. |
| [Finding](#finding) | [The26b U001 residue lift](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC and 09ED give the required surjection over the localized integers in the finite Galois extension. |
| [Finding](#finding) | [C984 v5 reductions](../../claims/Yin_C_G0984_v5.md#approximation) | I checked only the four squarefree reduction patterns reused in v8. |
| [Finding](#finding) | [C984 v5 signed action](../../claims/Yin_C_G0984_v5.md#group) | I checked the pair action and the element acting by one inversion. |
| [Finding](#finding) | [Smy08 U001 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | The root product and additivity agree with total logarithmic measure. |
| [Finding](#finding) | [C43 v2 Chebyshev convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | The DLMF 18.5.1 identity agrees with the recurrence after rescaling the trace. |
| [Finding](#finding) | [Sha23 disk estimate](../literature/Sha23/readme.md#polynomials) | The recorded polynomial factorization and interior maximum statements apply to the disk step. |
| [Finding](#finding) | [MV226 U001 coefficient bounds](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I compared the integer coefficient and Landau inequalities with the direct real argument in v2. |
| [Finding](#finding) | [C986 v7 differences](../../claims/Yin_C_G0986_v7.md#covering) | The binomial difference identity extracts the coordinate coefficients on the integer lattice. |
| [Finding](#finding) | [Fuk19 strict volume](../literature/Fuk19/readme.md#edition) | I checked the attribution for the strict translate argument to Section 1.3 of the Spring 2019 notes. |
| [Finding](#finding) | [C147 v227 translate count](../../claims/Yin_C_G0147_v227.md#lattice) | I compared only the strict volume reasoning in the proof of (8). |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of printed pages 169 through 175. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on page 169 applies to the monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 U001 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The endpoint qualification in the coefficient lemma leaves this threshold intact. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) for unit preservation, degree loss and embedding multiplicities. |
| [Finding](#finding) | [R515 norm evidence](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I used the self-review only for the stated scope of the embedding product. |
