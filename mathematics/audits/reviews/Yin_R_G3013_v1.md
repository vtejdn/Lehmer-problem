---
author: Yin
---

# Coefficient intervals with unrestricted count in C1004 v26

## Finding

At 2026-12-31T01:57 UTC I found no mathematical gap in the full argument of [C1004 v26](../../claims/Yin_C_G1004_v26.md#statement), including (2) through (6) and the final necessary width bound.
I read $l$ in (2) as an integer count of columns, as used in (11).
The conclusion for strict records is uniform over the indicated representations for each fixed $\epsilon$.
It supplies no such representation for an unrestricted record and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
The assignment supplied the fixed candidate, review questions, project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, then checked the relevant input decisions, review evidence and source notes.
I received no earlier verdict on v26, development dialogue or author defense.
I checked the entire working file `mathematics/claims/Yin_C_G1004_v26.md` at SHA-256 `8460E835C14361F11DE3B3E8D1213667317CA3096892259E7DDABC9C8C4A5400`.

### Testing a shortest row

A common complex zero would have a minimal polynomial dividing every row, so the joint norm is positive and its logarithm is smooth near the circle.
A norming functional at the test point gives the scalar Poisson comparison, with a trivial upper bound at a common zero of the reversed rows.
Reversal to the common degree $w$ leaves the boundary norm unchanged and gives $G(s)-ws$ at radius $e^{-s}$.
The two inequalities touch at zero, and their sum gives $-w\le-2\Lambda F$ by right differentiation.

For a root $x$ of a shortest row $A$, the coefficient at $-j$ of its logarithm is $-\rho(x)^j/(2j)$ for $j>0$.
Radial convergence in $L^2$ covers boundary roots, and smoothness of $F$ permits pairing both signs with $\Lambda F$.
The missing constant Fourier mode contributes $M$ per root in (8).

For each primitive irreducible factor $f$ of positive degree, a single row $C$ avoiding $f$ works on its entire orbit.
The choice may vary with $f$.
The sum of $U_F(\rho(x))$ over the roots of $f$ is at least
$$
\log|\operatorname{Res}(f,C)|-(\deg C)\log|\operatorname{lc} f|
       -w\sum_{f(x)=0}\log^+|x|.
$$
The Sylvester determinant is a nonzero integer, and $\deg C\le w$ gives the lower bound $-w m(f)$.
Summation with multiplicities allows the nonnegative content contribution in $m(A)$.
For two rows the direct product for $A,C$ retains $Z$, including $Z=w\log|A|$ for constant $A$ and $Z=0$ for two constants.
The integrable difference $F-\log|A|$ is nonnegative, so
$$
2\mathcal E(F)\le w(M-m(A))+aM-Z+w m(A)=(w+a)M-Z .
$$
No estimate here incurs a factor depending on the number of rows.

### Determinants and the endpoint at zero

Through column count $g$ each shifted row ends before the next row starts, even at equality in the minimum separation.
Parseval therefore gives the weight $e^{2F}$ with internal holes allowed.
The squared norm of the projection residual for column $j$ equals the minimum weighted squared norm over monic polynomials of degree $j-1$.
Jensen gives its logarithm at least $2M$, proving (11) after centering and division by $d$.
The error in (10) is $4\sum_{j>0}j|\widehat F(j)|^2=2\mathcal E(F)$.

Dividing by the leading coefficient $c$ subtracts $2j\log|c|$ from the log determinant and $\log|c|$ from the mean.
Translation by the same constant in the obstacle and its majorants preserves the cost.
With $n=d$ and $m=j$ in C933 v251, its $\gamma_{d+j}$ is exactly the candidate's $\gamma_j$.
The entropy bound gives $0\le 2X_s-\gamma_j\le s\log(1+1/s)=2E_s$ at $s=j/d>0$.
At zero $X_0$, $\gamma_0$ and $E_0$ vanish by definition.
For $s>0$ one has $2E'_s=\log(1+1/s)-1/(1+s)>0$.

Each root supplies one reflected probability, including an atom for each boundary root with its multiplicity.
Thus C1004 v25 applies at total mass $d$, also after changing turns to radians.
For $s=(g-l)/d$ one has $\log(1+s)=L-h$, so the chord from zero gives $X_s\ge(1-h/L)X_R$.
For $l=g$ this is equality at zero and the shorter determinant is empty.
Using the upper comparison at $g$ and the lower one at $g-l$ gives
$$
(l/d)(M-\mu)\le (h/L)X_R+E_s .
$$
The lower comparison at $g$ and (10) give $X_R\le R(M-\mu)+\mathcal E(F)/d+E_R$.
Since $l/d=(1+R)u$, substitution and (9) give (2) with error $E_R+(L/h)E_s\le E_R(1+L/h)$.
This requires no sign assumption on $M-\mu$ or on its coefficient.

### Width and separation

Write $B$ for the coefficient of $M-\mu$ in (2).
For $\epsilon g\ge16$ the chosen floor lies between $\epsilon g/16$ and $\epsilon g/8$.
The bounds $u\le h\le u/(1-u)$ give $U(R)-(l/d)L\le B\le U(R)$ and $L/h\le32/\epsilon$.
Integrating $x/2\le\log(1+x)\le x$ up to $R\le1$ gives $R^2/4\le U(R)\le R^2/2$.
Thus $B\ge(1-\epsilon/2)U(R)$, leaving at least $\epsilon U(R)/2$ on $M$ under (3).
After dropping the nonnegative resultant term, the right side is at most $U(R)\mu+E_R(1+32/\epsilon)$, which yields (4).
For $\epsilon g<16$, disjointness and the root product give $e^F\le\ell(P)\le 2^d e^\mu$ on the circle.
Here $d<16/(\epsilon R)$ and $\log(1+1/R)\ge\log 2$, covering $g=1$ as well.

For two rows $U(R)-(1-R)/2=(1+R)(L-1/2)$.
The strict threshold gives fixed slack on $[\delta,1]$ and equality at the threshold supplies none.
Removing an integral gcd $D$ of degree $b$ preserves the nonzero constant terms and changes $(g,d)$ to $(g+b,d-b)$ with $d-b\ge g+b>0$.
The same separation threshold applies even if both reduced rows are constants.
Restoration adds $m(D)$ to both means, with $0\le m(D)\le\mu$, giving (5).
The arithmetic assertions for this reduction concern the quotient and its divisors only.

### The two arithmetic assertions

The starting positions give $(t-1)g\le d$.
At infinity $\max(|A_i|,|P|)\le\sqrt t\,e^F$ and at every finite prime the coefficient maximum is at most one.
Over $\mathbb Q$ the height $T=T(A_i,P)$ is nonnegative since taking only $P$ in each maximum gives the measure of its primitive part.
For $0<\mu<\log 2$ both content and absolute leading coefficient are one, and $P(0)\ne0$.
The zero measure criterion therefore gives a nontorsion root.
A row avoiding its irreducible factor leaves a genuine pole, even if other factors cancel.

There is only one coefficient embedding, so the positive pole orders are invariant as required in C904 v309 (7).
Taking $a_j=j$ selects all nonzero nontorsion poles with their surviving multiplicities.
The primitive product is nonconstant and divides $P$ integrally by Gauss's lemma.
With $H=T$ this gives
$$
\mu\ge m(P_{\ast})\gg(1+T)^3 e^{-36T}\ge e^{-36T},
$$
where the implied constant in the middle comparison is absolute.
Put $Q=\log(1+1/R)/(\epsilon^2R)$.
By (4) and $t\le1+1/R$ one has $T\ll Q$ in this range.
Since $Q\ge\log 2$, increasing the absolute exponent constant absorbs the prefactor and covers $\mu\ge\log 2$.
This proves (5a) for the whole polynomial.

A single pole order can contain several irreducible factors.
For the divisor assertion choose a row separately for each primitive irreducible factor of positive measure.
That factor divides the reduced denominator over $\mathbb Q$, so C904 v309 (3) applies with $b=1$ and the common height ceiling from (4) for $R\ge\delta$ and $\mu\le H$.
Taking the smaller of this gap and $\log 2$ covers arbitrary integral divisors by content, additivity and nonnegativity.
Only this step uses the bounded length factor theorem at the source scope of C345 v1004.

### Uniformity for strict records

The definition includes competitors of the same degree.
C933 v35 supplies eventual irreducibility, reciprocity, even degree, constant term one and preservation of degree under every positive power.
Thus C933 v181 (7) applies with an even integer asymptotic to $k=(2/\mu)^{1/3}$.
Its $G=\gamma_{2d}(P)$ is the present $\gamma_d$, and $q\le G$ yields $G\ge(1/512-o(1))k$.

Reversing and conjugating a monic predictor of degree $j$ gives every constant-one predictor of degree at most $j$ with unchanged boundary modulus.
Nesting makes the centered log increments nonincreasing, so the first $g$ have average at least the average of the first $d$.
Consequently
$$
R G\le\gamma_g\le 2R(M-\mu)+(w+a)M/d\le 3RM .
$$
Here $M\ge0$, (3) holds and $2U(R)\le R^2\le R$.
Cancellation of $R>0$ gives $M\gg k$ simultaneously for every eligible representation of the same record.
For fixed $\epsilon$ the term $\mu/\epsilon$ in (4) is negligible, giving $Rk\ll_\epsilon\log(1+1/R)$.
Splitting at $R=1/k$ yields (6) even for growing $t$.

A common nonconstant factor would leave a quotient with at least two separated nonzero rows, contradicting irreducibility.
For any lower separation scale as in the final paragraph, a subsequence with $w+a\le(1-\eta)g^2/d$ for fixed $0<\eta<1$ would satisfy (3) with $\epsilon=\eta/2$ eventually since $2U(R)\sim R^2$.
One may use the actual minimum separation there because $U$ is increasing.
Then (6) contradicts the assumed growth of the lower scale, proving the claimed uniform necessary width.

### Evidence and limits

I matched the mathematical bodies through their final prose newlines to the reviewed digests for C1004 v20 and v25, C933 v210, v227, v251, v35 and v181, C904 v309 and C345 v1004.
I checked the selected decisions and the relevant coverage in R3001, R3011, R3012, R2515, R2808, R2948, R1890, R2306, R2861 and R2347.
The current C917 v87 body digest differs from the earlier working digest recorded in R1628.
I checked the two singleton lists with unit weights directly in its displayed (3) for comparison only.
The proof of (9) above uses no result from that review.

I used the local source inspections at the passages bound below.
The divisor result retains the first assertion of ND26 Theorem A over $\mathbb Q$ at the combined verification depth in C345 v1004 and R2347, including the reported external kernel checks and correspondence for the Ser26 input.
I did not recheck original publications, compile formal sources or audit the full upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v26 statement](../../claims/Yin_C_G1004_v26.md#statement) | I checked (1) through (6), the whole measure, the divisor hypotheses and the quantifiers for varying rows. |
| [Finding](#finding) | [C1004 v26 comparison](../../claims/Yin_C_G1004_v26.md#origin) | I checked the proposed use of the last increments for arbitrary row count. |
| [Finding](#finding) | [C1004 v26 shortest row](../../claims/Yin_C_G1004_v26.md#row) | I checked (7) through (9), reflection, multiplicities, integrality, contents and constant rows. |
| [Finding](#finding) | [C1004 v26 increments](../../claims/Yin_C_G1004_v26.md#increments) | I checked (10), (11), the finite errors, the chord through zero and the derivation of (2). |
| [Finding](#finding) | [C1004 v26 separation](../../claims/Yin_C_G1004_v26.md#threshold) | I checked the floor, both gap regimes, the strict threshold and removal and restoration of the gcd. |
| [Finding](#finding) | [C1004 v26 positive measures](../../claims/Yin_C_G1004_v26.md#arithmetic) | I checked the height estimate, complete pole orders, integral divisibility and the separate argument for each divisor. |
| [Finding](#finding) | [C1004 v26 records](../../claims/Yin_C_G1004_v26.md#records) | I checked the comparison at twice the degree and both uniform conclusions for shrinking records. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, natural logarithm and leading coefficient in the total measure. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Jensen’s formula with integrable boundary zeros and multiplicities, removing any zero at the center by a monomial. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant product at the actual degrees, including the leading coefficient power. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the content identity over the integers for gcd removal and primitive divisibility. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the zero measure criterion with all cyclotomic multiplicities. |
| [Finding](#finding) | [C1004 v20 reflection](../../claims/Yin_C_G1004_v20.md#roots) | I checked the two Fourier signs and the boundary limit of (5) for smooth test functions. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I compared the two coprime rows with singleton lists of weight one. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I compared the two-row specialization of (9) with (3), including constant polynomials. |
| [Finding](#finding) | [C933 v210 determinants](../../claims/Yin_C_G0933_v210.md#determinants) | I checked the reflected probabilities and the coefficient of the two-sided energy in (13) for the smooth joint logarithm. |
| [Finding](#finding) | [C933 v251 finite comparison](../../claims/Yin_C_G0933_v251.md#statement) | I checked the monic normalization, column count and error in (2) and (3) whenever the respective length is positive. |
| [Finding](#finding) | [C933 v251 entropy](../../claims/Yin_C_G0933_v251.md#entropy) | I checked the contact density bound and the direction of each determinant comparison. |
| [Finding](#finding) | [C933 v227 conventions](../../claims/Yin_C_G0933_v227.md#statement) | I checked the obstacle, energy and mass under the change of angular coordinate. |
| [Finding](#finding) | [C933 v227 root measure](../../claims/Yin_C_G0933_v227.md#polynomials) | I checked the representation of the normalized polynomial logarithm by one probability per root. |
| [Finding](#finding) | [C1004 v25 concavity](../../claims/Yin_C_G1004_v25.md#statement) | I checked the concavity hypothesis for a positive measure of mass equal to the full degree. |
| [Finding](#finding) | [C1004 v25 endpoint](../../claims/Yin_C_G1004_v25.md#growth) | I checked the extension to zero and the chord inequality at the shorter length. |
| [Finding](#finding) | [C904 v309 divisors](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height at all places and the reduced denominator hypothesis for (3) with one embedding. |
| [Finding](#finding) | [C904 v309 pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked invariance, the product with weights equal to the orders and the absolute estimate (7). |
| [Finding](#finding) | [C904 v309 order selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the exponent 36 and the scope of selection by complete classes. |
| [Finding](#finding) | [C904 v309 integral descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the use of the bounded length gap in (3) after removing torsion. |
| [Finding](#finding) | [C345 v1004 divisor gap](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for the primitive nontorsion part of a divisor of a polynomial of bounded length. |
| [Finding](#finding) | [C345 v1004 source scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked the recorded assumptions supporting the factorization theorem used for divisors. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the first assertion of Theorem A in Hexagon 2612.05226v1 at the scope inherited through C345 v1004. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the eventual unit and reciprocal hypotheses and the norm descent excluding any degree drop. |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#statement) | I checked the hypotheses, even parameter and consequence of (7) for the determinant at length twice the degree. |
| [Finding](#finding) | [C933 v181 shifts](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the determinant ratio and nesting of the prediction minima in (9). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked how the coefficient 512 and the bound on the next increment give the required lower bound. |
