---
author: Yin
---

# Independent review of polynomial majorants and the trace derivative in C933 v184

## Finding

At 2026-12-27T12:18 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v184.md#statement) or the argument through (17), including the sufficient tests on shrinking records.
I reviewed the entire working file `mathematics/claims/Yin_C_G0933_v184.md` at SHA-256 `2A4549D026C0553D384DDDB7563FB9B636580F1206D8D7F86A0E2D74F32366F1`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from this candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, earlier review coverage, the cited norm passage following the history of C231 v1 and the local source evidence.
This finding covers the intermediate comparison and makes no Task determination.

### Prediction and the majorant

I used Haar probability, the total natural logarithm and the shift count $s-d$.
At length $d+j+1$ projecting the first shift off the remaining $j$ shifts gives the squared distance $E_j(P)$ of C933 v181.
The latter shifts have the preceding Gram determinant, so this distance is the ratio of successive determinants.
Nesting and $m(U)\ge\log|U(0)|=0$ make the excesses $\log E_j(P)-2\mu$ decreasing weakly and nonnegative.
Their first $d$ terms average to $G$, which bounds the next excess $q$.
For real $P$ the squared coefficient norm splits into the sum for the real and imaginary coefficient parts, and the real part preserves $U(0)=1$.

Write $r=\deg W$ and $t=\operatorname{ord}_0 W$.
A circle zero would contradict $J(W)>0$ by domination.
There are exactly $t+d-r$ zeros in the reflected list counting padding.
Each contributes a factor $z$ to $N$, a factor one to the product defining $C$ and a factor $|P(0)|=1$ to (6).
In the product for $J(W)$ the original $z^t$ contributes $\prod_\beta|\beta|^t=1$.
Expansion in root differences gives $J(W)=|\operatorname{lc}(W)|^d\prod_{W(\xi)=0}|P(\xi)|$ even for $r=0$.
Reflection divides the value at each exterior root in modulus by $|\xi|^d$, so (6) retains the exponent $d$ for every $r$.
On the circle the corresponding divisor for each linear factor is $|\xi|$, giving $|W|=|C|=e^{m(W)}|N|$.

The pointwise comparison acts on all complex multipliers of degree below $s-d$, so the determinant costs $e^{2(s-d)m(W)}$.
For distinct disk nodes the finite evaluation Gram matrix is bounded by the geometric series matrix in positive semidefinite order.
The unit triangular completion of the shifts in C933 v180 gives the evaluation denominator $|\det V_d|^2$.
It cancels the Cauchy numerator before taking limits.
The series proof works for arbitrary open disk lists, including $d=1$, and continuity after cancellation allows zero and coincident nodes, including collisions caused by reflection.
At $s=d$ the two shift determinants are one.

The polynomial $C$ has no zero on the closed disk, so the boundary bound on $P/C$ applies at every node.
Together with (6) this gives a cost at most $2d\,m(W)-\log J(W)$ for the logarithm of the geometric series determinant after cancellation.
Adding the shift cost and subtracting $2(s-d)\mu$ gives (1) after division by $d$.
Under the reversal identity both $W/C$ and $W^\#/C$ have modulus at most one.
Each node kills one numerator and the other equals $2P(b_i)\ne0$.
In particular $r<d$ forces $W^\#(0)=0$ and $W(0)=2$, while an actual zero of $W$ at zero forces $r=d$ and $W^\#(0)=2$.
The gain is $d\log 2$ before normalization, including all multiplicities.

### Lower degrees, trace and integral coefficients

For $B$ the constant term is $a$, and irreducibility ensures that multiplication by $B$ modulo $P$ has nonzero integer determinant.
At $s=2d$ scaling by $2/a$ contributes $3\log(2/|a|)$ after combining measure and resultant.
The extra subtraction of $\log 2$ gives the first line of (2) for either sign of $a$.
For $W=P+iz^n$ reversal changes the sign of the added term and $J(W)=\prod_\beta|\beta|^n=1$.
The inequalities $2|y|\le y^2+1$ and $1-|\cos(n\theta)|\ge\sin^2(n\theta)/2$ give the claimed comparison with $Q$.
The mean of $\log|\sin(n\theta)|$ is $-\log 2$ from $z^{2n}-1$, so the total constant in the second line is $(4\cdot 3/2-1)\log 2$.

