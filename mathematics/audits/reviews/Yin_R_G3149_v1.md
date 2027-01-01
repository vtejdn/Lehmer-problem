---
author: Yin
---

# Independent review of the square root bound for polynomial changes of a trace

## Finding

At 2027-01-01T03:27 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1019_v9.md#statement) or any argument of C1019 v9 for Sheng Yin.
The proof gives (1) with absolute constants, its truncated form, the positive gap under the hypotheses of (2) including the surviving pole extension, and the simultaneous record estimates in (3) with the stated refinement and real coefficient variant.
I checked the entire working file `mathematics/claims/Yin_C_G1019_v9.md` at SHA-256 `95FEE7D6E2F13A87526D09B3215EBF380FB3C73CA03DD753BF685EC4C37C2F06`.
This finding concerns this intermediate result only.
The existence of a suitable change on arbitrary shrinking records remains outside the conclusion.

I worked as a fresh isolated agent with no role in developing the proof.
I received the fixed candidate, the mathematical scope and review instructions from the responsible main agent.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, source evidence and prior findings at the interfaces below.
I used no development dialogue, author defenses or prior verdict on this candidate.

### The circle estimate and the signed change of radius

For a polynomial of degree $a$ with leading coefficient $c$, the lift has degree $2a$ and both its leading and constant coefficients equal $c$, including when $a=0$.
Each trace root $y$ supplies the quadratic $z^2-yz+1$ with its full multiplicity.
Thus $\mu=\sum_{Q(y)=0}\rho(y)\ge0$ and the leading coefficient of $B$ contributes $\log|\operatorname{lc}(B)|$ to its own measure.
All logarithms of nonzero rational functions used on the circle have integrable singularities by factorization, even at a double lift of an endpoint.
In particular $J$ is finite before either scale is chosen.
For $Q=X^2-2$ and $Q=X$ with $B=-M$ and $M>2$, the lifts of $Q$ have all roots on the circle, $F$ has only real roots and $|Q(x)|\le2$, verifying the two excluded degrees.

Subtracting the logarithmic derivatives of $F$ and $B$ gives numerator $Q'B-QB'$ over $FB$.
The same numerator over $QF$ gives the derivative difference for $Q$ and $F$, so $U_1=UB/Q$ almost everywhere.
The term $(N-b)/X$ at infinity excludes an identically zero difference.
For each lift, the exterior and reflected interior sums in C345 v902 have positive real part in the disk when nonempty.
For a sum $V$ of mass $m$ at zero, the mean value property applied to $\Re\sqrt V$ and Fatou's lemma bound the boundary half moment by $\sqrt{2m}$.
Subadditivity with degree bound $2N$, the factor two from changing the normalization to $N$, and the constant $\deg A/N\le1$ give absolute bounds for the half moments of $U,U_1$.
This also covers constant $B$.
Integrating $\log^+|B/Q|\le\log^+|U_1|+\log^-|U|$ gives (4) because $\int\log|1-z^2|\,d\nu=0$ and $\log^-|U|=\log^+|U|-\log|U|$.

After cancellation every pole is simple with residue equal to a multiplicity difference.
Write $p\le k$ for the number of poles other than the marked real ones.
Each failed pairing between consecutive marks requires its own intervening real pole, and the other gaps contain a zero by the opposite infinite limits.
Including a possible last mark leaves at most $2p+1$ unpaired poles in total.
There is exactly one fewer unpaired zero by the order at infinity, so $\#\mathcal U\le4k+1$ even with no marks or with multiple zeros.
Integrating $(Z-x)^{-2}$ along each disjoint paired interval and bounding by the integral of $|Z-x|^{-2}$ over the real line gives (6).

For $|z_0|=e^{-w}$ the two linear factors of $v_w-u$, followed by division by $z_0$, give mean $\rho(u)+\max(-w,-\rho(u))+w=\max(w,\rho(u))$.
This holds also when a zero lies on the displaced circle.
The increment $(w-\rho(u))_+$ rises from zero to $w$, stays constant on $[-2,2]$ and falls to zero on the real axis.
The sum of absolute differences across the disjoint pairs is bounded by its variation $2w$.
Each remaining signed factor costs at most $w$, giving (7) with bound $(4k+3)w$.

