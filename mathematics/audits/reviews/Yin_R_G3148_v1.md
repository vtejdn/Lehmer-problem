---
author: Yin
---

# Independent review of the square root bound for polynomial changes of a trace

## Finding

At 2027-01-01T03:31 UTC I found **no mathematical gap** in the [full statement of C1019 v9](../../claims/Yin_C_G1019_v9.md#statement) or its proof at the input scopes below.
This includes the absolute estimates for real coefficients, the gap with a surviving nontorsion pole and the simultaneous record bounds.
The working file had SHA-256 `95FEE7D6E2F13A87526D09B3215EBF380FB3C73CA03DD753BF685EC4C37C2F06` over all its bytes.

Sheng Yin is the human author of this record.
I was the separate reviewing agent in a fresh context and took no part in developing the proof.
I received the fixed candidate, the review requirements and the mathematical objective.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the input decisions, the relevant portions of their selected findings and the cited local source evidence.
I used no development discussions, author defenses or prior verdict on v9.

### Normalization and logarithmic derivatives

For $A$ of degree $a$ and leading coefficient $c$, the lift is $c\prod_y(z^2-yz+1)$, so both extreme coefficients are $c$ and the degree is $2a$.
Its modulus on the circle is $|A(x)|$.
I checked the Haar probability and natural logarithm convention in Den09 and the deduction of the root sum from Hay59, Part I, Section 1.2, (1.2).
Removing a zero at the center preserves the boundary modulus, and a boundary zero gives an integrable logarithm with zero Jensen correction.
This retains $\log|c|$ and gives $\mu\ge0$.
Every nonzero integral change meets $m(B^\sharp)\ge0$.
For the two excluded degrees the lifts of $X^2-2$ and $X$ are $z^4+1$ and $z^2+1$.
Both have measure zero, $|Q(x)|\le2$, and subtracting $M\ge1$ leaves only real trace roots, so $k=0$ and $J\ge\log(M/2)$.

Expanding $F=Q+B$ gives $F'B-FB'=Q'B-QB'=Q'F-QF'$.
The denominators $FB$ and $QF$ therefore give $U_1=UB/Q$ with the asserted sign, including after common factors cancel.
At infinity $D$ has leading term $(N-b)/X$, so both quotients are nonzero rational functions.
Differentiating $A(x)=z^{-a}A^\sharp(z)$ along the circle gives $i(z(A^\sharp)'/A^\sharp-a)$.
In C345 v902 (5) the degree bound is $2N$, so changing the divisor to $N$ costs $\sqrt2$ in the half moment and centering costs at most $\sqrt{a/N}$.
The two root sums in the boundary identity have positive real part when nonempty, and their analytic square roots satisfy $|\sqrt V|\le\sqrt2\Re\sqrt V$.
The mean value property on smaller circles and Fatou's lemma give the stated bound even for boundary roots, with empty sums contributing zero.
Subadditivity and $\log^+t\le2\sqrt t$ bound both positive logarithmic integrals by an absolute constant, including for constant $B$.

The inequality $\log^+|U_1/U|\le\log^+|U_1|+\log^-|U|$ gives (4) because $\int\log^-|U|=\int\log^+|U|-\int\log|U|$ and $m(1-z^2)=0$.
Factorization gives finite signed integrals even at repeated zeros and at the critical angles of $x$.

### Interlacing and change of radius

At a common root of orders $f,e$ the singular part of $D$ has residue $f-e$ and disappears for $f=e$.
Every pole left after reduction is simple.
Each unmarked pole uses a root occurrence counted by $s$ or $b$.
An interval between successive positive marks free of other poles has limiting signs $+,-$, so it contains a zero, even if a removable singularity lies there.
Each spoiled interval uses a different unmarked pole.
With $p$ poles and $q$ selected pairs, $p-q\le 2k+1$, also when there are no marks.
The simple zero at infinity gives $p-1$ finite zeros with multiplicity.
Thus (5) leaves $2(p-q)-1\le4k+1$ occurrences, including any excess order at a chosen zero.
For a pair $(a,y)$ the logarithmic derivative of $(Z-y)/(Z-a)$ equals $\int_a^y (Z-x)^{-2}\,dx$.
The integral of $|Z-x|^{-2}$ over the disjoint paired intervals is at most its integral $\pi/|\Im Z|$ over the line, giving (6).

For $u=\gamma+\gamma^{-1}$ and $\rho=\log|\gamma|\ge0$, the two factors and the monomial denominator give mean $\rho+\max(-w,-\rho)+w=\max(w,\rho)$.
This also covers $\gamma=\pm1$ and a root on the ellipse.
Each factor changes by $(w-\rho)_+$.
On the real line this function rises to $w$, stays constant on $[-2,2]$ and falls to zero.
Disjointness thus bounds the absolute sum of the paired increments by $2w$, and the remaining occurrences cost at most $(4k+1)w$.
This proves (7) for the signed mean.

### The displacement argument

At the displaced points the absolute heights lie between $2\Delta$ and $6\Delta$.
At either point all real-root contributions of $F$ have the same imaginary sign, and each nearby occurrence contributes at least $2/((C_0+9/2)^2\Delta)$ in absolute imaginary part.
Integrating reciprocal distance over the part of either disk within distance $\Delta$ of a singularity costs at most $2\pi\Delta$ before division by area.
The rest costs at most the area divided by $\Delta$.
Thus the combined exceptional mean is $O(k/\Delta)$, even for coincident roots of $F$ and $B$.
For small enough $\eta$, the probability of losing half the real-root bound at either point is at most $1/4$.

Reflection preserves $|D_0|$ since all paired roots and poles are real.
For $0<\theta<\pi$ integrating (6) on the two vertical segments and the intervening horizontal segment costs at most
$$
\pi\left(\log\frac{6\Delta}{|\Im Z|}+\frac56+\log3\right),
\qquad \frac{\Delta}{|\Im Z|}=1+\frac{t}{\sin\theta}.
$$
For an unpaired occurrence with $0<r\le10$, rescaling by $\Delta$ cancels all scale logarithms.
The displaced logarithms have bounded absolute means by local area integrability on a fixed bounded disk, leaving only $2|\log r|$ to control.
For $r>10$, $|h/(Z-u)|\le 9/(2r)$, so combining the two displacements before taking the absolute value bounds the error by $O(r^{-2})$.
A second exclusion of probability at most $1/4$ controls the sum over the list while preserving (9).
Averaging at this pair gives (10) pointwise off a finite set and needs no measurable choice of $h$.

For a nearest parameter $\phi$, the chord length is at most $2|Z-u|$.
The two sine factors in that chord have moduli at least $(\sin\theta+\sinh w)/(2\sqrt2)$ and $|\theta-\phi|/\pi$, respectively, by concavity on $[0,\pi]$ and the complex sine identity.
For $w\le1$ one has $\Delta/t\ll\sin\theta+w$, including $\Delta\asymp w^2$ at both ends.
For $w\ge1$ one has $\Delta/t\le4\sinh w$ uniformly.
Hence $r\gg|\theta-\phi|/t$ in both regimes, even for a nearest endpoint.
The decreasing majorant in (10) has integrable logarithmic growth at zero and integrable quadratic decay at infinity, giving $O(t)$ per occurrence by substitution.
The endpoint term is bounded in integral by that of $\log(1+1/\sin\theta)$, and $\Delta/t\ll e^w$.
Conjugation supplies the other half of the mean, so (10), (7) and (4) give (8) since $t\le w$.

### Obtaining the real roots and closing the estimate

Since $j=b+1$ kills $B$, the derivatives $F^{(j)}$ and $Q^{(j)}$ coincide.
Normalization of this derivative multiplies the coefficient of $X^i$ for $i\ge j$ by $\binom ij/\binom Nj\le1$ and shifts its exponent by $-j$.
The coefficient sum in absolute value is at most $\prod_y(1+|y|)\le3^N e^\mu$ over the roots of $Q$.
This bounds the ordinary measure of the monic normalized derivative by $N\log3+\mu$ and its count beyond $e^w$ by $N/16$ at $w=32(1+\mu/N)$.
On each open ray, a root of order $m$ retains order $m-1$ and each gap between distinct roots contains an interior extremum.
Thus each differentiation loses at most one occurrence per ray.
The closed interval retains at least $15N/16-2k-2\ge N/8$ for $k\le N/16$ even at $N=3$.
Here $\Delta\asymp e^w$, so (8) applies after decreasing the absolute threshold and $(k+1)\mu/N\ll\mu$ gives (11).

For (12), almost everywhere
$$
\max(g_F,g_B)\le \log2+\log|Q(x)|+\log^+|B(x)/Q(x)|.
$$
Integrating gives at most $L$.
Both means are nonnegative by monicity of $F^\sharp$ and the hypothesis on $B^\sharp$.
Consequently $m(F^\sharp)\le L$ and the identity $|g_F-g_B|=2\max(g_F,g_B)-g_F-g_B$ gives the bound $2L$.
This step allows arbitrary coefficient size, a small leading coefficient of $B$ and shared boundary zeros.
It needs no separate uniform bound on either absolute logarithm.

The second difference on a Fourier mode gives $4\sin^2(na/2)$ times that mode.
The integral of the squared geometric sum over $[0,\pi]$ is $\pi|n|$, confirming the kernel constant $1/(4\pi)$.
Splitting at $w$ gives $\|\Lambda\psi\|_\infty\ll1/w$ for every translated bump.
For a nonzero lift root $\beta$ the nonconstant part of its logarithm is $\log|1-e^{-u_\beta+i(\theta-\phi_\beta)}|$.
The coefficient at $n\ne0$ is $-e^{-u_\beta|n|-in\phi_\beta}/(2|n|)$, with the unit-radius limit in $L^2$.
The smooth test makes the pairing absolutely summable.
Each factor therefore contributes $\int\psi\,d\nu-(\mathcal P_{u_\beta}\psi)(\phi_\beta)$ to twice the pairing, giving (13) with $2\deg A$ factors.
The Poisson density has mass one and is positive, so integrating the derivative of its multiplier gives the claimed displacement norm up to $u=0$.

Subtracting the $B$ identity adds its nonnegative Poisson sum to the lower bound for the $F$ sum.
The remaining pairing costs $O(L/w)$ by (12).
The product of root moduli of $F^\sharp$ is one, so $\sum u_\beta=2m(F^\sharp)\le2L$ and angular replacement costs another $O(L/w)$.
The upper semicircle support admits at most one sample from each interior real occurrence, none from exterior or endpoint roots, and at most $2s$ from nonreal roots.
This proves (14) since $b\le k\le\kappa_1 N$ ensures $N-b\gg N$.
For $|\phi-\theta|\le w$, the real cosine difference is $O(w\sin\theta+w^2)$ and the complex shift adds $O(w^2+w\sin\theta)$.
The chosen interval lies within angular distance $w$ of $\theta$ even at $0,\pi$, so the trace distance is $O(\Delta)$ there as well.

Fixing $K$ first, the large choice $K\sqrt{L/N}>1/10$ implies $N\ll L\ll1+\mu+k$ by (11).
Multiplication by $k/N$ then bounds $k$ by $O(1+\mu+k^2/N)$.
For the small choice, $k>\epsilon Nw$ gives $L<k^2/(\epsilon^2 K^2 N)$.
Otherwise the two losses in (14) are each at most $c_2Nw/4$, and $\epsilon$ can also meet (8) with these fixed window constants.
The resulting term $Ck\sqrt{L/N}$ is at most $L/2+C^2k^2/(2N)$, which closes (1).
Above the absolute threshold $N\le \kappa^{-2}k^2/N$ proves the truncated estimate.

### Arithmetic transfers

For integral inputs the finite coefficient maxima of $(B^\sharp,P)$ are one by monicity of $P$.
On the circle $|B^\sharp/P|=|B(x)/Q(x)|$, so the joint height before reduction is $\mu+J$.
When $\mu\le1$ and $k\le A_0\sqrt N$, the threshold in (1) holds for $N\ge(A_0/\kappa)^2$ and this height is bounded solely in terms of $A_0$.
Since $P(0)=1$ and $2b<2N$, every pole is finite and nonzero.
A surviving pole has positive excess denominator order, so its monic irreducible polynomial over $\mathbb Q$ divides the reduced denominator even if the numerator vanishes there.
Thus C904 v309 (1) applies to that primitive divisor with one variable, the identity embedding and embedding bound one.
Kronecker's criterion for the nonzero nontorsion root excludes measure zero in (3) of that input.
Additivity and nonnegativity on the remaining integer factors transfer the gap to $P$.
The off-circle condition in (2) suffices, and $\mu>1$ already supplies a bound.
At bounded degree the coefficient bounds $\binom di e^\mu$ give only finitely many integer polynomials for $\mu\le1$.
Monic reciprocal cyclotomic padding of even degree with constant coefficient one preserves the measure and the integral monic trace representation since $z^j+z^{-j}$ satisfies the recurrence with initial terms $2,x$ and next term $x$ times the current term minus the preceding one.
The degree, change, count and surviving pole must satisfy the hypotheses for the padded input.

For shrinking strict integer records the fixed degree minimum forces $d\to\infty$.
Strict decrease excludes proper factors carrying positive measure, and Smyth's threshold $e^\mu<\theta_0$ gives reciprocity on the tail.
The roots are distinct nontorsion units, with no fixed point under inversion, so $d=2N$ and the same recurrence gives an integral trace.
For $E=\mathbb Q(\alpha^j)$ with $j\ge1$, the extensions of any embedding of $E$ give equal moduli on $\alpha$.
The relative norm $\gamma$ from $\mathbb Q(\alpha)$ to $E$ therefore satisfies $[E:\mathbb Q(\gamma)]m(\gamma)=\mu$ for the measure of its minimal polynomial.
A proper subfield would give a smaller-degree positive competitor, so all required power degrees equal $d$.

In C904 v333 take a splitting field and numerator $B^\sharp$.
Irreducibility and $2b<d$ give full support at every embedding, span ratio $q=2b/d<1$ and $I(f)=J$.
The resultant is a nonzero integer, so its normalized log modulus is nonnegative.
At penalty $R=3$, (2) and (11) of that input give
$$
4J\ge 2\mathcal E(h_3)+(3-q)\delta_3-(1+q)\mu
\ge \tfrac23 X_3-2\mu .
$$
Here $X_3\asymp G$ and C933 v226 (3) gives $G\gg\mu^{-1/3}$ with its even auxiliary integer asymptotic to $(2/\mu)^{1/3}$.
The Gram matrix uses exactly $d$ shifts in length $2d$, and $G$ subtracts $2\mu$ after dividing its log determinant by $d$.
The penalty and the tail are independent of $B$, including constant changes.

In C1019 v7 the simple-root Vandermonde block $A_0$ of the evaluation matrix $A$ has squared determinant modulus $|\operatorname{disc}P|\ge1$.
Writing $A_0^{-1}A=(I,C)$, the equation $AV=0$ expresses the upper block of $V$ as $-C$ times its unit triangular lower block.
Thus $\det(V^*V)=\det(I+C^*C)=\det(AA^*)/|\det A_0|^2$.
The product of squared row norms is at most $(2d)^d e^{(4d-2)\mu}$, giving $G\le\log(2d)+(2-2/d)\mu$.
It follows that $\min(J,N)\gg G\to\infty$ uniformly, and the truncated estimate absorbs $1+\mu$ on this tail.
Hence $k\gg\sqrt{N\min(J,N)}\gg\sqrt{NG}\gg\sqrt N\,\mu^{-1/6}$.
For real changes the assumption $J\ge cG$ supplies the needed lower bound with dependence on $c$ and the same truncation argument applies.

### Evidence and limits

I found the cited source evidence adequate for these uses.
I treated the elementary ray count by differentiation and interior extrema and checked the Fourier normalizations directly.
The constant-level and earlier polynomial-change estimates supply context for the method and the exponent comparison.
Only the Gram calculation from v7 enters the bounds.

I checked the selected proved decisions and the relevant prior reasoning and bindings for the analytic inputs in [R1493](Yin_R_G1493_v1.md#finding), [R1728](Yin_R_G1728_v1.md#finding) and [R1739](Yin_R_G1739_v1.md#finding).
For the record reduction, divisor gap, bounded span, determinant growth and upper bound I checked the corresponding scopes in [R1890](Yin_R_G1890_v1.md#finding), [R2861](Yin_R_G2861_v1.md#finding), [R2938](Yin_R_G2938_v1.md#finding), [R2806](Yin_R_G2806_v1.md#finding), [R3140](Yin_R_G3140_v1.md#finding) and [R3141](Yin_R_G3141_v1.md#finding).
I matched the underlying sparse presentation, bounded length, fixed penalty and short determinant estimates to [R2221](Yin_R_G2221_v1.md#finding), [R2347](Yin_R_G2347_v1.md#finding), [R2517](Yin_R_G2517_v1.md#finding) and [R2306](Yin_R_G2306_v1.md#finding).

I accept the divisor gap at the verification depth of C904 v309 and C345 v1004.
Their use of the first assertion of Nguyen-Dang's Theorem A over $\mathbb Q$ in Hexagon 2612.05226v1 relies on the combined inspections recorded in C345 v1004.
The two-step Witt input retains the reported external kernel checks and correspondence between the Ser26 release and the checked export.
The local reference traversal supplies no type checking.
I used the retained source inspections and did not repeat the external checks, audit the original publications anew or reprove all earlier Claims.
This is an intermediate proof review.
The existence of a suitable change on arbitrary records remains open here, and I give no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1019_v9.md#origin) | I checked the roles of the constant level and polynomial change comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1019_v9.md#statement) | I checked (1) through (3), truncation, excluded degrees, multiplicities, padding, the pole variant and the uniform real and integral conclusions. |
| [Finding](#finding) | [Derivative identity](../../claims/Yin_C_G1019_v9.md#derivative) | I checked both numerators, the lift, the half moments and the sign and integrability in (4). |
| [Finding](#finding) | [Interlacing](../../claims/Yin_C_G1019_v9.md#interlacing) | I checked cancellation, zero and pole counts, disjoint pairs, the complex mean and total variation in (5) through (7). |
| [Finding](#finding) | [Ellipse](../../claims/Yin_C_G1019_v9.md#ellipse) | I checked the simultaneous displacements, reflection, symmetric logarithmic error, endpoint integrals and uniform constants in (8) through (10). |
| [Finding](#finding) | [Large ellipse](../../claims/Yin_C_G1019_v9.md#coarse) | I checked the ordinary derivative measure, the two open rays, the least degree and the dependence on the radius in (11). |
| [Finding](#finding) | [Angular windows](../../claims/Yin_C_G1019_v9.md#angles) | I checked (12) through (14) for arbitrary allowed coefficients, all lift types and both endpoint windows. |
| [Finding](#finding) | [Choice of radius](../../claims/Yin_C_G1019_v9.md#choice) | I checked the order of the constants, both size cases, absorption and the truncated estimate. |
| [Finding](#finding) | [Arithmetic consequences](../../claims/Yin_C_G1019_v9.md#arithmetic) | I checked the joint height, partial cancellation, uniform gap, padding, record hypotheses, span, determinant comparisons and final quantifiers. |
| [Finding](#finding) | [C345 v955](../../claims/Yin_C_G0345_v955.md#statement) | I compared the single-level hypotheses and conclusion for context. |
| [Finding](#finding) | [C345 v955 moments](../../claims/Yin_C_G0345_v955.md#moments) | I checked the use of exponential variables for even derivatives in the introductory comparison. |
| [Finding](#finding) | [C1019 v7](../../claims/Yin_C_G1019_v7.md#statement) | I compared the previous exponent and its multiplicity and degree restrictions. |
| [Finding](#finding) | [C1019 v7 derivatives](../../claims/Yin_C_G1019_v7.md#sublevel) | I checked the role of the high derivative after removal of exceptional poles in the comparison. |
| [Finding](#finding) | [C1019 v8](../../claims/Yin_C_G1019_v8.md#long) | I compared the smooth test and the change from the radius to its negative logarithm. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of the retained preprint for probability measure and total natural logarithms through the source inspection. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, removed monomial and boundary terms. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and the treatment of zeros on the bounding circle. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked (5) for arbitrary nonzero lifts of degree at most twice the trace degree, including constants. |
| [Finding](#finding) | [C345 v901](../../claims/Yin_C_G0345_v901.md#boundary) | I checked the signs of the interior and exterior sums used in the half moment. |
| [Finding](#finding) | [C917 v140](../../claims/Yin_C_G0917_v140.md#circle) | I checked the second difference kernel on the half interval and the uniform bump estimate. |
| [Finding](#finding) | [C917 v130](../../claims/Yin_C_G0917_v130.md#linear) | I checked (5) for complex factors, the reflected radius and the boundary limit. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk kernel and probability normalization in the recorded inspection of pages 12–15. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the uncancelled joint height and (1) through (3) for one rational divisor and one embedding. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#sparse) | I checked why the reduced denominator divides the sparse representative. |
| [Finding](#finding) | [C904 v309 divisor](../../claims/Yin_C_G0904_v309.md#descent) | I checked the primitive integer multiple and the passage to its nontorsion divisor. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I matched the height and support bounds for the original pair over the rationals. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for the primitive divisor of the part left after removing torsion. |
| [Finding](#finding) | [C345 v1004 input](../../claims/Yin_C_G0345_v1004.md#source) | I checked the accepted scope of the first assertion of Theorem A and its combined proof evidence. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I matched the fixed-polynomial factorization statement over the rationals and removal of torsion after evaluation. |
| [Finding](#finding) | [ND26 input limits](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I checked the conditional scope of the assembly in the source unit against the combined acceptance in C345 v1004. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#verification) | I checked the reported external verification and the limits of the local export evidence. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the irreducible nonzero case of the measure-one characterization on page 322. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked fixed degree finiteness, strict integer minima, irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold on page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the coverage of the published proof and the scope of its endpoint qualification. |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#statement) | I checked (2) and the bounded span conclusion with the full root set, identical numerators across embeddings and support fraction one. |
| [Finding](#finding) | [C904 v333 resultant](../../claims/Yin_C_G0904_v333.md#mixed) | I checked the resultant sign and the leading coefficient in (8) with no common root. |
| [Finding](#finding) | [C904 v333 support](../../claims/Yin_C_G0904_v333.md#products) | I checked the full-support case of (1) and the positive logarithm in (2). |
| [Finding](#finding) | [C904 v333 penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked (11) at penalty three with span ratio below one, uniformly in the numerator. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I matched the energy, excess integral, density cap and normalization of the penalty. |
| [Finding](#finding) | [C933 v212 comparison](../../claims/Yin_C_G0933_v212.md#records) | I checked (7) for the same short determinant at a fixed penalty greater than one. |
| [Finding](#finding) | [C933 v226](../../claims/Yin_C_G0933_v226.md#records) | I checked the degree and power assumptions and the first lower bound in (3). |
| [Finding](#finding) | [C933 v226 determinant](../../claims/Yin_C_G0933_v226.md#lengths) | I traced the growth estimate to (7) of C933 v181. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#statement) | I checked the even parameter and the degree and measure normalizations for (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#linear) | I checked how the bound on the next increment implies linear growth in the auxiliary integer. |
| [Finding](#finding) | [C1019 v7 upper bound](../../claims/Yin_C_G1019_v7.md#gram) | I checked the evaluation blocks, determinant quotient and row norms for the record. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the multiplicity-one case of Lemma 4 on page 417 for the initial evaluation block. |
