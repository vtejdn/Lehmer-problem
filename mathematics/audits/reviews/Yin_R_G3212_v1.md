---
author: Yin
---

# Independent review of signed powers and short ternary multiples

## Finding

I found no mathematical gap in the full intermediate argument of [C931 v15](../../claims/Yin_C_G0931_v15.md#statement), including (1) through (11), the examples and the stated limits.
The simultaneous divisibility in (2) uses $E\in(2,P)^k$ in addition to the ternary and length conditions.
The existence of a pair distinguishing the two evaluation levels on the required subsequences remains open.
This finding makes no Claim or Task decision.

Sheng Yin is the human record author.
I completed the review at 2027-01-01T07:42 UTC as a delegated Codex reviewer in a fresh context with no role in developing or repairing the proof.
I checked the entire 20,665-byte working file at SHA-256 `E17E0CFE77BDD54369696D70AAF9A2C85ED884CDB3A4D80548A0D8441A60DE4F`.
I received the fixed input, the objective, the requested checks and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories and prior findings withheld.
I then compared the fixed input decisions, cited review findings and local source evidence at their actual uses.
I used no development dialogue, drafts or author defenses.

### Records, kernels and length

The strict minimum in C933 v35 includes integer competitors of every lower degree.
Below $\log 2$ removal of a zero root and factorization into lower degrees would each contradict strictness, and the leading and constant coefficients have absolute value one.
For a monic minimizer with positive measure eventually below $\log\theta$, where $\theta>1$ satisfies $\theta^3-\theta-1=0$, Smyth's theorem gives reciprocity and constant coefficient one.
Inversion pairs the roots without fixed points, so $d$ is even.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^r)$ with $r\ge1$, the extensions of any embedding of $L$ give the same modulus of $\alpha$.
Thus $\nu=N_{K/L}\alpha$ has total measure $\mu/[L:\mathbb Q(\nu)]>0$.
A proper subfield $L$ would give a lower-degree competitor of measure at most $\mu$.
This checks degree preservation for every positive exponent, including the exponent one step beyond $J$.

The remainder in the integral power basis of $A$ identifies the kernel of evaluation modulo $2^tA$ with $(2^t,P)$.
For $t\ge2$ the generators of $\mathfrak a^t$ lie in this kernel, and their reductions generate $(\bar P^t)$, which excludes $\bar P$.
In particular $P$ separates the ideals in the full polynomial ring.
A nonzero ternary polynomial keeps its leading degree modulo two, so membership in $\mathfrak a^k$ requires $kd\le\deg E\le n-1$.
This requires $n\ge kd+1$ even when the prescribed word has leading zeros.
Indeed for fixed $C\le3/(4\log 2)$ eventually $n>d$ and $n-1<Cd\log d\le 3d\log n/(4\log 2)\le kd$.
In that range the nonzero product assertion is vacuous.
This degree test uses reduction modulo the full power $\bar P^k$.

### Signed powers and the strict threshold

In C911 v1 (3), $v_2(2^j)=j$ gives the modulus $2^{j+1}$, starting with modulus two at $j=0$.
The coefficient map for squaring fixes integral vectors modulo two and improves agreement modulo $2^h$ to agreement modulo $2^{h+1}$ for $h\ge1$ because the coordinate squares have this property and the other terms are twice integral polynomials.
Both signs therefore give $(2,Q)=\mathfrak a$.
Even degree preserves monicity under the negative substitution.
The full degree of $\epsilon\alpha^{2^j}$ gives irreducibility, and its conjugates have total measure $2^j\mu$.
Positivity distinguishes different indices, and coincidence of the two signs at one index would merge two distinct conjugates under the next squaring.
Thus there are exactly $2(J+1)$ factors.

