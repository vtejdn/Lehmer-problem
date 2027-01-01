---
author: Yin
---

# Independent review of the radical construction and the two height bounds in C1029 v1

## Finding

At 2027-01-01T12:21 UTC I found **no mathematical gap** in the [fixed statement](../../claims/Yin_C_G1029_v1.md#statement) or its proof, including both bounds in (7) for arbitrary number fields.
One square works for both tests and every admissible lift of that square.
The upper estimates in (3) and (6) use the constructed lift.
The existence of a simultaneous integral choice with bounded cost and all the original poles remains open.

Sheng Yin is the human author of this record.
I reviewed the entire working file `mathematics/claims/Yin_C_G1029_v1.md` at SHA-256 `CA354755BB0BB4BD7CDAF809C88ED602AD5377FB95A3E864D74514E005F304B5` as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing or repairing the proof.
I received the specified candidate, review questions, mathematical objective and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the applicable decisions, source evidence and earlier reviews at the interfaces described below.
This intermediate review makes no Task assessment.

### Quantifiers and the integral lift

At bounded degree, total logarithmic measure at most $\log 2$ bounds each coefficient of index $j$ from the leading end by twice the corresponding binomial coefficient.
The constant two supplies a competitor, so failure of a gap forces strict record decreases in unbounded degree.
Below $\log 2$ a minimizer has unit leading coefficient and content, and strict decrease rules out a removable zero root.
Additivity and nonnegativity on integer factors would make a proper factorization yield a positive competitor of smaller degree.
Its constant coefficient has modulus one by the root formula.
After fixing the leading sign, the strict Smy71 threshold applies eventually since $e^\mu$ tends to one.
Reciprocity pairs the roots without fixed points, giving $d=2g$ and $P(0)=1$.
This reduction retains the leading coefficient in the original problem.

Rounding $\log(3d)/\sqrt\mu$ up to a power of two gives an even integer in the required interval for large $d$.
The prime interval is open at both ends since $2N^{12}$ is composite.
The equalities $N=2ubM$, $2m=2N-nd$ and $m=n(k-g)$ give the support, symmetry and divisibility margins uniformly in the chosen parameters.

The denominator of $H_\gamma$ is at least one by Cauchy–Schwarz and the absolute values of its numerator coefficients sum to at most one.
At $\gamma$ the two arguments are $r,r^{-1}$.
On the circle the product is a squared modulus.
Inversion and coefficient conjugation each exchange the factors indexed by conjugate roots, even for coincident directions.
Raising each complementary factor to power $n$ gives vanishing to order at least $n$ at each simple root of $P$ and a Laurent radius at most $ub(M-1)<N/2$.
Thus $A_0-X^N$ is divisible by $P^n$, with the endpoints of $A_0$ supplied by $P^n(1+X^{2m})$.
The term $P^n(1+X^{2k-nd})$ has both endpoints one at degree $2k$, and $L^n$ has residue $X^{kn}=X^N$ modulo $P^n$.

Reversal at $2N$ of the differences defining the real and modular quotients cancels the reciprocal factor $P^n$ at $nd$ and leaves reversal at $2m$.
Their two endpoint coefficients vanish and $2n$ is invertible modulo $p$.
Rounding one representative for each reflected pair therefore preserves the full congruence and costs at most $p/2$ per coefficient.
The fixed part of (8) is coprime to $X^mP^n$ by its constant term and its residue $X^N$.
The ratio has a pole at zero, so its derivative has a nonzero numerator of degree at most $4N-1$.
Each multiple root excludes only one parameter, fewer exclusions than the $4N+3$ available integers.
The central change preserves both congruences, reciprocity and the endpoints.

### Boundary integrals and derivatives

On the circle $P_c^n=|P|^n$ and the error in $V-D$ is $O(npN)$ against $D=2npN^4$.
At every circle zero of $P$ we have $U=1$, so positivity extends across that point for $X^{-N}A$.
Elsewhere $Z\ge D/2$.
Outside the arcs, the geometric sum and the distance to the nonnegative ray give $H_\gamma\le1/4$ and $|X-\gamma|\ge2/M$.
Distributing $i\le2$ Euler derivatives among the $b$ factors costs at most $b^iM^i4^{i-b}$ for a single kernel.
In the product of $u$ complementary factors at least one differentiated factor retains the exponential saving for $i>0$.
For $i=0$ the sum of the $u$ kernel bounds suffices.

For $P_c^{-n}$ the logarithmic derivative and its Euler derivative have bounds $uM$ and $uM^2$, using $|\gamma|\le e^\mu\le e$.
The resulting bound $2u(5ubM)^i4^{-b}(M/2)^u$ tends to zero uniformly by the choice of $b$.
On the arcs the integral of each reciprocal linear factor's positive logarithm is at most $\delta(1+\log(1/\delta))$ by centering the angular majorant.
The total with multiplicity $n$ is $O(u^{-2}\log u)$.
This gives $\int\log Z=\log D+O(1)$ and the two measure formulas since $|F|=Z^{1/n}>1$ almost everywhere.
Here $\log D=O(\log u)$ and $(\log d)/n\le\sqrt\mu$, so $I(F)$ tends to zero on the stated sequences.

Orthogonality on the full circle bounds the rounding contribution to $\|\theta^i Z\|_{L^2(E^c)}$ by $O(npN^{i+1/2})$ for $i=1,2$.
The two endpoint monomials and (10) fit this bound.
Multiplication by $S_i/(nZ)$ leaves an absolute bound since the powers of $N$ sum to four.
On $E$, a logarithmic derivative term and its Euler derivative are bounded by $1/\rho$ and $2/\rho^2$.
The degrees and the weight $n$ in (12) then give $|S_iG_i|\ll N^{7/2}\rho^{-i}$.
The angular estimate gives $\nu\{\rho<v\}\le(2N+d)v$ for $0<v<1$ independently of root separation and radii.
Integrating the minimum of $\delta$ and $(2N+d)e^{-s}$ gives the stated $O(u^{-3}\log u)$ contribution from $\log(1/\rho)$.
This proves the remaining bounds in (3).
The triangle inequality followed by concavity of the logarithm and the coefficient square norm identity gives (6) at each embedding.

### Extraction, reflection and local orders

For $s>0$ the scalar in (11) is $2^s\prod_{j=0}^{s-1}(1-jn)/s!$.
Its order at two is $s-\operatorname{ord}_2(s!)\ge1$.
At each odd prime the constant-one root recursion for $1+2nT$ divides only by the unit $n$.
Thus all scalars are integers and the formal power identity survives substitution.
At zero the series argument has zero constant coefficient because $J_{\ast}(0)=0$, and division by $L$ or $P$ preserves integrality because both have constant term one.
The reflected numerator satisfies $\big(X^{2k} A(1/X)^{1/n}\big)^n=X^{2N}A(1/X)=A(X)$.
Choosing constant one and using $P(1/X)=X^{-d}P(X)$ gives exactly the original integral germ for $X^{2k-d}F(1/X)$.

In the $(P)$-adic completion, $X$ is a unit already modulo $P$, so the inverse of $L$ lifts from that of $X^k$.
Each term of index $s>0$ contains $P^{ns}$, giving convergence and residue $X^k$ modulo $P^n$.
At each root $\alpha$, the value $L(\alpha)=\alpha^k$ is an algebraic unit by monicity and $P(0)=1$.
The expansion there has integral numerator coefficients and converges analytically on a small disk.
Division gives residue $\zeta\alpha^k/P'(\alpha)$ for each $\zeta^n=1$, with no integrality requirement on this quotient.
Strict positivity and compactness place $X^{-N}A$ in the right half-plane on a common annulus.
Its positive root multiplied by $X^k$ agrees with the prescribed values at the circle roots.
At a simple zero $\beta$ of $A$, $P(\beta)\ne0$ and substitution $X=\beta+s^n$ gives order one for $F$.
The orders of the terms with rational function coefficients in a relation of degree below $n$ are distinct modulo $n$, proving exact degree $n$.

### Cancellation and the modular kernel

Differentiating $Z$ gives $nG_1=\theta A/A-a$ and $G_2=\theta G_1+nG_1^2$ with $a=m+n\theta P/P$.
At $\beta$ the two double terms cancel and (12) gives residue $\beta(1+\beta A''(\beta)/A'(\beta)-2a(\beta))/n$ for $G_2$.
At $\alpha$ the respective double coefficients are $\alpha^2$ and $n\alpha^2$.
The double coefficient of $R$ is $(n+1)\alpha^2 B(\alpha)$, and when it vanishes the simple coefficient is $\alpha((n+1)\alpha B'(\alpha)-C(\alpha))$.

The congruence with $L^n$ gives $n\mid\theta A$ coefficientwise, so $APG_1$ is integral since $n\mid m$.
The differential identity first clears $A^2P^2$ for $G_2$.
The simple pole bound at every root of $A$ and monic division remove one factor of $A$ integrally.
More explicitly, with $D_P=mP+n\theta P$ the identity is
$$
 nAY=P\big(B(P\theta^2A-2D_P\theta A)+CP\theta A\big)
       +A\big(BP^2(a^2-\theta a)-CPD_P\big).
$$
Here $P^2\theta a$ is polynomial and $P$ is invertible modulo $A$.
This proves both implications of (4) over the field.
Integrality of $AY$ before division by the monic $A$ then gives $Y$ over the original coefficient ring and over each localization.
The argument survives reduction of the polynomial identity even when $\bar A$ has double roots.
At zero and infinity $Z$ has pole order $m$, giving the opposite signs for $G_1$ and the same $m^2/n$ for $G_2$ in (13).
For integral $B,C$, the second factor of a nonzero endpoint in (13) has absolute norm at least one.
The constant and leading coefficient bounds for the measure of $Y^\sigma$ therefore give $H\ge\log(m/n)$ whenever such an endpoint survives.

For squarefree $W$, both $\bar P$ and $\theta W$ are units modulo $W$.
Reducing (4) first modulo $W$ forces $\bar B=Wq$.
Dividing by $W$ and reducing again forces $\bar C=-q\theta W+Wr$, and substitution proves sufficiency.
The degrees of both parameters are bounded by $t$ at cap $N+t$.
Below $N$ the kernel is zero, so the integer matrix has full column rank in characteristic zero.
At $N$ a maximal minor of size $2N$ is a unit over $\mathbb Z_{(p)}$, giving two free coordinates and lifting every prime-field kernel vector.
Clearing denominators prime to $p$ for $(q,r)=(1,0)$ leaves a nonzero multiple of $W$ in the first entry modulo $p$.
Divisibility by $P$ would survive monic division and contradict coprimality there.
Irreducibility therefore gives all the double poles for this integer lift.

In the rational function field modulo $p$, substitution of (14) cancels the opposite terms $2q(\theta W)^2/W$ and leaves coefficient $-4+1=-3$ on $qa_p\theta W$.
The other terms give exactly (15).
The cleared identity identifies the result with $n\bar Y/\bar P^2$, and the unit constant coefficients justify reduction of the Taylor coefficients.

### One choice for both tests

The coefficients of $D_1$ at indices $1$ through $h$ are free because $s/2>h$.
Convolution with $\bar P^n$ has diagonal one, and neither the reflected coordinates nor $X^{N/2}$ intervenes.
For fixed rows, the multiplier of $w_j$ in (16) factors as $(2j-m)(q_0(j-m)+r_0)$.
It has at most two exceptional positions because $p>h$ and at least one constant is nonzero.
Successive conditioning therefore gives at least six uniform coordinates among the eight for each fixed nonzero constant pair, including the factor $1/n$.
At most $3\sqrt p$ residues have representatives of modulus at most $\sqrt p$, so the union over the $p^2-1$ nonzero pairs costs at most $p^2(3/\sqrt p)^6=3^6/p$.

For a fixed triple in (17) at least $h-2$ coordinates must hit specified values.
Listing the positions and values gives at most $hp^{h/4}<p^{h/3}$ triples for large $h$.
Thus the sum of the failure probabilities is at most $3^6/p+p^{-2h/3+2}<1$ eventually.
After fixing a successful prefix, each support pattern in (17) gives linear equations over the prime field.
Normalizing a surviving left constant to one makes consistency descend from any extension by elimination.
For the eight coordinates only injectivity extends by rank, and the small representative test will be used on prime-field vectors.

The remaining middle coefficient changes $W$ by a multiple of $X^{s/2}\bar P^n$ and preserves the prefix.
Coprimality follows at zero and at the roots of $\bar P$ even if $\bar P$ has repeated roots.
The ratio has a pole of order $s/2$ prime to $p$, so its derivative is nonzero.
At most $2N-1<p$ scalars are excluded.
The resulting squarefree $W$ precedes the choices of lift, field, degree cap and solution.

### The interval of degrees and arbitrary presentations

At any prime above $p$, dividing both rows by a coefficient of minimum order gives a nonzero reduced pair, even under ramification.
Monic division gives an integral local numerator $Y_{\ast}=Y/\lambda$.
For $t+1\le h/32$, a zero output modulo that prime would give rows $q,r,0$ with at most $2(t+1)\le h/16$ terms.
Removing the common initial monomial and truncating gives (17), a contradiction.
This proves nonvanishing also in characteristic zero.

After clearing Laurent powers in an arbitrary presentation, normalize $(U_0/\lambda,V_0)$ together by a second minimum-order coefficient.
The identity $V_{\ast}Y_{\ast}=U_{\ast}P^2$ forces both reduced entries to survive since $\bar Y_{\ast}$ and $\bar P^2$ survive.
In (18) the common initial power of the two left rows divides the right row by regularity at zero.
After division and truncation one left constant survives even if the right row disappears.
Consequently $h/8<2(t+1)\#V_0+\#U_0\le 2(t+1)(\#V_0+\#U_0)$ by the support bound for each product.
These normalizations are confined to reduction.

For the original pair, (5) follows by taking out $|P|^2$ and using finite coefficient maximum one for $P^2$.
Common factors are allowed.
In C904 v309 the two divided series give one averaged mass of total at most two.
The shift estimate with $\tau=c e^{-4H}$ applies to every set of at most $2s_0$ retained rows.
At full rank the product formula gives a mean log determinant at least $-2s_0H$ after triangular division.
The $s_0$ exterior rows and the remaining row bounds give at most $-2s_0H+(s_0/2)\log(2Cc)$, strictly smaller for fixed small $c$.
Hence a dependence over the original field gives two nonzero polynomials on the same set, with $\log(2s_0)\ll e^{8H}$ by the box dimensions.
Applying (19) to this presentation yields $N/(t+1)<80(2s_0)$.
Since $H\ge0$, taking the two logarithms gives the second bound of (7) with absolute constants.
For $t=o(N)$ the range condition holds eventually and this bound diverges.

### Eight output coefficients at the first degree

The lifted free coordinates give a basis over $\mathbb Z_{(p)}$ whose two Taylor images remain independent modulo $p$.
Thus every nonzero solution at cap $N$ over any number field has nonzero image in the scalar extension of the same rational plane.
A two-row unit minor solves for the coordinates of any primitive integer vector in that plane over $\mathbb Z_{(p)}$.
Primitivity precludes reduction to zero, so the test on the full set of nonzero constant pairs forces maximum modulus greater than $\sqrt p$.

In rows zero through eight the nine shifts of $P^2$ form a triangular matrix of determinant one.
Replacing the column indexed by $j$ with $Y$ gives exactly $[X^j]R$ by truncated division.
The boundary log maximum is integrable even at common zeros.
For complex coefficients the Poisson extension majorizes both log moduli by reflecting interior factors, using $|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)$.
Circle factors admit the radial logarithmic limit in $L^2$ by square summability of $1/j$.
The common analytic denominator therefore works at each embedding without a reality assumption on $Y^\sigma$.
Division scales each determinant by $e^{-9H_\sigma}$ and bounds each divided column norm by one by integration on increasing radii.
The finite determinant expansion costs at most $\max(1,\|Y\|_{\mathfrak p})^9$.
The normalized sum yields $h_{\rm coeff}(v)\le9H$.

Each embedding repeats with the relative degree on extending fields, and at finite places the sum of the ramification indices times residue degrees gives the same multiplicity.
Thus the heights are unchanged in a Galois closure.
The span of the conjugates of $v$ has rank $r_0$ between one and two.
The Galois group preserves the span and hence fixes the unique rows with prescribed pivot coordinates.
After multiplication by the pivot minor their entries are signed maximal minors or zero.
The determinant expansion costs a factor $r_0!$ only at infinity, so a primitive integral representative of a pivot row has log maximum at most $r_0 h_{\rm coeff}(v)+\log(r_0!)\le18H+\log 2$.
Comparison with $\frac12\log p$ gives exactly the first bound of (7).

### Scope of the implication and source evidence

If $B$ avoids every root of $P$, coprimality persists at each embedding and (4) leaves precisely the whole order-two class of nonzero nontorsion poles.
A torsion root would force $\mu=0$ by irreducibility.
In C904 v309 the minima of orders are preserved on taking rational bases because vanishing to each given order is linear.
The difference of the two minima recovers the common pole order after taking the positive part.
For the integral rows in the common box, the logarithm of two plus the log length bound is $O(e^{8H})$ by the minor estimate and $\log(2s_0)\ll e^{8H}$.
The box dimension and log radius are $O(e^{4H})$, giving $Z\ll e^{12H}$ for the parameter of C147 v303.
Weight one on the realized order-two class selects $P$ itself and gives $\mu\gg(1+H)^3 e^{-36H}$.
This use of (7) of C904 v309 is independent of its bounded length factor theorem.

For integral $B,C$ the finite contribution in (5) vanishes.
Uniform bounds on the two scaled coefficient norms at all embeddings for the same choices in (3)–(4) would therefore bound $H$ and contradict shrinking measures even along a subsequence.
The degree-$N$ lift supplies no such upper bound.
For the selected square, (7) forces the mean of $I(R^\sigma)$ to diverge for nonzero integral pairs with $t=o(N)$ since $2\mu\le2$.
Other reductions and larger degrees remain outside that obstruction.

I found the source evidence adequate for these uses.
I used the local inspections for the indicated editions and passages without rereading the original publications or reauditing the entire upstream chain.
Den09 supplies the normalization and the local deduction uses the centered Hay59 formula after removing zero roots.
The boundary argument there covers circle roots despite the display issue in the electronic edition.
I accepted the strict Smy71 theorem and Erd32 prime statement at the recorded scopes.
The full-circle orthogonality and integer prime orders use only the indicated conventions of Sha23 and BGH21.

The pre-assessment bodies through their final prose newlines match the reviewed digests for C933 v35, C1025 v6, C904 v284 and v309, and the shift and order inputs C147 v310 and v303.
I used the reviewed shift and order bounds at their stated scopes and checked their application in C904 v309.
For C858 v4 the corresponding SHA-256 is `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`, different from the working digest in R1497.
I checked the current root test directly and used the PS24 inspection only for the statement attribution.
The completion and reflection arguments were checked here separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v1 statement](../../claims/Yin_C_G1029_v1.md#statement) | I checked the hypotheses, the quantifiers on the lifts and fields, and all conclusions in (1)–(7). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1029_v1.md#origin) | I distinguished the comparison with the earlier weighted construction from the proof inputs. |
| [Finding](#finding) | [Integral lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the higher order residue, symmetric rounding and squarefree specialization in (8). |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G1029_v1.md#circle) | I checked positivity, both derivative orders in (10), exceptional integrals and the shrinking limit. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11) in both completions, exact reflection, the local and annular branches and the degree. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1029_v1.md#poles) | I checked residues, integral denominator clearing, the equivalence in (4) and the two endpoints. |
| [Finding](#finding) | [Derivative costs](../../claims/Yin_C_G1029_v1.md#estimates) | I checked the uniform scaled norms, the distance integral and (6) at each embedding. |
| [Finding](#finding) | [First feasible degree](../../claims/Yin_C_G1029_v1.md#degree) | I checked the modular kernel, the lift over the localization and the reduced output in (15). |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_G1029_v1.md#choice) | I checked both probability estimates, descent of the linear tests and squarefreeness with the prefix fixed. |
| [Finding](#finding) | [Interval of degrees](../../claims/Yin_C_G1029_v1.md#reduction) | I checked both local normalizations, the support count and the application of the presentation bound. |
| [Finding](#finding) | [Height at degree N](../../claims/Yin_C_G1029_v1.md#height) | I checked the primitive vectors, the nine-row determinant bound and descent from arbitrary fields. |
| [Finding](#finding) | [Scope of the implication](../../claims/Yin_C_G1029_v1.md#limits) | I checked preservation of the order class, the sufficient condition and the range of the obstruction. |
| [Finding](#finding) | [C933 v213](../../claims/Yin_C_G0933_v213.md#statement) | The comparison concerns an integral numerator avoiding the factor $P$ in the definition of the weighted minimum. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) through irreducibility, positive reciprocity and even degree for shrinking records. |
| [Finding](#finding) | [C1025 v6](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the real symmetric kernels and angular estimates with the new parameters and multiplicities. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the witness modulo twice the dyadic exponent and the PS24 v1 statement attribution for Theorem 1.1 and Proposition 1.2 on pages 1–2. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint and projective normalizations including extension of the field and common factors. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the common set of shifts and its absolute size bound over the original field. |
| [Finding](#finding) | [C904 v284 division](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic denominator for complex data and its triangular action on the first nine rows. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked the pivot minors in (5)–(6) for the conjugates of the eight Taylor coefficients. |
| [Finding](#finding) | [C904 v309 order classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the hypotheses of (7) and the weight selecting the entire order-two class. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked the preservation of orders in the two spans under the invariance hypothesis. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the parameter growth and the absolute lower bound for the selected class. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the reflected factors in the analytic denominator used through C904 v284. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the application of (1)–(2) to the averaged mass and every permitted choice of retained indices. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked that (2) permits the full nonempty order selection on the common integral list. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 on pages 1–2 supplies the probability normalization and natural logarithm. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading term and removal of monomials. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, pages 3–4, formula (1.2) and the boundary zeros. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the endpoint qualification for the strict threshold used in C933 v35. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I used the prime statement and endpoint inspection on pages 197–198 for the integer power in (1). |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I used the full-circle convention at the top of page 97 for integration of monomials. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime orders, absolute norms and residue degrees at primes above the chosen prime. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I used the reviewed common box, rational rows and quantitative order estimate at their one-variable scope. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I compared the division and determinant evidence for C904 v284 with the current analytic input. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I checked the recorded PS24 statement inspection and the scope of the earlier root calculation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record reduction with its reviewed scope. |
| [Finding](#finding) | [R3283](Yin_R_G3283_v1.md#finding) | I compared the real kernel and arc bounds with the first reviewed construction in C1025 v6. |
| [Finding](#finding) | [R3285](Yin_R_G3285_v1.md#finding) | I compared the independent check of the reflected real lift with the current kernel input. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I used the coverage of the shift estimate for every allowed set of exterior indices. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I used the coverage of the lower bound for a nonempty selection of complete order classes. |
