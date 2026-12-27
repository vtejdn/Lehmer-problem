---
author: Yin
---

# Independent review of the residue classes and trace determinants in C933 v185

## Finding

At 2026-12-27T12:24 UTC I found no mathematical gap in (1) through (5), the exclusion in (6) or its stated conditional application to strict records.
I reviewed the entire working file `mathematics/claims/Yin_C_G0933_v185.md` at SHA-256 `A86EAEABBC7FDC52C709F5CB7EF8E9D46F41465265B3887BBB19E4A0BA0C00F9`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and prior findings withheld.
I then checked the applicable input decisions, the cited passages of C231 v1 following its history, the local source evidence and the relevant earlier findings.
This is an intermediate proof review and makes no Task determination.

### Powers and the two lengths

Degree preservation identifies the fields for all positive powers and separates the images under all $d$ embeddings.
Thus $P_a$ is monic integral and irreducible, with inverse pairs, constant term one and total measure $a\mu$.
Distinct exponents give coprime polynomials since these measures differ.
The identity $(P_p)_r=P_{pr}$ holds even at $r=p$.
Only the auxiliary exponents $r$ in the prime sums require primality.

For $R_s=[I\ C']$ the bottom square block $V'$ of the shift columns is unit upper triangular and the top block is $-C'V'$ by the zero remainder.
Block elimination therefore identifies the shift and remainder Gram determinants, including the empty determinant at $s=d$.
Substitution of $X^p$ descends to the integral quotients by monic division and represents the inclusion of orders by $M_p$ in the two power bases, with absolute determinant $I_p$.
The $p$ blocks $M_pB_p^jR_s(P_p)$ partition the columns through exponent $ps-1$.
Their row Gram matrices add, giving the factor $I_p^2p^d$ against the determinant of the average in $\eta_p(s)$.
Every summand in that average is positive definite with determinant $\det G_{p,s}$ since $|\det C|=1$.
Conjugation by the inverse square root of the average makes the mean trace equal to $d$, so $\log x\le x-1$ gives $\eta_p(s)\ge0$.
The measure correction is $-2((ps-d)-p(s-d))\mu/d=-2(p-1)\mu$.
Subtracting the identity at $s$ from the one at $d$ cancels the entire constant part and gives (7) with the stated sign.

In C933 v178 (A) I substituted $P_p$, $p\mu$ and $k_p$, with $p$ fixed and $p\mu k_p^3\to2$.
All further powers preserve degree and the arithmetic input imposes no record condition on $P_p$.
The repeated block uses $N_p-dk_p=dS_p$ shifts and the shorter determinant has length $b_p=d+dk_p/2$.
The squared resultant bound contributes $(2+o(1))k_p^3\log k_p$ after division by $d$.
The prime measure cost is $2p\mu(N_p/d-1)\sum_r r\sim k_p^3\log k_p/2$ and the repeated block error is $O(k_p^3)$.
Division by $k_p^2=2S_p$ gives the weight $1/(2S_p)$ and coefficient $3/2$ in (8).

The selected columns for exponent $r$ end at $r(N_p-1)$ inclusive.
Restoring omitted columns increases the Gram matrix and the squared basis index is at least one.
Since $h_r-d-r(N_p-d)=(r-1)(d-1)$, the normalized transfer costs $2(r-1)(1-1/d)p\mu$.
Its weighted sum is at most $p\mu\max\mathcal R_p=O(\log k_p/k_p)$.
Both $b_p$ and every $h_r$ lie below or at $H_p$, giving the first line of (8) by monotonicity and the total weight $3/2$.

On $P$ the successive ratios are the prediction minima of v181 (9).
The logarithmic mean bounds them below by $e^{2\mu}$, also with circle zeros.
This gives $q\ge0$ and $\gamma_{pd}(P)\ge g$.
In v181 (17) the $254d$ projected increments from $2d$ to $256d$ each cost at most $q+2\mu$ by nesting and the pointwise radial comparison.
The grid coefficient divided by $d$ is at most $256(q+2\mu)$, with cancellation before continuity for coincident projected roots.
The two radial errors after normalization total at most $4\mu$.
Applying (17) at $ps\ge256d$ and subtracting $\gamma_{pd}(P)$ proves (9) for $s\ge d$.

The prime count gives $H_p/d\sim k_p^4\log k_p/2$, and $\tau_p/\tau\to p^{-1/3}$.
At $s=H_p$ the bound in (9) is $o(\tau)$ when $q=o(k)$, proving (2) by (7).
For (3) the same length threshold holds eventually at $b_p$ and uniformly at $h_r\ge N_p$.
Equation (7) bounds $\gamma_s(P_p)$ from above by the increment in (9) plus $\eta_p(d)$ since the subtracted $\eta_p(s)$ is nonnegative.
The logarithm of $b_p/d$ contributes $(1+o(1))\log k_p$.
The identity $h_r=rN_p(1-(1-1/r)/N_p)$ gives a uniform $O(1/N_p)$ logarithmic error.
Both $\log(N_p/d)$ and the mean of $\log r$ are asymptotic to $2\log k_p$, so the second contribution with weight $1/2$ is $(2+o(1))\log k_p$.
Consequently $\mathcal L_p(A_p)=(768+o(1))\log k$ and its product with $\mu$ tends to zero.
Division by $3/2$ yields $512+o(1)$ multiplying $q\log k$.
Keeping the error on this coefficient avoids assuming an upper bound on $q$.

### The orders and the restricted determinants

Inversion on $K$ moves both $\alpha$ and $t$ because either fixed point condition would force torsion.
The two quadratic equations give degree two over each trace field, and inclusion then gives $\mathbb Q(u)=\mathbb Q(v)$ of degree $m$.
The inverses belong to their respective orders by the unit constant coefficients.
The convention $c_0=1$, with $c_2=X^2-2$ and the recurrence starting at $j=2$, makes both changes from powers to trace polynomials integral triangular with diagonal one.
The quadratic relations give spanning over the corresponding trace orders, and field independence gives directness.
Replacing $t$ by $t+1=\alpha u$ preserves the second decomposition over $\mathbb Z[v]$.
As $u\ne0$, multiplication by $u$ preserves the index $J$ between the two lattices it maps.
The second summand therefore contributes $J|\det U|$ and the first contributes $J$.
The rational matrix $U$ in the $v$ basis has the same determinant as the integral multiplication matrix in the $u$ basis, hence a nonzero integer determinant.
The $m$ distinct inverse pairs give the eigenvalues $\beta+\beta^{-1}$, proving (11) since both moduli are at most $e$ for $\mu\le1$.

The coordinate matrices $T$ and $TU$ are integral in the $u$ basis.
Factoring $T$ and expanding along the retained identity columns leaves rows $I$ and columns $L$, giving the asserted absolute value including $J$ for the empty choice.
For any prime $\ell$, even and odd powers span $\mathbb Z[v]+u\mathbb Z[v]=\mathbb Z[u]$.
Thus the composite of multiplication by $u$ with projection onto $V_\ell/D$ maps the spanning list of $D$ onto a spanning list of the quotient.
A choice $L$ lifting a quotient basis has independent original vectors in $D$ by applying this composite to any relation.
Extending them within the original list leaves a complement $I$ of size $\dim(V_\ell/D)$ disjoint from $L$.
The retained basis of $D$ together with the multiplied lifts gives a determinant nonzero modulo $\ell$.
This works even at $\ell=2$ and at primes dividing $J\det U$, with no invertibility requirement on the reduced multiplication map.
A different determinant can witness each prime, which proves the gcd assertion.

### Changes of coordinates and perturbations

For $D=I+X^\top X$, the identity $I-XD^{-1}X^\top=(I+XX^\top)^{-1}$ bounds $XD^{-1}X^\top$ by $I$.
Adding $X^\top X$ before factoring $D$ and interchanging rectangular factors gives (12).
For an invertible factor $A$ the inverse cost is $F(A)-2\log|\det A|$.
A column norm bound of two and $|\det A|\ge1$ therefore bound both costs by $n\log5$ from the stacked Gram matrix.
Applying (12) also to the inverse operation controls the absolute change on either side.

The maps $S_\pm$ use the independent vectors $1\pm t$ over the trace field and a common nonzero multiplier.
For $1\le i<m$ the two pairs of exponents are disjoint since $2i\ne1$, and all lie in $[0,2m-1]$.
The column for each sign at $i=0$ has just two entries, also when $m=1$.
Thus $\Psi$ is integral and invertible over $\mathbb Q$ with the required column bound.
Unimodularity of $\Psi$ is unnecessary.
Using $\alpha(1+t)=ut$ and $\alpha(1-t)=2(1+t)/u-ut$ gives $U/2$ above $-U/2$ in the first block column and $2U^{-1}-U/2$ above $U/2$ in the second.
The displayed outer factors multiply out to these blocks, have determinant one and meet the column bound.
The four changes cost at most $4d\log5$, proving (13).

In $U^2=V+2I$ the coefficient two at $vc_1(v)$ accounts for $c_0=1$.
Deleting the $c_m(v)$ term leaves absolute row and column sums at most five, hence norm at most five by the displayed weighted Cauchy–Schwarz bound.
For $m=1$ the deletion occurs at $vc_0(v)$.
Reciprocity pairs the coefficients around the unique middle term, so the omitted column has entries $-a_j$ with no factor of two on $a_0$.
The root product bounds each by $2^{2m}e^{2\mu}$ and the column norm by $e^{5m}$.

For (15) conjugation by the inverse square root is contractive because the reference matrix dominates $I$.
In a basis starting with the kernel of the conjugated rank term, at most two columns incur the extra $2e^{5m}$ cost.
The logarithmic determinant ratio is at most $2m\log11+2\log(11+2e^{5m})$, and exchanging the two positive matrices bounds the opposite ratio.
Expanding $W^\top W$ gives the two negative squares $-U^2$ and $-(U^\top)^2$ in the first comparison.
The same squares occur with positive sign off the diagonal in the second block matrix.
Both comparisons have lower bound $I$ on each endpoint, total bounded norm at most ten for the two small parts and total exceptional rank at most two.
The rectangular determinant identity then gives $F(W)=2F(U)+O(m)$.
The real quadratic form of $I+xW$ excludes a kernel along the path from zero to one, so the positive determinant at one has logarithm $F(W)/2$.

### Alternating expansion and leading coefficients

Identity columns leave principal minors with positive cofactor sign, and odd skew determinants vanish by transposition.
For $|S|=2r$ the top alternating coefficient transforms by $\det T$ under congruence since the substituted top monomial has that coefficient.
A nonzero alternating pair splits off a nondegenerate plane by solving the two pairing equations.
Iteration gives two-dimensional blocks and a possible zero summand.
A nonempty zero summand kills both sides of $\det A=b(A)^2$.
Otherwise the block pairs commute and their $r!$ orders cancel the divisor, giving the product of the upper entries for $b(A)$ in that basis.
This also gives one for the empty product.

For $W$ each oriented term $U_{ij}y_i y_j$ already incorporates the subtraction through the opposite orientation.
In a surviving term all $2r$ indices are distinct, so the first and second index sets are disjoint.
Ordering the pairs by their first indices cancels $r!$, and moving all second indices to the right costs $\binom r2$ transpositions.
Ordering the second list gives the determinant sign, and merging the lists gives $\varepsilon(I,L)$.
This verifies (17), including its sign and normalization.
Squaring the bound $2^{|S|}D_*$ and summing gives $5^mD_*^2$.
In the reverse direction the expansion of each column Gram determinant sums squares of row minors since repeated rows vanish and the signed coefficient sum gives the second determinant.
This includes the empty minor and every eligible maximum, so (14) gives (16) with a two-sided absolute $O(m)$ error.

At $s=d$ the powered Gram matrix is $I$, so $d\eta_2(d)=F(B_2)-d\log2$ and $\log D_{2d}(P)=2\log I_2+F(B_2)$.
Equations (13) and (16) give $F(B_2)=4\log(\mathcal M/J)-2\log|\det U|+O(m)$.
The determinant term is $O(m)$ by (11) and cancels exactly along with the index term when $2\log I_2$ is added.
Division by $2m$ gives both coefficients $2/m$ in (5), with the subtraction of $2\mu$ for $g$ bounded uniformly.
Under $q=o(k)$, (2) and $\eta_2(H_2)\ge0$ imply $\eta_2(d)\ge(2^{-1/3}-o(1))\tau$.
Since $\tau\to\infty$, the bound on $\log(\mathcal M/J)$ from below has coefficient $2^{-1/3}/2=2^{-4/3}$ on $m\tau$, contradicting any fixed deficit in (6).

### Record reduction and evidence limits

At bounded degree the coefficient bound at multiplicative measure at most two gives finiteness, and the constant two ensures attainment of a positive minimum.
Failure of the unrestricted gap would force infinitely many strict decreases to zero.
Below $\log2$ a minimizer at a decrease has unit leading coefficient up to sign, and removing a zero root or taking a positive-measure proper factor would contradict the decrease.
Smyth's strict threshold applies eventually to its monic irreducible representative, and inversion has no fixed root, giving even degree and constant term one.
For any power, all extensions of a given embedding of $L=\mathbb Q(\alpha^a)$ have the same modulus on $\alpha$.
Thus the relative norm $\beta$ has total logarithmic measure $\mu/[L:\mathbb Q(\beta)]$ by counting embeddings.
A proper $L$ would yield a lower-degree competitor even in the equality case.
This supplies every power condition simultaneously on the tail, and the powers themselves have larger measure for $a>1$.
The test requires both upper bounds on the same subsequence with a fixed positive deficit.
The gcd assertion provides no upper bound for the maximum, and the candidate leaves the existence of such a subsequence unresolved.

The mathematical bodies of v178, v181 and v35 through their last sentence with its terminating newline match the SHA-256 values recorded in R2303, R2306 and R1890 respectively.
I used their coverage only for the indicated interfaces, including the earlier estimates for distinct nodes underlying v181.
I checked the order and norm calculations directly, with R515 retaining its self-review relationship.
I used the local source records for the one-variable root formula, the prime count at modulus one, the transpose convention for real minors and the strict nonreciprocal threshold.
I did not reinspect original publications, independently review their proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0933_v185.md#origin) | I checked how retaining all residue classes extends the selection of multiples in v178. |
| [Finding](#finding) | [C933 v185 statement](../../claims/Yin_C_G0933_v185.md#statement) | I checked the hypotheses, power quantifiers, normalizations and full conclusions (1) through (6). |
| [Finding](#finding) | [Residue classes](../../claims/Yin_C_G0933_v185.md#classes) | I checked the finite assertion for every integer $p\ge2$ and both asymptotic assertions for fixed $p$. |
| [Finding](#finding) | [Integer determinants](../../claims/Yin_C_G0933_v185.md#columns) | I checked the allowed disjoint choices, empty case, absolute errors and joint subsequence condition. |
| [Finding](#finding) | [Remainder blocks](../../claims/Yin_C_G0933_v185.md#blocks) | I checked the inclusion of orders, the determinant of the sum, positivity and the cancellation in (7). |
| [Finding](#finding) | [Two lengths](../../claims/Yin_C_G0933_v185.md#lengths) | I checked both substitutions in (8), the increment in (9) on the original polynomial and the implication (2). |
| [Finding](#finding) | [Weighted lengths](../../claims/Yin_C_G0933_v185.md#weights) | I checked the endpoint of the column transfer, the uniform error and the coefficient 512 in (3). |
| [Finding](#finding) | [Trace orders](../../claims/Yin_C_G0933_v185.md#orders) | I checked the equal fields, integral bases, two summand indices and the conjugate bound (11). |
| [Finding](#finding) | [Disjoint columns](../../claims/Yin_C_G0933_v185.md#gcd) | I checked integrality, extraction of the minor and the prime-dependent quotient basis establishing (4). |
| [Finding](#finding) | [Matrix bounds](../../claims/Yin_C_G0933_v185.md#volume) | I checked (12), the inverse formula and the resulting two-sided bound for changes of coordinates. |
| [Finding](#finding) | [Multiplication basis](../../claims/Yin_C_G0933_v185.md#basis) | I checked the exponent range, the two block columns and the four changes giving (13). |
| [Finding](#finding) | [Skew part](../../claims/Yin_C_G0933_v185.md#skew) | I checked the last column, both applications of (15), determinant positivity and (14). |
| [Finding](#finding) | [Alternating expansion](../../claims/Yin_C_G0933_v185.md#minors) | I checked the square identity, signs and multiplicities in (17) and both bounds in (16). |
| [Finding](#finding) | [Two logarithms](../../claims/Yin_C_G0933_v185.md#trace) | I checked the exact index cancellation and the two leading factors in (5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v185.md#test) | I checked the fixed deficit in (6), the reduction and its remaining simultaneous hypothesis. |
| [Finding](#finding) | [C933 v178 estimates](../../claims/Yin_C_G0933_v178.md#statement) | I checked the two bounds in (A) at the powered input with measure $p\mu$. |
| [Finding](#finding) | [C933 v178 normalization](../../claims/Yin_C_G0933_v178.md#inputs) | I checked field equality, measure scaling, the shift determinant and its empty case. |
| [Finding](#finding) | [C933 v178 arithmetic](../../claims/Yin_C_G0933_v178.md#powers) | I checked the resultant bound and the selected columns through the last multiple of the exponent. |
| [Finding](#finding) | [C933 v178 repeated block](../../claims/Yin_C_G0933_v178.md#sample) | I checked the sampling weights, omitted pairs and factorial cancellation for the arithmetic error. |
| [Finding](#finding) | [C933 v178 primes](../../claims/Yin_C_G0933_v178.md#primes) | I checked (9), the two measure costs and both lengths in (A). |
| [Finding](#finding) | [C933 v178 decision](../../claims/Yin_C_G0933_v178.md#decision-finite-prime-determinants) | I checked the selection of the arithmetic estimates and R2303. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I checked the independent coverage of (A), the shift identity, finite transfer and prime estimates. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I checked the arithmetic assumptions and the normalization of the prediction increment. |
| [Finding](#finding) | [C933 v181 shifts](../../claims/Yin_C_G0933_v181.md#shifts) | I checked (9) for the sign of the increment and monotonicity on all needed lengths. |
| [Finding](#finding) | [C933 v181 projection](../../claims/Yin_C_G0933_v181.md#radii) | I checked the pointwise comparison and the radial errors used in (17). |
| [Finding](#finding) | [C933 v181 grid](../../claims/Yin_C_G0933_v181.md#grid) | I checked the rotation, run lengths and applicability of the cited lower volume estimate. |
| [Finding](#finding) | [C933 v181 rows](../../claims/Yin_C_G0933_v181.md#rows) | I checked cancellation of the distance product and the coefficient in the logarithmic comparison. |
| [Finding](#finding) | [C933 v181 coincidences](../../claims/Yin_C_G0933_v181.md#repeats) | I checked the arc parameters in (13) and continuity with fixed assignments. |
| [Finding](#finding) | [C933 v181 transfer](../../claims/Yin_C_G0933_v181.md#joint) | I checked the first line of (14) with base $P_p$ and auxiliary prime $r$. |
| [Finding](#finding) | [C933 v181 scale](../../claims/Yin_C_G0933_v181.md#scale) | I checked the uniform logarithmic expansion and both contributions to (16). |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#linear) | I checked (17) at $t=ps$ with the prediction minimum of $P$. |
| [Finding](#finding) | [C933 v181 decision](../../claims/Yin_C_G0933_v181.md#decision-linear-prediction) | I checked selection of the length and prediction argument with R2306. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the independent coverage of (9), (13), (14), (16) and (17) including coincident projections. |
| [Finding](#finding) | [C231 v1 order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked (3) for full degree between the two displayed monogenic orders. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in the strict record reduction. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I checked selection of the retained index and norm arguments. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope on the power coordinates and norm product. |
| [Finding](#finding) | [C933 v8 trace conventions](../../claims/Yin_C_G0933_v8.md#statement) | I checked the positive degree recurrence and the separate constant convention in v185. |
| [Finding](#finding) | [C917 v171 comparison](../../claims/Yin_C_G0917_v171.md#skew) | I checked the principal minor comparison in (1) as context only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), strict decrease, reciprocity and the degree of every power. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked selection of the strict record reduction within the broader decision. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of the record and norm argument only. |
| [Finding](#finding) | [Joint G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure for the conditional implication only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, multiplicities and integrable circle zeros in preprint v1. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Spring 2007 Theorem 4 on page 3 at modulus one with error exponent greater than one. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the real transpose convention of v3 equation (1) on page 1 and Corollary 8 on page 16. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the extent of the recorded inspection of printed pages 169 through 175. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the coefficient lemma endpoint qualification leaves the threshold applicable. |
