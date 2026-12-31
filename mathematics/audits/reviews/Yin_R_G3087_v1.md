---
author: Yin
---

# Uniform Mahler measure bounds for pairs of prime level modular units in C1013 v6

## Finding

At 2026-12-31T09:24 UTC I independently reviewed the entire working [C1013 v6](../../claims/Yin_C_G1013_v6.md#statement) for Sheng Yin.
The SHA-256 of the full file was `EF1ECCE5E59AF8EB4D00C376114FB00D6806F2A196235D77F145A92E93B86348`.
I found no mathematical gap in (1), the disk estimate (4) or either application.
There is one incorrect theorem number for complex root existence and one phrase about cusps whose scope matters.
The argument needs the width $p$ cusps in (7) only.
This finding concerns the full integral Laurent equation and gives no Task verdict or bound for factors after specialization.

I worked as an isolated agent with no role in the development of the proof.
The assignment supplied the object, questions to test, project context and earlier adoption identifiers.
I formed my first findings from the candidate and the relevant mathematical bodies of v1, v2, v4 and v5 with the assessment histories withheld.
I then compared the applicable source inspections, selected input decisions and earlier findings at the interfaces below.
I received no proof development discussion or author defense.
I used the recorded source inspections at statement and applicability depth without a fresh audit of the original source proofs.

### Extreme coefficients and embeddings

For every nonzero order row, including a row with one zero entry, the determinant of the change to $Z,W$ is $-(Bu_0+Ar)/d_0=-1$.
Its integral inverse preserves both the Laurent coefficient ring and Haar probability on the two angles.
After shifting the minimum powers, $W$ tends to zero and $Z$ tends to $Z_0\ne0$, giving $a_0(Z_0)=0$.
Inversion on the $W$ circle preserves the mean of the log modulus, and the reversal has leading coefficient $a_0$.
This yields $m(P)\ge m(a_0)$ even for $b=0$.
Removing the initial monomial from $a_0$ and using both orientations bounds each extreme coefficient modulus by $\exp m(a_0)$ and gives $|\log|Z_0||\le m(a_0)$.
The strict cutoff $\log 2$ therefore makes both extremes units in $\mathbb Z$.

Two independent order rows remain independent after rotation through a right angle and division by their respective gcds.
Removing the phase factors leaves two algebraic unit monomials in $C,D$.
The product argument on a finite spanning list works even with relations among its entries because their value vector is nonzero and satisfies the integer matrix eigenvalue equation.
The adjugate gives powers with exponent the nonzero determinant, and inversion and substitution into monic equations recover both constants as units.
Thus the proof begins with arbitrary nonzero complex scalars.

Gauss's lemma applied over $\mathbb Z$ makes the minimal polynomials of $\xi$ and $\xi^{-1}$ monic integral.
Their reciprocal relation makes the constant term of each a unit, so a conjugate of $\xi$ has modulus at most one.
The transported irreducible polynomial for $\eta$ over the image field has positive degree, and evaluation at any complex root extends the chosen embedding.
The citation in [the disk argument](../../claims/Yin_C_G1013_v6.md#disk) at line 116 of the reviewed file misidentifies the result.
The [Sha23 inspection](../literature/Sha23/readme.md#polynomials) gives complex root existence and factorization in Theorem 6.33 and Corollary 6.34 on p. 54 of the 14 May 2023 notes.
Corollary 7.52 on p. 88 concerns an interior maximum of the modulus.
The former statements supply the required input at the same linked anchor.
Each coefficient of the substituted Laurent identity is a finite expression over the common number field since the exponential series have rational coefficients and the polynomial has finite support.
Conjugation therefore preserves the identity, which extends across the punctured disk after clearing the possible pole at zero.

### Counting roots and retaining the center term

For $|s|<R'=R e^{-M/A}$ the strict comparison $|s|<b e^{-M/A}$ holds on every sufficiently large inner radius $b<R$.
Rouché gives exactly one preimage with multiplicity one, and the local inverses agree by uniqueness.
The inverse has derivative one at zero, so $H=J\circ t$ retains $c_j$.
For equal first values the parameters differ by an $A$th root $\omega$.
Equality of the second values identically forces $\omega^B=1$ at the center and then $H(\omega s)=H(s)$ by continuity of the difference in $2\pi i A\mathbb Z$.
Other rotations have discrete coincidence sets.
The stabilizer has size $h\mid\gcd(A,B,j)$, including for $B=0$ or $B<0$.

On $|Z|=1$ the inverse identity $f=Z^{-u_0}W^{A/d_0}$ gives (5) directly from $f=\xi s^A$.
Only the chosen conjugate of $\xi$ needs a modulus bound.
Nonconstancy of $Z$ forces $b\ge1$ in the polynomial.
Remove the center value, the projections onto $Z$ of the exceptional pairs, the critical values of $Z$ and the zeros of $a_0a_b$.
This costs a countable set of phases.
For a remaining phase the parameter roots are simple, and equal values of $W$ give equal pairs by the inverse monomials.
Each such value accounts for at most $h$ parameters, with $d_0\log(\rho/|s|)\le-\log|W|$ for each.
Polynomial multiplicities can only increase the available sum.
The reversal gives exactly $m(P)-m(a_0)$ after averaging the inside roots with probability measure, proving (6).

For fixed $\rho<R'$ the positive part of $\log|Z(\rho z)-\zeta|$ is bounded.
The mean of the full logarithm in $\zeta$ is $\log^+|Z(\rho z)|\ge0$, so the negative part has uniformly bounded integral too.
Tonelli on both parts permits the exchange, and boundary zeros in centered Jensen have zero weight.
With $\delta=\log|Z_0|$ the subtraction is $d_0\log^+|Z_0|$ after multiplication by $d_0$.
The mean of $\Re H$ is zero, giving
$$
2d_0\int N_\rho\,d\lambda
=\int|d_0\delta+\Re H(\rho z)|\,d\lambda(z)-d_0|\delta|.
$$
The positive frequency $j$ of the expression inside the absolute value is $c_j\rho^j/2$ by uniform convergence on this circle.
Thus $|c_j|\rho^j/4\le h(m(P)-m(a_0))+d_0m(a_0)/2\le d_0m(P)$.
Only a numerical inequality passes to the limit $\rho\uparrow R'$.

As a test take $\alpha=(3+\sqrt5)/2$, $f=\alpha t^N$ and $g=\alpha^{-1}t^N(1+t^N)$ for $N\ge1$.
Multiplying $Y-\alpha^{-2}X-\alpha^{-3}X^2$ by its conjugate gives an integral equation.
In either embedding one constant has modulus greater than one and the other has modulus less than one.
The embedding sending $\alpha$ to $\alpha^{-1}$ gives $Z_0=\alpha^2$ for $Z=g/f$, and $m(a_0)=2\log\alpha=|\delta|$.
Here $h=d_0=N$ and $c_N=N$, testing both the center correction and unbounded repetitions.

### Siegel functions and cusp scope

In the published Str23 convention the marking is $\tau/p$ and $S_s=h_{(s/p,0)}$ has the factor $i$ in (1.4).
For a matrix with first row $(a,p)$ the transformed index is $(as/p,s)$.
Its first coordinate stays nonintegral, and integral translation and sign reduce the row to $(d(as)/p,0)$ up to a root of unity by Lemma 2.13 and (2.7).
The two progressions $\pm as$ give each eligible $l$ once at its unique label $l/a$.
This calculation uses individual functions and survives arbitrary integer powers.
The sign discrepancy recorded in the proof of Theorem 4.8 leaves these phases and orders within the stated scope.
Changing the marking to $1/p$ would require changing the cusp as well.
For $L=12p$ the exponent $L A_a(x)$ has integer multipliers $6d(as)^2-6p d(as)+p^2$.
The common parameter $T_0$ therefore gives genuine meromorphic germs of the transformed functions for unrestricted lists.
Precomposing the functional identity with the matrix gives the same polynomial at each of these germs.

The phrase “at every cusp” in [the selection](../../claims/Yin_C_G1013_v6.md#selection) at line 263 of the reviewed file should specify the cusps in (7).
At those cusps the unit assertion follows by taking integral monomials in the two leading units.
The same inference from unit rescalings alone would fail at width one.
For a test, $F=(S^{\mathbf1})^{12p}$ satisfies both source congruences, so it is meromorphic at the width one cusp zero.
Set $h_0=2\pi/y$ and $g_0(x)=\log((1-e^{-x/p})/(1-e^{-x}))$.
At $-1/(iy)=i/y$ the product in the statement gives, as $y\to\infty$ with $p$ fixed,
$$
\frac{\log|F(i/y)|}{12p}
=O(h_0)+\sum_{m\ge1}g_0(mh_0)
=\frac{1}{h_0}\int_0^\infty g_0(x)\,dx+\tfrac12\log p+O(h_0).
$$
Indeed the quotient of the two products removes the multiples of $p$, and $g_0$ extends smoothly with $g_0(0)=-\log p$ and exponentially decreasing derivatives at infinity.
Integrating the linear interpolation error on each interval of length $h_0$ costs at most $h_0^2$ times the integral of $|g_0''|$ there, which gives the displayed sum.
Comparing the constant term with the expansion in $e^{-2\pi y}$ gives leading modulus $p^{6p}$.
A leading algebraic unit would have product with its complex conjugate a unit, which excludes $p^{12p}$.
This example tests the cusp inference alone and makes no claim about the existence of an equation of measure below $\log 2$ for a pair containing $F$.
The proof of (1) uses only the rows with $a\ne0$ in (7).

### Uniformity of the order and logarithm estimates

The full sum of $b$ is $1/(6p)$, so removing $b(0)$ and using the factor $p/4$ gives the constant eigenvalue $-(p-1)/24$.
Symmetry preserves its orthogonal complement.
The cyclic second difference has constant part $2/p^2$ and correction $-2/p$ at zero, yielding the stated positive nonzero Fourier coefficients.
On the mean zero space the even extension doubles the squared norm, and its transform multiplies the squared norm by $p$.
The output extension is $(p/4)\sum_{j\ne0}\widehat b(j)V(ja)$.
The equal modes at $\pm1$ leave a lower multiplier of $4\widehat b(1)-\sum_{j\ne0}\widehat b(j)\ge 2/\pi^2-1/6$ after subtracting the remaining mass.
Writing $\gamma=(2/\pi^2-1/6)/4>0$ gives $\|A(x)\|_2\ge\gamma p^{3/2}\|x-\bar x\mathbf1\|_2$ for every prime in the statement.
The nonzero constant eigenvalue then gives invertibility and rank two for the two columns, even after the common clearing of denominators.

I also checked the introductory comparison of singular values.
For $p\ge23$ the last lower bound on the mean zero space exceeds $p/24$.
For $p=5,7,11,13,17,19$ I checked by exact integer arithmetic that all leading principal minors of $D^\top((12p A)^\top(12p A)-(p(p-1)/2)^2 I)D$ are positive, where the test matrix $D$ has columns $e_i-e_n$ for $i<n$.
I started the divisor at one and at each step replaced the symmetric block matrix with first entry $a$, remaining first column $v$ and trailing block $B$ by $(aB-vv^\top)$ divided by the current divisor.
I then set the divisor to $a$ for the next step.
The proof of (8) itself applies uniformly without this supplementary finite check.

Zero vectors belong to every line.
Annihilating a largest nonzero direction by a primitive integral row gives support $m_*$ and $n|\bar x|^2\le(m_*/n)\|x\|_2^2$ when $m_*\le n/2$.
Above this threshold a primitive row perpendicular to the integral sum gives mean zero and support at most $n<2m_*$, including when that sum vanishes.
Independence keeps $x$ nonzero and Bézout supplies the second row.
The transformation permutes lines, and sign reversal of the first row changes no determinant test for vanishing.

In v4 (2) the weighted array can be chosen independently of the vectors and all the lines.
The counting proof gives an absolute power saving even for sets of unequal size.
In particular its contradiction uses the same denominator for the many dilations, and the digit cost divided by $\log N$ is bounded by an absolute multiple of $\log Q/\log N+\log Q/\log b$, tending to zero there.
For $H/2<j_a\le H$ the avoidance estimate gives $O(p^3/(m_* H^2))$ labels.
On a support of size at most $m_*$ the logarithmic square sum then gains $(H/p)^c$ after the factor $H^{-2}$ cancels against $j_a^2$.
The geometric sum through $H\le p$ is bounded independently of $p$.
Splitting only the support of $x$ keeps the full vectors, lines, order rows and indices fixed.
The two disjoint squared norms add, and squaring the sum of the two majorants costs at most two.
With $C'$ from v4 (2) this gives
$$
\sum_{a\in\mathcal A}j_a^2 Z_a(x)^2\le 2C'p^3\|x\|_2^2
\le \frac{4C'}{\gamma^2}\sum_{a\in\mathcal A}|A_a(x)|^2.
$$
The last sum is positive, so some ratio $j_a Z_a(x)/|A_a(x)|$ in (10) is at most $2\sqrt{C'}/\gamma$.
For instance $u_s=1,\ v_s=s$ has $m_*=n-1$, testing the dense case for $n>2$ and equality at the threshold for $p=5$.

### First term and applications

For fixed arrays the logarithm series converge normally on compact subdisks and have rational coefficients.
The coefficient of degree $Lk$ in $A V-B U$ sums $(B x_{l/a}-A z_{l/a})/(k/l)$ over $l\mid k$ with $p\nmid l$.
The contribution of each $l<j$ vanishes separately, including every contribution from a proper divisor of $j$.
Since $j\le n<p$, the surviving term at $Lj$ is nonzero and divisible by $d_0$, also when $B=0$.
At $R=e^{-1/(Lj)}$ the sum of absolute values of the ungrouped terms of $U$ is $Z_a(x)$.
Thus $Lj(\log(1/R)+M/A)\le1+2\sqrt{C'}/\gamma$.
Together with (4) and the complementary case $m(P)\ge\log 2$ this gives an absolute lower bound with no cost for $L$, common factors, coefficient size or map degree.

Str23 Theorem 4.8 gives exactly the rational constant and integral list with $\sum x_s\in12\mathbb Z$ and $\sum s^2x_s\in p\mathbb Z$ in the stated rational model.
Uniqueness identifies independence modulo constants with rank two.
For rank one the primitive integral relation can be completed unimodularly, producing a rational constant $a/b$ and a nonconstant second function with infinite image.
After clearing monomials each polynomial coefficient vanishes at $a/b$, and Gauss's lemma gives divisibility by $bX-a$ for coprime $a,b$.
Primitivity and irreducibility leave just the binomial up to a Laurent unit.
Its measure is $\log\max(|a|,|b|)$, with the zero case attainable for $a/b=\pm1$.
This conclusion uses the original rational pair.

For the derivative ratios the lattice weights cancel, and the marked multiples have order $p$, avoiding the poles and half-period zeros.
The theta quotient has the derivative divisor, so its common scalar cancels as well.
The sign in v1 (7) accounts for negation of the residue and $1\le d(as),2d(as)<p$ gives residual products with constant term one.
Switching a representative to $ks$ replaces $H_s$ by $-1/H_s$ and reverses the corresponding order column, allowing arbitrary transversals.
The two equal Fourier modes in v1 (8) leave at least $(4/\pi^2-1/4)p$ before transforming back, with full residue norm $4\|Mx\|_2$ for $-2S^*(x)$.
This gives rank two and the uniform order estimate needed in v4 (10).
For $p=5$ there is only one representative and there is no independent pair.

The signed extension $E$ has norm factor $\sqrt2$, and $J$ is four times the identity minus a permutation, with norm bounds three and five.
The reciprocal fourth power and doubled numerator give $4(Ex)_s-(Ex)_{s/2}$ in the holomorphic logarithm by the two progressions of v2.
Only this product identity is needed from the annulus argument.
The first nonzero coefficient with $L=1$ is consequently $A(JE z)_{j/a}-B(JE x)_{j/a}$.
The determinant and bound in v4 (10) apply to these same arrays and index, so the divisor cancellation and radius estimate give (4) with an absolute lower bound here too.
This application is independent of the rational generation theorem.

### Input decisions and source evidence

The mathematical bytes through the last content line, excluding the extra LF before each assessment history, match the recorded review hashes for [v1](../../claims/Yin_C_G1013_v1.md#decision-modular-products), [v2](../../claims/Yin_C_G1013_v2.md#decision-radial-projections), [v4](../../claims/Yin_C_G1013_v4.md#decision-first-transverse-label) and [v5](../../claims/Yin_C_G1013_v5.md#decision-single-disk).
I compared the applicable passages in [R3071](Yin_R_G3071_v1.md#finding) and [R3072](Yin_R_G3072_v1.md#finding) for the charts, products and order matrix.
For v2 the product check in [R3073](Yin_R_G3073_v1.md#finding) and [R3074](Yin_R_G3074_v1.md#finding) is unaffected by the later integer qualification and the layout checks in [R3073](Yin_R_G3073_v1.md#display-layout) and [R3074](Yin_R_G3074_v1.md#display-layout).
I compared the selection with [R3080](Yin_R_G3080_v1.md#finding) and [R3081](Yin_R_G3081_v1.md#finding), and the unchanged disk steps with [R3082](Yin_R_G3082_v1.md#finding) and [R3083](Yin_R_G3083_v1.md#finding).
The v5 statement assumes unit moduli, so I checked the embedding, (5) and the displaced center separately above.

I found the external inputs supported at their used scope, with the Sha23 citation correction specified above.
Den09 supplies the normalized integral and integrability, and the explicit root sum follows from Hay59 (1.2) with the full leading coefficient.
Tao11 Theorem 1.7.15 supplies both integration orders on the two probability circles.
The checked Str23 statements suffice without choosing a specific transformation phase or asserting generation over $\mathbb C$.
The review leaves the external proofs, including the finite index and bounded denominator steps behind rational generation, at their recorded inspection depth.

<a id="clarified-inputs"></a>
### Confirmation of the two clarifications

At 2026-12-31T09:27 UTC I independently rechecked only the two supplied clarifications in the working [C1013 v6](../../claims/Yin_C_G1013_v6.md#statement).
I took no part in editing the candidate.
The full revised file has SHA-256 `4026FB189D7E34DE4E34CCD175894677DD677137909608AE6864F3F8B6F47554`.
Reversing exactly those two replacements once each in memory recovered the original reviewed SHA-256 `EF1ECCE5E59AF8EB4D00C376114FB00D6806F2A196235D77F145A92E93B86348`.

The [embedding step](../../claims/Yin_C_G1013_v6.md#disk) now cites [Sha23, Theorem 6.33 and Corollary 6.34, p. 54](../literature/Sha23/readme.md#polynomials), which supply a complex root of the transported nonconstant polynomial.
The [leading constant assertion](../../claims/Yin_C_G1013_v6.md#selection) now specifies the width $p$ cusps of [equation (7)](../../claims/Yin_C_G1013_v6.md#matrix).
At those cusps the [transformation law](../literature/Str23/Yin_U001.md#expansion) gives root of unity factors, so the integral row change preserves the algebraic unit property.
The width one example above lies outside this clarified assertion.
Both concerns in the [original finding](#finding) are resolved, and its independent coverage of the full proof and both applications carries over to the revised digest.
The existing source locators and review bindings remain sufficient.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the extension](../../claims/Yin_C_G1013_v6.md#origin) | The constant direction has a smaller singular value, and v6 extends the disk test to arbitrary rescalings. |
| [Finding](#finding) | [C1013 v6](../../claims/Yin_C_G1013_v6.md#statement) | The quantifiers include every prime at least five, independent lists, nonzero complex scalars, every nonzero integral Laurent equation and both applications. |
| [Finding](#finding) | [Extreme coefficients](../../claims/Yin_C_G1013_v6.md#orders) | Reversal and the strict cutoff recover units from independent orders. |
| [Finding](#finding) | [Algebraic unit constants](../../claims/Yin_C_G1013_v6.md#disk) | The embedding, inverse, stabilizer, inside roots and displaced center give (4). |
| [Finding](#finding) | [Siegel orders](../../claims/Yin_C_G1013_v6.md#matrix) | The row action and denominator clearing give (7), and Fourier inversion gives (8). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G1013_v6.md#selection) | The primitive row and two support pieces give (10) at a cusp from (7). |
| [Finding](#finding) | [First nonzero coefficient](../../claims/Yin_C_G1013_v6.md#comparison) | Proper divisors cancel, and divisibility offsets the gcd in the prefactor of (4). |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G1013_v6.md#applications) | The checks cover rational generation, the rank one equation and the separate argument for derivative ratios. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1013_v6.md#limits) | The bound concerns the whole equation, with generation confined to the indicated rational model. |
| [Finding](#finding) | [C1013 v5 hypotheses](../../claims/Yin_C_G1013_v5.md#statement) | The original hypothesis requires unit moduli. |
| [Finding](#finding) | [C1013 v5 inverse](../../claims/Yin_C_G1013_v5.md#inverse) | Strict comparison on inner disks gives an inverse tangent to the identity. |
| [Finding](#finding) | [C1013 v5 repetitions](../../claims/Yin_C_G1013_v5.md#fibers) | The constants cancel and the exceptional images are countable. |
| [Finding](#finding) | [C1013 v5 inside roots](../../claims/Yin_C_G1013_v5.md#roots) | The inverse monomials and reversal give the inside root identity (6). |
| [Finding](#finding) | [C1013 v5 averaging](../../claims/Yin_C_G1013_v5.md#average) | The parameter count and integrability argument persist with the new center subtraction. |
| [Finding](#finding) | [C1013 v5 coefficient](../../claims/Yin_C_G1013_v5.md#coefficient) | The positive frequency and the numerical limit give the stated factor. |
| [Finding](#finding) | [C1013 v4 estimates](../../claims/Yin_C_G1013_v4.md#statement) | Estimate (2) permits independent weight arrays with fixed vectors, arbitrary lines and a subset of labels. |
| [Finding](#finding) | [C1013 v4 dilations](../../claims/Yin_C_G1013_v4.md#sums) | The scalar operations have the fixed loss in (3). |
| [Finding](#finding) | [C1013 v4 digit bound](../../claims/Yin_C_G1013_v4.md#digits) | The collision quotient and digit cost give the contradiction in both size ranges. |
| [Finding](#finding) | [C1013 v4 small products](../../claims/Yin_C_G1013_v4.md#spectrum) | The reduction of sizes and nonnegative kernel apply to unequal nonempty sets. |
| [Finding](#finding) | [C1013 v4 intersections](../../claims/Yin_C_G1013_v4.md#neighbors) | The common neighbors and intersections give one denominator for many dilations. |
| [Finding](#finding) | [C1013 v4 first label](../../claims/Yin_C_G1013_v4.md#waiting) | Two direction groups give the squared avoidance estimate. |
| [Finding](#finding) | [C1013 v4 logarithms](../../claims/Yin_C_G1013_v4.md#logs) | The two progressions and support restriction give geometric summability over scales. |
| [Finding](#finding) | [C1013 v4 derivative selection](../../claims/Yin_C_G1013_v4.md#selection) | The integral row change retains the same index in the determinant and (10). |
| [Finding](#finding) | [C1013 v1 ratios](../../claims/Yin_C_G1013_v1.md#statement) | The definition fixes the point, derivative quotient and representatives. |
| [Finding](#finding) | [C1013 v1 charts](../../claims/Yin_C_G1013_v1.md#charts) | The first rows distinguish the two cusp widths. |
| [Finding](#finding) | [C1013 v1 local products](../../claims/Yin_C_G1013_v1.md#products) | The divisor calculation gives the signs, orders and holomorphic residual factors in (7). |
| [Finding](#finding) | [C1013 v1 order estimate](../../claims/Yin_C_G1013_v1.md#matrix) | Estimate (9) holds for the full column space and every transversal. |
| [Finding](#finding) | [C1013 v2 progressions](../../claims/Yin_C_G1013_v2.md#products) | The two signed classes give the doubled numerator and reciprocal fourth power contributions. |
| [Finding](#finding) | [C1013 v2 reversal](../../claims/Yin_C_G1013_v2.md#chart) | The polynomial slices have the normalization used in v5. |
| [Finding](#finding) | [C1013 v3 coordinates](../../claims/Yin_C_G1013_v3.md#cylinders) | The labels and marking in v4 agree with these cusp coordinates. |
| [Finding](#finding) | [C1013 v3 notation](../../claims/Yin_C_G1013_v3.md#arrays) | The maps in v4 use this signed extension and shift. |
| [Finding](#finding) | [Str23 rational units](../literature/Str23/Yin_U001.md#units) | Formula (1.4) and Theorem 4.8 fix the two congruences, uniqueness and rational constant. |
| [Finding](#finding) | [Str23 transformation](../literature/Str23/Yin_U001.md#expansion) | Lemma 2.13 and (2.7) apply to individual rows before imposing congruences. |
| [Finding](#finding) | [Str23 inspection limits](../literature/Str23/Yin_U001.md#scope) | The phase discrepancy is harmless at the recorded depth of the generation input. |
| [Finding](#finding) | [Str23 marking](../literature/Str23/readme.md#marked) | Formulas (1.2) and (1.3) fix the subgroup and point at infinity. |
| [Finding](#finding) | [Mil97 parameters](../literature/Mil97/Yin_U001.md#cusps) | The translation periods determine the parameters in both cusp tests. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | The divisor and scaling law apply to the ratios in v1. |
| [Finding](#finding) | [Mil97 constancy](../literature/Mil97/Yin_U001.md#surface) | The holomorphic quotient is constant on the compact torus. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | The log modulus of a nonzero Laurent polynomial is integrable for Haar probability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The deduction retains the leading coefficient after removing zero roots. |
| [Finding](#finding) | [Hay59 centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Formula (1.2) counts multiplicities and permits boundary zeros with nonzero center value. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 applies to both nonnegative parts over probability circles. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 applies to the minimal polynomials and the primitive linear divisor. |
| [Finding](#finding) | [Sha23 polynomial roots](../literature/Sha23/readme.md#polynomials) | Theorem 6.33 and Corollary 6.34 on page 54 supply root existence at the miscited step. |
| [Finding](#finding) | [Sha23 inverse count](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 counts multiplicities under the strict boundary comparison. |
| [Finding](#finding) | [Tao08 differences](../literature/Tao08/readme.md#triangle) | The finite set inequality matches the direct proof in v4. |
| [Finding](#finding) | [Tao08 covering](../literature/Tao08/readme.md#covering) | The disjoint translates have the orientation used in v4. |
| [Finding](#finding) | [Pet12 minimal growth](../literature/Pet12/readme.md#edition) | The minimizing subset in v4 meets the hypothesis of Proposition 2.1. |