The symmetric Laurent recurrence gives monic integral $S$ of degree $n$.
A factor of degree $j$ lifts after multiplication by $z^j$ to degree $2j$, proving irreducibility of $S$.
The inverse pairs are distinct with no fixed point, and equality of traces identifies the same pair by the quadratic equation for its roots.
The even and odd Laurent parts after division by $z^n$ are real and purely imaginary on the circle.
This proves the squared modulus identity, with integrable polynomial logarithms even at circle zeros.
For each trace $t_i$, the pair contributes $(4-t_i^2)V(t_i)^2$ to the product for $T_V$.
Multiplication gives the sign $(-1)^n$ before taking the absolute value of the endpoint product.
The measure formula includes $V=0$, and the logarithmic resultant bound and its minimization require $J(T_V)>0$.
For $x=\log\delta$ the two derivative integrands are bounded by one and $1/2$ respectively.
The second is positive almost everywhere and the first tends almost everywhere to zero and one at the two ends.
Thus the derivative of the bound crosses zero exactly once at (8), also for $s=d$.

For $A$ of degree $n-1$, irreducibility gives the nonzero integer resultant with $S$.
The extreme coefficients of $T_A$ are $b$ at degree $d$ and $-b$ at zero.
This yields (7), the degree drop at $\delta=1$ and constant term $2b$ for $B_{A,b}$.
Clearing $\delta=p/q_0$ multiplies $W$ by $q_0 b$, adding $\log(q_0 b)$ to its measure and leaving $p^dJ(T_A)$ as its absolute resultant.
The quotients of $z^j-z^{-j}$ by $z-z^{-1}$ are integral and monic of successive degrees $0$ through $n-1$ in the trace variable.
This unit triangular basis preserves content and recovers $A$ from $bP-B$ for $a=2b$, or from $aP-2B$ for positive $a$ after doubling $B$.
Negation covers negative $a$.
With $c$ the content of $A$, clearing $W_1(A/b)$ is equivalent to clearing $T_A/b$, giving the least denominator $b/c$.
The content of $B_{A,b}$ is divisible by $c$ and divides the content $2c$ of $2T_A$.
Dividing by that actual content $v$ removes $\log v$ and the factor $v^d$ from the two costs.

### Strict derivative estimate