For each $\gamma=\epsilon\alpha^{2^j}$ the generators of $(2,Q)^k$ evaluate into $q\mathbb Z[\gamma]$.
This supplies the order required by C931 v14 (2) without identifying the different integral orders.
I checked its weighted estimate with degree parameter $2n$ in C345 v987 (1), actual degree $d\le n$, one squarefree layer and nonzero constant term.
The nonzero integral discriminant permits dropping its negative logarithm, and the energy weights are $e^{-h/n}/h$.
The kernel average has constant term $d/n$ and the remaining terms use $(h/n)e^{-h/n}\le1/e$, giving $B_j$.
In the notation of v14, the first $n$ outer products in the kernel matrix $K$ have weights greater than $e^{-2}$, $\overline K$ is positive semidefinite and $nL-\Re K$ has quadratic form $\tfrac12\sum_{i,l}\Re K_{il}\lvert u_i-u_l\rvert^2$.
The positive row weights therefore give squared operator norm at most $2e^2n$ after weighting.
For exterior conjugates the length-$n$ reversal at $1/\overline\beta$ has modulus $\lvert E(\beta)\rvert/\lvert\beta\rvert^{n-1}$.
Using both vectors costs at most $4e^2w(E)$ after division by $n$.
A nonzero multiple of $q$ in the order has absolute norm at least $q^d$, so the geometric mean bound gives
$$
 4e^2w(E)\ \ge\ \frac{dq^2}{n\exp(2(n-1)\mu_j/d)B_j}.
$$
With $w(E)\le n$ this verifies the strict cutoff in v15.

Both entries in the minimum defining $J$ tend to infinity and $M\le2\lfloor k/2\rfloor\le k$.
For every included index, $2^j\mu\le1/(8C)$ and $n-1<Cd\log d$ give an exponential factor at most $d^{1/8}$.
Since $B_j$ and $n/d$ are $O_C(\log n)$, the cutoff divided by $q\ge n^{3/4}$ is $O_C(n^{-1/8}\log n)$ uniformly in the sign and index.
All evaluations vanish simultaneously.
Distinct irreducibles divide together over the rationals, and division by their monic product gives the integral quotient.

### Product factors and resultants

The $k$ factors in (3) all lie in $\mathfrak a$ by evaluation modulo two.
No $T_i$ can contain $P$, and two listed factors in one $T_i$, including a square, would place $2u_i$ in $4A$.
Cancellation in the free additive group puts $u_i$ in $2A$, impossible for a unit since $A/2A$ is nonzero.
Each missing divisor therefore needs a different $T_i$ even modulo sign and monomial shifts, which preserve the list of divisors because every listed constant coefficient is one.
The bound $ds_F\le\deg F$ includes the compulsory divisor $P$.

For $Q\ne P$ the element $v=Q(\alpha)/2$ is integral in $A$ and nonzero.
A factorization $T_i=QW$ gives $vW(\alpha)=u_i$, and a polynomial representative of $v^{-1}$ gives the converse for the value two.
Evaluation at the distinct roots diagonalizes multiplication by $v$ over $\mathbb C$, giving absolute determinant $2^{-d}\lvert\operatorname{Res}(P,Q)\rvert$.
Determinant $\pm1$ gives the inverse image of one in the same integral power basis.
This verifies necessity and sufficiency in the order itself.
Every larger resultant forces the divisor into $F$, leaving at most $\lfloor B\rfloor-1$ such divisors and requiring at least $M-\lfloor B\rfloor$ different representatives.
The inverse construction imposes no ternary restriction on its output.

### Division, initial forms and the next residue

In the expansion in powers of any signed monic $Q$, a generator $2^{t-h}Q^h$ times a multiplier contributes to coefficient $i$ only for $h\le i$, with the factor $2^{t-i}$ when $i<t$.
Conversely each allowed term lies in the ideal power, including every term of index at least $t$.
Shifting the expansion by one proves the division rule for $t\ge1$.
Applying it to all $M$ actual divisors leaves $H\in\mathfrak a^{k-M}$, including the case $M=k$ with unrestricted quotient.

