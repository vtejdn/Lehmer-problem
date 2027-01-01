---
author: Yin
---

# Independent review of integral inverse branches with prescribed branch values

## Finding

I found no unresolved gap in the full statement and argument of [C1032 v4](../../claims/Yin_C_G1032_v4.md#statement) for the specified working file with SHA-256 `CFBC662A7DED3DAA2CC2ED6639D9C95567C8B9E5FCFE7EB3C6B5CD4416D1E904`.
The review took place at 2027-01-01T16:39 UTC for Sheng Yin.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the applicable fixed decisions, the cited source records and the supporting review passages, including the earlier norm calculation cited in the strict record argument.
I used no development dialogue, defenses or parallel candidates.
This finding covers the intermediate result, including its conditional application to shrinking records.
The realization of sufficiently many integral points remains open, and I make no Task decision.

### Normalized inverse and its two integrality tests

Over $K$ the two rational points determine the source coordinate up to a nonzero factor.
Multiplication by the initial derivative makes the new derivative one, since the zero at $i$ is simple.
The simple zero at infinity forces denominator degree $n$ and numerator degree $n-1$, giving $\deg A_i=n-2$ even for $n=2$.
The values at zero fix both constants and the coefficient recursion agrees with the analytic inverse at each embedding.
As $\operatorname{Frac}(D)=K$, the field $\mathcal F_D$ contains $K(X)$.
An invertible fractional linear change and its inverse are defined on the nonconstant series in $K((X))$, including when a denominator vanishes at the origin.
This proves invariance of field membership, while rescaling the series can change its linear coefficient.

Locally, put $Y=T_i(X)$ and $V=LY$ with $L=cb_nX$ as in the candidate.
Multiplication of the cleared equation by $L^{n-1}$ gives the stated monic equation for $V$ because $\deg(TA_i)<n$.
For $Y\in\mathcal F_D$ the first $n$ powers starting at one admit one common denominator $C$, and the equation propagates it to every power.
If $c_*$ is the first nonzero coefficient of $C$, then $v(c_*)+m v(V(0))\ge0$ for every positive $m$, forcing integrality of the constant term.
The binomial expansion and division by $X^m$ preserve the same denominator for powers of the shifted series.
Iteration gives integral $V$, so removing $X$ bounds all coefficient valuations of $Y$ below.

The minimum exists by discreteness and $Y'(0)=1$.
After dividing by a minimizing coefficient $b$, the nonzero reduction of $h=Y/b$ has positive order $q$.
Substitution multiplies orders of nonzero residue polynomials by $q$, so the reduced identity rules out either reduced polynomial vanishing alone.
Primitivity rules out both vanishing.
The order difference multiplied by $q$ is one, forcing $q=1$ and making $1/b$ a unit.
This checks the necessity of coefficient integrality at every residue characteristic without an unramifiedness assumption.

Compositional inversion of an integral series with linear coefficient one gives integral $A_i/B_i$ after division by the variable.
The Bézout identity bounds valuations for $1/B_i$ below.
Minimum valuations add because the two scaled reductions have nonzero product.
The constant terms one force both minima for $B_i$ and $1/B_i$ to be zero, hence both polynomials $B_i$ and $A_i$ are integral.
The converse recursion determines the next coefficient of $Y$ with multiplier one.
A global fraction gives local fractions everywhere, and coefficientwise intersection of the valuation rings gives global integrality.
Only primes dividing a common nonzero integer denominator can obstruct this test.
Restriction of a prime exponent from a finite extension multiplies it by a positive ramification index.
This proves ascent and descent at every prime above the given one and globally, with independence of $j$ following from field invariance in the common field.

### The field intersection and all projective fibres

The equation $R_i(Y)=X$ makes $Y$ transcendental over $K$.
For each nonconstant reduced $U/V$, coprimality rules out any nonunit factor independent of $X$ in $U(T)-XV(T)$.
Linearity in $X$ and primitivity over $K[X]$ give irreducibility over $K(X)$ and degree $\max(\deg U,\deg V)$.
In particular $[K(Y):K(X)]=n$.

For $Z\in K(Y)\setminus K(X)$ put $E'=K(X,Z)$ and $\ell=[K(Y):E']$.
Neither cross product has a factor in one variable alone, by linear independence of its numerator and denominator and their coprimality.
Interchanging variables negates each cross product, so the polynomial gcd has equal degrees and loses no factor on passing to $K(Y)[T]$.
No solution is a pole, and its image $X$ forces it to be transcendental over $K$.
Substitution thus identifies the common roots exactly with the images under $E'$-embeddings.
Separability for $R_i$ makes them simple, so the monic gcd is the minimal polynomial over $E'$ and both original degrees are $\ell$.
A nonconstant coefficient exists by transcendence and has rational function degree at most $\ell$ as a quotient of coefficients.
The tower law forces equality and gives $E'=K(J(Y))$ for that coefficient $J(Y)$.