### Displacing the two evaluation points

At either point the absolute imaginary part is between $2\Delta$ and $6\Delta$.
All the real root terms have the same imaginary sign at that point, and each nearby occurrence contributes at least $2/((C_0+5)^2\Delta)$ in that direction.
Thus one may take $c_1=2c_0/(C_0+5)^2$.
The normalized disk mean of a reciprocal distance is at most $9/\Delta$ by integrating over distances below $\Delta$ and bounding the rest by $1/\Delta$.
The sum of absolute contributions for the two points and all exceptional occurrences has mean at most $18k/\Delta$, including roots of $B$ shared with $F$.
Taking $\eta\le c_1/144$ bounds the probability of losing half the real contribution at either point by $1/4$.

Reflection preserves $|D_0|$ since all its zeros and poles are real.
For $0<\theta<\pi$ the path in one half plane costs at most
$$
 \pi\left(\log\!\big(6(1+t/\sin\theta)\big)+5/6+\log 3\right)
$$
in absolute log modulus by (6).
For an unpaired factor, normalization by $\Delta$ cancels the scale exactly in the symmetric log difference.
For $0<r\le10$ the two translated absolute logarithms have bounded means by local area integrability on a fixed disk, and $|\log r|\le\log 10+\log(10/r)$.
For $r>10$ the product gives $1-h^2/(Z-u)^2$ after division, with the subtracted term of modulus at most $(4.5/r)^2$.
The absolute log modulus is therefore $O(r^{-2})$ for either exponent sign.
A second application of the mean bound to the sum of absolute differences excludes at most another quarter of the disk.
The remaining choices give (10) by averaging the two signed logarithms, with the same constant factor $(N-b)/N$ on both sides.
This is a pointwise lower bound and needs no measurable choice of $h$.

For a nearest parameter $\phi$, the chord length is at most $2|Z-u|$.
The two sine factors in the cosine difference bound it below by an absolute multiple of $(\sin\theta+\sinh w)|\theta-\phi|$, using concavity and $|\theta-\phi|\le\pi$.
For $w\le1$ one has $\Delta/t\ll\sin\theta+w$, and for $w\ge1$ one has $\Delta/t\le4\sinh w$.
Consequently $r\gg|\theta-\phi|/t$ in both regimes.
The decreasing function $L(r)$ in (10) has integral $30$ on the positive half line, so its parameter integral is $O(t)$ per occurrence, including a nearest endpoint.
Also $\Delta/t\le4e^w$ and $\log(1+1/\sin\theta)$ is integrable.
Conjugation supplies the other half of the mean.
The losses in (10) and (7) are thus $O(1+w+(k+1)t+(k+1)w)$, giving (8) since $t\le w$.

### The coarse count and the angular count

At order $j=b+1$ the change disappears and the coefficient of $X^i$ in $Q$ for $i\ge j$ is scaled by $\binom ij/\binom Nj$ and moved to degree $i-j$.
The normalized derivative is monic and the sum of its absolute coefficient values is at most $\prod_y(1+|y|)\le3^N e^\mu$.
Its ordinary logarithmic measure is at most $N\log3+\mu$, so the chosen $w=32(1+\mu/N)$ puts at most $N/16$ roots outside the disk of radius $e^w$.
On each open exterior ray differentiation preserves one fewer occurrence at each repeated root and gives a new root between distinct neighbors.
Iterating loses at most $j$ per ray.
With $k\le N/16$ the closed interval therefore contains at least $13N/16-2\ge N/8$ real occurrences, already for $N=3$.
Here $|Z|+e^w\le3\Delta$, so fixing $\kappa_1\le\min(1/16,\eta(1/8,3))$ gives (11) since $(k+1)/N\le1$.

