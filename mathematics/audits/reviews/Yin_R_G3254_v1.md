---
author: Yin
---

# Independent review of the irrational ratio bounds in C1024 v3

## Finding

At 2027-01-01T09:40 UTC I completed an independent review of the entire working [C1024 v3](../../claims/Yin_C_G1024_v3.md#statement) for Sheng Yin, the human record author.
The SHA-256 of the file was `C9288B6279D8731567DC03B0F360D031CC8506715688837F80BA012D8D86943B`.
I worked in a fresh isolated agent context and took no part in developing or repairing the proof.
I formed my initial finding from this text and the mathematics of the cited inputs with assessment histories withheld.
I then compared the relevant input decisions, source evidence and earlier review passages with my checks.
I used no development discussion or author defense.

I find both inequalities in (2) justified for every nontorsion product in (1) on a neighborhood of each fixed irrational $\rho$ in $(0,1)$, uniformly in the integer parameters there.
The two issues identified for v2 in [R3250](Yin_R_G3250_v1.md#finding) and [R3251](Yin_R_G3251_v1.md#finding) are resolved in this text.
Equation (5) now has coefficient one at every embedding, and the final exclusion specifies nontorsion products.
I checked the full argument afresh, including the effect of multiplying the exponents in (5) on the circle parametrizations.
This finding concerns the intermediate claim only and makes no Task decision.

### Equations and radial estimates

The cycle calculation uses $f(z)=w$ and $f(w)=z$, allowing $w=z$.
For the converse, $w=u/z$ gives $w^r=u^r/x=y$, so both evaluations use the permitted denominators.
Since $B^*(t)=t^bB(1/t)$ and $G(t)=u\ne0$, inversion is valid for both arguments even when the displayed polynomials share a factor.
At a finite place with $|u|>1$, both leading terms dominate at the larger modulus $R>1$.
This gives $R^{r(b+1)}=|u|^r\le R^2$, contradicting $r(b+1)>2$.
Inversion excludes $|u|<1$, and the same dominance followed by the product equation gives $|x|=|y|=1$ there.

At each complex embedding choose the orientation with $|u|\ge1$.
For $D=R^b$ large enough in terms of $\eta$, the numerator polynomial has modulus at least $D-D^{1-\eta}-1\ge D/2$ and the denominator has modulus at most $3D$.
Consequently $(b+1-2/r)\log R\le\log 6$, with $b+1-2/r\ge b-1$.
This bounds $b\log R$ uniformly, as does the complementary bounded range of $D$.
The smaller modulus is at least $1/R$ and $br\log|u|\le2b\log R$, giving all three absolute bounds in (3) after undoing inversion.

Failure of the neighborhood height bound allows both the radius and the proposed constant to tend to zero.
Then $b\to\infty$ by irrationality and $brh(u)\to0$ since $N\ge br$.
Equation (3) and the finite places give $h(x),h(y)=O(1/b)$, so $T,S,U,V,A$ all have vanishing heights, including for unbounded $r$.
Dividing $xZ(Z-W-1)=u(1-Z/W-Z)$ by $xZ$ gives the signs in $F_U$, and $y^b=T/Z$ and $y^a=S/W$ give the other equation of (4).

### Small heights and the two uses of C904 v271

I checked the relative phase estimate and the descent underlying (2) of [C904 v271](../../claims/Yin_C_G0904_v271.md#statement).
For distinct conjugates the order of the difference dominates the sum of the two orders truncated above at zero.
By the product formula this gives the lower bound $-2h$ for the mean logarithm of the normalized distance.
Equal extension counts transport the entire ordered pair sum over each base embedding.
For relative degree $m\ge2$ the reflected points lie in the closed disk, and the distance comparison and logarithm series at $t=1-1/m$ bound the squared reflected mean on average by $2h+(2\log m+1)/m$.
Indeed the diagonal contributes $(\log m)/(m-1)$ after division by $t$, and the off-diagonal scaling costs $-\tfrac12\log t$.
Changing to phases costs at most twice the mean absolute log modulus, hence at most $4h$.
This yields (3) of that input, with $m=1$ covered by $3\log 2\ge1$.

The embedded relation vectors remain independent by a nonzero minor and are killed by the row-scaled matrix.
In the projection estimate each unordered pair contributes twice to the squared Gram error and at most $2h_{ij}$ to the mean squared row error before doubling the latter.
Thus the height coefficient is $12+4=16$ and the logarithmic coefficient is $6$.
For a dependent list of length $\ell$ satisfying the height threshold, having all degrees at least $64\ell^2\log(2\ell)$ would bound the integer rank loss by $(53/64)(1-1/\ell)<1$.
Adjoining one small-degree quotient allows the corresponding terms to be combined with nonzero coefficient in a minimal relation.
Any proper zero subsum after combining would lift to a proper zero subsum before combining.
The other ratios retain their absolute height bounds, so induction over the enlarged field bounds the degree of the entire ratio field, ending with degree one at length two.

If $h(Z)\to0$ on a subsequence, $h(T/Z)\to0$ there and both $a$-power heights are $a/b$ times the corresponding $b$-power heights.
Every pairwise ratio in either six-term list then eventually has height at most $1/(16\cdot6^2)$.
The descent applies over $\mathbb Q$ to each minimal block of length two through six.
Bounded degree and bounded total measure bound all primitive coefficients by the binomial estimate.
The resulting finite set and the zero-height criterion force every within-block quotient to be torsion on a tail.
A nontorsion unit $u$ has an embedding with $|u|\ne1$.
After dividing log moduli there by $\log|u|$, signs have weight zero and the two argument weights sum to $r$.
For the larger weight $s\ge1/2$, we have $bs>as$ and $bs\ge3/2$, while the four weights other than $bs$ and $as$ are at most $1/2$.
This contradicts equality of weights inside its block.
Thus $h(Z)$ stays bounded below by a positive constant, and so does $h(T/Z)\ge h(Z)-h(T)$.

### Embeddings and the compact projection

For a fixed phase character the algebraic monomial has vanishing height.
Each embedding of its field has the same number of extensions to the field of the tuple, so degree divergence makes the character mean vanish by (3) of C904 v271 over $\mathbb Q$.
The normalized Fejér kernels have integral one by orthogonality and mass tending to zero off any fixed arc about the origin by the geometric sum bound.
Their products give uniform approximation of continuous functions, which suffices for convergence to product arclength.

For a character on $P$ with $(i,j)\ne(0,0)$ the exponent divided by $br$ tends to $i+\rho j\ne0$, since $|2-r|/r\le1$.
A pure nonzero power of $A$ occurs only on the branch $r\ne2$, where it is nontorsion.
Thus every nontrivial fixed character on $P$ has degree tending to infinity by bounded-degree finiteness.
If this fails on $(P,U)$, a fixed character involving $U$ takes a fixed torsion value along a further subsequence.
Raising to its order multiplies every exponent together and leaves a nonzero exponent on $U$.
After orienting its sign, (5) therefore holds for all embeddings with the same $q\ge1$ and coefficient one.
The free case uses the full base $(P,U)$, and the relation case uses just $P$.

Torsion of $U$ or $V$ infinitely often would give $h(Z)=bh(u)$ or $h(T/Z)=bh(u)$ along that subsequence, contradicting the lower bounds.
All their fixed nonzero powers therefore have divergent degrees, and $T/S$ is already a character of $P$.
The uniform upper bound and positive mean of $\log^+|Z|$ give a fixed positive fraction above a fixed $\gamma>0$.
Removing three short arcs uses only these marginal phase limits.
For each of the five units the mean absolute log modulus is twice its height by the product formula.
Markov's inequality at the proposed shrinking threshold removes a fraction tending to zero.

Every sequence of retained samples with indices tending to infinity has a convergent subsequence in the bounded annuli.
The limiting entries satisfy (4), the applicable base equations and (6), since $|W|=|Z|^{a/b}$ and $|\operatorname{ph}(T/S)-1|$ tends along this subsequence to the limiting $|T-S|$.
The cleared equations can admit extra limiting points without losing any of these samples.
A sequence staying a fixed distance from the base projection would contradict this subsequence property.
Continuous cutoffs on shrinking neighborhoods of the closed projection therefore give it product measure at least $\sigma/3$ by convergence of the full base averages.
This step requires no distribution law for the individual lifts in (5).

### Elimination and finite sets on circles

For $U\ne0,1$ the two values $U-1\pm2\sqrt{-U}$ are distinct and cannot both belong to $\{\pm2\sqrt{-U}\}$, since their sum is $2(U-1)$.
At least one fiber of $W-U/W$ thus has two simple nonzero roots, disjoint from the other fiber.
The discriminant has a simple zero, proving irreducibility over the rational function field in $W$ even after extending the constant field to an algebraic closure.
The second quadratic has leading coefficient $-V/T$ and mixed coefficient $V/S$ against $1$ and $-1$ in the first.
Proportionality would force $S=T$.
Interchanging variables changes the discriminant shift to $1-U$ and gives the same obstruction to proportionality.
Clearing a polynomial Bézout identity in each direction leaves a nonzero polynomial in the other coordinate vanishing on every permitted pair.
This gives finite fibers, also when the base admits several choices of $U$ by (5).

On any coordinate circle in the relation case the substitution of $v^q$ covers the circle and $U^q$ becomes a constant times $v^{qn}$ for some integer $n$.
All lifts occur among the $q$ constant roots times $v^n$, with no coprimality requirement.
In either case the parameters are Laurent monomials times constants on each parametrization.
An identically excluded equality gives an empty slice.
Otherwise elimination over $\mathbb C(v)$ fails to specialize at only finitely many parameter values, and a nonzero degree-zero relation permits only finitely many values.
The fixed-parameter result handles all exceptional values.

Conjugation on the circle replaces $v$ by $v^{-1}$ and conjugates the constants.
The four separate monic equations give a finite-dimensional quotient algebra over $\mathbb C(v)$ by successive division, including in the presence of multiple roots.
For products of length at most $m$, clearing the common denominator to power $m$ leaves vectors of fixed length and polynomial degree $O(m)$.
Their complex span has dimension $O(m)$, strictly smaller for large $m$ than the number of monomials of degree at most $m$ in the two products.
The resulting nonzero constant-coefficient polynomial identity specializes by monic reduction away from finitely many poles.
Substitution of $N'=M^\rho$ gives distinct real exponents by irrationality.
A nonzero real or imaginary part has finitely many positive zeros by division by its lowest power, differentiation and Rolle's theorem, starting with a single term.
This proves finiteness on each entire coordinate circle.

### A common modulus and algebraic dependence

The graph of allowed squared moduli and each event $E_j$ are compact projections, with the common modulus in a fixed compact interval.
For fixed duplicated variables and fixed later coordinates, the possible common members as the next coordinate varies lie in the finite set of values along the slice of any one corner.
Each particular member works on a closed set of next coordinates.
If the section of $E_j$ has positive measure, some member works on a set of positive measure, so two independent draws preserve it with positive probability.
Integrating the measurable event $E_{j+1}$ proves the induction without a measurable choice of member or a uniform bound on the slice sizes.
The two opposite corners at the last stage are independent.
A positive intersection probability and one finite fiber of positive conditional intersection probability yield a single $M$ occurring on a set of positive measure.

With $c=\sqrt M>1$ and $e'=c^\rho$ fixed, conjugation followed by multiplication by $-U$ gives exactly (8).
After multiplication by $Z$, the constant part in $W$ of the linear coefficient is $U-1$ in both quadratics.
This forces a putative proportionality factor of one, incompatible with leading coefficients $1$ and $c^{-2}$.
Irreducibility of the first over $\mathbb C(W)$ implies irreducibility over $\mathbb Q(c,e',U)(W)$.
Elimination over the smaller field gives algebraicity of $W$ over $K_0(U)$ and the first quadratic gives that of $Z$.
For $T/Z,S/W$ the moduli are $1/c,1/e'$ and $V\ne1$, so the same argument applies over $K_0(V)$.

Thus $T,S,A$ are algebraic over a field generated over $K_0$ by at most two elements.
For $r=2$, $V=1/U$ leaves one generator for $T,S$.
In each case the finite extension argument bounds the dimension of the span of degree at most $m$ by $O(m^s)$ for $s$ generators, even with relations among them.
The $s+1$ base entries of $P$ have more formal monomials than this bound, hence satisfy a nontrivial polynomial over the same countable field $K_0$.
Each zero set is null by integrating in the last variable off the null set where a chosen nonzero coefficient vanishes.
The countable union remains null with a free $U$ coordinate appended, contradicting (7).

### Total measure, examples and source scope

After shrinking the interval, $N/(br)\le3$ gives $\log\max_\tau|\tau u|\le3C_\eta/N$.
A rational unit would be $\pm1$, so the primitive minimal polynomial of this nontorsion unit is monic, irreducible, noncyclotomic and of degree $d_u>1$.
I checked and accept [Dim19, arXiv 1912.12545v1, Theorem 1 on page 1](../../literature/pdf/Dim19.pdf#page=1) at statement scope.
The lower bound $(\log 2)/(4d_u)$ for the logarithmic house yields $d_u/N\ge(\log 2)/(12C_\eta)$.
Multiplying $Nh(u)$ by $d_u/N$ gives $m(P_u)=d_u h(u)$, with the leading coefficient included in the convention and equal to one here.
Taking the smaller of the two positive constants proves (2) with one constant throughout the interval.

The triple $(1,1,1)$ satisfies (1) with zero measure, so the restriction in the final exclusion is essential.
For odd $a,b,r$ and $s\ge1$, the signs of $B(-s)$ and $B^*(-s)$ give a continuous positive $v(s)$ with $v(1)=1$ and $v(s)\sim s^{b+1}$.
Since $x(s)\sim s^{r(b+1)-1}$, the last point with $x(s)=1$ exists and the subsequent values are at least one, where $B^*$ is negative.
The difference $-G(x(s))-v(s)$ starts at $-2$ there and becomes positive by the larger growth exponent.
Clearing the valid denominators gives a nonzero polynomial, so the intermediate root is algebraic.
At that root $xy=-v(s)^r=u^r$ and $|u|^r=s x(s)>1$.
Nearest odd numerators for increasing odd denominators give the required approximations to any interior ratio.

I found no unresolved source dependency for these uses.
I checked the selected decisions of [C904 v271](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) and [C904 v279](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) and compared the pertinent estimates in [R2177](Yin_R_G2177_v1.md#finding), [R2213](Yin_R_G2213_v1.md#finding) and [R2214](Yin_R_G2214_v1.md#finding).
Only the continuous character argument of v279 is relevant here.
I used the cited source records for conventions, the zero-height criterion, the kernel formula and polynomial division over fields.
I did not re-audit the original proofs of external theorems or compare later editions of Dim19.
The argument leaves rational limits, endpoints and the unrestricted Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v3 context](../../claims/Yin_C_G1024_v3.md#origin) | I checked that the motivating ratio $\sqrt 2-1$ is covered and that the stated changes address the two earlier qualifications. |
| [Finding](#finding) | [C1024 v3 statement](../../claims/Yin_C_G1024_v3.md#statement) | I checked the cycle equations, denominator restrictions, neighborhood quantifiers and both nontorsion bounds. |
| [Finding](#finding) | [Radial bounds](../../claims/Yin_C_G1024_v3.md#radial) | I checked inversion, the unit property and uniformity of (3) in all three integers. |
| [Finding](#finding) | [Heights of powers](../../claims/Yin_C_G1024_v3.md#powers) | I checked the small-height sequence, (4), minimal relations and the weight contradiction for the two large powers. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G1024_v3.md#angles) | I checked the base choices, torsion tests, invariant relation (5) and the simultaneous fraction of embeddings. |
| [Finding](#finding) | [Compact limit](../../claims/Yin_C_G1024_v3.md#compact) | I checked the limiting constraints, uniform proximity and positive projection measure. |
| [Finding](#finding) | [Fixed parameters](../../claims/Yin_C_G1024_v3.md#finite) | I checked the discriminants, mixed coefficients and both eliminations over fields. |
| [Finding](#finding) | [Coordinate circles](../../claims/Yin_C_G1024_v3.md#slices) | I checked all lifts, the exceptional values, the specialized product relation and the irrational powers. |
| [Finding](#finding) | [Constant modulus](../../claims/Yin_C_G1024_v3.md#constant) | I checked compact measurability, successive duplication and the independent opposite corners. |
| [Finding](#finding) | [Algebraic dependence](../../claims/Yin_C_G1024_v3.md#rank) | I checked (8), both coefficient fields, both dimensions of the base and the countable null union. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v3.md#total) | I checked the degree comparison, common constant, torsion example, odd real solutions and limits of the exclusion. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I checked the rational quotient field bound for minimal blocks of two through six terms. |
| [Finding](#finding) | [C904 v271 (3)](../../claims/Yin_C_G0904_v271.md#phases) | I checked relative embedding weights, the normalized distance estimate and the phase bound for fixed characters. |
| [Finding](#finding) | [C904 v271 rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the projection and both error contributions to the dependence threshold. |
| [Finding](#finding) | [C904 v271 descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked minimality after merging and the tower of fields controlling all ratios. |
| [Finding](#finding) | [C904 v279 character argument](../../claims/Yin_C_G0904_v279.md#relative) | I checked the passage from character means to continuous phase tests in the proof of (13). |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | I checked the product formula and height conventions used in the phase estimate of v271. |
| [Finding](#finding) | [Mil22 embedding facts](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero separability input to the extension count in v271. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the natural logarithms and local degree weights in the absolute height. |
| [Finding](#finding) | [Smy08 U001 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, the degree factor, bounded-degree finiteness and the nonzero case of Kronecker’s criterion. |
| [Finding](#finding) | [DTU17 kernel](../literature/DTU17/readme.md#edition) | I checked the recorded normalization of the Fejér kernel from page 15 of arXiv 1601.03978v3. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the field hypothesis for the polynomial example and the Bézout identity in III.3.9 and III.3.11. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the house convention and the recorded scope of the Dim19 statement. |
| [Finding](#finding) | [Dim19 Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I verified the degree, monicity, irreducibility, cyclotomic exclusion and exponent in the 2019 first arXiv version. |