For degree $m$ the derivative determinant $W=U'V-UV'$ is nonzero in characteristic zero and its top possible term of degree $2m-1$ cancels.
The reversed pair has determinant $-w^{2m-2}W(1/w)$, so infinity contributes $2m-2-\deg W$ even when it is a pole.
At any pole differentiating the reciprocal gives the same order $e-1$ as at a finite value.
This includes critical points at infinity of either factor in a decomposition.
If $\ell>1$, the outer factor $f$ in $R_i=f\circ J$ has degree $[E':K(X)]>1$, hence has a ramification point $a$.
The entire projective fibre of $J$ over $a$ maps to a single branch value of $R_i$ with local degrees multiplied by $e_f(a)\ge2$.
Simple branching would leave one point of $J$-degree one there, contradicting total multiplicity $\ell$.
Thus every such $Z$ generates $K(Y)$ over $K(X)$.
This proves both directions of (2) using (1) and $n>1$, including the stated sufficient condition on $F(Y)$.

### Branch values and a common system of paths

The degree hypothesis gives $d$ distinct conjugates in each powered list.
An overlap would equate the two orbits despite their different maximum moduli, since $\mu>0$.
Symmetry gives integral coefficients and $D_0(0)=1$.
Squarefreeness, $H(0)=0$ and the branching assumptions give exactly $2Nd$ finite nonzero branch values, each contributing one to $2n-2$.
Hence $n=Nd+1$, and extension of each embedding to algebraic points preserves these multiplicities.

For fixed $\sigma$ the labels are projective points of the same fibre before any individual normalization.
Disjoint local inverse charts exhaust each regular fibre, so transport along paths respects homotopy by subdivision.
At the unique double point a local square root of the unit reduces the map to a square, giving a transposition after transport back to zero.
Disjoint sectors and a fixed approach side per ray let all labels use the same paths.
Shrinking the circles by deformation accommodates every branch value inside the open disk of radius $e^t$.

The initially slit disk contracts to zero.
A fixed label reaches a simple preimage and its local inverse agrees on the connected disk slit outward from that branch value.
Continuation on overlapping disks along the next regular interval glues both sides.
At the next point the approach remains on the original side, so its original based permutation tests the same label.
The construction on other rays agrees on the initial domain.
Inversion sends the first moving point to the outermost moving reciprocal and places boundary points in the closed disk, also at $t=0$.
The only coordinate pole is $\sigma j$ over zero, where the section takes $\sigma i$.
This gives holomorphy including infinity.
Membership in a selected set requires movement by the common transposition, so at most two labels select any one point even if separately normalized series coincide.

### Shifted determinants and the capacity bounds

For each marked point the nonrational series $Y/X$ has coefficients $f_{k+1}$ and leading Hankel determinant of size $h$ equal to $\Delta_h$.
I checked the recurrence argument over $K$ as well.
Starting with a nonsingular size $m$ block, including size zero, the monic orthogonal polynomial $Q$ exists by linear algebra.
Vanishing of all subsequent moments of $Q$ would give rationality.
For first nonzero moment at index $q\ge m$, the mixed block with $Q,\ldots,X^{q-m}Q$ vanishes since its indices are below $q$.
Reversing columns of the new block gives a triangular matrix with that moment on its diagonal, proving nonsingularity at size $q+1$.

Deforming the contour to a large circle extracts $\sigma f_{k+1}$ from the coefficient of $z^{-1}$.
Expansion of the two Vandermonde determinants counts each determinant term $h!$ times.
The absolute bound has the squared distance product and prefactor $A_\Gamma^h/h!$ with fixed positive $A_\Gamma$.
Its prefactor contributes $o(h^2)$ to the logarithm and the transfinite diameter exponent is $h(h-1)$.
The normalized exterior map applied to $|w|=r>1$ gives a curve of capacity $r\operatorname{cap}K_{i,\sigma}(t)$.
Taking the limit superior first leaves no requirement of uniform contour bounds as $r$ decreases to one.
The nonzero indices are common to all embeddings for this point.
The absolute norm of each nonzero integral determinant is at least one, so the finite sum of the embedding bounds gives the lower inequality in (3), counting both complex embeddings in each pair.
Each point can use its own subsequence.

For one slit of logarithmic length $v\ge0$, the normalized Joukowski image removes an interval of length $2+e^v+e^{-v}$, giving the factor $\cosh^2(v/2)$.
On the common exterior the sum of the differences between the disk Green function and the individual Green functions dominates the corresponding difference for the union on the boundary.
At each boundary point one individual Green function vanishes there, and the other differences are nonnegative by comparison with the disk.
The differences extend harmonically at infinity, so the minimum principle gives the stated upper bound there.
If every length is zero or the collection is empty, the union with the disk is the disk itself.
This proves (3) with $v=(t+\log|p|)_+$, including neutral and contracting endpoints.

### Summation and substitution

Summing with multiplicity at most two gives (7) for $t\ge0$ and the first bound of (4) for $t>0$.
For $H=X^N$ each pair $(x,a)$ gives $N$ distinct points of the same log radius $a u_x/N$.
The roots of $p^N=x^a$ are simple for every $N$ since $x^a$ is nonzero and the field has characteristic zero.
Integrating the hyperbolic tangent bound yields $g(w)\le w_+^2/4$.
Using full squares cancels the mixed term by $\sum u_x=0$ and gives $Nd\,t^2-st+10E/N$ since $2^2+4^2=20$.
Using positive parts of $u_x$ instead gives $Nd\,t^2-(s-6\mu)t+10E_+/N$.
Both quadratics are nonnegative on the half-line, so their constrained minima give (5), including $s=0$ and $s\le6\mu$.
Reciprocity gives $E=2E_+$ and $E_+\le\mu^2$ follows by squaring the sum of nonnegative terms.

For each fixed $x,a$ the product of reciprocal moduli is $|\sigma h_N||x|^a$ by the constant and leading coefficients.
The entire root set is available at every embedding, allowing this grouping without any splitting hypothesis on $K$.
The mean log radius over embeddings and the $N$ points exceeds or equals $a u_x/N$ by the nonzero integral norm of $h_N$.
Monotonicity and convexity of $g$ give the first comparison between lists.
Integrating $g''(v)=1/(2\cosh^2(v/2))$ on the positive half-line gives the stated decreasing ratio $g(v)/v^2$.
Thus $N^2g(v/N)\ge g(v)$, including $v\le0$ by vanishing.
With $v=Nt+a u_x$ this compares $2N g(v/N)/t$ with $2g(v)/(Nt)$ in the required direction.
The rescaling ranges over all positive parameters, which verifies the optimization statement for the full lists only.

### Exact example

I checked the trace factorization and every displayed decimal comparison by rational arithmetic.
The quintic in C858 v20 takes the values $-1,3/32,-1,3,-1,159$ at its six test arguments.
Modulo two it has no linear factor and its remainder modulo $u^2+u+1$ is $u$, proving irreducibility.
Four real roots are inside $(-2,2)$ and one exceeds two.
The negative conjugate of $u^2-4$ excludes a square in the totally real quintic field, giving the degree-ten lift and the asserted signature.
Transitivity would carry any collision of equal positive powers of distinct conjugates to a collision involving the unique exterior root, impossible by modulus.

Translation by two gives coefficients $(-1,36,69,43,11,1)$ in ascending order.
At $1.1$ the value of $X^{-5}P(X)$ is $-10741979489/16105100000$.
At $a=1.1763$ the excess of $w$ over $0.02642$ is $961/294075000$.
At $w=0.02642$ the sum $36w+69w^2+43w^3$ exceeds one by $9515013923/125000000000000$.
The exponential truncation exceeds $a$ by $383/90000$, so $s^2<800/36<25$ for every monomial substitution.

For $N=1$ the choice $r=1.19<1.1^2$ removes both contracting terms, leaving sixteen neutral terms and two expanding terms.
The identity $g(\log y)=\log q(y)$ and monotonicity on $y\ge1$ give the claimed upper product.
The differences $1.6466-ra^2$ and $2.2784-1.6466^2/r$ are $187889/10^{10}$ and $111/29750000$.
The four successive squaring bounds have positive margins $23919/10^{10}$, $4839/625000000$, $159/9765625$ and $39/6250000$.
The three bounds on $q$ at $r,1.6466,2.2784$ have respective margins $71/11900000$, $3621/164660000$ and $263/3560000$.
The product of the final upper bounds equals $141571926753/10^{11}$, below $r^2$ by $38073247/10^{11}$.
Consequently $s\log r<4\log r$, giving the integer bound three.

### Scope of the record argument and sources

For measures at most $\log 2$, the coefficient bounds $2\binom ji$ in each bounded degree give attainment of the positive minimum.
Failure of the gap gives infinitely many strict drops tending to zero.
Below $\log 2$, the leading coefficient and nonzero constant have absolute value one, and deleting a zero root or taking a positive-measure proper factor would contradict strict decrease.
After a sign change the minimum is monic and irreducible.
Below Smyth's strict multiplicative threshold the minimum equals its reversal and has constant one.
If a power lowered the degree of a root $\alpha$, the extensions of each embedding of $L=\mathbb Q(\alpha^k)$ would have equal moduli on $\alpha$.
Their product gives the modulus of the relative norm $\gamma$, a unit of lower degree.
Counting each embedding of $\mathbb Q(\gamma)$ exactly $[L:\mathbb Q(\gamma)]$ times gives $m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0$, contradicting strict decrease even at equality with $\mu$.
Thus the required inputs on $P$ hold eventually.
For $H=X^N$, (5) gives $s/\sqrt d\le\sqrt{80}\,\mu$ uniformly in $N$ whenever the map and marked points exist.
The proposed lower count would imply $\mu\ge c/\sqrt{80}$ under those hypotheses.

I found the cited local source evidence adequate for these uses.
Den09 supplies the normalized integral and Hay59 supplies the centered Jensen formula after removal of zero roots.
Adding the interior corrections to the logarithm of the remaining constant term retains $\log|c|$ and all multiplicities, with integrable circle zeros contributing zero correction.
BGH21 supplies the prime ideal exponent convention.
Mil22 and For19 identify the field facts and integrated determinant identity proved locally.
I accepted the Dim19 capacity identities, the BNZ22 criterion and the Smy71 threshold at their recorded statement and applicability scopes.
I checked the local deductions independently, including the moment proof over $K$.
I did not re-audit the original source proofs or verify any construction realizing the hypothesized counts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G1032_v4.md#origin) | I checked how the common meridians and the number field comparison enter the inverse problem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1032_v4.md#statement) | I checked the full hypotheses, equivalences, quantifiers and bounds (1) through (5). |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1032_v4.md#coordinates) | I checked normalization, the two degrees, formal inversion and fractional linear invariance. |
| [Finding](#finding) | [Formal denominators](../../claims/Yin_C_G1032_v4.md#local) | I checked the monic rescaling, uniform denominator and reduction at every finite prime. |
| [Finding](#finding) | [Coefficient criterion](../../claims/Yin_C_G1032_v4.md#coefficients) | I checked necessity, sufficiency, extension, descent and independence of the second point. |
| [Finding](#finding) | [Intermediate fields](../../claims/Yin_C_G1032_v4.md#fields) | I checked the gcd, tower law, projective ramification count and both directions of (2). |
| [Finding](#finding) | [Branch count](../../claims/Yin_C_G1032_v4.md#count) | I checked disjoint powered lists, embedding invariance and the equality of degrees from ramification. |
| [Finding](#finding) | [Common paths](../../claims/Yin_C_G1032_v4.md#paths) | I checked transport, simultaneous choices of cuts, gluing, the pole and multiplicity bound (6). |
| [Finding](#finding) | [Norm comparison](../../claims/Yin_C_G1032_v4.md#determinants) | I checked nonvanishing, contour estimates, the order of limits and both bounds in (3). |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G1032_v4.md#sum) | I checked (7), the constrained quadratic minima and both constants in (5). |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1032_v4.md#substitution) | I checked the norm average, convexity and the comparison at the rescaled parameter. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G1032_v4.md#example) | I checked the polynomial identity, all rational inequalities and both integer bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1032_v4.md#limits) | I checked source roles, the strict record implication and the missing existence assumption. |
| [Finding](#finding) | [C1032 v1 context](../../claims/Yin_C_G1032_v1.md#statement) | I checked the earlier character restriction solely as context. |
| [Finding](#finding) | [C1032 v1 denominators](../../claims/Yin_C_G1032_v1.md#characters) | I checked the argument for extracting successive coefficients with one denominator. |
| [Finding](#finding) | [C1032 v1 norms](../../claims/Yin_C_G1032_v1.md#capacity) | I checked the common nonzero determinant indices and embedding weights for a fixed germ. |
| [Finding](#finding) | [C1032 v1 sources](../../claims/Yin_C_G1032_v1.md#limits) | I checked the recorded inspection scope of Dim19 and BNZ22 for the number field comparison. |
| [Finding](#finding) | [C1032 v2 context](../../claims/Yin_C_G1032_v2.md#statement) | I checked the two successive prime powers in the earlier character test solely as context. |
| [Finding](#finding) | [C1033 v2 lists](../../claims/Yin_C_G1033_v2.md#germs) | I checked the powered orbit separation using the two maximum moduli. |
| [Finding](#finding) | [C1033 v2 meridians](../../claims/Yin_C_G1033_v2.md#paths) | I checked the approach paths and successive extensions for collinear branch values. |
| [Finding](#finding) | [C1033 v2 moments](../../claims/Yin_C_G1033_v2.md#capacity) | I checked the moment recurrence and block argument over the given number field. |
| [Finding](#finding) | [C944 v11 orders](../../claims/Yin_C_G0944_v11.md#orders) | I checked (3) in both charts, allowing unequal degrees and ramification over infinity. |
| [Finding](#finding) | [C977 v1 parameter](../../claims/Yin_C_G0977_v1.md#parameter) | I checked the degree formula and generation from the symmetric gcd over the given number field. |
| [Finding](#finding) | [C855 v2 conventions](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the Dim19 transfinite diameter and exterior map normalizations. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1) and (SC2) for common disks and (SC6) and (SC7) for the shifted determinants. |
| [Finding](#finding) | [C858 v20 input](../../claims/Yin_C_G0858_v20.md#input) | I checked the quintic, the quadratic lift, the root signature and the degrees of positive powers. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction in (9) for all integer competitors. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) for degree loss, units and exact total measure with multiplicity. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original measure and the unrestricted gap as context for the conditional implication. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm in Section 1 of the first preprint version. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) on pages 3 and 4 with the boundary zero qualification. |
| [Finding](#finding) | [BGH21 valuation](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime ideal exponent in Section 2 of version five. |
| [Finding](#finding) | [For19 attribution](../literature/For19/readme.md#edition) | I checked the locator of (1.7) on page 2 for the integrated determinant expansion. |
| [Finding](#finding) | [Mil22 attribution](../literature/Mil22/readme.md#subfield) | I checked the Kea Books locators for Theorem 9.19 and Lemma 9.24. |
| [Finding](#finding) | [R1074 v1 on BNZ22](Yin_R_G1074_v1.md#hankel-all-place-whole) | I checked the field convention and the shifted indexing of Corollary 2.3 in Section 2.2 of version three. |
| [Finding](#finding) | [R1086 v1 on Dim19 and BNZ22](Yin_R_G1086_v1.md#original-source-checks-and-limits) | I checked the retained original readings for the capacity identities and eventual vanishing criterion. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on page 169 and positive reciprocity for the monic minimum. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the stated inspection scope and why the constant endpoint is inapplicable in the coefficient lemma. |
| [Finding](#finding) | [R515 v1 on norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review cited in C933 v35 for embedding multiplicities and degree loss. |