Write $L=1+\mu+J$ as in (12).
The pointwise bound $\max(|F|,|B|)\le2\max(|Q|,|B|)$ gives $\int\max(g_F,g_B)\,d\nu\le L$.
Both signed means are nonnegative by monicity of $F$ and the hypothesis on $B$.
The identity $|g_F-g_B|=2\max(g_F,g_B)-g_F-g_B$ yields (12) even when the two polynomials have common factors.
This is where control of the denominator's signed mean is needed.

The second difference on a Fourier mode gives $4\sin^2(na/2)$ times that mode, hence multiplier $|n|$ with the stated kernel.
Splitting the integral at $w$ with numerator $O(\min(1,a^2/w^2))$ gives $O(1/w)$ uniformly in the translate.
For each lift root $\beta$ the factor expansion with $\gamma=1/\beta$ gives coefficient $-e^{-u_\beta|n|-in\phi_\beta}/(2|n|)$ at $n\ne0$, including the square summable radial limit on the boundary.
Pairing against the smooth test gives twice the logarithmic pairing equal to the sum of the mean of $\psi$ minus its Poisson value for each root.
This verifies the sign and factor $2\deg A$ in (13), including an empty root list.
The multiplier derivative is $-\mathcal P_u\Lambda$, and summability for the smooth test and positivity of the probability kernel bound the displacement error by $u\|\Lambda\psi\|_\infty$.

Subtracting the identity for $B$ leaves its nonnegative Poisson sum on the lower bound side for $F$, with error $O(L/w)$ by (12).
Only the list for $F$ needs radial displacement, costing another $O(L/w)$ since its root product has modulus one and $\sum u_\beta=2m(F^\sharp)$.
At most $2s$ samples come from nonreal roots.
Both lifts of an exterior or endpoint real root have arguments outside the support, and at most one direction per interior occurrence can contribute.
The bump has mass comparable to $w$ even at either end of the parameter interval, giving (14) since $N-b\ge15N/16$.
For $|\phi-\theta|\le w$, the real cosine difference is $O(w\sin\theta+w^2)$ and the complex displacement costs $O(w^2+w\sin\theta)$, so the distance bound remains valid at both endpoints.

### Closing the estimate

After fixing the bump and the coarse constants, choose $K$ so $C_4/K^2<c_2/4$.
For $w=K\sqrt{L/N}>1/10$ one has $N<100K^2 L\ll1+\mu+k$ by (11).
Multiplying by $k/N\le1$ bounds $k$ by a constant times $1+\mu+k^2/N$ and (11) applies again.
For $w\le1/10$, choose $\epsilon\le c_2/8$ also below the threshold of (8) for $c_0=c_2/2$ and the fixed distance constant in (14).
If $k>\epsilon Nw$, then $L<k^2/(\epsilon^2K^2N)$.
Otherwise the two losses in (14) cost at most $c_2Nw/2$, giving (8).
Now $J\le C+C'k\sqrt{L/N}$ and the last term is at most $L/2+(C')^2k^2/(2N)$.
Moving $J/2$ to the left proves (1), including $k=0$.
For $k>\kappa_1N$, truncation costs at most $N<k^2/(\kappa_1^2N)$.
The constants are independent of the coefficients, multiplicities and degrees.

### Integer changes and strict records

The finite coefficient maxima of the original integral pair $(B^\sharp,P)$ are one because $P$ is monic.
On the circle the monomial factors have modulus one, so the joint height before cancellation is exactly $\mu+J$.
When $\mu\le1$ and $N\ge(A_0/\kappa_1)^2$, the size condition in (2) bounds this by a constant depending only on $A_0$.
Every pole is finite and nonzero since $2b<2N$ and $P(0)=1$.
A surviving pole means the multiplicity in $P$ strictly exceeds the multiplicity in $B^\sharp$.
Its monic integral minimal polynomial then divides the reduced denominator over $\mathbb Q$, even if the numerator also vanishes there.
Thus (1) of C904 v309 applies with one embedding and parameter $b=1$ in that claim, independently of the degree of the change here.
Its (3) and Kronecker's criterion give a positive gap for the nontorsion divisor.
The remaining integral factor has nonnegative measure.
The case $\mu>1$ is immediate, and at bounded degree the coefficient bound $2\binom di$ at measure at most $\log 2$ gives finiteness.
An off-circle root as in (2) is a nontorsion pole.
Centering an even reciprocal product gives an integral combination of $1$ and $z^j+z^{-j}$, which are integral polynomials in $x$ by the recurrence $S_0=2$, $S_1=x$, $S_{j+1}=xS_j-S_{j-1}$.
The highest term preserves monicity, and cyclotomic padding adds zero measure with the degree, intersections and pole condition tested on the padded input.

