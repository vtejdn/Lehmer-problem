---
author: Yin
---

# Separated heights of rational leading coefficients at one small unit

## Finding

At 2027-01-01T19:40 UTC I found **no mathematical gap** in the [statement of C1028 v24](../../claims/Yin_C_G1028_v24.md#statement) or its seven argument sections.
The constants in (9), (12) and (18) suffice for (2) and (3), and the passage to (4), (5) and the return test is valid.
The same unit must serve the whole sequence.
The length bound is uniform in that unit, its degree and the coefficient fields.
It leaves the position of an isolated exceptional height open.
This intermediate review makes no Claim decision or Task determination.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 23,756-byte working file `mathematics/claims/Yin_C_G1028_v24.md` at SHA-256 `D4E0F437AAB63C82D2FCAC4A84BD7F26CF1420E7321908B5C692E2B3C93395C6`.
I received the fixed input, scope, review questions and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories and selectors withheld.
I then compared the fixed input decisions, relevant prior findings and source evidence at the interfaces below.

### Heights and the two images

For a prime of ramification index $e$ and residue degree $f$ above $p$, the logarithm $-\operatorname{ord}_v(x) f\log p$ includes the local weight $ef$ for the normalization extending $|p|_p=p^{-1}$.
Relative weights sum to the extension degree, and every complex embedding has that many extensions.
Thus one can compute a finite comparison in any common field and transport all entries by an automorphism without changing the heights.
The product formula cancels common scalars, and restricting a list to a nonzero subtuple cannot increase any local maximum.
In particular $h(x_i/x_j)\le h_{\rm pr}((x_i)_i)$.
The primitive polynomial formula retains the logarithm of the leading coefficient, and for this unit the two sums of positive and negative log moduli have absolute value $\mu=d h_0$.

For the conjugate indexed by $g$, the distances from $R_g f$ to $f$ and $-f$ are twice the heights of the quotient and product, respectively.
This follows by uniform orbit multiplicity and the zero mean of the log modulus of each unit.
Failure of (6) gives a unique sign with error less than $\|f\|_1/2=h_0$.
The product of two signs has error less than $\|f\|_1$ for the composite translation.
An opposite assigned sign would force $2\|f\|_1<3\|f\|_1/2$.
The resulting character is trivial on the stabilizer and its signed average is within $\|f\|_1/2$ of $f$.
The average for the trivial character is zero.

In the remaining case the kernel has index two and contains the stabilizer, so the positive half of the orbit consists of $d/2$ distinct images.
Its product $z$ is fixed by the kernel and has degree at most two.
The signed average at $x$ is $2\log|xz|/d$ since the complementary sum has opposite sign.
It is nonzero somewhere, so $z$ has a conjugate off the unit circle.
A rational unit and a nonreal quadratic unit both fail this condition.
For the larger real modulus $r>1$ the integral trace gives $r-r^{-1}\ge1$ at norm $-1$ and $r+r^{-1}\ge3$ at norm $1$.
Thus $\log((1+\sqrt5)/2)\le\log r=2h(z)\le d h_0$, violating the strict upper hypothesis.
This proves (6) without a restriction on degrees of powers.

Write $m\ge l$ for the absolute values of the two exponents in decreasing order.
The triangle inequality gives $(m-l)h_0$, and applying (6) to the equal powers before subtracting the excess gives $(3l/2-m)h_0$.
They meet at $l=4m/5$, so their maximum is at least $m h_0/5$, including $m=0$.
It follows that the two generators are independent and that $h(\pi(x))\le5h(x)$ on $\Gamma$.

### The covering theorem and the recursion

I checked the Torino author manuscript of Amoroso and Viada, *Small points on subvarieties of a torus*, internal pages 1, 24 and 25, corresponding to PDF pages 2, 25 and 26.
The embedding has an initial coordinate one, and page 24 distinguishes the sum of coordinate heights from the height used in (6.23).
I verified both exponents and the ambient vector space in the rendered Theorem 6.1.
Fix $n\ge2$ and a subgroup of $(\overline{\mathbb Q}^{\times})^n$ of rank $R$.
Take $X$ in this subgroup and $Z$ anywhere in the torus with $h_{\rm aff}(Z)\le(8n)^{-6n^3}(1+h_{\rm aff}(X))$.
A single union of at most $(8n)^{6n^3(n+R)}$ proper linear subspaces of $\overline{\mathbb Q}^{\,n}$ covers all such coordinatewise products $y=XZ$ satisfying $\sum y_i=1$.
This gives homogeneous forms over the algebraic numbers simultaneously for varying perturbations.
The statement requires neither a common number field for the points nor nondegeneracy of the equation.
It gives no bound on the heights of the forms.
I accept this statement at that scope and did not audit its proof or its antecedents.

In (8), using $X_i=x_i/x_l$ and $Z_i=-a_i/a_l$ for $i<l$ gives $h_{\rm aff}(Z)=J$ and $h_{\rm aff}(X)=h_{\rm pr}((x_i)_i)$.
For length two the sole off-diagonal ratio up to inversion is $-a_2/a_1$, of height $J$.
For larger length, failure of the conic inequality bounds every ratio height by $(8n)^{6n^3}J$, so the all-ones array suffices.
At equality the theorem applies.
With $n=l-1$ the product group has rank at most $nr$, giving at most $(8l)^{6l^4(1+r)}$ hyperplanes.

Fix a form $b$ for one hyperplane, append $b_l=0$ and fix $b_u\ne0$.
The two supports for $c=0,b_u$ are proper and nonempty, and a singleton cannot give the required zero sum.
Each minimal sublist has length between two and $l-1$.
For each $c$ the group enlarged by the nonzero $b_i-c$ has rank at most $r+l$ and is fixed before the coefficients of a relation are chosen.
The coefficient subtuple still has height at most $J$.
Dividing the approximant by $(b_i-c)/(b_j-c)$ cancels the identical multiplier of the true ratio inside the error.
This is the step that keeps the estimate uniform even for forms of unbounded height.

Each graph component retains whole sublists for both relations, with omitted terms of weight zero.
Subtraction gives $b_u$ times the original sum on that component, so minimality forces connectivity.
Paths of length at most $l-1$ charge at most $(l-1)D_{l-1}J$ even if some indices recur in the two partitions.
The recursions are monotone in length and the count is nondecreasing in the rank bound by induction from length two.
Labelling each block by its least index bounds the number of partition pairs by $l^{2l}$.
There are at most $2l$ sublists, each allowing at most $C_{l-1}(r+l)$ choices.
With paths fixed from the partitions, the hyperplane count and the additional all-ones array give the count in (9).
The recurrence for $D_l$ dominates both $(8n)^{6n^3}$ and $(l-1)D_{l-1}$.
For a fixed entry the group generators and that entry lie in one number field.
Among competitors no worse than the identity, the height formula and binomial coefficient bounds give only finitely many possible quotients.
Replacing the entry by a minimizing group element costs at most twice the original error by comparison with the true ratio.
This works also for $J=0$ and leaves the number of arrays unchanged.

### A common list and the determinant comparison

One image $\alpha'$ works throughout.
An automorphism of the splitting field taking $\alpha$ to $\alpha'$ extends to each finite normal closure in use, and every such extension fixes $c$.
Transporting (11) gives $A^\rho(\alpha')=cB^\rho(\alpha')$ with nonzero denominator.
Elimination in (14) gives $2\#A\,\#B\le L=k^2$ labelled terms, even when some exponents agree.
The joint coefficient maximum is bounded locally by the product of the original and transported maxima, giving height at most $2J$.
Applying (10) on a minimal sublist gives error at most $2D_LJ$.
Replacement in $\Gamma$ raises this bound to $4D_LJ$, so projection of the group error costs at most $20D_LJ$.
Projection removes the second exponent exactly.

Every sublist lies over one first-index component.
Restricting to any component $I$ therefore gives $A_I(\alpha)B^\rho(\alpha')=B_I(\alpha)A^\rho(\alpha')$ with both transported rows intact.
Since $\sum_I B_I(\alpha)=B(\alpha)\ne0$, one component recovers $c$ with nonzero denominator.
After division by the origin power, multiplying along fixed paths costs at most $20kD_LJ$ per coordinate.
At each place the new joint maximum is bounded by the old maximum times the product of the maxima of one and the individual correction moduli.
Summing costs over at most $k$ coordinates gives $E_kJ=(1+20k^2D_L)J$.
There are at most $k^2$ ordered term counts, $L^L$ partitions, $C_L(2)^L$ array assignments and $k$ component choices.
Origins, paths and witnesses can be fixed from ordered labels.
This proves the bound $P_k$ with no dependence of the list on the exponents, field, heights or choice of extension of the automorphism.

For one fixed nonzero vector $z$ of length $l$, the rows $w_j$ lie in its annihilator of dimension $l-1$ over $\overline{\mathbb Q}$.
If $w_i$ lies in the preceding span, adjoining $b_i$ to a basis of that span raises its rank since $b_i\cdot z\ne0$.
On a nonzero minor $\Delta$ of this augmented matrix, substitution of $a_i=w_i+c_i b_i$ gives $c_i\Delta$.
The pair has projective height $Y_i$.
At finite places expansion costs only the row maxima.
The maximum for each earlier $w_j$ costs at most the joint maximum for $(a_j,b_j)$ times $\max(1,|c_j|_v)$, with an additional factor two at infinity.
This contributes $J'_j+Y_j+\log2$ per basis row, and at most $k!$ determinant products contribute a single further $\log(k!)$.
Using the joint maximum for the two possible last rows proves (15), also for an empty basis.
The estimate uses no height of $z$.

### Vanishing orders and the cost of the two rows

Positive height excludes torsion.
C855 v2 (SC17) and (SC20) apply at the actual degree, with each complex pair counted twice.
In the notation of (SC18), the $e$ extensions give the unit equal moduli, so the relative norm multiplies the log modulus by $e$ and the embeddings of the field generated by the norm repeat $f$ times.
The sum of squares changes by $e/f$ and the degree by $1/(ef)$, so the squared raw norm changes by $1/f^2$.
The reciprocal endpoint gives $d\sum\ell_i^2\ge1/10$ at its own degree, and the nonreciprocal endpoint gives raw norm at least $2\log\theta_0>2/5$ for the real root $\theta_0>5/4$ of $X^3-X-1$.
Thus the bound used here applies even when a power lowers degree.
The two signs of the logarithms contribute at most $\mu^2$ each to the square sum.
Consequently $1/10\le2d\mu^2$ and $h_0\ge d^{-3/2}/\sqrt{20}$.

For $D=1+J+\log(2d)$ and $T_0=10^4 k^2D^2d^2$, $1+kT_0\le 2\cdot10^4 k^3D^2d^2$.
Its logarithm is at most $10+3k+4D\le20kD$ for $k\ge2$ and $D\ge1$.
Since $J\le D$ and $\log(k!)\le k^2$, even the larger left side in (16) is at most $30k^2D$.
Also $T_0h_0\ge(10^4/\sqrt{20})k^2D^2\sqrt d>10^3k^2D^2$.
This verifies strict separation for every allowed degree.

At a cut after $u$ and before $v$, a nonzero prefix equals the negative suffix.
For the prefix use the exponent $u$ when the modulus is at least one, and for the suffix use $v$ otherwise.
This also bounds negative powers.
The two contributions of the unit average to $(u-v)h_0$, and its finite moduli are one.
The product formula would give $0\le J+k\log(1+kT_0)+\log k-(v-u)h_0<0$.
Thus all cut prefixes vanish and differences give vanishing on each block.
Deleting terms preserves the separation, and an identically zero offset row gives zero on every block by disjoint supports.

For a row with $q$ occupied exponents the map from coefficients to Euler evaluations of orders zero through $q-1$ has matrix equal to a Vandermonde matrix times an invertible diagonal of powers of $\alpha$.
Both orders are below $k$.
Writing each exponent as $b+s$ for a block minimum $b$, the expansion of $(b+s)^a$ has only the $s^a$ contribution left after the lower offset sums vanish blockwise.
The initial multiplier is one, including at offset zero.
For $a$ below the order the resulting total is zero and the cut argument applies again.
At the first nonzero order the same expansion preserves the value.
Each block spans at most $(k-1)T_0$, so $0\le s\le kT_0$ and $a<k$.
The integer multipliers cost at most $k\log(1+kT_0)$ jointly at infinity and nothing extra at finite places.

In the local coordinate the first nonzero Euler evaluation at order $a$ equals $a!$ times the leading coefficient.
The numerator row therefore takes $j!$ and the denominator row takes $i!\beta$ in the ordinary equation for $c$.
The factorials cost at most one $\log(k!)$ on the joint maximum, and the multiplier costs at most $h(\beta)$.
This gives (17) without increasing the number of terms, including common zeros and either sign of $i-j$.
For ordinary values the sole adjustment is the multiplier, giving $J+h(\beta)$.

### Counting increases and passing to joint height

Put $A=30k^2E_k$ and $Q=10^4 k^4E_k$.
Then $A/Q=3/(1000k^2)$.
In (2) we have $J'_i\le A D_i$.
For each $j<i$, separation and strict growth give $J'_j\le A D_j<A Y_j/Q\le A Y_{i-1}/Q$, including on any selected sublist.
For a dependent row (15) therefore gives
$$
Y_i\le A D_i+k(1+A/Q)Y_{i-1}+k\log 2+\log(k!).
$$
Here $D_i\ge1$, $A+k\log2+\log(k!)\le32 k^2E_k<Q$ and $k(1+A/Q)<2k<Q$.
This contradicts (2) even for a zero first row.

For (3) take $D_i=J_i+h(\beta_i)$, which can vanish.
In a nonempty sequence rationality gives $Y_1\ge\log2$ because $Y_1>0$.
For $i\ge2$ we have $k\log2+\log(k!)\le k^2\log2\le k^2Y_{i-1}$ by $k\le2^{k-1}$.
The same estimate for $J'_j$ holds since $E_kD_j\le A D_j$.
The coefficient of $Y_{i-1}$ is then bounded by $2k+k^2<Q$.
After discarding at most the first index globally, each vector allows at most $k-1$ independent rows.
This gives length at most $1+(k-1)P_k\le N_k$ and covers the version with only the degree term removed.

For C904 v284 it suffices to clear negative powers by a common monomial and use the one-variable result.
At each embedding analytic division acts triangularly on the first independent rows with diagonal $e^{-L_\sigma}$.
The two bounded series give total averaged square mass at most two.
The translate argument has at most $d_0$ disjoint mass increments greater than $\epsilon$, so its terminal box has at most $(4J(2J+1)^{d_0}+1)^{d_0}$ points in the notation of (3) there.
At full column rank at most $3|S|/2$ of the $2|S|$ retained rows are exceptional, so at least a quarter have mean squared norm at most $\epsilon$.
The resulting mean logarithmic determinant bound per row is $\frac18\log\epsilon+\frac12\log2=-2(H+2)+\frac12\log2<-(H+1)$, contradicting the product formula bound.
At deficient rank $p$ the signed minors give at most $p+1\le k$ terms and projective height at most $p(H+1)\le k(H+1)$, with $k$ the integer in that result.
The equality $FV=GU$ preserves the entire Laurent germ, including its order when either presentation has common zeros.

Write $B=\log(2d)>1$ since a rational unit has height zero.
For $t=h(\beta_i)+Y_{i-1}\ge0$ we have $1+k(H+1)+B+t\le(2+k(H+1))(B+t)$.
Thus $Q(H)=Q_k(2+k(H+1))$ and $N(H)=N_k$ suffice in (4).
For $Q=Q(H)$ the floor rule gives $j_i\log p>Q(B+j_{i-1}\log p)$ and
$$
j_{N+1}\le(1+QB/\log2)\sum_{a=0}^{N} Q^a,\qquad N=N(H).
$$
These are strictly increasing positive indices with an upper bound uniform in $p$.
Realizability at every selected index would contradict (4), proving (5) for $p=2$.

### Returns and limits of the finding

The constant term of the monic minimal polynomial is a unit, so $\alpha^{-1}\in\mathbb Z[\alpha]$ and reduction modulo $p^j$ gives a unit in a finite ring.
For the odd prime case of C1036 v11 let $T$ be the order modulo $p$ and $s$ the largest depth with $\alpha^T-1\in p^s\mathbb Z[\alpha]$.
Every return exponent is divisible by $T$, and the binomial expansion gives depth $s+v_p(n)$ at exponent $Tn$.
Indeed taking the $p$th power at depth $a\ge1$ puts all terms of degree at least two at depth at least $a+2$, and a subsequent prime-to-$p$ power multiplies the first nonzero residue by a unit.
Thus the order is $T$ through depth $s$ and $Tp^{j-s}$ beyond it.
The present argument uses only the return congruence and so includes $p=2$ and nonsquarefree reduction.

For any return $L_j$ the divided value lies in $\mathbb Z[\alpha]$ and is nonzero by nontorsion.
An integral representative exists by the definition of this ring.
The first denominator factor becomes the local parameter and the other has nonzero value $\alpha^{L_j}-1$, giving a simple pole with coefficient $p^{-j}$ for every allowed representative.
The finite joint maxima equal one by integrality and the constant coefficient of $G_j$.
The two circle means of the log moduli of the denominator factors are $\log^+|\sigma\alpha|^{-1}$ and zero.
The embedding mean of the first is $h_0$ by the product formula.
Factoring out $G_j$ almost everywhere gives exactly the displayed joint height in the candidate, including common circle zeros by logarithmic integrability.

For each fixed unit and prime, at least one of the selected indices therefore has cost greater than $H$ for **all** returns and representatives at that index.
The index may depend on the prime and the unit, and the argument gives no guarantee that it exceeds $s$.
The proof assumes no condition at a sparse denominator.
It supplies no family of presentations of bounded joint height on shrinking records and gives no conclusion about a uniform gap for arbitrary positive total logarithmic Mahler measures.

### Evidence used

I checked the decisions for the fixed Claim inputs used in the proof.
The v22 estimate serves only as context.
For C904 v284 and v313, C1028 v20 and C1036 v9 and v11 the bodies ending in one LF before appended assessments match the digest in each corresponding review checked below.
For C855 v2 I checked the fixed statement, the square norm and descent passages and the adopted R1086 coverage of the underlying endpoint bound.
I relied on that reviewed input without reconstructing the earlier capacity argument.
I used the recorded source inspections for the other normalization, Galois and Jensen conventions and checked their application here.
Only AV09 received a new reading of the original source in this review.
The root formula follows by centered Jensen after removing powers at zero, with the interior corrections cancelling the negative root logarithms and the boundary zeros contributing zero.
The available source evidence suffices for the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v24 statement](../../claims/Yin_C_G1028_v24.md#statement) | I checked all quantifiers, normalizations and conclusions in (1)–(5). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1028_v24.md#origin) | I distinguished the comparison with v22 from the inputs used here. |
| [Finding](#finding) | [Two images](../../claims/Yin_C_G1028_v24.md#pair) | I checked the sign argument, the quadratic obstruction and the projection constant in (6)–(7). |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G1028_v24.md#cover) | I checked (8)–(10), both eliminations, connectedness, counts and replacement inside the group. |
| [Finding](#finding) | [Ordinary values](../../claims/Yin_C_G1028_v24.md#values) | I checked (11)–(14), simultaneous lists, component selection and all height costs. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1028_v24.md#determinant) | I checked (15), the zero row case, the two minors and the dimension bound. |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked (16)–(17), the gap inequality, offset induction and factorials. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G1028_v24.md#count) | I checked (18), strict thresholds and absorption of constants on all sublists. |
| [Finding](#finding) | [Joint height and returns](../../claims/Yin_C_G1028_v24.md#cost) | I checked the transfer to (4), the interval bound and the order of the return quantifiers. |
| [Finding](#finding) | [C1028 v22](../../claims/Yin_C_G1028_v22.md#statement) | I checked the single-value comparison only, with no reliance on its estimate. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, absolute height, rational height and bounded-degree finiteness. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, relative weights, extension invariance and common scaling. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal orders and absolute prime norms in the finite terms. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the orbit, fixed field and splitting field statements in characteristic zero. |
| [Finding](#finding) | [AV09 edition](../literature/AV09/readme.md#torino) | I checked the author manuscript and the one-page offset from PDF numbering. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#conic-cover) | I checked the height, (6.23), both exponents and the simultaneous homogeneous cover in Theorem 6.1. |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked the offset method and the local parameter with the new cutoff proved in v24. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I checked the domain of Part A and the normalization of the raw norm. |
| [Finding](#finding) | [C855 v2 unit norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17)–(SC19) with the actual degrees and all embeddings. |
| [Finding](#finding) | [C855 v2 endpoints](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the two endpoints giving (SC20) for every nontorsion unit. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1)–(3) for a pair in one variable before cancellation over any number field. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds on the retained rows. |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | I checked the size, rank contradiction and coefficient height of the resulting pair. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the mass bound and box sizes used for the univariate input. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used the one-variable root formula with its leading modulus and multiplicities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and integrability of the logarithm. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with Laurent shifts and zeros on the circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros in the electronic edition as recorded. |
| [Finding](#finding) | [C1036 v11](../../claims/Yin_C_G1036_v11.md#statement) | I checked the hypotheses for the exact order test and the representative at that order. |
| [Finding](#finding) | [C1036 v11 order](../../claims/Yin_C_G1036_v11.md#order) | I checked the original ring, finite quotients and the depth calculation for odd primes. |
| [Finding](#finding) | [C1036 v11 heights](../../claims/Yin_C_G1036_v11.md#heights) | I checked the pole parameter and the joint maximum before cancellation. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I verified prior coverage of the raw square norm bound and its descent for C855 v2. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the one-variable minors and common translates in C904 v284. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the comparison of local weights in C904 v313. |
| [Finding](#finding) | [R3348](Yin_R_G3348_v1.md#finding) | I checked the C1028 v20 derivative and block argument at the earlier cutoff. |
| [Finding](#finding) | [R3349](Yin_R_G3349_v1.md#finding) | I checked the offset and factorial coverage for C1028 v20. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the source scope of the C1036 v9 root identity. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the centered Jensen deduction used in C1036 v9. |
| [Finding](#finding) | [R3420](Yin_R_G3420_v1.md#finding) | I checked the order and local height coverage for C1036 v11. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I checked the exact depth and pole calculation for C1036 v11. |