Differentiating $P=z^nS(z+z^{-1})$ gives $T_{V_0}=zP'/n-P$.
Evaluation at the roots uses $\prod_\beta|\beta|=1$ and $\prod_\beta|P'(\beta)|=\mathfrak d$, giving (9).
The reciprocal identity $dP-zP'=z^{d-1}P'(1/z)$ preserves the boundary modulus of $P'$ even if its constant term vanishes.
It gives $m(nW_1(V_0))=m(P')$ and $J(nW_1(V_0))=\mathfrak d$.

The rank-one expansion uses $\sum_j\beta_j/(z-\beta_j)=zP'/P-d$.
Since $\lambda/d=\delta/(n(1+\delta))$, the resulting monic characteristic polynomial is $W_\delta(V_0)^\#/(1+\delta)$, also when the reversal has a zero at zero.
This proves the lower estimate in (10).
For the upper estimate the generalized exterior eigenspaces count algebraic multiplicities, and $KDU=UM$ gives the determinant of $M^*M$ in (11).
The Gram determinant for $DU$ is a convex combination of the squared products of root moduli by Cauchy–Binet with conjugation.
Its maximum possible bound is $e^{2\mu}$.

If equality holds in that last bound, every nonzero maximal minor uses each exterior row.
Such a row exists since $\mu>0$.
Deleting it lowers the rank, so some nonzero linear combination of the columns of $U$ is supported on that coordinate alone.
The same coordinate line belongs to the range of $DU$, giving $v^*DU\ne0$.
Consequently the subtraction $\lambda(2-\lambda)(v^*DU)^*(v^*DU)$ from the positive definite Gram matrix is nonzero for every $\delta>0$.
Conjugation by the inverse square root leaves a positive semidefinite contraction with at least one eigenvalue below one, giving a strict determinant decrease even at $\lambda=1$.
If there is no exterior eigenvalue the characteristic polynomial has zero logarithmic measure and strictness follows directly from $\mu>0$.
This proves (10) and the strict derivative inequality at $\delta=1$.
Since $h$ divides the leading coefficient $n$ of $S'$, the primitive pair is $A_0=S'/h$ and $b_0=n/h$.
The factor $h^{-d}$ in $J(T_{A_0})$ cancels the subtraction of $\log h$ in $\log b_0$, proving (12).

### The three lengths and the approximation test

I checked the arithmetic inputs for the same monic integral irreducible reciprocal $P$, positive $\mu$ and full degree for every positive power.
The unit triangular block of the shift matrix identifies its Gram determinant with the remainder determinant by $\det(I+C^*C)=\det(I+CC^*)$ for the remaining block $C$ of the remainder matrix.
In C933 v178 the distinct power polynomials are coprime by their measures.
The prime congruence gives the factor $p^d$ in each base resultant, and the repeated block raises it to $k$ before squaring.
Sampling one point from each consecutive group gives weights $1/k$ and $1/k^2$ for points and cross-group pairs.
The missing within-group logarithms are bounded above by $du(k-1)\log(2\pi/(dk/2))$.
The factorial in the Fourier sum cancels the degree logarithm, leaving $O(dk^3)$.
With $u=k^2/2$ and $\mu k^3\to2$, the two leading terms after division by $d$ are $2k^3\log k$ from the squared resultants and $k^3\log k/2$ from the powered measures, each up to relative error $o(1)$.
Division of the difference by $k^2$ gives the joint coefficient $3/2$.
The transferred lengths $p(d(k+u)-1)+1$ are at most $H$, with errors $O(\mu p_u)=o(1)$.
Monotonicity then yields the third bound of (13), and $p_u\sim k^2\log k$ gives $\mu H/d\sim\tau$.

In C933 v181 the same grid compares all lengths after the within-run distance factors cancel, before taking limits at coincident projected roots.
The weighted sum of logarithmic lengths is $(3+o(1))\log k$, while $\log((d+dk/2)/d)-12\sim\log k$.
The joint coefficient therefore gives $1/2$ at $d+dk/2$.
At grid length $256d$ the arc estimate uses total degree $2d$ and gives $K_{256d}/d\le256(q+2\mu)$.
The $254d$ intervening increments have the same predictor bound $q+2\mu$.
Dividing the leading coefficient $256\cdot3$ by $3/2$ gives $512$ in the comparison with $q\log k$.
Using $q\le G$ yields the first bound of (13).
The factor four in (2) changes this to $1/2048$ for both measures, uniformly since $\log|a|$ and $\log J(B)$ are nonnegative.

Put $L=2H/d$, so $L\mu\sim2\tau$ and $\log L=o(\tau)$.
For the primitive derivative the upper estimate $L\log(1+\delta)-\log\delta$ attains its minimum at $1/(L-1)$, where its value is at most $\log L+1$.
Together with $J(T_{A_0})\ge1$ this gives both inequalities in (15) with the displayed $+\log 2$.

For a single pair $(A,b)$ the leading terms cancel in $E=A-bV_0$, allowing $E=0$.
The identity $T_{A/b}=T_E/b+T_{V_0}$ uses exactly the $b$ in $J(W)=(\delta/b)^dJ(T_A)$.
The ratio of the larger of the two vector norms used for (16) to the smaller is at most $1+|y|$ since each norm is at least one.
In C345 v902 the two positive-real-part sums each have value at zero at most $d$.
The mean value bound for their analytic square roots followed by Fatou gives the uniform half moment after division of the logarithmic derivative by $d$.
This includes circle poles, and $T_{V_0}/P=2zP'/(dP)-1$ gives the factor $\sqrt 2$ in the moment bound.
Integration of $\log(1+|y|)\le2\sqrt{|y|}$ costs $O(\sqrt\delta)$ independently of $A,b$.

For fixed $0<\eta<1$, $L e^{-\eta\tau/2}=o(\tau)$, so (14) loses only $\eta\tau+o(\tau)$ on passing to (17).
At $\eta=1/3$ the restriction $\log b\le\tau/3$ and the sign of $\log J(T_A)$ leave $L\Lambda_{e^{-\tau/3}/b}(E)\ge(1/3-o(1))\tau$.
Division by $L\mu$ gives the coefficient $1/6-o(1)$.
This excludes every fixed smaller positive cutoff and leaves equality at $1/6$ undecided by this estimate.
Monotonicity in the scalar excludes (4) with its larger argument and cutoff $1/8$.
Directly, the measure excess contributes at most $(1/4+o(1))\tau$ and the negative normalized logarithm of the resultant at most $2\tau/3$ for the same $W$.
Their sum gives the claimed coefficient $11/12$.

### Scope and evidence

Bounded degree and measure at most $\log 2$ bound every integer coefficient, so failure of the unrestricted gap supplies infinitely many strict decreases of attained positive minima.
On a shrinking tail the leading coefficient is one after normalization and the constant coefficient has modulus one, and strictness excludes zero roots and proper factorizations by additivity.
Smyth's strict multiplicative threshold gives reciprocity, and exclusion of the fixed points of inversion gives even degree.
For $F=\mathbb Q(\alpha^e)$ all extensions of an embedding of $F$ give the same modulus on $\alpha$.
The relative norm $\beta$ thus has total logarithmic measure $\mu/[F:\mathbb Q(\beta)]$ in its minimal polynomial.
A proper subfield would violate strictness even if this equals $\mu$.
This establishes the reduction for every positive exponent.
The proposed upper estimate on a subsequence of every hypothetical shrinking record sequence would suffice for the gap.
The comparison leaves the existence of such an estimate or approximation unresolved.

I matched the mathematical text preceding each assessment history in C933 v178 and v181, ending with one line feed, to the respective SHA-256 values recorded in R2303 and R2306.
I checked the current arguments at the interfaces used here and used those findings to confirm the scope of the earlier reviews.
I accepted the recorded source statements at the indicated editions for their uses below.
The geometric determinant and strict derivative estimate have local proofs.
I did not re-audit the original external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v184.md#origin) | I checked the role of the two lower comparisons in the proposed majorant test. |
| [Finding](#finding) | [C933 v184 statement](../../claims/Yin_C_G0933_v184.md#statement) | I checked the hypotheses, normalizations, exceptions and quantifiers of (1) through (4) and the derivative and record assertions. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_G0933_v184.md#majorant) | I checked (5) and (6), the leading coefficient, both kinds of zeros at zero, repeated nodes and the gain under reversal. |
| [Finding](#finding) | [Degree reduction](../../claims/Yin_C_G0933_v184.md#lower) | I checked the two scalings in (2), the nonzero integer determinant and the logarithmic sine integral. |
| [Finding](#finding) | [Trace and resultant](../../claims/Yin_C_G0933_v184.md#trace) | I checked the trace pairs, endpoint factors, integral and resultant in (3). |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G0933_v184.md#integers) | I checked (7), the endpoint coefficients, the inverse integral basis, the least denominator and both possible contents. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0933_v184.md#scalar) | I checked differentiation, strict convexity, the limiting slopes and the unique minimum in (8). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0933_v184.md#derivative) | I checked (9) through (12), including the exterior invariant subspace, strictness and primitive numerator. |
| [Finding](#finding) | [Three lengths](../../claims/Yin_C_G0933_v184.md#records) | I checked the three lower bounds in (13), the uniform measure estimates and the optimization in (14) and (15). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0933_v184.md#approximation) | I checked the common denominator, uniform error in (16), full resultant in (17) and both cutoff computations. |
| [Finding](#finding) | [Sufficiency](../../claims/Yin_C_G0933_v184.md#limits) | I checked the direction of the implication and the missing existence step on a subsequence. |
| [Finding](#finding) | [C933 v181 bounds](../../claims/Yin_C_G0933_v181.md#statement) | I checked the total length convention, the power hypotheses and the two uses of (6) and (7). |
| [Finding](#finding) | [C933 v181 ratios](../../claims/Yin_C_G0933_v181.md#shifts) | I checked (9) with the constant term constraint and the comparison of the next excess with its preceding average. |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#linear) | I checked the increment count and the coefficient 512 at twice the degree. |
| [Finding](#finding) | [C933 v181 lengths](../../claims/Yin_C_G0933_v181.md#scale) | I checked the weighted logarithmic lengths giving the coefficient at the shorter arithmetic length. |
| [Finding](#finding) | [C933 v181 decision](../../claims/Yin_C_G0933_v181.md#decision-linear-prediction) | I checked the selection of the prediction and length comparisons and their review. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the reviewed revision and the coverage of the shift, projection, grid and arithmetic arguments used here. |
| [Finding](#finding) | [C933 v178 bounds](../../claims/Yin_C_G0933_v178.md#statement) | I checked both estimates in (A) with the same power degrees, even integer and prime range. |
| [Finding](#finding) | [C933 v178 determinants](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the equality between the remainder and shift determinants and monotonicity of the excess. |
| [Finding](#finding) | [C933 v178 transfer](../../claims/Yin_C_G0933_v178.md#powers) | I checked the prime resultant factors and the transfer ending at exponent $p(N-1)$. |
| [Finding](#finding) | [C933 v178 sampling](../../claims/Yin_C_G0933_v178.md#sample) | I checked the omitted pair terms and cancellation of the degree logarithm in (D). |
| [Finding](#finding) | [C933 v178 prime sums](../../claims/Yin_C_G0933_v178.md#primes) | I checked the length asymptotic, the measure costs and the transfer to $H$. |
| [Finding](#finding) | [C933 v178 decision](../../claims/Yin_C_G0933_v178.md#decision-finite-prime-determinants) | I checked the selection of (A) and the determinant and prime arguments supporting it. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I checked the reviewed revision and the coverage of (A) and its finite inputs. |
| [Finding](#finding) | [C933 v180 geometric series](../../claims/Yin_C_G0933_v180.md#series) | I checked (5) for complex monic polynomials and the extension after cancellation to all interior lists. |
| [Finding](#finding) | [C933 v137 trace convention](../../claims/Yin_C_G0933_v137.md#statement) | I checked the integral trace recurrence and the distinct inverse pairs with $g=n$. |
| [Finding](#finding) | [C933 v168 differentiation](../../claims/Yin_C_G0933_v168.md#statement) | I checked the identity for $zP'-nP$ and division by $n$ in (9). |
| [Finding](#finding) | [C901 v130 compression](../../claims/Yin_C_G0901_v130.md#critical) | I checked the original compression method at the first derivative and the scope of its adaptation. |
| [Finding](#finding) | [C345 v902 half moment](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked (5) for $G=P$ and $D=d$ with no separation from the circle. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), finite attainment, passage to reciprocal units and the degree of every positive power. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and one-variable root formula, including circle zeros, in the record for preprint v1. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with multiplicity and the leading factor on reversing the order in Section 2 of preprint v1. |
| [Finding](#finding) | [Kra99](../literature/Kra99/readme.md#cauchy) | I checked the substitution for nonzero nodes in the attribution to (2.7), page 6 of arXiv v3, and the local continuity argument for zeros. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked the conjugated first factor in the rectangular product formula (1), page 1 of arXiv v3. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I checked the non-strict multiplicative derivative inequality quoted in (2.5) as historical context for (10). |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the modulus-one specialization of Theorem 4, page 3 of the Spring 2007 edition, for the prime sums. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pages 169 through 175 and the endpoint qualification for the coefficient lemma. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and possible equality in (18) for the reduction in C933 v35. |
| [Finding](#finding) | [C911 v1 powering](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at $a=1$ for the prime resultant in C933 v178. |
| [Finding](#finding) | [C917 v80 grid](../../claims/Yin_C_G0917_v80.md#grid) | I checked the grid ratio and the lower volume (8) used at one fixed rotation in C933 v181. |
| [Finding](#finding) | [C917 v80 arcs](../../claims/Yin_C_G0917_v80.md#comparison) | I checked the count and length parameters of (1) at $N=r=d$. |
| [Finding](#finding) | [C917 v80 arc proof](../../claims/Yin_C_G0917_v80.md#lower) | I checked the translated disk loss and its integrated constant for total degree $2d$. |
| [Finding](#finding) | [C345 v901 boundary values](../../claims/Yin_C_G0345_v901.md#boundary) | I checked the two sums and conjugation in the logarithmic derivative on the circle. |
| [Finding](#finding) | [C147 v201 square root](../../claims/Yin_C_G0147_v201.md#transform) | I checked the positive real part estimate on smaller circles used in the half moment. |
| [Finding](#finding) | [G0002 domain](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure and unrestricted class solely for the scope of the record reduction. |