On shrinking strict records the same finiteness forces $d\to\infty$.
Strict decrease excludes a proper positive-measure factor and a removable zero, and the bound below $\log 2$ gives a unit constant term.
Smyth's threshold applies once $e^\mu$ is below the real root greater than one of $X^3-X-1$.
Reciprocity and the absence of roots $\pm1$ then give the monic integral trace representation of degree $N=d/2$.
If $E=\mathbb Q(\alpha^j)$ were proper in $\mathbb Q(\alpha)$, all extensions of a given embedding of $E$ would give equal moduli on $\alpha$.
The relative norm $\gamma$ would have lower degree and positive total measure $\mu/[E:\mathbb Q(\gamma)]\le\mu$, contradicting strict decrease even at equality.

Irreducibility and $\deg B^\sharp=2b<d$ give the full set of surviving roots and a nonzero integral resultant.
Every embedding fixes the numerator, whose span is $2b$ because its constant coefficient is nonzero.
Thus $I=J$, $\rho=1$ and $q=2b/d<1$ in C904 v333.
At penalty three its (2) and (11) give
$$
 4J\ge 2\mathcal E(h_3)+(3-q)\delta_3-(1+q)\mu
       \ge \tfrac23 X_3-2\mu .
$$
Here the normalized log resultant is nonnegative, $X_3\asymp G$ and the short determinant in C933 v226 is precisely $\gamma_{2d}=d^{-1}\log\det(V^*V)-2\mu$.
Its even auxiliary integer is asymptotic to $(2/\mu)^{1/3}$, giving $G\gg\mu^{-1/3}$.
These estimates give $J\gg G$ on a common tail for all the integral changes.

For the upper bound in C1019 v7, the first $d$ columns $A_0$ of the evaluation matrix $A$ have squared determinant modulus $|\operatorname{disc}P|\ge1$.
Writing $A_0^{-1}A=(I,C)$, the relation $AV=0$ and the unit triangular bottom block of $V$ give $\det(V^*V)=\det(I+C^*C)=\det(AA^*)/|\det A_0|^2$.
The product of squared row norms is at most $(2d)^d e^{(4d-2)\mu}$, giving $G\le\log(2d)+(2-2/d)\mu$.
Hence $\min(J,N)\gg G\to\infty$, so the truncated estimate absorbs the bounded $1+\mu$ and yields $k\gg\sqrt{N\min(J,N)}\gg\sqrt{NG}$.
Taking the square root of the growth bound for $G$ gives the exponent $-1/6$ in (3).
For real $B$ the assumed $J\ge cG$ supplies the needed input with dependence on $c$.

### Source completeness and review limits

I found the local source evidence sufficient for these uses.
Den09 supplies the Haar normalization and Hay59 supplies the centered Jensen formula after removal of monomials at zero, including integrability at boundary zeros.
The disk kernel agrees with ABR01 and the Fourier calculations are explicit.
The use of Smy08 concerns a nonzero irreducible monic divisor, the use of Smy71 concerns the strict threshold, and the determinant uses Mat96 with multiplicities one.
The earlier level and polynomial change estimates explain the comparisons in the introduction, and the earlier circle test explains the single interval calculation.
Their size and multiplicity restrictions do not enter (1).

