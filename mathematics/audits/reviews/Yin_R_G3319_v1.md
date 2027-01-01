---
author: Yin
---

# Geometric factors and excess multiplicities under monomial maps

## Finding

At 2027-01-01T13:10 UTC I found **no mathematical gap** in the full [C1028 v9 argument](../../claims/Yin_C_G1028_v9.md#statement) for Sheng Yin.
The reviewed working file had SHA-256 `643E2B47D44BEBC0F163AEC24DC275A908786ADE8BD8F09DC3C8D013C6D920A5`.
I checked (A), (B), (1) through (10), both hypotheses on poles, the simultaneous choice of quotient and the final parameter estimates.
This finding concerns the intermediate comparison only.
The existence of a uniform gap for positive total logarithmic Mahler measures of integer polynomials remains undecided by this argument.

I was a Codex reviewer in a separate context with no role in developing the proof.
I received the fixed candidate, review instructions, applicable rules and access to the cited local inputs.
I formed my first findings from the candidate and the relevant mathematical bodies of its fixed Claim inputs with assessment histories withheld.
I then checked the applicable input decisions, review passages and source records.
No development dialogue or author defense entered the review.

### What the height measures

For each finite argument the coefficients of the polynomials, their geometric factors and the required roots of unity lie together in a number field.
Over a prime the minimum order scales by the relative ramification index and the log norm by the residue degree.
The sum of the products of these two indices over the primes above a given prime is the relative degree, which is also the number of extensions of each complex embedding.
This works for negative orders and counts both members of a complex pair.
The product formula cancels scalar changes and the product of two nonzero normalized reductions is nonzero.
Thus the finite term adds under multiplication and the triangle inequality gives subadditivity of $\lambda$ independently of the field degree.

After removing a monomial at zero, centered Jensen gives the stated root sum with the leading coefficient and with zero correction at boundary roots.
In several variables the positive part is bounded and the integral in the last variable is bounded below by the logarithm of its leading coefficient in the others.
Induction gives a null exceptional set and an integrable negative part.
Taking the same extreme coefficient in every embedding gives a lower bound canceled or exceeded by the finite contribution.
Hence $0\le\mathcal H\le\lambda$ and the height of a one-variable polynomial is the sum of the absolute heights of its roots with multiplicities.
For an integer polynomial of content $d>0$ this gives $\mathcal H=m-\log d$ while the total measure $m$ retains the full leading coefficient term.

### Changes of variables and the cyclic estimate

An injection preserves coefficient lists and Haar averages because every nontrivial character stays nontrivial on pullback.
Integer row and column reduction gives basis changes, extra variables and positive powers.
Width additivity excludes genuine factors involving an extra variable.
After shifting off initial powers, distinct primitive irreducibles of positive width have disjoint simple nonzero roots in an algebraic closure of the fraction field of the other variables.
Powering preserves that disjointness and simplicity since the derivative is nonzero at every preimage.
Unchanged content excludes new factors in the coefficient ring.
Thus radicals commute with injections, including injections with torsion in the cokernel, even when irreducibles split.

For a divisor of $f$, equal weights force $g$ to divide a difference of $Y$-exponents of modulus at most $M<g$.
The two $Y$-exponents and then the $X$-exponents coincide.
This preserves the list of coefficients in the Laurent ring of the free variables and works for negative $a$.
Width zero reduces to an injection and includes the only possible case $a=0$.
All coordinate shifts used before differentiating preserve widths and heights.

For a factor $Q_1$ of positive degree $q$, the nonzero end coefficients, discriminant and specialization exclude only null sets of parameters and finitely many circle points per remaining fiber.
Simple roots give locally analytic branches and measurable symmetric sums.
On the grid $t^g=X$ the $t^a$ exhaust the solutions of $Y^g=X^a$, so the product of the distances from $y$ is $|y^g X^{-a}-1|$.
The same finite term $\nu(Q_1)$ enters $h,h_{\ast},h_0$, and $\nu(A_1)\le\nu(Q_1)$ gives $h_0\ge0$.
The circle calculations averaged over all embeddings give $h-h_0$ and $g(h_{\ast}-h_0)$ in (6).
Subtracting the signed sum from twice the positive part bound leaves $2q\log 2+2gh-g(h_0+h_{\ast})$ as an upper bound for the integral of $|u|$.
This proves absolute integrability.
The triangle inequalities for $T$ and $T-1$ give (7).

The Sylvester rows give the bounds $d_1=gN+q|a|$ and $q$ for the two degrees of $L$, with equality in the second by the root product.
If the constant coefficient in $U$ vanished identically, the grid would give infinitely many zeros of the nonzero specialization of $Q_1$.
Conjugating coefficients and reversing $X$ gives the two level tests since $\overline{W'}$ equals $r^2/W'$ or $e^{-2i\phi}W'$ on the respective levels.
At one regular $X_0$ the two root lists are finite and avoid zero, so only finitely many products or quotients can defeat each test.
Degree $2qd_1$ in $X$ and at most $q$ branches per point give $2q^2d_1$ pairs even for coincident values.
Nonnegative integration over the monotone intervals counts all angular translates, with zero variation on constant pieces.
The exceptional levels may depend on the free variables because this estimate precedes averaging.
Concavity after division by $q$ bounds the mean in (8) by $\log(1+Cqd_1)+2\log(1+2\log 2+2gh/q)$, which is $O(\log B'+h)$.

Only the terms differentiating each of the $e$ copies once survive modulo $Q_1$ in $\Delta^e f$.
If $Q_1$ divided $\Delta Q_1$, total degree would force a scalar multiple and hence a single weight, impossible here by noncollision.
This proves nonvanishing of the resultant over the generic parameter field.
Its bidegree $(r,q)$ and the integral weights give $\nu(\mathcal R)\le r\nu(Q_1)+q\nu(f)$.
Dividing by the length separately at each embedding subtracts $q\log\ell(f^\sigma)$ from the signed branch sum.
The lower bound is therefore $-r h_0-q\lambda(f)$.
The positive part costs at most $2eq\log B'+M(h-h_0)$ since $gN+|a|M\le (B')^2$.
The remaining coefficient of $h_0$ is $r-M\le0$, proving (9) even for a degree drop.

Implicit differentiation gives $X\partial_X Q_1=i\dot y\partial_Y Q_1$ on a regular branch.
The identical factorials cancel and the ratio of the first derivatives is $iy\dot T/T$.
When $|W'|\le1/2$, the factor $|T|^{-e}\max(1,|y|)^M$ costs at most $2^e(3/2)\le4^e$.
This gives the displayed small-value bound almost everywhere, and elsewhere $\log^-|W'|\le\log 2$.
The variation term $eqh$ is at most $Mh$.
Weighting by $e_A/e$ costs at most $M\lambda(f)$ for the length term and $M\mathcal H(f)$ for the height term, since each $e_A\le e$.
The other sign costs at most $M\log 2$ by (7).
This proves (B) for arbitrary subproducts without a factor count or a coefficient estimate for the divisor.

### The radical through one specialization

Over $\mathscr R=K[\boldsymbol z^{\pm1}]$ noncollision retains the entire coefficient list of every shifted $Q_i$ in the two active coordinates.
Its image has positive width and unit content, so the factors in the free variables cancel exactly once in the radical ratio.
Coprimality and separability over $E(X)$ persist over $k_1(X)$, and the same tests over $E(Y)$ handle components depending only on $X$.
By primitivity and separability the distinct irreducible factors of positive $t$-width of $f^\ast$ have disjoint simple roots over $k_1$.
At $\beta$ the ratio has order $(\sum_i h_i(\beta)-1)_+$, independent of the original exponents $e_i$.

The operator $\Delta-w_0$ loses exactly one copy along each active prime since the leading term after division by $Q_i^{e_i-1}$ contains $e_i\Delta Q_i$ times a nonzero class.
The full content $c$ divides $G_1$ because differentiation leaves the free variables fixed.
Hence division by $B_1$ removes the entire gcd, including the vertical powers.
At $\beta\ne0$ the specialized derivative loses at most one order, so subtracting $\sum_i(e_i-1)h_i(\beta)$ leaves at least $u_\beta$ for both quotients.
This makes the map to $k_1[t]/(H)$ well defined, including negative powers of the unit $t$.

Over $k_1(X)$ the relation multiplier has degree below $h_1$ because $\deg_Y f_1=M-h_1$ and $\deg_Y G_2\le M-h_1$.
Thus the row rank is $2M-h_1=q_1$.
Modulo $X-x$ the simple roots of $t^g-x$ give distinct evaluations with distinct $\beta^a$ by coprimality.
A common vertical line would contradict the full division.
The nonzero specialized polynomial bounds the number of evaluations by $M-h_1$, so interpolation gives surjectivity on this fiber.
Any nonzero remaining finite dimensional quotient would have an eigenvalue $x$ among the $\beta^g$ and a nonzero reduction there.
This proves surjectivity on the full algebra including nilpotents.

Polynomial diagonalization gives a finite dimensional cokernel whose characteristic polynomial divides every maximal minor.
On each local summand of the quotient the action of $X=t^g$ has diagonal $\beta^g$ repeated $u_\beta$ times.
The exponents therefore add at coincident powered roots.
Multiplication by $B_1$ is injective and the intermediate dimension is exactly $q_1$, so a nonzero original minor exists and each such minor retains the divisibility.

As a check with a free variable take $c_1=z+2$, $P=c_1^6 X-1$, $L=c_1^6XY^2-3c_1^2+2Y^2$ and $f=P^3L^2$ with $(g,a)=(6,-1)$.
Both factors are primitive over the Laurent ring in $Y,z$ and linear in $X$ over its fraction field, and $M=4$.
Here $L^\ast=t^{-2}(c_1^2t^2-1)^2(c_1^2t^2+2)$.
At each of $\beta=\pm c_1^{-1}$ the orders of $f^\ast,G_1^\ast,B_1^\ast$ are $7,6,4$ respectively.
The defect has order two at each root and the same powered value $c_1^{-6}$ receives four copies.
The norm is $(c_1^6X-1)^4$, including its coefficient in the free variable.

In general multiplication modulo $t^g-X$ gives the norm with its full leading coefficient.
Reduction modulo any prime element of $\mathscr R$ leaves a nonzero multiplier in the field generated by $t$ over the residue rational function field in $X$, by distinct exponent classes modulo $g$.
Thus the determinant is primitive and zero remainder over $k_1$ descends first to $E$ and then to divisibility over $\mathscr R$ by content.
After powering, the rotations preserve Haar probability and all finite coefficient maxima.
Hence the norm has height $g\mathcal H(H)$.
Expansion of the original minor uses at most the product of the column lengths at infinity and the product of the maxima at finite places.
With shifted weights in $[0,D_{\ast}]$ this costs at most $q_1(\lambda(f)+\log(1+D_{\ast}))$, giving (5) since $q_1\le2M$.

### The common quotient and accumulation of errors

Reverse rounding after $j$ choices gives a representative of norm at most $B\sqrt{1+j/4}\le R_{\ast}$ for each projected length at most $B$.
A shortest positive projection generates its group on its line, preserving saturation by induction inside each saturated kernel.
This proves the common stopping criterion and $D\le B^l$.
Every support difference of length at most $W$ killed by any compatible map already lies in $\Lambda$.
Consequently all intermediate full products have the same surviving coefficients as $F_w$, even after cancellations in the first quotient.
They have $\lambda\le J$ and every divisor has nonzero image.
The identical construction applies to the integral lists with the common bounds in (1), including their prescribed removal of zero image rows.

The projected lattice has rank $h$ and volume $D_I/D$ by basis extension.
The Euclidean minimum bound in its span and in the dual of reciprocal volume gives $T\ge B/\sqrt h$ and $\|v\|_2\le\sqrt h/T$.
The functional on $I$ is integral, nonzero and annihilates $\Lambda$, so its kernel is saturated of codimension one.
For a row basis matrix $E_1$ of $I$, the expression $v=E_1^{\mathsf T}(E_1E_1^{\mathsf T})^{-1}E_1v$ clears denominators by $D_I^2$.
Saturation extends the functional integrally and reducing in the complementary minor vectors costs at most $n^{3/2}D_I$.
Those vectors cut out $I$ on integral points.
The remaining functionals restrict to $v,gv$ there before the substitution and to zero afterwards, giving exactly the two required kernels.

The original diameter bounds the lifted widths even after support points disappear.
Since $M/g\le hW/(B\xi)$ and $g\le D_I^2\le (B^l(B\xi)^h)^2$, we have $g>M$ and both logarithmic costs are $O(n\log(2nWB)(1+\log\xi))$.
Using $(1+\log\xi)/\xi\le1$ and (1), the sum of the two errors per step is at most an absolute multiple of $\eta(1+\log C_0)/(C_0 n^4 L_0^3)$.
One absolute choice ensures $\eta/(3n)$ for all the maps.

At each step the image of the current radical contains the next radical as a divisor because every image prime comes from some original factor.
The change of height between successive radicals therefore costs (B) on the current radical plus (5) divided by $g$.
Over at most $n$ steps this costs $\eta/3$, including a final injection of zero cost.
Transporting the initial radical as a divisor gives a second error of at most $\eta/3$.
The final radical divides that transported product, so the difference is nonnegative and at most $2\eta/3$.
The first bound in (A) uses just the transported divisor estimate.
A chain of length zero and a quotient of rank zero satisfy the same conclusions.

### Cancellation, translating constants and directions

Write $d_A=\operatorname{ord}_A V-\operatorname{ord}_A U>0$ and $q_A=\operatorname{ord}_A Q$.
At a nonzero nontorsion root of $A_w$ of multiplicity $j$, the absence of another contributing geometric prime of $F$ would give pole order $jd_A$ and covering order $jq_A$, since $Q$ divides $W_1$.
Support coverage excludes this when $q_A=0$.
Order coverage excludes it whenever $d_A>q_A$, exactly the condition for a factor of $D_0/\gcd(D_0,Q)$.
This accounts for common factors already present in $U,V$ as well as further cancellation after substitution.
A distinct contributing prime adds at least one copy to the $j$ in $S_w$, leaving at least $j$ after removing the image radical.
Summing the absolute root heights gives (10) separately for each $A$, since torsion roots cost zero and monomial shifts do not affect height.
The argument also covers an image with no nontorsion root.

The complementary minors give spanning integral functionals of norm at most $\sqrt n D$ by the Gram determinant expansion.
Width additivity gives a positive width $b\le Z$ for each nonunit in question.
Restriction to the difference lattice preserves that width, absolute irreducibility and height, even for a nonsaturated inclusion.
For rank $r\ge2$ I checked the bound in C955 v1 by following the $p^r$ distinct translates through localization.
Their distinctness follows because the exponent differences generate the chosen lattice, and each translated prime survives localization by its positive width.
For $q=p^r$ and $N=qb$, the squared pair resultants give $q(q-1)b$ factors of $1-\zeta_p$ after local normalization, while restoring the scale has degree $q(2N-2)$.
The integrated Vandermonde bound on the mean log modulus of the discriminant is $N\log N+(2N-2)q\mathbb E_\sigma m(A^\sigma)$.
Combining the two estimates gives $2(q-1/b)\mathcal H(A)\ge (q-1)\log p/(p-1)-\log(bq)$.
For $4p_0<p<8p_0$ the two losses $r\log p$ and $\log b$ each cost at most a quarter of $p^{r-1}\log p$, giving C955 (2).
Since $Z\ge1$, a prime above $\lceil2\log(2+Z)\rceil$ and at most twice that integer qualifies and is at most $6\log(2+Z)$.
Thus (2) and (10) exclude rank at least two.

Rank one gives a linear factor in a primitive character over the algebraic closure after removing a monomial.
Evaluation at its nonzero constant forces cancellation separately in every coset of the primitive line.
A fixed support point of $V$ therefore has a partner and at most $s-1$ differences can supply directions up to sign.
Each copy costs at least one in a bounded integral direction nonzero on that line, so at most $Z$ copies occur there.
The diameter of $V_0$ is at most $W$ by additivity in every real direction.
The two distinct projected support points stay distinct in every compatible image and their difference is a nonzero integral multiple of $w'(\gamma)$, proving both bounds in (4).

For a check on the scope of (3), take $U_0=X-2$, $V_0=Y-2^{1/g}$, $W_0=Q=1$ and $w=(g,1)$.
One can fix $W=2$, $J=\log 9$ and a sufficiently small $\eta$ for (2) with $D=1$.
For integers $g>R_{\ast}$ the kernel has no nonzero tested vector, so indeed $D=1$.
The denominator cancels in the image and the translating constant has infinite order and height $(\log 2)/g$.
Thus arbitrarily small positive heights are compatible with the original coverage hypothesis.

Three translated boxes give diameter at most $6\sqrt n R$ by summing their diameters.
The length at each embedding is bounded by the coefficient maximum times the support size, giving the stated choice of $J$ by subadditivity.
Under the final growth assumptions $L_0=O(\log x)$, $\log B,\log R_{\ast}=O(\log x)$ and $D\le B^n$ gives both remaining bounds of order $O(n\log x)=x^{o(1)}$.
In particular $\eta\log(2+Z)$ tends to zero.
Coverage is required at the original map and the result gives no assertion about residues or multiplicative orders after reduction.

### Source evidence and scope

I found the cited evidence sufficient for the uses above.
The selected decisions for C147 v302 and v305 through v308, C904 v275 and v309 and C955 v1 refer to the inspected versions.
I compared the relevant passages and bindings of [R2543](Yin_R_G2543_v1.md#finding), [R2548](Yin_R_G2548_v1.md#finding), [R2549](Yin_R_G2549_v1.md#finding), [R2551](Yin_R_G2551_v1.md#finding), [R2552](Yin_R_G2552_v1.md#finding), [R2203](Yin_R_G2203_v1.md#finding), [R2861](Yin_R_G2861_v1.md#finding) and [R2441](Yin_R_G2441_v1.md#finding) after reconstructing the argument.
The integral comparisons in C147 supply methods whose extension to algebraic coefficients is justified above.
The minimum orders in C904 v309 bound the detected order between the least and greatest pole orders across embeddings.
Only the implication from a common pole is relevant to the motivation, and (A) and (3) use the explicit hypotheses of v9.

I used the local source inspections at their recorded editions and depths.
Den09 supplies the convention and Hay59 supplies the centered Jensen formula after removal of zeros at the center.
The recorded normalization issue in Den09 and the electronic display issue in Hay59 do not enter these uses.
BGH21 supplies the valuation convention and the JT26 inspection specifies the resultant normalization.
I accept the inspected content lemma of Hun74 over the Laurent coefficient domains, the first minimum consequence of Hen02 in the real spans and the prime interval of Erd32 at the indicated integers.
I did not re-audit the original source proofs, including the proof of Minkowski's theorem and the central binomial estimates for the prime interval.
I made no Task assessment or claim of formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v9.md#statement) | I checked all parameters, every allowed map and divisor, both forms of coverage and the bounds (A) and (2) through (4). |
| [Finding](#finding) | [Pole question](../../claims/Yin_C_G1028_v9.md#origin) | I checked the role of common poles and distinguished the motivation from the explicit coverage hypotheses. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1028_v9.md#heights) | I checked the field extension, scalar invariance, additivity, logarithmic integrability and root normalization. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G1028_v9.md#injections) | I checked both heights and the preservation of squarefreeness and coprimality under exponent injections. |
| [Finding](#finding) | [Cyclic substitution](../../claims/Yin_C_G1028_v9.md#cyclic) | I checked the assumptions of (B) and (5), coefficient preservation, coordinate shifts and zero width. |
| [Finding](#finding) | [Branch integrals](../../claims/Yin_C_G1028_v9.md#branches) | I checked the grid, free variables, embedding averages, both level counts and (6) through (8). |
| [Finding](#finding) | [Differentiated resultant](../../claims/Yin_C_G1028_v9.md#resultant) | I checked nonvanishing, all finite terms, (9), implicit differentiation and summation for (B). |
| [Finding](#finding) | [Full excess](../../claims/Yin_C_G1028_v9.md#minor) | I checked geometric base change, content, the full gcd, the module quotient and every repeated powered root. |
| [Finding](#finding) | [Norm height](../../claims/Yin_C_G1028_v9.md#norm) | I checked primitive divisibility and both local estimates for the original minor in (5). |
| [Finding](#finding) | [Lattice flag](../../claims/Yin_C_G1028_v9.md#flag) | I checked the common data, both kernels, lifted widths and the uniform cost per step. |
| [Finding](#finding) | [Successive radicals](../../claims/Yin_C_G1028_v9.md#sum) | I compared the transported initial radical and the radicals taken anew at every step to obtain (A). |
| [Finding](#finding) | [Additional factor](../../claims/Yin_C_G1028_v9.md#poles) | I checked both order contradictions and the full multiplicity charged in (10). |
| [Finding](#finding) | [Binomial directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the rank exclusion, primitive factorization, direction counts and survival in every compatible map. |
| [Finding](#finding) | [Growth and scope](../../claims/Yin_C_G1028_v9.md#size) | I checked the three boxes, image lengths, asymptotics, small translating heights and the limits on conclusions. |
| [Finding](#finding) | [C147 v302 grid](../../claims/Yin_C_G0147_v302.md#fiber) | I checked the root grid and the signs of both logarithmic differences. |
| [Finding](#finding) | [C147 v302 variation](../../claims/Yin_C_G0147_v302.md#logder) | I checked the countable monotone decomposition and angular translates. |
| [Finding](#finding) | [C147 v302 differentiation](../../claims/Yin_C_G0147_v302.md#direction) | I checked the order of differentiation and the identical factorials at a repeated component. |
| [Finding](#finding) | [C147 v305 comparison](../../claims/Yin_C_G0147_v305.md#statement) | I compared the integral divisor bound with the version of (B) using the coordinate sizes. |
| [Finding](#finding) | [C147 v305 averages](../../claims/Yin_C_G0147_v305.md#averages) | I checked regularity for almost every parameter and integration of the signed sums. |
| [Finding](#finding) | [C147 v305 level tests](../../claims/Yin_C_G0147_v305.md#variation) | I checked complex conjugation, the generic test point and uniformity before averaging. |
| [Finding](#finding) | [C147 v305 resultant](../../claims/Yin_C_G0147_v305.md#resultant) | I checked the global resultant estimate used as the model for the finite correction. |
| [Finding](#finding) | [C147 v306 excess](../../claims/Yin_C_G0147_v306.md#statement) | I checked the one-derivative count with one copy per parent. |
| [Finding](#finding) | [C147 v306 components](../../claims/Yin_C_G0147_v306.md#geometric) | I checked separability over the generic field and full removal of vertical factors. |
| [Finding](#finding) | [C147 v306 interpolation](../../claims/Yin_C_G0147_v306.md#minor) | I checked the rank, fiber interpolation and retention of all powers on passage to the quotient. |
| [Finding](#finding) | [C147 v306 norm](../../claims/Yin_C_G0147_v306.md#norm) | I checked the power norm, reduction modulo prime elements and column estimates. |
| [Finding](#finding) | [C147 v307 injections](../../claims/Yin_C_G0147_v307.md#injective) | I checked the reduction to powering and the treatment of coefficient factors. |
| [Finding](#finding) | [C147 v307 vectors](../../claims/Yin_C_G0147_v307.md#lattice) | I checked the Gram denominator, saturated basis extension and complementary minors. |
| [Finding](#finding) | [C147 v307 lifts](../../claims/Yin_C_G0147_v307.md#step) | I checked the two injections and the specialization with exponent minus one. |
| [Finding](#finding) | [C147 v308 lists](../../claims/Yin_C_G0147_v308.md#statement) | I checked the matching radius, image length bound and simultaneous data in (1) and (2). |
| [Finding](#finding) | [C147 v308 projection](../../claims/Yin_C_G0147_v308.md#greedy) | I checked tie selection, reverse rounding, saturation and cancellation on the original supports. |
| [Finding](#finding) | [C147 v308 relative volume](../../claims/Yin_C_G0147_v308.md#relative) | I checked the lattice and its dual in the projected span and the dependence on the relative covolume. |
| [Finding](#finding) | [C147 v308 directions](../../claims/Yin_C_G0147_v308.md#directions) | I checked the existence of a bounded functional of positive width. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding counts and ideal factors in (16) for the extension calculation. |
| [Finding](#finding) | [C904 v309 coefficients](../../claims/Yin_C_G0904_v309.md#statement) | I checked the convention for projective coefficient height used to choose the image bound. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked the two inequalities of (9) as context for the pole question. |
| [Finding](#finding) | [C955 v1 height](../../claims/Yin_C_G0955_v1.md#height) | I checked the sign and normalization of the absolute polynomial height. |
| [Finding](#finding) | [C955 v1 width bound](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) for absolute irreducibility and any positive integral width on the difference lattice. |
| [Finding](#finding) | [C955 v1 translates](../../claims/Yin_C_G0955_v1.md#fibers) | I checked the lattice restriction and distinctness after localization. |
| [Finding](#finding) | [C955 v1 finite discriminant](../../claims/Yin_C_G0955_v1.md#finite) | I checked the scaling degree, pair count and cyclotomic norm in (4). |
| [Finding](#finding) | [C955 v1 integrated bound](../../claims/Yin_C_G0955_v1.md#infinite) | I checked the Vandermonde bound and Haar average leading to (1). |
| [Finding](#finding) | [C955 v1 prime choice](../../claims/Yin_C_G0955_v1.md#rates) | I checked the two losses and the constant in (2). |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I used the Haar probability and natural logarithm convention of arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction from centered Jensen and its attribution. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [BGH21 places](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order, absolute norm and local weights in arXiv 2108.09857v5, Section 2, page 4. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I applied the inspected statement and proof of Lemma III.6.11, pages 162–163, to primitive products and descent. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and root multiplicities in the convention recorded for arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 of arXiv math/0204158v1, page 2, at the statement and Euclidean specialization scope. |
| [Finding](#finding) | [Erd32 interval](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the integer endpoints and ranges of the journal edition, Sections 4–5, pages 197–198. |
