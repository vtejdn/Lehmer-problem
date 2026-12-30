---
author: Yin
---

# Signed Hankel moments and overlapping groups of simple poles

## Finding

At 2026-12-30T16:21 UTC I found **no mathematical gap** in the [statement of C904 v331](../../claims/Yin_C_G0904_v331.md#statement), the proof of (1)–(7), the examples or the conditional Taylor coefficient test.
The bound in (7) concerns the mean logarithm of the scale in (4).
Cancellation among summands or addition of a Laurent polynomial can still affect the circle integral.
The existence of a suitable numerator remains open in this argument.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v331.md` with SHA-256 `8C1953370A9150BC17CA0F209AB930E87DFFDA4D5E85D756AA0ADEC134D8E6C1`.
I received the task setting, delegation limits and the main agent's startup and batch information.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld before checking the fixed input decisions, source evidence and prior review passages.
I used no development dialogue or author defense.
This review concerns an intermediate claim and makes no Task determination.

### Integral representatives and the Hankel determinant

Clearing negative powers preserves vanishing at every nonzero node.
Distinctness then gives the kernel $(D)$, and the interpolation sum has degree below $n$ and takes the values $r_iD'(x_i)$.
The coefficient of $X^{-j-1}$ in the expansion of $R/D$ at infinity is $u_j$ for $j\ge0$, allowing initial zeros.
Multiplication by $D$ gives $[X^{n-1-a}]R=\sum_{b=0}^a d_bu_{a-b}$ with coefficient one on $u_a$.
For unit nodes this triangular map and its inverse are integral at every finite prime, so the two coefficient maxima agree.
The representative $-(D-d_n)/(Xd_n)$ of $X^{-1}$ is integral because $d_n$ is a unit.
Substitution and monic division contract the coefficient maximum, so every lift has norm at least that of $R$ and $J=0$ attains all minima together.
Consequently an integral numerator exists exactly when the first $n$ moments are integral.
The recurrence has unit coefficients at both ends and propagates integrality in both directions.
No integrality of individual residues or group coefficients is needed.

Reduction of two normalized Laurent polynomials over the residue field gives a nonzero product, proving multiplicativity.
Since $\|D\|_v=1$, the minimal additional finite term is the sum of the positive logarithms in (1) divided by $[K:\mathbb Q]$.
For an integral lift this term vanishes, and factoring out the denominator almost everywhere gives the stated pair height.

For $h\ge l$ evaluation gives $V_h=V_lR_h$ on distinct roots, hence the factor in (9) is the squared absolute Vandermonde determinant.
The shift columns have blocks $-CU,U$ with $\det U=1$, so their Gram determinant is $\det(I+C^*C)=\det(I+CC^*)$ even for repeated roots and for the empty shift list.
For the simple poles, $V=UZ$ with $ZZ^*=I_n$ gives $B_h=Z^{\mathsf T}U^{\mathsf T}\operatorname{diag}(r_i)UZ$.
The left factor $Z^{\mathsf T}$ is isometric since $\bar Z Z^{\mathsf T}=I_n$, and the right factor $Z$ is unitary on the orthogonal complement of its kernel onto $\mathbb C^n$.
The middle matrix is invertible, so there are exactly $n$ positive singular values with product $|\det U|^2\prod_i|r_i|$.
Every unordered root distance occurs twice in $\prod_i|D'(x_i)|$, which gives (2) including $h=n$.

### Subsets and embeddings

Both evaluation products in the arithmetic comparison are nonzero algebraic integers by simplicity, integrality of the complementary factor and invertibility of each node among algebraic integers.
Their absolute norms give $X_S,\mathcal R\ge0$, with $X_S=0$ for the full set.
Uniform embeddings restrict with equal multiplicity to the splitting field.
Transitivity gives inclusion probability $n/d$ at each root and mean measure $n\mu/d$.
This calculation uses only individual inclusion probabilities and allows a nonnormal coefficient extension.

For $h\ge d$ the full rows are independent, and restricting the same ordering only decreases each preceding span.
Expressing both Gram determinants as products of squared projection distances gives the difference $Y_h\ge0$ between their normalized logarithms after averaging.
Equality holds for the full selection.
Selecting the first root in the ordered discriminant sum counts each selected-to-omitted difference once.
Thus the internal mean per root loses exactly $X_S$, and subtracting the discriminant in (9) adds $X_S$ to the determinant comparison.
The measure correction is $-2(h-n)\mu/d+2(h-d)\mu/d=-2(1-n/d)\mu$, proving (3) with excess $Y_h$.
Taking logarithms in (2) before the measure correction adds $\mathcal R$ to the determinant mean, giving (10).
For the stated partition into blocks or oriented halves, the relative basis determinant gives a factor $|\operatorname{disc}K_0|^n$ and the smaller order contributes the squared index.
Removing the internal discriminants and dividing by $d$ gives the asserted positive index term and the log root discriminant.
This last interpretation requires that partition.

### Circle integral and overlapping divided differences

For a group of size $j\ge2$, the inequality $1+a^j\le(1+a^2)^{j/2}$ and convexity at the $j$ logarithms give the half sum of single-node bounds.
For $|x|\le1$ and $v>0$ the larger root $c$ exceeds one and the circle mean is $\log c\le(c-1)/\sqrt c\le v$.
Reflection replaces $v$ by $v/|x|$ outside the disk.
The zero coefficient contributes zero and the total for these groups is at most $W/2$.
For singletons the two regions and four signed real or imaginary parts use at most eight normalized sums of total weight at most $\sqrt2$ after division by $A$.
Each sum has real part at least $1/2$ and value one at zero.
Applying the root formula separately to its numerator and denominator gives mean log modulus zero, including integrable boundary singularities.
The negative part costs at most $\log 2$ per sum, hence so does the positive part.
The product bound therefore costs $\log^+ A+(8+1/2)\log 2+1/2$ as in (5), also when either class is empty.

At a fixed pole each incident group leaves one factor $v_C$ and at most one ratio $v_C/\delta_{ij}$ for each other member.
Replacing those ratios by the common product of maxima in (11) before summing leaves exactly $w_i$ as the sum of the remaining factors.
Nonzero residues imply $w_i>0$.
Multiplication charges each strict edge twice regardless of overlap, and equality at the threshold costs one.

Ordering by modulus lets each row use all its earlier neighbors in one divided difference of the original evaluations.
The diagonal entry at $i$ is the product of the reciprocals of $x_i-z_p$ over its earlier neighbors.
The absolute determinant of the triangular transformation contains each inverse edge distance once, so the row Gram determinant is divided by the product of the squared edge distances.
The recursion for order $a_i$ introduces $y^{a_i}$ and $a_i+1$ geometric factors.
At exponent $l\ge a_i$ there are $\binom l{a_i}$ terms of degree $l-a_i$ in nodes of modulus at most $|x_i|$, and earlier coefficients vanish.
This gives the row bound $\sqrt h\,h^{a_i}\max(1,|x_i|)^{h-1}/a_i!$ even at tied moduli or isolated vertices.
The Gram bound (12) restores exactly the squared distances needed to cancel (11).

### The scale and its minimum

Bounding each remaining $\min(w_i,w_j)$ by the weight of the later vertex $i$ bounds the edge and factorial factors by the square of $\prod_i\frac{(hw_i)^{a_i}}{a_i!}$.
This product before squaring is one multinomial term in $(hW)^{m_G}/m_G!$.
Together with $\prod_iw_i\le(W/n)^n$ this proves (13), with the empty edge factor one.
Writing $t_\sigma=2m_G/n$ changes $ehW/m_G$ to $(2e/t_\sigma)(h/n)W$ for positive edge count.
The difference $2(h-n)-2(h-1)=-2(n-1)$ gives precisely the loss in (14).
Since $0<W\le1$, dropping $(1+t_\sigma)\log W$ preserves the lower bound on $\log A$.
Averaging gives loss $2(n-1)\mu/d$, and convexity of $t\log(t/(2e))$ with its continuous value at zero gives the stated mean term.
Using the same choices at $h$ and $n$ permits the maximum in (6) since $\gamma_n=0$.
The decompositions may vary freely across embeddings.

At bounded degree the coefficient bound gives finitely many records of measure below $\log 2$, so a shrinking sequence has $d\to\infty$.
Strict minimality excludes zero roots and proper positive-measure factors, and the unit and reciprocity conclusions of C933 v35 apply on the tail.
The roots occur in inverse pairs with no fixed points, giving even degree and constant term one.
If a power dropped degree, equal moduli above each embedding of its field would give a lower-degree norm of positive measure at most $\mu$, contradicting strictness.
Thus the arithmetic determinant estimate applies to $P$.
At $h=d(1+k/2)$ the joint lower coefficient $3/2$ in C933 v178 and the comparison factor $3+o(1)$ in C933 v181 give the second bound of (6) there, with $k\mu=o(1)$.
Equation (3) transfers the lower bound to the mean for possibly nonreal subsets because $X_S\ge0$ and the loss is at most $2\mu$.
Hence $C\ge(1/2-o(1))\tau$ and $a=\log(h/n)\le(1+B+o(1))\log k$.

The two derivatives of $g$ are $\log(t/2)-a$ and $\log(t/2)$ on the respective active and inactive intervals.
They give the stated minimum, including a nonpositive switching point.
For fixed $0<c<1/(2(1+B))$, eventually $(1+ck)a<C$ and $2<ck<2e^a$.
The function decreases up to $ck$, and beyond it the first term alone is at least $ck\log(ck/(2e))$.
Dividing by $\tau$, taking the lower limit and then increasing $c$ proves (7) uniformly in the choices at the embeddings, since the total measure loss is at most $2\mu$.

### Examples, Taylor coefficients and evidence limits

For one pole with $F=1$ the geometric sum is at most $h\max(1,|x|)^{2(h-1)}$, so (6) permits $A=1$ and the joint height is at most $\log 2+\mu/d$.
The opposite residues of a pair give the factor $2\sqrt{|b|/A}$.
For one group of size $j$ the least scale follows from $j(|b_C|/A)^{1/j}=1$, and the residue formula gives the stated diameter bound.
For $F=1$ triangularity gives $n-1$ initial zeros followed by one, including the empty zero list at $n=1$.
Adding $DJ$ leaves (2) fixed, and (5) gives only an upper estimate for the proper part.

The formal reciprocal is integral on the record tail.
Each mask gives degree at most $N+d-1$ and value one at every root, so no pole cancels and the residues stay fixed.
The coefficients are integral and $P$ is monic, giving zero finite cost.
An initial segment of length $b$ cancels through degree $b-1$ at zero, and division by $X^b$ leaves degree below $d$ and class $X^{-b}$, also for $b=0,N$.
On the indicated test set $\log^+|F_E/P|$ exceeds half of $\log(1/|P|)$ almost everywhere.
The proposed upper estimate would give $H=\mu+o(\log\log d)$, all $d/2$ pairs and zero additional nonzero nontorsion poles.
On either selection in C904 v325 both right sides of (3) there would be $(\log d)^{o(1)}$, while both left sides are asymptotic to $\log d$.
This checks the conditional test without asserting that such a selection of coefficients exists.

I found the local source evidence sufficient for the uses below.
I used the fixed results and their recorded reviews only at the indicated interfaces.
The interpolation, determinant, boundary integral and divided difference calculations were checked directly.
I did not re-audit the original external proofs or the entire chain behind each fixed input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v331.md#origin) | I checked the comparisons motivating the overlapping groups. |
| [Finding](#finding) | [C904 v331 statement](../../claims/Yin_C_G0904_v331.md#statement) | I checked the domains, quantifiers, normalizations and all conclusions (1)–(7). |
| [Finding](#finding) | [Integral representatives](../../claims/Yin_C_G0904_v331.md#moments) | I checked the Laurent kernel, (8), simultaneous finite minima, recurrence and joint height. |
| [Finding](#finding) | [Hankel product](../../claims/Yin_C_G0904_v331.md#hankel) | I checked (9), the shift convention, complex transpose, rank and product of singular values. |
| [Finding](#finding) | [Subset comparison](../../claims/Yin_C_G0904_v331.md#subset) | I checked norm signs, equal extension counts, the projection excess, ordered differences, (10) and the block specialization. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0904_v331.md#circle) | I checked the two group estimates, boundary singularities, reflection and the constant in (5). |
| [Finding](#finding) | [Overlapping groups](../../claims/Yin_C_G0904_v331.md#edges) | I checked the residue sum, edge multiplicities, rectangular transformation, factorials and squared distances in (11)–(12). |
| [Finding](#finding) | [Finite scale](../../claims/Yin_C_G0904_v331.md#scale) | I checked (13)–(14), empty graphs, the signed logarithmic costs and averaging at both lengths. |
| [Finding](#finding) | [Minimum over edge counts](../../claims/Yin_C_G0904_v331.md#minimum) | I checked the record hypotheses, shorter length, change of slope and limiting coefficient for every fixed B. |
| [Finding](#finding) | [Examples and limits](../../claims/Yin_C_G0904_v331.md#limits) | I checked the one-pole height, pair residues, one-group minimum and zero moments. |
| [Finding](#finding) | [Taylor coefficient test](../../claims/Yin_C_G0904_v331.md#masks) | I checked integrality, both endpoints, the necessary integral estimate and the conditional contradiction. |
| [Finding](#finding) | [C904 v313 conventions](../../claims/Yin_C_G0904_v313.md#statement) | I matched both sets of places and the field degree divisor in (1). |
| [Finding](#finding) | [C904 v313 heights](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, multiplicativity and (7) for a monic integral denominator. |
| [Finding](#finding) | [C904 v328 reduction](../../claims/Yin_C_G0904_v328.md#remainder) | I checked monic Laurent reduction for arbitrary distinct unit nodes. |
| [Finding](#finding) | [C933 v178 determinants](../../claims/Yin_C_G0933_v178.md#statement) | I checked the definition of the normalized determinant and the joint inequality in (A). |
| [Finding](#finding) | [C933 v178 shifts](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the monic block identity for complex coefficients and repeated roots. |
| [Finding](#finding) | [C933 v178 prime weights](../../claims/Yin_C_G0933_v178.md#primes) | I checked the normalization by twice the number of primes and the coefficient in (A). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum through degree d, reciprocity on the tail and degree preservation for every positive power. |
| [Finding](#finding) | [C933 v181 shorter length](../../claims/Yin_C_G0933_v181.md#statement) | I matched all arithmetic hypotheses and the second estimate of (6) at the specified length. |
| [Finding](#finding) | [C933 v181 joint estimate](../../claims/Yin_C_G0933_v181.md#joint) | I checked the normalized lengths and weights of (15) for the full polynomial. |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#scale) | I checked the factor three and the separate specialization at the shorter length. |
| [Finding](#finding) | [C933 v234 block hypotheses](../../claims/Yin_C_G0933_v234.md#statement) | I checked the two eligible kinds of subsets and the normalization of the cross resultants. |
| [Finding](#finding) | [C933 v234 block index](../../claims/Yin_C_G0933_v234.md#index) | I checked (6) for the stated partition, including the sign and factor of the order index. |
| [Finding](#finding) | [C917 v226 integral estimate](../../claims/Yin_C_G0917_v226.md#proof) | I checked substitution of the squared group weight in (5) and the eight sums with positive real part. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | I checked the square Vandermonde identity on distinct complex nodes. |
| [Finding](#finding) | [C917 v80 monomials](../../claims/Yin_C_G0917_v80.md#divided-differences) | I checked the recurrence, generating series and positive-order attribution to Dub20. |
| [Finding](#finding) | [C917 v234 graph](../../claims/Yin_C_G0917_v234.md#graph) | I checked use of original rows, modulus order and the change to a rectangular evaluation matrix. |
| [Finding](#finding) | [C904 v325 pole counts](../../claims/Yin_C_G0904_v325.md#statement) | I checked the given pair height, both branches of (3) and which additional poles count. |
| [Finding](#finding) | [C904 v325 selections](../../claims/Yin_C_G0904_v325.md#selected) | I checked the applicability of the alternative on either separate selection. |
| [Finding](#finding) | [C904 v330 comparison](../../claims/Yin_C_G0904_v330.md#residues) | I checked the separate product of absolute residues as motivation. |
| [Finding](#finding) | [C917 v226 pairing](../../claims/Yin_C_G0917_v226.md#cost) | I checked how an antisymmetric transfer gives opposite residues at two poles. |
| [Finding](#finding) | [C986 v7 square case](../../claims/Yin_C_G0986_v7.md#setting) | I matched the square Hankel determinant for the stated recurrence comparison. |
| [Finding](#finding) | [C933 v213 degree scale](../../claims/Yin_C_G0933_v213.md#limits) | I checked the first-power specialization that motivates the Taylor cutoff. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure, leading coefficient and integrable circle zeros in Section 1. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic evaluation convention of Section 2 for ordinary polynomials. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I matched DLMF 3.3.1–3.3.2 at distinct complex nodes with degree below their count. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic discriminant in Section 9 and the separate empty product in degree one. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and the orbit of a root in Remark 3.14. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) separately on the polynomial factors with boundary zeros. |
| [Finding](#finding) | [EP17 graph operation](../literature/EP17/readme.md#edition) | I checked the ordering in the proof of Theorem 3, equation (3), for a simple graph. |
| [Finding](#finding) | [Nay18 Gram bound](../literature/Nay18/readme.md#edition) | I checked the singleton blocks in Theorem 1.1 on the positive definite transformed Gram matrix. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the inclusion of the strict record reduction. |
| [Finding](#finding) | [C933 v178 decision](../../claims/Yin_C_G0933_v178.md#decision-finite-prime-determinants) | I confirmed the joint bound at the two lengths. |
| [Finding](#finding) | [C933 v181 decision](../../claims/Yin_C_G0933_v181.md#decision-linear-prediction) | I confirmed the selection of the shorter length argument. |
| [Finding](#finding) | [C933 v234 decision](../../claims/Yin_C_G0933_v234.md#decision-relative-deficit) | I confirmed the selection of the order and field computation. |
| [Finding](#finding) | [C904 v313 decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I confirmed the selection of the local height calculation. |
| [Finding](#finding) | [C904 v325 decision](../../claims/Yin_C_G0904_v325.md#decision-extra-poles) | I confirmed the selection of both record comparisons. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of strict records and the relative norm argument in C933 v35. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I confirmed coverage of the repeated modulus and the joint inequality in C933 v178. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I confirmed coverage of the separate shorter length and the coefficient one half in C933 v181. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I confirmed coverage of the finite and archimedean normalizations in C904 v313. |
| [Finding](#finding) | [R2901](Yin_R_G2901_v1.md#finding) | I confirmed coverage of the discriminant identity for a whole block or an oriented half. |
| [Finding](#finding) | [R2894](Yin_R_G2894_v1.md#finding) | I confirmed coverage of both earlier degree selections and the pole count alternative. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | I checked the recorded attributions for the Vandermonde identity and Dub20, Section 3.4, Theorem 12. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the delegated setting only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and the leading coefficient convention for context. |
| [Finding](#finding) | [S48 selected poles](../../strategies/Yin_S_G0048.md#selected-poles) | I identified the growing subset question that motivates the comparison. |