I checked the selected proved decisions and matched the SHA-256 digests of the eight direct Claim inputs through their last mathematical prose newlines to the indicated independent findings.
I also checked the supporting interfaces for the sparse presentation, bounded length divisor, fixed penalty and short determinant at their recorded scope.
In particular the divisor gap in C904 v309 inherits the use of the first assertion of ND26, Hexagon 2612.05226v1, Theorem A over the rationals through C345 v1004.
This retains the external kernel checks and correspondence of the export to the pinned Ser26 source described there.
I relied on the local inspections and fixed reviews for those inputs and performed no new source proof audit, compilation or kernel verification.
This review makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v9 context](../../claims/Yin_C_G1019_v9.md#origin) | I checked the roles of the constant level and polynomial change comparisons. |
| [Finding](#finding) | [C1019 v9 statement](../../claims/Yin_C_G1019_v9.md#statement) | I checked the hypotheses, degrees, exceptional examples, truncation, pole extension, padding and all quantifiers of (1) through (3). |
| [Finding](#finding) | [C1019 v9 derivatives](../../claims/Yin_C_G1019_v9.md#derivative) | I checked the rational identity, half moments, sine normalization and signed estimate (4). |
| [Finding](#finding) | [C1019 v9 interlacing](../../claims/Yin_C_G1019_v9.md#interlacing) | I checked multiplicity cancellation, the unpaired count, (5) and (6), the displaced means and the variation bound (7). |
| [Finding](#finding) | [C1019 v9 ellipse](../../claims/Yin_C_G1019_v9.md#ellipse) | I checked (8) through (10), both signs, the joint disk estimates and uniform parameter integrals at both scales. |
| [Finding](#finding) | [C1019 v9 coarse count](../../claims/Yin_C_G1019_v9.md#coarse) | I checked derivative normalization, both exterior rays and (11) down to degree three. |
| [Finding](#finding) | [C1019 v9 angular count](../../claims/Yin_C_G1019_v9.md#angles) | I checked (12) through (14), subtraction of the denominator, both endpoints and the distance bound. |
| [Finding](#finding) | [C1019 v9 scale choice](../../claims/Yin_C_G1019_v9.md#choice) | I checked the order of the constants, both size splits, absorption and truncation. |
| [Finding](#finding) | [C1019 v9 arithmetic](../../claims/Yin_C_G1019_v9.md#arithmetic) | I checked height before cancellation, pole divisibility, the gap, the determinant bounds and simultaneous record conclusions. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability normalization in Section 1 of the first preprint version. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula in Part I, Section 1.2, (1.2) and the boundary zero convention. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked (5) for arbitrary polynomials of degree at most twice the trace degree. |
| [Finding](#finding) | [C345 v901](../../claims/Yin_C_G0345_v901.md#boundary) | I checked the two boundary sums for roots inside, on and outside the circle. |
| [Finding](#finding) | [C147 v201](../../claims/Yin_C_G0147_v201.md#transform) | I checked the positive real part square root estimate used for the half moment. |
| [Finding](#finding) | [C917 v140](../../claims/Yin_C_G0917_v140.md#circle) | I checked only the smooth second difference kernel and the uniform bump estimate. |
| [Finding](#finding) | [C917 v130](../../claims/Yin_C_G0917_v130.md#linear) | I checked (5) for a single factor, its reflected parameter and the boundary limit. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk probability on printed pages 12–15, formulas 1.15–1.16. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height and (1) through (3) for one rational divisor and one embedding. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#sparse) | I checked divisibility by the reduced denominator with common factors allowed. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the primitive rational row and application of the bounded length theorem. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the count and height bounds for a presentation over the original field. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the normalization of the initial rows and the height of their minors. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the rank contradiction and the resulting short relation for the univariate pair. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for a primitive nontorsion divisor of a parent of bounded length. |
| [Finding](#finding) | [C345 v1004 source scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked which assertion of Theorem A and which external verification assumptions enter the gap. |
| [Finding](#finding) | [C345 v1004 measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the application of the positive measure bound to the whole multiple. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker criterion on printed page 322 for the minimal polynomial of a surviving pole. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked bounded degree finiteness, (9), irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible unit. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection and the endpoint qualification. |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#statement) | I checked the bounded span result with integral numerator, all roots active and identical conjugates. |
| [Finding](#finding) | [C904 v333 resultant](../../claims/Yin_C_G0904_v333.md#mixed) | I checked the leading coefficient, the sign of the degree loss and nonvanishing in (8). |
| [Finding](#finding) | [C904 v333 products](../../claims/Yin_C_G0904_v333.md#products) | I checked (2) with the full orbit and a nonnegative normalized log resultant. |
| [Finding](#finding) | [C904 v333 penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked (11) at penalty three with span ratio below one. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked the density cap and energy and mean conventions. |
| [Finding](#finding) | [C933 v212 comparison](../../claims/Yin_C_G0933_v212.md#records) | I checked (7) for a fixed penalty greater than one on the record tail. |
| [Finding](#finding) | [C933 v226](../../claims/Yin_C_G0933_v226.md#records) | I checked the Gram length, normalization and first bound in (3). |
| [Finding](#finding) | [C933 v226 determinant input](../../claims/Yin_C_G0933_v226.md#lengths) | I checked the invocation of the bound at twice the degree. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#statement) | I checked the hypotheses and arithmetic parameters of (7). |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#linear) | I checked the lower bound for the mean from (7) using the increment bounded by the mean. |
| [Finding](#finding) | [C1019 v7 determinant](../../claims/Yin_C_G1019_v7.md#gram) | I checked the complementary blocks, discriminant, row norms and the upper bound for the same determinant. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the simple root case of Lemma 4 on printed page 417. |
| [Finding](#finding) | [C345 v955 level estimate](../../claims/Yin_C_G0345_v955.md#statement) | I checked the constant level comparison only. |
| [Finding](#finding) | [C345 v955 moments](../../claims/Yin_C_G0345_v955.md#moments) | I checked the exponential moment description of the earlier real gap test. |
| [Finding](#finding) | [C1019 v7 comparison](../../claims/Yin_C_G1019_v7.md#statement) | I checked the earlier degree and multiplicity restrictions for the comparison. |
| [Finding](#finding) | [C1019 v7 derivatives](../../claims/Yin_C_G1019_v7.md#sublevel) | I checked the description of the earlier high derivative after exceptional pole removal. |
| [Finding](#finding) | [C1019 v8 circle test](../../claims/Yin_C_G1019_v8.md#long) | I checked the correspondence of the test with (9) through (11) there. |
| [Finding](#finding) | [R1493](Yin_R_G1493_v1.md#finding) | I verified coverage of the derivative half moment in C345 v902. |
| [Finding](#finding) | [R1739](Yin_R_G1739_v1.md#finding) | I verified coverage of the circle kernel in C917 v140. |
| [Finding](#finding) | [R1728](Yin_R_G1728_v1.md#finding) | I verified coverage of the reflected linear factor in C917 v130. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I verified coverage of the rational divisor gap and its source limits in C904 v309. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified coverage of the strict minimum and norm descent in C933 v35. |
| [Finding](#finding) | [R2938](Yin_R_G2938_v1.md#finding) | I verified coverage of the bounded span and fixed penalty estimates in C904 v333. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | I verified coverage of the record determinant comparison in C933 v226. |
| [Finding](#finding) | [R3140](Yin_R_G3140_v1.md#finding) | I verified coverage of the complementary determinants in C1019 v7. |
| [Finding](#finding) | [R3141](Yin_R_G3141_v1.md#finding) | I verified coverage of the short determinant normalization in C1019 v7. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I verified coverage of the divisor theorem and its assembled evidence in C345 v1004. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I verified coverage of the height and short relation in C904 v284. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | I verified coverage of the fixed penalty comparison in C933 v212. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I verified coverage of the prediction bound in C933 v181. |
