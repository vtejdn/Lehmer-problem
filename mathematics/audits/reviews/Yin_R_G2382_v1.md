---
author: Yin
---

# Independent review of the degree and cost of a rational return

## Finding

I found no mathematical gap in (A), (4), either assertion of (5), or the consequence at $q=\lceil d/\mu\rceil$ in [C345 v1010](../../claims/Yin_C_G0345_v1010.md#statement) at the input scopes below.
The estimate in (A) permits unrestricted degrees, coefficients and varying $1\le j<q$.
The degree inequality in (5) holds throughout the small record range.
The comparison in (4) and the product bound in (5) use $q\mu\ge 2C_A\log(2d)$, including equality.
The argument leaves open the simultaneous construction of two returns of cost $o(\sqrt d)$ on a common subsequence.
This review concerns the intermediate claim only and makes no adoption or Task decision.

I completed the review at 2026-12-27T20:58 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 39,219-byte working file `mathematics/claims/Yin_C_G0345_v1010.md` at SHA-256 `B8FE2D65F258A70A3BA6DD5E58CBA195404F4C416DD0C55152223FD0904704D4`.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then compared the selected decisions, prior findings and local source evidence at the interfaces used below.

### The two sets of maps

The coefficient bounds at measure at most $\log 2$ give finitely many competitors in every bounded degree, so shrinking positive records force $d\to\infty$.
A zero root or a proper factorization would give a lower degree competitor of positive measure at most $\mu$.
Below $\log 2$ the nonzero constant coefficient is a unit, and below the strict Smyth threshold the irreducible monic polynomial is reciprocal.
No root is torsion since $\mu>0$.
For $K=\mathbb Q(\alpha)$, $L=\mathbb Q(\alpha^i)$ and $\gamma=\mathrm N_{K/L}\alpha$, all extensions of each embedding of $L$ agree in modulus on $\alpha$.
Summing positive logarithms therefore gives $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$ for this unit.
If $L$ were proper, strict decrease would exclude even equality of the two measures.
Thus all positive powers preserve the degree, inverse pairing has no fixed points, and $m(P_i)=i\mu$ counts all $d$ conjugates once.

A denominator zero at $x$ would leave the nonzero term $U(x)^d$ in the full pullback.
A return consequently gives the image $\beta^j$ for a conjugate $\beta$ of $\alpha$.
In C345 v1005 the torsion quotient classes here are singletons, since a torsion quotient would cause a collision under a positive power.
At the fixed logarithmic measure bound one, the independent alternating actions of v270 have block sizes tending to infinity.
If the image label differed, the alternating group on its block with the original label omitted when necessary would still be perfect and transitive on at least five letters.
The preimage fixing the original label acts on its two roots through a group of order at most two.
Its commutator subgroup still maps onto the alternating group and fixes $\alpha$, so some element would move $\beta^j$ while fixing $R(\alpha^q)$.
This proves the two possible images uniformly in $j,q,R$.
Reciprocity preserves the full product under interchanging the rows, hence also the positive content and the cost after deleting exactly one copy of $P_q$.
Conversely a prescribed image $y$ gives divisibility by monic division.

For $a<d$ evaluation on polynomials of degree at most $a$ is injective.
A nonzero vector common to $E_a$ and $yE_a$ therefore gives a quotient defined at $x$, and cancellation preserves its value.
The converse uses $y\ne0$.
At $a=d/2$ the dimensions sum to $d+2$ inside $K$, so the intersection is nonzero.
Irrationality of $y$ excludes degree zero.
This proves attainment of $1\le n_{q,j}\le d/2$ and shows that every return has degree at least this minimum.

### The integral kernel and the order at zero

In (6) equal monomial values give distinct coefficient positions.
The rational coordinate matrix has rank $t$ even after extension to the splitting field and multiplication by the invertible conjugate Vandermonde matrix.
Selecting $t$ independent rows preserves the kernel.
The lattice in that kernel has rank $m_\Lambda=N-t$ and is saturated, since division of an integral kernel vector by a prime stays in the kernel whenever the quotient is integral.
A dependence of basis columns modulo a prime would therefore give a lattice vector with nonintegral basis coordinates.
This proves primitivity of the list of maximal minors, including when $t<d$.

The blocks $[I\ D]$ and $\binom{-D}{I}$ give complementary minors up to sign, and the two changes of basis contribute one common scalar.
The local weight $e_v f_v/[E:\mathbb Q]$ cancels the $e_v$ in the valuation denominator, so the scalar contributes zero by (16) of C904 v275 applied to numerator and denominator and the archimedean norm identity.
The primitive minors have finite maximum one and Euclidean norm equal to the covolume at infinity.
Cauchy–Binet with conjugation gives the row volume for the evaluation matrix.
The product of row norms at infinity and of row maxima at finite places gives the logarithmic bound $t(aX+rY+\tfrac12\log N)$, since each fixed embedding has the same absolute heights and the infinite weights sum to one.
In the real span the inscribed cube in the unit ball gives $\lambda_1^{m_\Lambda}\le m_\Lambda^{m_\Lambda/2}\operatorname{covol}(\Lambda)$ by the successive minima bound.
Converting to the sum of absolute coefficients costs $\sqrt N$ and gives exactly (6).

In (7) the source is $P_j$ and the mean root height is $Y$, possibly unbounded.
Averaging $\log|U-\xi V|$ over unit $\xi$ gives $\log\mathcal M$ by the linear factor formula.
The bounded positive part and continuous finite mean justify the exchange of circle integrals, giving monotonicity of $H$ and $H(s)\ge\log\mathcal M(0)\ge0$.
A temporary row interchange preserves the pair maximum and the reciprocal pullback.
For the first nonparallel index $g$, the determinant $\Delta=U(0)V_g-V(0)U_g$ is a nonzero integer.
The finite place estimate of v919 uses coefficient minima bounded by the valuation of $\Delta$, with pairwise minima bounded by valuations of root differences using a unit coefficient of the second row whenever a minimum is positive.
Integrating the counts and their ordered pairs gives the content bound used in v1003, also for $|\Delta|=1$.
At $gs\le1$, Jensen gives $\log|\Delta|\le2H(s)+\log 2+1$.
The discriminant upper bound in v1003 then permits absorption of $H(s)/4$ with an error $O(1+Y)$.
The leading term of $V/U-V(0)/U(0)$ is $\Delta z^g/U(0)^2$, so the normalized first derivative polynomial has leading coefficient $\Delta$ at order $g$.
Its mean log modulus is at least $-gs$, and differentiating $1-\beta V/U$ gives the stated identity with the minus sign.
This verifies v1003 (6) with $k=1,L=2,J=g$ at every required depth.
Its (10) bounds the content and $H(1/g)$, and (12) supplies the remaining depths since $\log(1/(gs))\le\log(1/s)$.
Monotonicity handles $s\ge1/g$.
The later presentation threshold in v1003 is unnecessary here.

In the restored orientation the product at zero is a nonzero integer by irrationality and coprimality.
The ordered discriminant gives mean $p_i$ at most $\log 2+2Y$ and at most $d/4$ bad rows.
The negative sum of their initial logarithms is bounded above by the signed sum on the good rows, which costs $O(dB)$ by (7).
The difference $A_i-A_l$ isolates $V$, and $y_l A_i-y_i A_l$ isolates $U$, covering either row attaining $\mathcal M$.
Minimality of the selected normalized ratio gives $|A_i|/(\lambda_i\mathcal M)\ge e^{-p_{i i_*}}$ for every other good index.
Symmetry then bounds their normalized sum by $p_{i_*}$.
The finite tie rule is measurable and all the polynomial logarithms are integrable, proving (9).

Failure of an absolute constant and cutoff gives (10) by choosing increasing trial constants and decreasing cutoffs.
Writing $m_0=\min(n,d)$, the inequalities $1\le B/X=o(m_0)$ imply $k\to\infty$, $k=o(m_0)$ and $B/(kX)\to0$ even after flooring.
Hence $k+r=o(d)$, $rk\le2d$ and $rB=o(dX)$.
Since $2d<k(r+1)\le2d+k$, (6) has $t/(N-t)\le1$ and gives $L=o(dX)$ using $Y<X$ and $\log(2d)=o(dX)$.
If substitution killed $F$, clearing the top power of $V$ forces $V$ to divide the leading coefficient in $w$ by coprimality with $U$.
Descending division would give the factor $Vw-U$ of $z$-degree $n$, impossible since $k-1<n$.
This also covers constant $V$ and coincident monomial values in the rectangle.

The nonzero $G$ is divisible by $P_q$, which survives removal of $z^J$ because $P_q(0)=1$.
The sum of $\log^+(1/|\beta|)$ over the roots of $P_q$ is $dX$ since their product has modulus one.
Moving to depth $s$ loses at most $ds$ from those roots and exactly $Js$ from the initial monomial.
The remaining initial coefficient is a nonzero integer.
The upper bound follows term by term after multiplication by $V^r$, giving (11).
At $s_0=\min(1,X/4)$ we have $s_0\ge1/d$ eventually even if $X\to0$, since $dX/\log(2d)\to\infty$.
Thus (7) gives $H(s_0)=O(B)$ and (11) forces $Js_0\ge dX/2$, whence $J\ge2d$.

### The common derivative bound

For each sign the integer pair at zero gives $|V_c(0)|^2=U(0)^2+V(0)^2\ge1$.
At the common radius avoiding zeros, $\max(|A_i|,|V_c|)\le2\lambda_i\mathcal M$ and $H(\tau)\le H(s/4)$.
The absolute difference of the two logarithms equals twice their maximum minus their sum.
Jensen bounds both the mean absolute difference and the combined zero weights by $B_{ic}$.
The initial product in (8) gives $\sum_{i,c} B_{ic}\ll B_s'=d(1+Y+H(s/4))$, allowing individual initial values to be small.

Removing the interior zeros and poles by disc factors leaves a logarithm holomorphic on a neighborhood of the closed scaled disc with the same real boundary data.
For $5s/12\le u-\tau\le s$ the differentiated kernel has angular mean of its modulus $2v/(1-v^2)=O(1/s)$, so integration in $u$ costs an absolute constant.
For $|\eta|<1/4$ both distances in the disc factor are bounded below since $v\ge e^{-1}$.
For the other factors the far angular integral costs $O(s\int_s^\pi t^{-2}\,dt)=O(1)$.
On $|\theta|<s$ the second distance is $\gg s$ and the reciprocal first distance integrates to $O(s)$ over the rectangle in $v,\theta$ by the planar integral of the inverse radius and the area outside the radius $s$ disc.
The Jacobian is bounded since $|dv/du|=v$.
The numerator costs at most $2\log(1/|\eta|)$, so (14) holds even across a zero or pole radius.

A lift within $4vs$ for $v<1/16$ costs at least $5s/12$ in Jensen weight.
Counting each zero modulo a period gives $O(B_s'/s)$ intervals of angular probability $O(vs)$ each.
Each point in the area integral occurs for angular probability $O(s)$, canceling the factor $1/s$ in $Q_\theta$.
Integrating the distance tail and applying concavity to $Q_\theta$ bounds both logarithmic means by $O(\log(2B_s'))$.
The exceptional angles form a finite set at each fixed depth.

The discs used in the mean estimate reach at most $2\delta_\theta$ from the center and avoid all lifted zeros.
They give the simultaneous bound $O(sQ_\theta/\delta_\theta^2)$ for the logarithmic derivatives.
Conjugating $\partial=-d/dw$ by multiplication by $Z_{ic}$ gives $\partial+R_{ic}$.
Cauchy's formula on each loss of radius $\delta_\theta/k$ therefore charges at most $J^{-1}(k/\delta_\theta+CsQ_\theta/\delta_\theta^2)$ per application.
The common majorant is at least one for $Js\le1$ and bounds order $a$ by its $a$th power, including order zero.
This proves both parts of (12) without a separate term depending on the degree of the map.

### Differentiation and iteration

The two squared moduli $|1+c y_i|^2$ average to $1+|y_i|^2$.
Fixing a maximizing sign for each index gives $|w_{ic}|\le1$ and $w_c-w_{ic}=Z_{ic}/(1+c y_i)$.
The identity $1-cw_c=V/V_c$ gives $F_c(z,w_c)=G/V_c^r$ as rational functions.
The quotient rule introduces one further denominator factor per step.
Since $\partial V_c$ vanishes at zero, step $l$ multiplies the coefficient of order $J$ by $V_c(0)(J-l)$ and creates no lower term.
After normalization each $1-l/J$ is at least $1/2$.
Jensen and $Js\le1$ now give (15) for each sign.

The change of coordinate and the expansion about $w_{ic}$ each cost at most $2^r$ in length.
The Euler factors annihilate every $z^a$ with $0\le a<k$, removing the part constant in $w-w_{ic}$.
After moving $z^a$ to the left the scalar choices cost $|a-l|/J\le1$.
For $h$ remaining factors there are at most $(h+1)^k$ paths, including multiplicities.
Each path has derivative orders totaling at most $k$, so (12) costs at most $D_s^k$ for the entire product.
Keeping one factor $|A_i|/\lambda_i$ leaves $r+k-1$ factors each bounded by $2\mathcal M$ after clearing denominators.
This gives (16) with logarithmic coefficient cost at most $L+(3r+k)\log2+k\log(r+1)$.

Taking logarithms of (16) gives the signed upper bound $\Phi_c+k\log D_s-\log\lambda_i$ for the proximity.
For each used sign a single fixed index bounds the negative part of $\Phi_c$ by $\log2+k\log D_s$.
All the means exist by (12), (15) and integrability of the polynomial logarithms.
The identity $(\Phi_c)_+=\Phi_c+(\Phi_c)_-$ then controls its positive mean.
Summing over at most two signs accommodates the moving closest index, with coefficient $2(r+k)/d$ on $H(s)$ in addition to the bad rows' quarter.

Using $\log(1+Y+H(s/4))\le Y+H(s/4)$ gives (18), since $k,r\le d$ eventually and $Y\le B$.
On one tail $k+r=o(d)$ allows absorption of the current mean and leaves a coefficient at most $1/2$ on the next mean.
At $s=4^{-u}/J$ the same polynomials work and $\log(1/(Js))=u\log4$.
For each fixed pair the remainder is at most $2^{-v}H(0)\to0$ and $\sum u2^{-u}$ converges.
Taking this limit first proves (19) without any uniform bound on $H(0)$ or $\log J$.
At $s=1/J$ the lower bound is at least $dX-3/2$.
In the upper bound $rL/d=o(dX)$ by $r=o(d)$, $r^2/d=o(dX)$ by $rB=o(dX)$ and $B\ge1$, and $rk\log(2d)/d\le2\log(2d)=o(dX)$.
Together with $L+rB=o(dX)$ this contradicts (11) since $dX\to\infty$.
This proves (A) with a single absolute constant and cutoff.

### The two extrema and the composition

In v1009 the relative charge uses $d_q=d_j=d$ here and the same primitive quotient with multiplicities.
Its bounded $X$ contradiction uses divergence in v1006, and the remaining sequence has $X\to\infty$ and $b=o(X)$.
The forward implication of v1007 then gives four distinct exponents $0,K,N,N+K$ with nonzero rational coefficients at the original nontorsion $\alpha$.
C901 v620 excludes this with unrestricted dilation.
The upper bound follows from $M\le\mathcal H(R)+Y+\log2$ and $Y<X$.
This verifies (20) at the reviewed input scope.
Gauss's lemma makes $T/P_q$ primitive, so $b>0$ excludes a constant quotient.
A degree one map would give $\deg T\le d$ and force just such a quotient.

After fixing $C_A$ and taking $C_0=2C_A$, one can decrease $\kappa$ to meet all the input cutoffs independently of $j,q,R$.
At $q\mu\ge C_0\log(2d)$ the logarithmic term of (A) costs at most $X/2$, and $B\le(1+2/c_*)b$.
Absorbing $X/2$ gives $b\ge\min(n,d)X/(2C_A(1+2/c_*))$.
Since $\min(n,d)\ge n_{q,j}$, every return satisfies $b\gg n_{q,j}X$.
Combining this with $b\ge c_*$ and taking the infimum yields the stronger lower bound $b_{q,j}^*\gg1+n_{q,j}X$.
For $q\mu\le C_A\log(2d)$ the logarithmic term of (A) already covers $X$.

For $a=n_{q,j}\le d/8$, the minimizing pair admits $d/(8a)\le l=\lfloor d/(4a)\rfloor\le d/(4a)$.
In C904 v279 the enlarged box has exponents $0,\ldots,d-1$, the dimension of the multiple space is $d-2la$, and both row cost coefficients are $d$.
The two values are nonzero, the projective value height is $Y$, and joint primitivity kills the finite coefficient contribution.
With $1-2la/d\ge1/2$, (4) there gives $\mathcal H(R)\ll Y+a(X+\log(2d)/d)\ll aX$ at the stated threshold.

For $n_{q,j}>d/8$, (6) at $a=\lfloor3d/4\rfloor,r=1$ has $N>3d/2$ and $t/(N-t)\le2$.
If either $A(x)$ or $D(x)$ vanished, both polynomials would vanish identically by $a<d$ and $y\ne0$.
Irrationality of $y$ forces a nonconstant quotient.
After reduction the common polynomial multiplier is integral, since a prime in its least denominator would annihilate both rows modulo that prime after multiplication by a nonzero reduced polynomial.
Joint primitivity excludes this and $D(x)\ne0$ preserves the value.
The multiplier has nonnegative total measure, so the resulting pair costs at most $\log\ell(F)\ll dX+\log(2d)\ll n_{q,j}X$ in joint height.
Applying (20) to the constructed returns proves the upper bound of (4) without assuming that any return realizes the cost infimum.

The maps $f$ and $g$ have defined images of degree $d>1$ and are nonconstant.
Composition of their reduced homogeneous pairs preserves absence of common projective zeros, giving the product of degrees even if the original expressions for $f,g$ cancel factors.
A fixed point $x$ of degree $d$ forces identity if the product plus one is less than $d$, by clearing the denominator and comparing the numerator degree with $d$.
Then $g$ would be Möbius from exponent $q+j$ to $q$, excluded throughout the small record range.
This proves the first inequality of (5).
Each minimum $n$ satisfies $n+1\le2n$, so the degree inequality gives $n_{q,j}n_{q+j,j}\ge(d-1)/4$.
The cost threshold passes from $q$ to $q+j$ and the lower bounds for the infima themselves give the asserted product.
For $j=1$ and $q=\lceil d/\mu\rceil$, both heights are at least one and $q\mu\ge d$ eventually exceeds the threshold.
Taking the larger cost gives the stated $\sqrt d$ lower bound on the same input.

### Source evidence and revision correspondence

I found the local source evidence sufficient for these uses.
I used Den09 v1 §1, pp. 1–2 for Haar probability and integrability and Smy08 v2, pp. 322–323, (1)–(5) for the explicit root product and the division by degree.
The reciprocal threshold uses Smy71, p. 169, at $e^\mu<\theta_0$.
I used BGH21 v5 §2, p. 4 for the valuation conventions, Kni14 v3 (1) and Corollary 8 with conjugation for complex minors, and Hen02 Theorem 1.3 for a full rank lattice in its span.
Hay59, Part I §1.2, centered corollary (1.2) allows integrable boundary zeros of zero radial weight.
The CGHR23 §4 inspection in R1610 identifies the differentiated Poisson–Jensen method.
The uniform estimates for the complex quotients follow from the integrations in v1010.

I matched the mathematical prefixes of C933 v35, C345 v993, v995, v1003, v1005 and C904 v275, v279 to the working digests in their selected findings.
For v1009, restoring the line break and twelve spaces after the escaped space before the relation sum in the definition of $\lambda_*$ reproduces the 10,476 bytes and SHA-256 recorded in R2373.
The join leaves the coefficient and exponent conditions unchanged.
Omitting the added Mah64 attribution sentence in memory likewise reproduces the 20,208-byte digest input of R1610 for v919.
The current v929 prefix differs from the digest in R1808.
Its decision records the clarification of the root product attribution, which I checked against the current source passage and the qualification in R1808.
I verified the complementary minors and evaluation bounds directly on the current text and make no claim of byte identity for v929.

I used the earlier fixed results at their reviewed scopes and checked their applications here.
In particular the Ope26u arithmetic Jacobian input has statement and applicability evidence, with the reported challenge comparison covering the final higher abc theorem.
The two Ser26 Witt steps retain the reported external kernel checks and the assumed correspondence between the pinned source and the solution export.
The reference traversal in J218 supplies no type check.
I did not reopen external originals, reprove the earlier group and arithmetic results, repeat the external checks or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0345_v1010.md#origin) | I checked how the question about one deleted copy leads to the degree estimate and the two returns. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1010.md#statement) | I checked (1)–(5), (A), both extrema, unrestricted parameters and the common cutoff. |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0345_v1010.md#images) | I checked norm descent, power degrees, the two image labels, inversion and the finite dimensional intersection. |
| [Finding](#finding) | [Integral rectangle](../../claims/Yin_C_G0345_v1010.md#rectangle) | I checked (6) at the actual rank with repeated values, primitive minors, all places and the short vector. |
| [Finding](#finding) | [Interior circles](../../claims/Yin_C_G0345_v1010.md#interior) | I checked (7)–(9), the first derivative, content, the signed bad sum and the measurable closest good index. |
| [Finding](#finding) | [Order at zero](../../claims/Yin_C_G0345_v1010.md#contact) | I checked (10)–(11), floors, nonvanishing under substitution, multiplicities and the lower bound on $J$. |
| [Finding](#finding) | [Derivative estimates](../../claims/Yin_C_G0345_v1010.md#derivatives) | I checked (12)–(14), both denominators, the annular singularities, the common discs and each derivative order. |
| [Finding](#finding) | [The two denominators](../../claims/Yin_C_G0345_v1010.md#charts) | I checked (15)–(16), the leading coefficient, the annihilation, the lengths and the total derivative order. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v1010.md#iteration) | I checked (17)–(19), both signs, absorption, the order of limits and the contradiction in (11). |
| [Finding](#finding) | [Minimum and infimum](../../claims/Yin_C_G0345_v1010.md#minimum) | I checked (20), both degree ranges, integrality after reduction and the inclusive cost threshold. |
| [Finding](#finding) | [Composition](../../claims/Yin_C_G0345_v1010.md#composition) | I checked the defined values, degree product, fixed point argument, scope of the threshold and ceiling example. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1010.md#limits) | I checked the single deletion, small exponent range, inherited evidence and the simultaneous upper bounds still required. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked bounded degree finiteness, the strict drop, irreducibility, reciprocity and the extension count in the norm. |
| [Finding](#finding) | [C345 v919 normalization](../../claims/Yin_C_G0345_v919.md#pullback) | I checked both primitive normalizations, the endpoint columns, the pole exclusion and multiplicities. |
| [Finding](#finding) | [C345 v919 first determinant](../../claims/Yin_C_G0345_v919.md#first-determinant) | I checked the finite valuation estimate (2) used by v1003 without an upper bound on the source measure. |
| [Finding](#finding) | [C345 v919 decision](../../claims/Yin_C_G0345_v919.md#decision-complete-pullback) | I checked the recorded discriminant attribution added after review. |
| [Finding](#finding) | [C345 v1005 image statement](../../claims/Yin_C_G0345_v1005.md#statement) | I checked the simultaneous quantifiers in (1) and the specialization to powers preserving degree. |
| [Finding](#finding) | [C345 v1005 image argument](../../claims/Yin_C_G0345_v1005.md#labels) | I checked the stabilizer action when each torsion quotient class is a singleton. |
| [Finding](#finding) | [C345 v270 label blocks](../../claims/Yin_C_G0345_v270.md#statement) | I checked the independent alternating actions at ceiling one and the diverging block size in the image argument. |
| [Finding](#finding) | [C345 v929 minors](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the complementary signs and the single scalar under changes of bases. |
| [Finding](#finding) | [C345 v929 evaluation](../../claims/Yin_C_G0345_v929.md#evaluation) | I checked the selected rows and the product formula calculation adapted to the two powers. |
| [Finding](#finding) | [C345 v929 source passage](../../claims/Yin_C_G0345_v929.md#sources) | I checked the current distinction between the integral and the explicit root formula. |
| [Finding](#finding) | [C345 v929 decision](../../claims/Yin_C_G0345_v929.md#decision-moving-sections) | I checked the recorded citation clarification and the selected determinant and evaluation arguments. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16), ramification, residue weights and passage to a quotient of algebraic integers. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | I checked the finite maximum, Euclidean exterior norm and height of complementary spaces. |
| [Finding](#finding) | [C345 v993 circle means](../../claims/Yin_C_G0345_v993.md#common) | I checked positivity, continuity and monotonicity of the pair mean, allowing a row interchange. |
| [Finding](#finding) | [C345 v993 annulus](../../claims/Yin_C_G0345_v993.md#annulus) | I checked the differentiated kernel and the two distance integrals before summation. |
| [Finding](#finding) | [C345 v993 common discs](../../claims/Yin_C_G0345_v993.md#circle) | I checked the common lift count, area integration and cost per Cauchy step. |
| [Finding](#finding) | [C345 v995 individual bounds](../../claims/Yin_C_G0345_v995.md#local) | I checked the dependence on the two initial values and the individual Jensen bounds in (11). |
| [Finding](#finding) | [C345 v1003 source parameters](../../claims/Yin_C_G0345_v1003.md#statement) | I checked the monic unit hypotheses, the definitions of $M,Y,B$ and the unrestricted upper bound. |
| [Finding](#finding) | [C345 v1003 distances](../../claims/Yin_C_G0345_v1003.md#distances) | I checked the ordered discriminant, the fixed exceptional fraction and separation from the closest good row. |
| [Finding](#finding) | [C345 v1003 local estimates](../../claims/Yin_C_G0345_v1003.md#local) | I checked (5)–(7) with mean $Y$ retained and the first derivative polynomial at every smaller depth. |
| [Finding](#finding) | [C345 v1003 initial bounds](../../claims/Yin_C_G0345_v1003.md#first) | I checked the content absorption and the iteration to (10) at the first nonparallel coefficient. |
| [Finding](#finding) | [C345 v1003 fixed rows](../../claims/Yin_C_G0345_v1003.md#rows) | I checked the signed initial sum, the single moving index and (11)–(12) before the presentation threshold. |
| [Finding](#finding) | [C345 v1009 cost statement](../../claims/Yin_C_G0345_v1009.md#statement) | I checked the primitive quotient, the absolute constants and the absence of degree or exponent restrictions. |
| [Finding](#finding) | [C345 v1009 relative charge](../../claims/Yin_C_G0345_v1009.md#relative) | I checked both ranges in the contradiction proving (5) there. |
| [Finding](#finding) | [C345 v1009 upper charge](../../claims/Yin_C_G0345_v1009.md#inverse) | I checked the unconditional upper bound with $M=b+X$ and $Y<X$. |
| [Finding](#finding) | [C345 v1009 degree exclusion](../../claims/Yin_C_G0345_v1009.md#fibres) | I checked positivity of the cost and exclusion of degree one at the ordered pair of exponents $q,q+j$. |
| [Finding](#finding) | [C345 v1009 evidence limits](../../claims/Yin_C_G0345_v1009.md#limits) | I checked the scope of the single deletion and the inherited verification limits. |
| [Finding](#finding) | [C345 v1009 decision](../../claims/Yin_C_G0345_v1009.md#decision-uniform-cost-outside-one-power) | I checked the selected arguments, R2373 and the documented join in the length definition. |
| [Finding](#finding) | [C345 v1006 bounded range](../../claims/Yin_C_G0345_v1006.md#statement) | I checked the divergence used when $X$ stays bounded in v1009. |
| [Finding](#finding) | [C345 v1007 large range](../../claims/Yin_C_G0345_v1007.md#statement) | I checked the forward hypotheses and the cleared four terms on the same input. |
| [Finding](#finding) | [C901 v620 factor bound](../../claims/Yin_C_G0901_v620.md#statement) | I checked applicability to the original nontorsion root with unrestricted coefficients and exponents. |
| [Finding](#finding) | [C904 v279 height bound](../../claims/Yin_C_G0904_v279.md#statement) | I checked the exact one variable inequality (4) and the normalization of the pair and value. |
| [Finding](#finding) | [C904 v279 evaluation kernel](../../claims/Yin_C_G0904_v279.md#linear) | I checked the enlarged box and the dimension of the space of common polynomial multiples. |
| [Finding](#finding) | [C904 v279 row costs](../../claims/Yin_C_G0904_v279.md#rows) | I checked both coefficients in (3) for a pair of rows. |
| [Finding](#finding) | [C904 v279 one variable](../../claims/Yin_C_G0904_v279.md#one) | I checked the power basis, degree restriction and error after division by $ld$. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, total logarithmic measure and integrable circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the explicit root product, multiplicities, leading coefficient and degree divisor in absolute height. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocal threshold in the record argument. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the fractional ideal exponent, normalized valuation and extension weights. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the transpose convention and the conjugation needed for the Gram determinant. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 in the real lattice span and the inscribed cube constant. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered (1.2), the boundary case and the initial monomial correction. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the Jacobian statement and the separate final theorem comparison. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the reported kernel evidence, the source correspondence assumption and the limits of reference traversal. |
| [Finding](#finding) | [R1610 sources](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | I checked the CGHR23 §4 attribution on pp. 154–155 and the scope of the uniform estimate. |
| [Finding](#finding) | [R1610](Yin_R_G1610_v1.md#finding) | I compared the normalization and content coverage and checked the digest before the Mah64 addition. |
| [Finding](#finding) | [R1808](Yin_R_G1808_v1.md#finding) | I compared the determinant and evaluation coverage and the qualification of the Den09 citation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and norm descent coverage for C933 v35. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I compared the local degree and norm calculation for C904 v275 (16). |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I compared the finite height estimate and the one variable substitution in C904 v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I compared the power basis and both coefficients in the one variable error. |
| [Finding](#finding) | [R2326](Yin_R_G2326_v1.md#finding) | I compared the annular and simultaneous disc estimates of C345 v993. |
| [Finding](#finding) | [R2330](Yin_R_G2330_v1.md#finding) | I compared the individual logarithmic and derivative estimates of C345 v995. |
| [Finding](#finding) | [R2346](Yin_R_G2346_v1.md#finding) | I compared the content, the two iterations and their unconditional range in C345 v1003. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I compared the image identification and the group input for C345 v1005. |
| [Finding](#finding) | [R2373](Yin_R_G2373_v1.md#finding) | I checked coverage of the relative charge, upper estimate, Möbius exclusion, working digest and inherited evidence. |
