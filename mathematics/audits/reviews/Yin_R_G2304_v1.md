---
author: Yin
---

# Independent review of integral complementary pairs at a prescribed scalar

## Finding

At 2026-12-27T11:32 UTC I found no mathematical gap in the full [statement and proof of C933 v179](../../claims/Yin_C_G0933_v179.md#statement).
Both finite tests for a prescribed scalar hold with the stated width bounds.
The cyclic hypotheses give one integral column satisfying (5) simultaneously for every $L>d$.
The cut need not preserve (1).
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v179.md`, 515 lines and 30,351 bytes, with SHA-256 `6773381F0FF489731D779C7166E73BF98DCB621C2C4380E4FDCB898D0351AFFF`.
I received the fixed input, original question, review scope and startup facts from the main agent.
I first read the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I formed my findings before consulting the selected input decisions, earlier reviews, source inspection records and cited Task and strategy context.
I used no development dialogue or author defense.

### Reduction and division

Evaluation at $\alpha$ identifies the rational Laurent quotient by $P$ with $\mathbb Q(\alpha)$ because $\alpha\ne0$ and $P$ is minimal.
Inversion preserves this field and induces the indicated automorphism by reciprocity.
The sum of the two field norms vanishes under (1), so a zero value of either entry would force the other to vanish.
Clearing negative powers and dividing by the monic $P$ would then put both in $P\Lambda$.
Thus both are coprime to $P$ over the rationals and invertible modulo $P^2$.
Since $PP^\star=X^{-d}P^2$, division by $VV^\star$ in $\mathcal R$ gives $hh^\star=-1$ for the only possible $h=U/V$.
At a circle conjugate the image of this equation modulo $P$ would be an absolute square equal to $-1$.

For $x,z\in\mathcal X_h$, reduction of $z^\sharp x$ modulo $P^2$ gives $z_2^\star(h^\star h+1)x_2=0$.
After clearing negative powers, coprimality with $X$ gives ordinary divisibility over the rationals, and division by the monic $P^2$ gives an integral quotient.
The Laurent unit $X^{-d}$ therefore gives (6) with no denominator left.
The circle mean of $G(x)$ is positive for $x\ne0$ since $P$ has no circle zeros and a nonzero entry vanishes at only finitely many circle points.
Hence each such energy is a positive integer.

The image $h_0$ modulo $P$ is a unit, so divisibility of either entry forces joint divisibility.
For $x=Pz$ choose a rational Laurent representative $\tilde h$ of $h$.
Then $P(z_1-\tilde h z_2)\in(P^2)$ gives $z_1=h_0z_2$ modulo $P$ by cancellation in the Laurent domain before reduction.
It follows that $G(x)=\mathcal N(z)$ vanishes modulo $P$, again with integral divisibility by monicity.
A positive constant survives in the field quotient.
This proves (7) and the automatic nondivisibility for every exact scalar at the prescribed residue.

At level two in v175 there are $2d+2$ unknowns and at most $2d$ independent rational constraints.
For a nonzero solution of degree at most $d$, the nonzero polynomial $X^d\mathcal N(x)$ is divisible by $P^2$ and has degree at most $2d$.
The quotient is a positive constant by circle evaluation and is integral for integral coefficients by the extreme lag.
That lag forces width $d$, and evaluation at one is injective on the rational kernel since $P(1)\ne0$.
Thus the dimension is exactly two and the rank is $2d$.
Clearing one nonzero vector bounds a finite search for a least scalar because the squared coefficient norm is the scalar times $\|P\|_2^2$.
Evaluation at one identifies the integral kernel with an ideal of $\mathbb Z[\mathrm i]$ because $J_d$ acts there by multiplication by $\mathrm i$.
Rounding both coordinates of a quotient by a least-modulus nonzero value leaves a remainder of modulus at most $1/\sqrt2$ times that minimum, hence zero.
The search therefore attains the $c_h$ of v175, and the nonempty set of positive integral energies has a minimum $\delta_h$.
For the free scalar comparison in the introduction, the lift of a field solution $u\bmod P$ uses the square-zero error $e=1+uu^\star\bmod P^2$.
Multiplication by $1+e/2$ gives norm $(-1+e)(1+e)=-1$ in the rational quotient.

For any admissible $b$, lag $d$ forces $w\ge d$.
The relation $hX^jU^\star=-X^jV^\star$ proves stability under $J_j$.
The mixed product of the two columns of $M$ cancels and the determinant is $X^w\mathcal N(b)=DX^{w-d}P^2$.
Both matrix products in (8) equal $DPP^\star I_2$, including the reversed product by invertibility over $\mathbb Q(X)$.
Equation (6) puts $M^\sharp x/(PP^\star)$ in $\Lambda^2$, and multiplication by $M$ gives $Dx$.
In the reverse direction $My/D$ is integral by the congruence and has the imposed residue since $D$ is invertible in $\mathcal R$.
Multiplying by $M^\sharp/(PP^\star)$ recovers $y$, and taking the Laurent norm and then its constant coefficient gives (2).
Since $M$ is supported in $[0,w]$, the output width is at most the input width plus $w$.
For $w=d$ both endpoint coefficient matrices have determinant $D$ by the constant and top coefficients of $\det M$.
They carry the two extreme vectors of $y\ne0$ to nonzero vectors, giving the exact increase $d$.

### The two smallest energies and the separated pieces

For $j\ne0$ equality in the coefficient Cauchy inequality would make the nonzero finite column $y$ proportional to its translate, impossible at an extreme exponent.
Integrality of $G$ therefore forces scalar one at energy one.
At energy two a nonconstant $G$ has extreme coefficients $\epsilon=\pm1$ at lags $\pm k$.
The $k$ roots of $X^k+\epsilon$ annihilate every intermediate nonzero lag on averaging, and the two extreme terms together contribute $-2$ even for $k=1$.
Nonnegativity forces both entries of $y$ to vanish on the entire set.
The roots are distinct, so the monic divisor $q=X^k+\epsilon$ gives $y=qy'$ over $\Lambda$.
Multiplication by $q$ is injective modulo $D$ by its leading coefficient, including for composite $D$, and the congruence is void for $D=1$.
Thus $y'\in\mathcal L$.
The factor $q^\star q$ already has highest exponent $k$, and the remaining symmetric factor has highest exponent zero and leading coefficient one.
It equals one.
Consequently a minimum of two yields scalar two, while a minimum of one also yields scalar two by adding $J_0x$ to $x$ and using orthogonality.
The converse bounds follow because every exact scalar is its column's energy.

A break at distance greater than $w$ separates the images under $M$ even at their endpoints.
Each piece separately satisfies the coefficient congruence, and its squared norm divided by $D$ is a positive integer at least $\delta_h$.
Disjointness before multiplication makes these energies additive.
A minimizer has just one piece, and at energy at most $C$ there are at most $CD$ occupied positions.
This gives $R_h=w(CD-1)$, including a singleton, and the reverse test follows from (2) for any qualifying nonzero column.
An exact solution gives at most $\lfloor C/\delta_h\rfloor$ pieces of width at most $R_h$ each.

### Integer translations and finite tests

A lag equality between two terms yields a row with at most four signed coordinate occurrences, zero row sum and right side of modulus at most $2R$.
A term of the target contributes no coordinate.
Each original class of equal lags has coefficient sum zero, so its contribution still vanishes at every solution of the system, even when classes merge.
The all-ones vector is in the kernel, giving $r\le s-1$.
Consistency at the original point makes the $r$ independent equations sufficient for the entire affine system.
Expansion of any minor along one row bounds the determinant of order $j$ by $4^j$ inductively, starting with the empty determinant.
In particular $\Delta\le4^r$ and the cofactors for $r>0$ are bounded by $4^{r-1}$.

Fixing the free coordinates modulo $\Delta$ retains the original point.
The pivot changes are integral since $\Delta B^{-1}$ is integral even for negative determinant.
For $r=0$ all coordinates are free with modulus one.
For one varying parameter the designated entry at $\alpha$ is a sum of at most $s$ exponentials.
After grouping equal bases, the first $a$ values determine all $a$ grouped coefficients by the nonsingular Vandermonde matrix.
All bases are nonzero, so vanishing extends to negative integers as well.
Extending one coordinate at a time proves that vanishing throughout $\{0,\ldots,s-1\}^{s-r}$ would contradict the original evaluation.
This includes $s=1$, where a common translation to zero suffices.

On the grid each free coordinate is between zero and $s\Delta-1$.
Each pivot has modulus at most
$$
\frac{r4^{r-1}}{\Delta}(2R+4s\Delta)
\le r4^{r-1}(2R+4s).
$$
Thus the range of the translations is at most $2s(2R+4s+1)4^s$ and appending supports in $[0,R]$ gives exactly the stated upper bound $W(s,R)$.
It increases in both variables.
At fixed $h$ the translated sum remains in $\mathcal L$ by linearity and shift invariance.
The preserved norm $CD$ gives (1) by (2) and (7), with width at most $w+W(C,R_h)$ for the output.
Conversely any bounded witness with the specified norm and congruence gives the same conclusion.
A common shift and the coefficient bound $\sqrt{CD}$ make both searches finite.

For a free residue the total squared coefficient norm is $H$.
Multiplication by $P$ is injective, so the quadratic form $\|PA\|_2^2$ is positive definite and the normal equations on the free coefficients are invertible over the rationals.
The case $p=1$ gives $A=1$.
The constant coefficient gives $a_p\ge1$.
Cutting each entry separately at distances at least $p$ gives width at most $(p-1)(H-1)$ per piece.
Multiplication by $A$ extends each piece to the right by at most $p-1$, leaving products in a given entry disjoint even at distance $p$.
Different entries are orthogonal and each product starts with a nonzero integer.
Hence $s\le\|Ax\|_2^2=Ca_p$ and $s\le S$.
The radius $d+pH$ covers the lag range of the target and the width of every piece.
Preservation of one nonzero entry at $\alpha$ excludes joint divisibility after translation.
A bounded solution already meets the unrestricted conditions, and after a common shift the width bound and coefficient bound $\sqrt H$ give a finite search.

The imaginary part of a complex predictor contributes a separate nonnegative squared norm with zero constant coefficient in the multiplier.
Thus the minimum agrees with C345 v989 at $r=p-1$, including $r=0$.
The minimum is the Schur complement of the trailing Gram block and therefore the ratio $\Delta_p/\Delta_{p-1}$.
The root formula gives $m(A)\ge0$ from $A(0)=1$, so taking the arithmetic mean of $|PA|^2$ bounds $a_p$ below by its geometric mean $e^{2(\mu+m(A))}\ge e^{2\mu}$.
In the upper bound (4) of C345 v989 take $N=d+p-1$, drop $-\log|\operatorname{disc}P|\le0$ and subtract $2\mu$.
This leaves $(d\log(d+p)+2(d-1)\mu)/p$, as in v169 at $t=N$.
The estimate applies for each fixed input.
Taking $p$ large enough makes the error at most $\mu$ and yields $0\le S-C\le C(e^{3\mu}-1)=O(1)$ in the specified regime.
This choice gives no uniform control of $pH$.

### What survives cutting a cycle

Reduction preserves the involution since $X^{-n}-1=-X^{-n}(X^n-1)$.
Thus (2) gives (3) at every period, even when coefficients coalesce.
In the reverse direction the coefficient at residue zero of the cyclic norm counts the squares of all coefficients in the standard cyclic basis.
There are between one and $CD$ occupied positions.
Their successive forward distances sum to $n$, with distance $n$ for a single position.
The strict inequality $n>wCD$ gives a distance at least $w+1$.
Rotation preserves (3) and puts the last occupied exponent at most $n-w-1$.
Consequently $My$ fits in $[0,n-1]$ and its cyclic congruence is a coefficientwise congruence on the line.
The lifted $y$ has squared norm $CD$, so $x=My/D$ has energy $C$.
The additive group of $\Lambda_n$ is free, which permits cancellation of $D$ in (11) and gives $\pi_n(G(x))=C$.

Divisibility of either entry would give $P\mid G(x)$ by (7).
Writing $C-G(x)=(X^n-1)F$ then gives $C=(\beta^n-1)F(\beta)$ for every root of $P$.
Since $P(0)=1$, multiplication by the Laurent polynomial $F$ maps the integral power basis lattice modulo $P$ into itself.
Its determinant is the product of the $F(\beta)$ by evaluation at the distinct roots, and every factor is nonzero.
Thus $C^d\ge|\operatorname{Res}(P,X^n-1)|$, contradicting the second strict inequality in (4).
For fixed $P$ the factors at interior roots tend in modulus to one, and dividing the moduli of the exterior factors by $|\beta|^n$ gives the same limit.
There are no circle factors, so the absolute resultant is asymptotic to $e^{n\mu}$ and both inequalities eventually hold for fixed data.

In (12) the term $\bar z^i z^j$ selects lag $i-j$ in $FF^\star$, giving $\sum_a f_{a+i}f_{a+j}$ without endpoint conditions.
The Gram matrix in v167 uses length $L$ and the one in v168 counts $l=L-d$ shifts.
The divisor is $L$ in both.
The shifts are independent and an orthonormalization with coefficient matrix $B$ gives $BB^{\mathsf T}=G_L^{-1}$.
The squared evaluation norm on their span is $|P(z)|^2v(z)^*G_L^{-1}v(z)$.
Completing the orthonormal basis inside the polynomials of degree below $L$ increases that sum to the monomial sum $L$.
Division by $|P(z)|^2$ is legitimate on the entire circle.
Integration and addition of the two bounds therefore give (5) for the same $x$ for every $L>d$, independently of $n$.
Under (1) the sum of the two autocorrelation matrices equals $CG_L$, giving the exact trace $C(L-d)/L$.

### Examples and scope

The discriminant of the quadratic is five, and the expansion $(t-1)^2+4(2-t)=(3-t)^2$ gives the base identity.
At the larger root $\alpha$, one has $\alpha^m A(\alpha)=2\alpha^{m+1}>2(\alpha-1)=|B(\alpha)|$ for every $m\ge1$.
The cross terms cancel, giving scalar two and width $m+2$ at $h_m$.
For the width-two pair $(U_0,V_0)$ the coefficient norm squared is $11c_{h_m}$.
The nonzero difference $h_m(\alpha)-1$ is $O(\alpha^{-m})$, so the product of the two conjugate values of $U_0-V_0$ has modulus $O(\alpha^{-m}c_{h_m})$.
This nonzero integer gives the stated exponential lower bound.

Scalar one requires two unit coefficients of $y$.
Putting both in one entry would leave a nonzero outer lag, so $y=(\pm X^i,\pm X^j)^{\mathsf T}$.
The equalities $X^2A^\star=A$ and $XB^\star=-B$ give $J_wb=(-A-X^{m+1}B,A-X^{m+1}B)^{\mathsf T}$.
Modulo two the congruence reduces to $A(X^{i+m}+X^j)=0$ in the Laurent domain over $\mathbb F_2$.
Since $A$ survives, exactly $j=i+m$ works with either relative sign.
Both columns $(b\pm X^mJ_wb)/2$ therefore work and exhaust the possibilities up to sign and shift.
The first summand alone supplies exponent zero and the second alone supplies $2m+2$, proving the exact width and $\delta_{h_m}=1$.

For the cyclic example $D=1$ makes the congruence automatic.
The largest exponent is seven and the closing distance is three, with $10>2\cdot4$.
Since $\alpha>2$, the product $\alpha^{10}+\alpha^{-10}-2$ exceeds $16=4^2$.
The nonconstant part of $\mathcal N(y)$ is $X^3+X^{-3}-X^7-X^{-7}$, which cancels modulo $X^{10}-1$.
This gives a specific allowed cut with $G(My)\ne4$ on the line.

For an indivisible entry of span $a$ under (1), v172 gives
$$
C\ge e^{-2(1+a/d)\mu}(1-e^{-2\mu})^{-4}.
$$
At width $d$ this gives $c_h\gg\mu^{-4}$ uniformly in $h$.
For $C\le K/\mu$ it gives $2a\mu/d\ge3\log(1/\mu)-\log(16K)-2\mu$ for each entry.
For the cyclic conclusion along a sequence with $0<\mu\to0$, the line theorem of v167 applies directly to the integral $U$ outside $(P)$ with arbitrary span.
Fix $\eta>0$ and choose an integer $L>d$ at least $d\log^3(3d)\mu^{-(2+\eta)}$ at each input.
Then $\mu C\ge\mu\mathcal Q_L(U)\to\infty$ by (5) and positivity.
The [objective in S33](../../strategies/Yin_S_G0033.md#forcing) still requires a construction with bounded scaled cost on a shrinking subsequence.
The finite tests provide no such construction and the hypothesis on $h$ excludes every input with a circle root.

### Input evidence

I checked the selected decisions and the relevant findings and bindings for the fixed Claim inputs.
The reviewed byte prefixes match [R2300](Yin_R_G2300_v1.md#finding) for v175, [R2298](Yin_R_G2298_v1.md#finding) for v173, [R2297](Yin_R_G2297_v1.md#finding) for v172, [R2294](Yin_R_G2294_v1.md#finding) for v169, [R2292](Yin_R_G2292_v1.md#finding) for v167 and [R2286](Yin_R_G2286_v1.md#finding) for C345 v989.
For v167 I followed the line argument using its established inputs within the coverage of R2292.
In that argument the common word difference $P^s A$ leaves the line error $P^{s-1}AF$ nonzero modulo $P^s$ through all erasures.
The scale $H\mu/(d\log^3(3d))\to\infty$ absorbs the counting loss in (11) there.
The surviving support then requires at least a constant times $(1/\mu)^{(1+\eta/2)\alpha_b}$ bad cells with $(1+\eta/2)\alpha_b>1$, exceeding the available $O(1/\mu)$ independently of the span.
I did not repeat the transitive proof audits.
The current v168 body differs in digest from the working text in [R2293](Yin_R_G2293_v1.md#finding).
I checked the current integral formula directly above.
The qualifications concerning the comparison after (10) and the product limit in v168 affect neither that formula nor its use here.

The local source evidence suffices for the two conventions used directly.
Smy08 U001 records the total natural logarithm with multiplicities in arXiv math/0701397v2, Sections 1–4, printed pages 322–327.
JT26 U001 makes the Section 2 convention of arXiv 2610.33631v1 explicit as a product of evaluations for monic first argument.
I used these recorded inspections without reopening the original papers or auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v179.md#origin) | I checked the distinction between free and prescribed scalars and the role of the two width tests. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v179.md#statement) | I checked all hypotheses, the criteria at energies one and two, both finite tests, the quantifiers in (3) through (5) and the limits on the estimates. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0933_v179.md#residue) | I checked uniqueness, circle roots, the mixed product (6), cancellation of one factor of $P$ and (7). |
| [Finding](#finding) | [Integral division](../../claims/Yin_C_G0933_v179.md#division) | I checked the short search, (8), the inverse maps, both normalizations and the exact endpoint ranks. |
| [Finding](#finding) | [Small energies](../../claims/Yin_C_G0933_v179.md#minimum) | I checked the strict lag bound, averaging, monic cancellation modulo $D$ and both scalar equivalences. |
| [Finding](#finding) | [Gaps](../../claims/Yin_C_G0933_v179.md#gaps) | I checked the disjoint congruences, integer costs, the minimizer and the number and widths of pieces. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0933_v179.md#translations) | I checked the consistent rank reduction, determinant bounds, integral grid, nonvanishing and $W(s,R)$. |
| [Finding](#finding) | [Fixed residue](../../claims/Yin_C_G0933_v179.md#fixed) | I checked the translated congruence, nondivisibility, the converse and finite coefficient bounds. |
| [Finding](#finding) | [Free residue](../../claims/Yin_C_G0933_v179.md#free) | I checked (10), the cut at distance $p$, both directions of the test and the asymptotic choice of $p$. |
| [Finding](#finding) | [Cyclic cut](../../claims/Yin_C_G0933_v179.md#cycle) | I checked reduction at every period, rotation, the lifted congruence, (11), the resultant contradiction and eventual admissibility. |
| [Finding](#finding) | [Gram estimate](../../claims/Yin_C_G0933_v179.md#gram) | I checked (12), the pointwise basis bound, simultaneous lengths in (5) and the exact trace under (1). |
| [Finding](#finding) | [Quadratic example](../../claims/Yin_C_G0933_v179.md#quadratic) | I checked every $m$ in the stated range, both signs, completeness of the list and the exact width. |
| [Finding](#finding) | [Ten positions](../../claims/Yin_C_G0933_v179.md#cut) | I checked both strict thresholds, the closing gap and the cancellation of distinct Laurent lags on the cycle. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0933_v179.md#limits) | I checked the short cost, the span bound for each entry, divergence for the cut column and the remaining construction problem. |
| [Finding](#finding) | [v173 field test](../../claims/Yin_C_G0933_v173.md#norm) | I checked the necessary relative norm in the introduction and the scope of its converse modulo $P$. |
| [Finding](#finding) | [v175 minimum](../../claims/Yin_C_G0933_v175.md#statement) | I checked the free scalar criterion and the definition of $c_h$ at level two and width $d$. |
| [Finding](#finding) | [v175 field and lift](../../claims/Yin_C_G0933_v175.md#field) | I checked inversion, the exclusion of circle conjugates and lifting an element of norm minus one. |
| [Finding](#finding) | [v175 interpolation](../../claims/Yin_C_G0933_v175.md#interpolation) | I checked the dimension, width and positive scalar of every nonzero short column. |
| [Finding](#finding) | [v175 integral lattice](../../claims/Yin_C_G0933_v175.md#integers) | I checked attainment by $x_h$ and minimality by evaluation at one and Gaussian division. |
| [Finding](#finding) | [v175 longer columns](../../claims/Yin_C_G0933_v175.md#longer) | I compared (4) and (5) there with (2) here at $w=d$ and $D=c_h$. |
| [Finding](#finding) | [v175 example](../../claims/Yin_C_G0933_v175.md#example) | I checked the same-residue comparison and the exponential lower bound from the two conjugate values. |
| [Finding](#finding) | [v175 short cost](../../claims/Yin_C_G0933_v175.md#cost) | I checked the level-two exponent with numerator span at most $d$. |
| [Finding](#finding) | [C345 v989 minimum](../../claims/Yin_C_G0345_v989.md#statement) | I checked the complex predictor convention and (4) for all $r=p-1$. |
| [Finding](#finding) | [C345 v989 equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the real rational normal equations and the ratio of successive Gram determinants. |
| [Finding](#finding) | [C345 v989 volume](../../claims/Yin_C_G0345_v989.md#width) | I checked the exponent in the determinant upper bound at $p$ shifts and the sign of the discriminant term. |
| [Finding](#finding) | [v169 prediction](../../claims/Yin_C_G0933_v169.md#gram) | I checked the fixed-input inequality (4) at $t=d+p-1$, including $p=1$. |
| [Finding](#finding) | [v168 indexing](../../claims/Yin_C_G0933_v168.md#statement) | I checked the shift count against the length and the factor $1/L$. |
| [Finding](#finding) | [v168 integral](../../claims/Yin_C_G0933_v168.md#predictors) | I checked the current integral representation by extracting the lags of the Laurent product. |
| [Finding](#finding) | [v172 quotient](../../claims/Yin_C_G0933_v172.md#statement) | I checked the hypotheses and (5) for each indivisible entry, including the exponent of the span penalty. |
| [Finding](#finding) | [v172 integral consequences](../../claims/Yin_C_G0933_v172.md#integer) | I checked the integral product lower bound and both uses of the circle supremum. |
| [Finding](#finding) | [v167 line theorem](../../claims/Yin_C_G0933_v167.md#statement) | I checked (1) and the application of (2) with the fixed positive parameter, arbitrary span and no period constraint. |
| [Finding](#finding) | [v167 scales](../../claims/Yin_C_G0933_v167.md#scales) | I checked the length choice on the line and the conversion from coefficient sums to the window residual. |
| [Finding](#finding) | [v167 local recurrences](../../claims/Yin_C_G0933_v167.md#local) | I followed the collision count and overlap argument on the good cells. |
| [Finding](#finding) | [v167 single polynomial](../../claims/Yin_C_G0933_v167.md#common) | I checked how the common word difference removes dependence on the total span. |
| [Finding](#finding) | [v167 erasures](../../claims/Yin_C_G0933_v167.md#erase) | I checked retention of the nonzero class modulo the required power of $P$ on the line. |
| [Finding](#finding) | [v167 pressure](../../claims/Yin_C_G0933_v167.md#local-pressure) | I checked the order of the losses in (11) using the established count and pressure inputs covered by R2292. |
| [Finding](#finding) | [v167 subdivision](../../claims/Yin_C_G0933_v167.md#branches) | I checked the exponent in the contradiction with the number of bad cells for fixed positive $\eta$. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the monic specialization of the total natural logarithm with all roots counted. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with second polynomial $X^n-1$. |
| [Finding](#finding) | [G0001 context](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I identified the cited continuation and its unrestricted mathematical objective solely as context. |
| [Finding](#finding) | [G0002 context](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the restricted hypotheses to the common unrestricted alternatives solely to delimit this review. |