For $Q=P$ the divided coefficients through index $t$ have degree below $d$ when nonzero.
They vanish in $R$ exactly when even, giving $\ker L_t=\mathfrak a^{t+1}$ on $\mathfrak a^t$ and $L_0(H)=[H]$.
Addition acts coefficientwise.
In a product, replacing a coefficient lift by another changes a term $2^{s+t-i-j}P^{i+j}U_iV_j$ by an element of $\mathfrak a^{s+t+1}$ because the lift difference belongs to $\mathfrak a$.
This also accounts for the higher powers of $P$ produced by reducing products of lifts to degree below $d$.
It proves (10) in the presence of zero divisors.

The difference $Q-P$ has degree below $d$ or vanishes, and $L_1(Q)=Y+[(Q-P)/2]$.
The odd coefficients of $P$ change by minus twice their values under the sign change, giving $[XP']=b$ after halving and reducing.
For $j\ge1$ all $Q_j$ agree with $Q_1$ modulo four, so halving gives $c$ at the positive sign and $c+b$ at the negative sign.
The two factors for $j=0$ contribute $Y(Y+b)$.
The remaining $J$ pairs give exactly the displayed product with exponents $J,J$ multiplying $L_{k-M}(H)$.
Multiplication before reduction retains all occurrences even for coincident linear forms or repeated factors of $\bar P$.
The identity includes $E=0$ and allows further divisibility from the quotient.

At $-\alpha$ each term through index $k$ after division by $q$ reduces to $[E_i/2^{k-i}]b^i$ since $P(-\alpha)/2$ has class $b$.
Higher terms contain a remaining factor of two, and at $\alpha$ only the constant term survives.
Thus (11) reads the next residue even without a height bound on the coefficients.
If $\bar P$ is a square, its derivative vanishes and an exact zero gives zero at both tests.
For $u_i=1$ the remainder of $T_i$ is two, giving $L_1(T_i)=1+Y[V_i]$ and $L_1(F)=Y[H_*]$.
Addition applies to summands in $\mathfrak a^k$, while ternarity of the sum supplies (2) and (6) only for the combined polynomial.
The factor $Y+b$ forces the residue at $b$ to vanish in characteristic two.

### The quartic and the congruence controls

The trace roots $(-1\pm\sqrt{13})/2$ lie in $(1,2)$ and $(-\infty,-2)$ respectively.
The first embedding excludes a root of $X^2-yX+1$ in the real quadratic field, so the quartic is irreducible.
The negative real roots have distinct moduli off the circle.
The inverse pair on the circle cannot be torsion because of those real conjugates, and equality of their $r$-th powers would give a $2r$-th root of unity.
All four powers therefore remain distinct for each $r\ge1$.

I obtained $P(X)P(-X)=X^8-3X^6+X^4-3X^2+1$.
The two half-differences evaluated at $\alpha$ are $\alpha^2(1-2y)$ and $\alpha^2(1+y)$.
The quadratic norms are $-9$ and $-3$, each occurring with extension degree two and with $N(\alpha)=1$.
I also reduced the products of each half-difference with $1,X,X^2,X^3$ modulo $P$ and obtained determinants $81$ and $9$ from those columns.
Multiplication by $2^4$ gives absolute resultants $1296$ and $144$.
Both determinants are odd and exceed one, verifying invertibility modulo two and failure of invertibility in $A$.

For the odd orders in v14, $d=\varphi(N)\ge8$ grows and $\zeta^{2^j}$ remains primitive.
I checked the lift in v14 with its depth set to $\ell$, independently of the shorter depth $k$ in v15.
The symmetric prescriptions modulo $2^\ell$ and nine are compatible, and the translate is monic Eisenstein at three with constant coefficient three modulo nine.
On radius two the perturbation has modulus at least $9\cdot2^\ell t(2^{d-1}-2)$ and eventually dominates the fixed polynomial for each $N,\ell$.
Its $d-1$ interior zeros give exactly one exterior root of the lift by Rouché's theorem.
The root sum forces that modulus to diverge, and transitivity makes all fibers of each positive power as small as the singleton at the largest modulus.

Monic division gives equal kernels at every depth through $\ell$, including the trivial quotient at zero.
Agreement modulo two separately gives equality of the two ideal powers.
For a ternary word in the depth-$k$ kernel, transfer to $\zeta$ uses the ordinary evaluation kernel alone.
Since $n\ge d$ eventually and $n/d=O_C(\log n)$, the zero-measure cutoff there is $O_C(\sqrt n\log n)<q$ eventually, so exact vanishing transfers back as divisibility by $2q$ since $\ell\ge k+1$.
This proves the failure to distinguish the levels on these controls.
The cyclotomic powers lose distinctness and the lifts lack the small-measure bound.

### Scope of the conclusion and source evidence

At $h=1$ and $N=n-1$ in C933 v74 (14), $\log(4n)/\log d\to1$ and $n/(d\log d)\to C$ give $U_1\to1/C$.
The indicated pairing parameter stays bounded uniformly for $0<\rho\le1$ and can vanish, in which case the positive-parameter hypothesis of that pairing theorem fails.
This comparison concerns the displayed choice of support bound.
The positive and negative supports recover two binary words with difference $D$.
By the evaluation kernels the desired set difference is $(2^k,P)\setminus(2^{k+1},P)$.
The weighted estimate would already rule out such a difference eventually along a shrinking sequence for each fixed $C$.
The unresolved sufficiency question asks for a construction on a subsequence of every such sequence, which would produce a contradiction.
The restrictions on products and sums supply no such construction.

I found the source evidence adequate for these uses.
Den09 v1, §1, pp. 1–2 supplies the Haar probability normalization.
After removal of any monomial at zero, Hay59, Part I, §1.2, pp. 3–4, (1.2) adds the interior corrections to the logarithm of the absolute constant term.
This retains $\log\lvert a\rvert$ and all root multiplicities with natural logarithms, including integrable boundary zeros with zero correction.
I accepted the recorded Smy71 theorem on p. 169 for the nonzero algebraic integer distinct from one with $e^\mu<\theta$.
For the controls, Bell supplies the cyclotomic factorization and integrality and states irreducibility, whose proof is given in v14.
Conrad's monic criteria apply to the translate, and Sha23 Corollary 7.44 counts multiplicities under the strict boundary inequality for the two entire polynomials.
I used the cited local source inspections without rereading the originals or independently auditing their full proofs.
The first 20,278 bytes of v14 have the SHA-256 recorded by R3202 and R3203, `FE45138D4DE3E2FEE92B7E4EC1CA6C595B43AC42C5E66A115AF7F92F67AC9C6F`.
I checked their bindings and reasoning for the weighted inequality, controls and certificate at that unchanged scope.
I made no independent assessment of unrelated upstream results or of the complete Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v15 question](../../claims/Yin_C_G0931_v15.md#origin) | I distinguished the proposed construction from the proved restrictions. |
| [Finding](#finding) | [C931 v15 statement](../../claims/Yin_C_G0931_v15.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions in (1) through (6). |
| [Finding](#finding) | [Evaluation and ideal powers](../../claims/Yin_C_G0931_v15.md#ideals) | I checked the kernel, strict inclusion and the minimum nonzero word length. |
| [Finding](#finding) | [Signed powers](../../claims/Yin_C_G0931_v15.md#powers) | I checked (7), the order in (8), distinctness and the simultaneous strict cutoff giving (2). |
| [Finding](#finding) | [Representations of two](../../claims/Yin_C_G0931_v15.md#products) | I checked repeated divisors, equivalence under shifts and signs, the determinant test and both counts. |
| [Finding](#finding) | [Initial forms](../../claims/Yin_C_G0931_v15.md#forms) | I checked (9), division through the last factor, the kernel, (10) and the multiplicities in (6). |
| [Finding](#finding) | [Sign change](../../claims/Yin_C_G0931_v15.md#signs) | I checked (11), the square case and the formulas for products and sums. |
| [Finding](#finding) | [Quartic example](../../claims/Yin_C_G0931_v15.md#example) | I checked the embeddings, every power degree, both half-differences, norms and resultants. |
| [Finding](#finding) | [Congruence controls](../../claims/Yin_C_G0931_v15.md#controls) | I checked the two depths, the zero-measure threshold and the separate failed hypotheses. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0931_v15.md#limits) | I checked the bounded parameter and the precise unproved subsequence condition. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility, reciprocity and the norm descent for every positive power. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at prime two and exponent $2^j$, including the first step. |
| [Finding](#finding) | [C933 v60 substitution](../../claims/Yin_C_G0933_v60.md#orders) | I checked preservation of the ideal under the negative substitution. |
| [Finding](#finding) | [C933 v57 division](../../claims/Yin_C_G0933_v57.md#colon) | I checked the monic expansion and (6) for the signed generators without a separability assumption modulo two. |
| [Finding](#finding) | [C931 v14 decision](../../claims/Yin_C_G0931_v14.md#decision-last-changes-in-the-same-pairs) | I matched the selected proof and reviews to the weighted estimate, controls and conditional certificate. |
| [Finding](#finding) | [C931 v14 threshold](../../claims/Yin_C_G0931_v14.md#statement) | I checked (2) for arbitrary ternary differences of length $n$ at each unit and modulus. |
| [Finding](#finding) | [C931 v14 weighted estimate](../../claims/Yin_C_G0931_v14.md#weights) | I checked the energy, matrix comparisons, reversal and geometric mean with the factor $d$. |
| [Finding](#finding) | [C931 v14 odd orders](../../claims/Yin_C_G0931_v14.md#binary) | I checked the specified products of odd primes, the degree and the primitive roots. |
| [Finding](#finding) | [C931 v14 lifts](../../claims/Yin_C_G0931_v14.md#control) | I checked the construction at depth $\ell$, all positive powers and the equality of kernels. |
| [Finding](#finding) | [C931 v14 certificate](../../claims/Yin_C_G0931_v14.md#certificate) | I checked (10), the dyadic choice and the quantifiers for the sufficient condition. |
| [Finding](#finding) | [C345 v987 energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) at parameter $2n$ with one squarefree layer in the weighted estimate. |
| [Finding](#finding) | [C933 v74 support condition](../../claims/Yin_C_G0933_v74.md#statement) | I checked the convention $n=N+1$ and the role of the upper bound in (1). |
| [Finding](#finding) | [C933 v74 adjacent pairs](../../claims/Yin_C_G0933_v74.md#counts) | I checked the pairing parameter, its positivity condition and the unit change of the constant coordinate. |
| [Finding](#finding) | [C933 v74 support bound](../../claims/Yin_C_G0933_v74.md#powers) | I checked the hypotheses and substitution in (14) for the first power. |
| [Finding](#finding) | [R3202 finding](Yin_R_G3202_v1.md#finding) | I matched the reviewed bytes and bindings for v14 (2), its proof, the controls and the certificate. |
| [Finding](#finding) | [R3203 finding](Yin_R_G3203_v1.md#finding) | I matched the reviewed bytes and bindings for v14 (2), its proof, the controls and the certificate. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading term and all multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and the treatment of boundary zeros in Part I, §1.2, (1.2). |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded edition and scope used for the reciprocity step in C933 v35. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict multiplicative threshold and the exceptions on p. 169. |
| [Finding](#finding) | [Bell on cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the uses of pp. 3 and 6–7 and the scope of the local proof of irreducibility. |
| [Finding](#finding) | [Conrad on monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorems 2.1 and 4.1 on pp. 2–4. |
| [Finding](#finding) | [Rouché on the disk](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict comparison and multiplicity convention of Corollary 7.44 on pp. 83–84. |
