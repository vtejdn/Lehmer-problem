---
author: Yin
---

# Signed powers and short ternary multiples in C931 v15

## Finding

At 2027-01-01T07:43 UTC I found **no mathematical gap** in the full intermediate argument of [C931 v15](../../claims/Yin_C_G0931_v15.md#statement) at working SHA-256 `E17E0CFE77BDD54369696D70AAF9A2C85ED884CDB3A4D80548A0D8441A60DE4F`.
The simultaneous divisibility and initial form restrictions hold on the stated shrinking sequences.
The count of factors applies to every admissible nonzero product, and the general construction of a pair remains open.
This finding gives no Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I received the fixed candidate, the objective, the requested checks and the responsible agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then checked the applicable fixed decisions, review evidence, local source inspections and context, including the passages of C231 and C281 that follow their histories.
I received no proof-development dialogue or author defense.

### Records and the two ideals

The root sum follows by removing the monomial at zero and adding the interior Jensen terms to the logarithm of the remaining constant modulus.
Boundary zeros have integrable logarithms and contribute zero correction.
This retains multiplicities and $\log|a|$ and gives the total natural logarithm even for constants.

The ceiling from the constant two bounds the degree-$j$ coefficients by $2\binom ji$, so the positive minima are attained in every bounded degree.
Failure of a uniform gap would force infinitely many strict decreases to zero.
Below $\log 2$ a minimizer has leading coefficient of modulus one, and removal of a zero root would contradict strict decrease.
Its nonzero constant coefficient has modulus at most $e^\mu<2$.
A proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
After choosing the monic sign, Smyth's strict threshold applies eventually since the root is an algebraic integer distinct from zero and one.
Reciprocity gives constant coefficient one and even degree by inversion without fixed points.

For each positive integer $r$ put $K=\mathbb Q(\alpha)$, $L=\mathbb Q(\alpha^r)$ and $v=N_{K/L}\alpha$.
Over each embedding of $L$ the extensions agree on $\alpha^r$, so the moduli of their images of $\alpha$ agree.
The positive parts of their logarithms sum to the positive part of the logarithm of the corresponding modulus of $v$.
Consequently $m(P)=[L:\mathbb Q(v)]m(v)$ for the measure of the minimal polynomial of $v$.
A proper $L$ would give a lower-degree unit with positive measure at most $\mu$, excluded even at equality.
This proves degree preservation for every positive power of each such record.

Monic division identifies the power basis of the order $A$ and the kernel $(2^t,P)$ for reduction of evaluation modulo $2^t A$, including the trivial quotient at $t=0$.
Each generator of $\mathfrak a^t$ lies in that kernel.
The reduction of $\mathfrak a^t$ modulo two is $(\bar P^t)$, which excludes $\bar P$ for $t\ge2$.
Thus $P$ separates the ideals, and any nonzero ternary member of $\mathfrak a^k$ has degree at least $kd$ since its reduction is nonzero.
A nonzero product of the stipulated length therefore requires $n>kd$.

### Simultaneous vanishing

The integral coefficient map for squaring the full list of roots has components $x_i^2+2H_i(x)$ by symmetry and reduction in characteristic two.
It fixes integral inputs modulo two and increases precision from $2^s$ to $2^{s+1}$ for $s\ge1$ by subtraction.
Iteration proves (7) for all $j$, including repeated residues.
In particular $(2,Q_j(\pm X))=\mathfrak a$.
Even degree and degree preservation give the claimed monic minimal polynomials, with measures $2^j\mu$ distinguishing the exponents.
Opposite conjugates at one exponent would coalesce at the next squaring, which would lower its degree.

For each signed root $\gamma$ the generators of $(2,Q)^k$ evaluate into $q\mathbb Z[\gamma]$ because every term involving $Q$ vanishes.
This supplies the order required by C931 v14 (2) separately at each root.
In its proof the primitive minimal polynomial has degree $d\le n$, nonzero constant term and one simple layer.
C345 v987 (1) at parameter $2n$ gives damping $e^{-h/n}$ in the energy and upper bound $d(2\mu_j+d/(2n)+\log(4n))$ by the nonzero integral discriminant.
The kernel average has zero-frequency term $d/n$, and $(h/n)e^{-h/n}\le1/e$ gives the mean bound $B_j$ with absolutely convergent series.
The first $n$ outer products have weights above $e^{-2}$, the conjugate kernel is positive semidefinite, and the real part has positive entries.
For $W=\Re K$ the row-sum comparison follows from $u^*(nL-W)u=\tfrac12\sum_{i,l}W_{il}|u_i-u_l|^2$ in the notation of v14.
Using the length-$n$ reversal at exterior roots contributes the divisor $|\beta|^{n-1}$ in modulus.
The two coefficient vectors each have squared norm $w(E)$, giving the factor $4e^2w(E)$ after division by $n$.
A nonzero value in $q\mathbb Z[\gamma]$ has absolute norm at least $q^d$.
The geometric mean bound on the positive row weights and $w(E)\le n$ therefore give exactly the strict threshold used in v15.

Fix any $C>0$.
Both entries of the minimum defining $J$ diverge, and $M\le2\lfloor k/2\rfloor\le k$.
For every $j\le J$ we have $\mu_j\le1/(8C)$ and $n-1<Cd\log d$, so the exponential factor is at most $d^{1/8}$.
Both $B_j$ and $n/d$ are $O_C(\log n)$, giving a threshold $O_C(n^{5/8}\log n)=o(n^{3/4})$ below $q$ eventually.
This single bound covers both signs, all indicated exponents and all ternary words simultaneously.
The distinct irreducibles divide together over $\mathbb Q$, and monic division gives the integral quotient in (2), also for zero.

### Admissible products and the quartic

Fix any nonzero ternary $E$ of length $n$ and any expression (3) over $\mathbb Z[X]$ with $P\mid F$ and all $u_i\in A^\times$.
All $k$ factors belong to $\mathfrak a$, so (2) applies with no separate length or coefficient restrictions on the factors.
Each listed irreducible missing from $F$ must divide some $T_i$ by primality over $\mathbb Q$ and monic division.
No $T_i$ contains $P$, and two listed divisors counted with multiplicity would divide together over the integers and force $2u_i\in4A$.
Cancellation would put a unit in $2A$, impossible since $A/2A$ is nonzero.
The list of divisors is unchanged by sign and powers of $X$ since every listed polynomial has constant term one.
Hence at least $M-s_F$ different classes occur, allowing repetitions among the $T_i$.

For each listed $Q\ne P$ the value $v=Q(\alpha)/2$ is integral in $A$ by the congruence and nonzero by distinctness.
A multiple $QW$ evaluating to twice any unit forces $vW(\alpha)$ to be a unit, so $v$ is a unit.
Conversely a polynomial representing $v^{-1}$ supplies a multiple of $Q$ evaluating to two.
This equivalence concerns unrestricted integer representatives and gives no control of the coefficients of their products.
Evaluation at the distinct roots diagonalizes multiplication by $v$ over $\mathbb C$ by injectivity in degree below $d$ and equality of dimensions.
The absolute determinant of multiplication by $v$ is $2^{-d}|\operatorname{Res}(P,Q)|$, a positive integer.
A determinant of modulus one gives an integral inverse on the order itself by applying the inverse matrix to the coordinates of one.
Thus (4) is exact.
For every product under consideration all larger resultants force the corresponding factors into $F$.
Since $F\ne0$ and contains $P$, the extra bound $\deg F\le Bd$ gives $1\le s_F\le\lfloor B\rfloor$.
This proves both the lower count $M-\lfloor B\rfloor$ and the upper count $\lfloor B\rfloor-1$ of excess resultants under that product hypothesis.

For the quartic, $y^2+y-3=0$ has roots $(-1\pm\sqrt{13})/2$, respectively in $(1,2)$ and below $-2$.
The negative discriminant of $X^2-yX+1$ at the first embedding rules out a root in the real quadratic field.
The resulting degree four and the exterior conjugate exclude torsion of the unit-circle pair.
A collision within this inverse pair under a positive power would imply torsion, and the two real roots have distinct moduli different from one.
All powers retain degree four.

I multiplied $P(X)P(-X)$ and obtained $X^8-3X^6+X^4-3X^2+1$.
The two half-differences in positive and negative order are $-2X^3+X^2-2X$ and $X^3+X^2+X$.
At $\alpha$ these are $\alpha^2(1-2y)$ and $\alpha^2(1+y)$.
The quadratic norms of the parenthetical factors are $1+2-12=-9$ and $1-1-3=-3$.
Both quadratic norms are squared in passing to the quartic field, and $N(\alpha)=1$.
I also reduced the products of each half-difference with $1,X,X^2,X^3$ modulo $P$ and obtained multiplication determinants $81$ and $9$.
Multiplication by $2^4$ gives absolute resultants $1296$ and $144$.
Both determinants are odd and exceed one, proving invertibility modulo two and failure of the unit condition in $A$.
This example tests (4) without any shrinking assumption.

### Initial forms and the two digit tests

For every signed $Q$, monic division gives unique additive digits of degree below $d$.
At index $i<t$ a generator $2^{t-h}Q^h$ contributes only for $h\le i$, hence with the factor $2^{t-i}$.
Conversely those divisibilities place every term in $(2,Q)^t$, including the unrestricted tail.
Shifting the expansion by one proves the division rule even at $t=1$.
With $Q=P$, a normalized digit of degree below $d$ maps to zero precisely when even, giving $\ker L_t=\mathfrak a^{t+1}$ on $\mathfrak a^t$, including $t=0$.
Changing any coefficient lift by an element of $\mathfrak a$ changes the corresponding product term by an element of $\mathfrak a^{s+t+1}$.
Thus the convolution in (10) holds over $R$ even with zero divisors.

The difference $Q-P$ has degree below $d$ and is even, giving $L_1(Q)=Y+[(Q-P)/2]$.
For $P(-X)$ the half-difference retains the odd exponents modulo two, giving $b=[XP']$.
Equation (7) fixes $Q_j$ modulo four from $j=1$ onward, and substitution of $-X$ preserves the reduced half-difference, giving $c$ and $c+b$.
Successive division of the actual integral factorization in (2) puts the quotient in $\mathfrak a^{k-M}$, allowing $k=M$.
Multiplying the forms yields (6) with every multiplicity preserved even for coincident factors and the zero form.
For a sum of members of $\mathfrak a^k$ the forms add, and the ternary and length hypotheses need hold only for the combined polynomial to apply (2) and (6) to it.
They yield no separate divisibility assertion for unrestricted summands.

For any $E\in\mathfrak a^k$ both signed evaluations are divisible by $q$ in $A$.
After division, terms of index greater than $k$ vanish modulo two since $P(\pm\alpha)\in2A$.
For indices at most $k$ one divides the coefficient first and then reduces at $\pm\alpha$, obtaining the same class at either sign.
The classes of $P(\pm\alpha)/2$ are $0$ and $b$, respectively, so the residues are $L_k(E)(0)$ and $L_k(E)(b)$ as in (11), without a size restriction.
For a ternary exact zero in this ideal power, $D=E(-X)$ therefore distinguishes the levels exactly when $L_k(E)(b)\ne0$.
If $\bar P$ is a square then $b=0$ and exact vanishing kills this residue.
On the shrinking records the factor $Y+b$ already kills it for every ternary member of the prescribed length.
When every $u_i=1$, the identities $F=PH_*$ and $T_i=2+PV_i$ give the stated form $Y[H_*]\prod_i(1+Y[V_i])$ directly by (10).

For every $D\in\mathbb Z[X]$ the kernels at $k$ and $k+1$ give $D\in(2^k,P)\setminus(2^{k+1},P)$ exactly when $D(\alpha)\in qA\setminus 2qA$.
The stronger ideal-power hypothesis is needed to use $L_k$ as defined in (5).
For a ternary word the positive and negative indicators are binary and realize its difference.
Equivalently the support indicator $F$ and negative indicator $Z$ give $D=F-2Z$ in the notation of v14 (10).
Evenness of $q$ forces $\bar P\mid\bar F$ for a witness, and cancellation of two in the torsion-free order gives exactly the half-difference test.
Conversely the support inclusion makes $F-Z$ and $Z$ binary and recovers the witness.

### Controls and the remaining question

For the odd prime products of v14 the cyclotomic polynomial has even degree $d=\varphi(N)\ge8$ and reciprocal endpoints one.
Its local irreducibility argument works since a prime outside $N$ sending a primitive conjugate into a complementary factor would force a repeated factor of $X^N-1$ modulo that prime.
At each $N$ and each $\ell\ge k+1$, take the construction depth to be $\ell$.
The symmetric prescriptions modulo $2^\ell$ and nine are compatible, and translation by one gives a monic Eisenstein polynomial at three with constant term three modulo nine.
At fixed $N,\ell$ the perturbation dominates on radius two for large parameter and has $d-1$ zeros inside.
Rouché gives exactly one exterior root whose modulus diverges by the sum of roots.
Its singleton fiber under every positive power forces all fibers to be singletons by transitivity.
This allows arbitrarily large measure with the asserted degree preservation.

Congruent monic polynomials give equal evaluation kernels in the respective orders through depth $\ell$ and equal powers of their common ideal at two.
Membership at depth $k$ transfers to $\zeta$, where the zero-measure threshold is $O_C(\sqrt n\log n)<q$ eventually.
Exact vanishing there transfers back at depth $k+1$, excluding a distinguishing pair for these controls.
Oddness of $N$ keeps all dyadic powers of $\zeta$ primitive.
The large-measure lifts lack the uniform small-measure bound used in (2).

For $N=n-1$ and $h=1$, the norm cells in C933 v74 give at most $(4n)^d e^{(n-1)\mu}$ possible remainders since distinct algebraic integers in one cell would have a nonzero difference of absolute norm less than one.
The displayed choice $U_1=\mu+d\log(4n)/n$ tends to $1/C$ since $\log n/\log d\to1$.
The parameter $\lfloor\rho/(512U_1)\rfloor$ is bounded uniformly for $0<\rho\le1$ and may be zero, outside the positive-parameter hypothesis of the pairing theorem.
This calculation limits the guarantee from that choice alone.
The general question keeps one fixed $C$ and asks for witnesses along a subsequence of every shrinking sequence of strict records.
The weighted estimate at $j=0$ would force such witnesses to vanish exactly, so producing them would exclude those sequences.
Neither their production nor a count of the minimum resultants for unrestricted records follows here.

### Source evidence and review scope

I found the source identifications and applicability adequate for the uses above.
I accepted the cited local source inspections at their recorded depth without rereading the originals or independently auditing their full proofs.
Den09 v1, §1, pp. 1–2 supplies the Haar probability convention, and the one-variable deduction uses Hay59, Part I, §1.2, pp. 3–4, (1.2).
Smy71, p. 169 uses the strict multiplicative threshold, and the constant-function endpoint noted in its inspection is outside that application.
For the controls Bell states cyclotomic irreducibility, v14 proves it locally, Conrad's monic criteria apply to the translate, and Sha23 counts zeros with multiplicity under strict boundary domination.
The first 20,278 bytes of v14 through line 326 match the SHA-256 recorded by R3202 and R3203.
I checked the weighted estimate, controls and certificate at their actual uses and found no reliance on a later conclusion of v15.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0931_v15.md#origin) | I checked the proposed sign change and its connection to binary pairs. |
| [Finding](#finding) | [C931 v15 statement](../../claims/Yin_C_G0931_v15.md#statement) | I checked the normalization, sequence, quantifiers, definitions and all assertions in (1) through (6). |
| [Finding](#finding) | [Two ideals](../../claims/Yin_C_G0931_v15.md#ideals) | I checked the kernels, strict inclusion and degree restriction. |
| [Finding](#finding) | [Signed powers](../../claims/Yin_C_G0931_v15.md#powers) | I checked (7), distinctness, the order in (8), the uniform strict cutoff and integral divisibility. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0931_v15.md#products) | I checked the counts for every admissible product, the unit criterion, the converse and both degree bounds. |
| [Finding](#finding) | [Initial forms](../../claims/Yin_C_G0931_v15.md#forms) | I checked (9), division, the kernel, (10) and the multiplicities in (6). |
| [Finding](#finding) | [Signed residues](../../claims/Yin_C_G0931_v15.md#signs) | I checked both evaluations in (11), the square case and the formulas for products and sums. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0931_v15.md#example) | I checked irreducibility, all power degrees, the signed half-differences, determinants and resultants. |
| [Finding](#finding) | [Congruence controls](../../claims/Yin_C_G0931_v15.md#controls) | I checked the variable lift depth, equality of kernels and the obstruction at the next level. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0931_v15.md#limits) | I checked the support substitution, remaining product restrictions, equivalent tests and subsequence quantifiers. |
| [Finding](#finding) | [C931 v14 statement](../../claims/Yin_C_G0931_v14.md#statement) | I checked the deterministic implication (2) for every ternary difference with the stated length and modulus. |
| [Finding](#finding) | [C931 v14 weights](../../claims/Yin_C_G0931_v14.md#weights) | I checked the energy, matrix comparisons, reversal, norm and strict cutoff. |
| [Finding](#finding) | [C931 v14 orders](../../claims/Yin_C_G0931_v14.md#binary) | I identified the odd squarefree orders, degrees and cyclotomic polynomials used for comparison. |
| [Finding](#finding) | [C931 v14 lifts](../../claims/Yin_C_G0931_v14.md#control) | I checked the construction for arbitrary positive depth and transfer between quotient orders. |
| [Finding](#finding) | [C931 v14 pair](../../claims/Yin_C_G0931_v14.md#certificate) | I checked (10) in both directions and the fixed constant required for sufficiency. |
| [Finding](#finding) | [C931 v14 decision](../../claims/Yin_C_G0931_v14.md#decision-last-changes-in-the-same-pairs) | I verified selection of the weighted proof, controls, certificate and both independent findings. |
| [Finding](#finding) | [R3202](Yin_R_G3202_v1.md#finding) | I verified the reviewed v14 digest and coverage of the threshold, controls and certificate. |
| [Finding](#finding) | [R3203](Yin_R_G3203_v1.md#finding) | I verified the same fixed input and the independent checks of the weights, controls and pair. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), strict decrease among all competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at prime two and exponent $2^j$ for the full root list. |
| [Finding](#finding) | [C933 v60 signs](../../claims/Yin_C_G0933_v60.md#orders) | I checked invariance of the ideal under substitution of the negative variable. |
| [Finding](#finding) | [C933 v57 division](../../claims/Yin_C_G0933_v57.md#colon) | I checked the digit criterion and (6) for the common ideal and its use for both signs. |
| [Finding](#finding) | [C933 v74 support](../../claims/Yin_C_G0933_v74.md#statement) | I checked the support convention including the first position and the meaning of the mask parameter. |
| [Finding](#finding) | [C933 v74 pairs](../../claims/Yin_C_G0933_v74.md#counts) | I checked the adjacent constant coordinates and the positive integer parameter required in Theorem 1. |
| [Finding](#finding) | [C933 v74 powers](../../claims/Yin_C_G0933_v74.md#powers) | I checked (14) for the original modulus with $h=1$. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral with Haar probability and natural logarithms. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, multiplicities and removal of zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary-zero qualification. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) and (18) for equal moduli in each embedding fiber and the exact degree loss. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | I checked the integral coefficient map and gain of one digit at two. |
| [Finding](#finding) | [C345 v987 energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for one monic squarefree layer at parameter $2n$. |
| [Finding](#finding) | [C281 v1 counting](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the real and complex cell sizes and the support bound (1). |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold and positive reciprocity for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the extent of the retained proof inspection and the endpoint qualification. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared root differences in the monic discriminant. |
| [Finding](#finding) | [JT26 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root product for the resultant with first polynomial monic. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree, integrality and scope of the irreducibility statement on pages 3 and 6–7. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked Theorems 2.1 and 4.1 on pages 2–4 at the monic scope. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 on pages 83–84 for the strict disk comparison and multiplicities. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked its coverage of strict records and the norm descent in C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the embedding count in the self-review of C231. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | I checked its coverage of coefficient contraction for C911 v1 at two. |
| [Finding](#finding) | [R1997](Yin_R_G1997_v1.md#finding) | I checked its coverage of the digit shift used from C933 v57. |
| [Finding](#finding) | [R2002](Yin_R_G2002_v1.md#finding) | I checked its coverage of the sign substitution in C933 v60. |
| [Finding](#finding) | [R2018](Yin_R_G2018_v1.md#finding) | I checked its coverage of the counting parameter and norm cells in C933 v74. |
| [Finding](#finding) | [R2283](Yin_R_G2283_v1.md#finding) | I checked its coverage of the layer estimate used in C931 v14. |
| [Finding](#finding) | [S69 motivation](../../strategies/Yin_S_G0069.md#obstruction) | I used the comparison of other signed values only to identify the question about exact vanishing. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this intermediate review. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the scope of the sufficient condition with the unrestricted question. |
