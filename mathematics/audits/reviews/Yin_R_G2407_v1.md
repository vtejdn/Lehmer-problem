---
author: Yin
---

# Independent review of simultaneous returns and primitive pullback measure

## Finding

I find that (1), the weighted agreement bound, both comparisons in (2) and the additional conclusions of [C345 v1014](../../claims/Yin_C_G0345_v1014.md#statement) follow at the stated input scopes.
The pointwise bound on line 166 in [the zero count](../../claims/Yin_C_G0345_v1014.md#zeros) is false as written.
The missing angular powers are a local error.
The displayed integral bound follows directly with the actual arguments of the two rows.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T22:32 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing or repairing the proof.
I checked the entire 19,819-byte working file `mathematics/claims/Yin_C_G0345_v1014.md` with SHA-256 `437E1D39EE0FE64BDF30D19692DBB19A61656917B08A9AAAF47CFAD95070C7A6`.
I received the fixed input, original question and requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then checked the fixed decisions, the two cited review findings and their applicable bindings, and the local source evidence.
This finding makes no Claim adoption or Task decision.

### The records and the interior estimate

The ceiling $\log 2$ bounds each coefficient of degree-$j$ competitors at position $j-i$ by $2\binom ji$ in absolute value.
Thus the positive minimum through each degree is attained and $\mu\to0$ forces $d\to\infty$.
At a strict decrease below $\log 2$, removing a zero root or choosing a positive-measure proper factor contradicts minimality through degree $d-1$.
The extreme coefficients have modulus one, and C933 v35 applies the nonreciprocal gap below its fixed threshold.
The resulting unit has infinite order since $\mu>0$.
For $E=\mathbb Q(\alpha^a)$, every extension of a given embedding of $E$ gives the same modulus of $\alpha$.
Consequently the norm $\gamma=N_{\mathbb Q(\alpha)/E}\alpha$ has total measure $\mu/[E:\mathbb Q(\gamma)]>0$.
A proper $E$ would violate the strict decrease even if the measure were unchanged.
This works for every positive $a$ on the same tail.
It excludes a torsion quotient of distinct conjugates and gives distinct powered roots in inverse pairs without fixed points.
Hence $P_a(0)=1$ and $m(P_a)=a\mu$, so distinct exponents also have disjoint root sets.

Coprimality makes the constant vector nonzero.
If every coefficient vector were proportional to it, the quotient would be constant.
Thus the first varying index $g$ exists even when one constant vanishes.
Exchange the rows for the interior estimate if $U_0=0$.
Reciprocity preserves the full pullback, the determinant changes sign, and $g$ and all row maxima are unchanged.
Averaging $\log|U-\xi V|$ over unit $\xi$ gives the logarithm of the maximum.
The positive part is bounded on each pair of circles and this last logarithm is continuous by coprimality.
Interchanging the means and using radial monotonicity for each polynomial gives nonincreasing $H(t)$.

In the chosen order, subtracting $(V_0/U_0)U$ from $V$ gives first term $(\Delta/U_0)Z^g$.
It follows that $(U\partial V-V\partial U)/g$ starts with $\Delta Z^g$ and has mean log modulus at least $\log|\Delta|-gt\ge-1$ for $0<t\le1/g$.
For each nonzero root $y$ of $P_b$, differentiation gives $\partial Z_y=-y(U\partial V-V\partial U)/U^2$.
The quotient by $Z_y$ in the proof is used almost everywhere.
The zeros of $U$ and $U-yV$ on any such circle form a finite exceptional set since both polynomials are nonzero.
This verifies (6) of C345 v1003 for $k=1$, $J=g$, $L=2$ at every required depth, including all smaller positive depths in the iteration.
The source is monic irreducible of degree $d$ with $Y=b\mu/d$ and its primitive output has measure $dM$.
The content estimate there uses the first determinant and the discriminant without a ceiling on $Y$.
In (11) the coefficient $C_6/d$ is eventually at most $1/2$, and the iterated remainder vanishes for each input since $H(0)$ is finite.
This gives (12) with the error in (A) before any restriction for recovering a short presentation.
The forward bound in (A) follows by bounding each factor by $2\max(1,|y|)\max(|U|,|V|)$ and subtracting the nonnegative log content.

### Orders and the angular variables

For $ri+sj\le rg$ the only possibility with either index at least $g$ is $(i,j)=(g,0)$.
All earlier vectors lie on the constant line, so the first coefficient of $J_-$ is $-\Delta$ at $rg$.
When the constant of $J_+$ vanishes, $U_0=\epsilon V_0$ with $V_0\ne0$.
The second bilinear form then vanishes on that line and gives $-\epsilon\Delta$ at $rg$.
Otherwise $J_+$ has order zero.
Thus $J$ is nonzero and $j_0$ is either $rg$ or $2rg$.

The powers $\alpha^\ell$ are distinct, so only finitely many can have positive weight.
Separability and rational coefficients carry each selected order to all conjugates, and the distinct $P_\ell$ are coprime to one another and to $Z$.
After removing $Z^{j_0}$ the center value is a nonzero integer.
For each copy of $P_\ell$ the sum of $\log^+(1/|\beta|)$ over its roots $\beta$ is $\ell\mu$ by reciprocity.
The centered Jensen sum loses at most $dt=\mu/(2rg)$ per copy, including zeros on the circle, and restoring the monomial costs at most $2rgt=\mu/d$ once.
This gives the lower bound for $m_t(J)$ with unrestricted multiplicities.

For line 166 take $U=1+Z$, $V=1$, $r=1$, $s=2$ and $z=-1$.
Both stated maxima equal one for $t>0$.
The product $V(e^{-t}z)U(e^{-2t}z^2)$ in $J_-$ equals $1+e^{-2t}$.
Writing $A(w)=\max(|U(w)|,|V(w)|)$, direct substitution gives
$$
 |J_\pm(e^{-t}z)|\le 2A(e^{-rt}z^r)A(e^{-st}z^s).
$$
Each positive integral power preserves probability arclength, as is seen by integrating over that many complete periods.
Linearity of the logarithmic integral therefore gives $m_t(J)\le 2\log 2+2H(rt)+2H(st)$ without any independence of the two powers.
Only monotonicity is needed at $st$, which can exceed $1/g$.
At $rt$ one has $grt=\mu/(2d)$, so Voutier's bound makes the error at most $C_8(\log(4d)+\log(d(\log(3d))^3))/d=o(1)$.
Combining the two means with $\mathcal B\ge1$ and $\mu/d\le1$ gives precisely $C=2(1+2\log2+4(C_7+1))$ in (B).
The constant is uniform in $g,r,s$ and in the map.

### Matching and the size of the interpolation

At every finite nonzero agreement the common denominator is a local unit, so the two rational orders add to the order of $J$.
This includes simultaneous vanishing at a common value $1$ or $-1$ and makes no demand on $r\ell$ relative to $b$.
For a selected factor $P_a$, a pole would leave the nonzero term $U(\alpha^a)^d$ in the full pullback.
With $(q,j)=(a,b)$ in C345 v1005 the image is $\alpha^{\pm b}$ because every torsion class is a singleton.
Indeed an automorphism fixing $\alpha$ fixes the image, while the alternating action in the cited argument moves any different label even after fixing both roots over the original label.
The simple target root, the unit denominator and the nonzero scalar content give order exactly $e_a$ for the difference from this constant.
At $\alpha^\ell\ne0$ the two power maps preserve orders by their nonzero derivatives.
Reduction modulo the smaller order gives equal or inverse constants, proving (1).
The smaller indices $r\ell$ are distinct as $\ell$ varies, so the product of the corresponding $P_{r\ell}$ with the indicated multiplicities has measure $r\mu\sum_\ell\ell w_\ell$.

Put $X=a\mu/d$ for any present factor with $a>b$.
The one-copy estimate of C345 v1012 gives $(M-X)/(1+X)\to\infty$ uniformly, since $m(T/P_a)=dM-a\mu$.
Thus $M\ge X>Y$, $M\to\infty$ and $\mathcal B/M$ stays bounded.
Dividing by $dM$ gives the asserted $O(r/d)$ fraction even when a smaller index occurs as the larger member of another pair.
The estimate can be vacuous for large $r$.

For $L\ge8$, the integer interval contains at least $L/4-1\ge L/8$ indices and $2\le\ell<2\ell\le L$ there.
The selected mass is at least $\delta\mu L^2/32\ge\delta\log(2d)/32$.
For fixed $\delta>0$ the additive $1+\mu/d$ can be absorbed to yield the stated lower constant $\delta/(64C)$.

At the $D=d(L-1)$ distinct nodes, every summand $Q/(X-x_{ai})$ has algebraic integer coefficients and the Galois action permutes the terms together with their weights.
This gives integral rows, with $B_L(x_{ai})=Q'(x_{ai})\ne0$ and ratio $\alpha_i$.
Distinct conjugate values force nonconstancy, and cancellation leaves a nonzero denominator at every node.
For the common multiplier $G$ of the reduced pair, any prime dividing its least denominator would leave a nonzero cleared polynomial annihilating both reduced rows modulo that prime.
Joint primitivity and the polynomial domain over the residue field exclude this.
Consequently the original joint logarithmic integral equals $H(0)+m(G)\ge H(0)$, including when $G$ has zeros on the circle.

The estimate with $S$ follows term by term from $|\alpha_i|\le e^\mu$.
For $|x|>1/2$ rotation and $\sin(|\theta|/2)\ge|\theta|/\pi$ give the claimed integrable majorant for the inverse square root of the distance.
For $|x|\le1/2$ the distance is at least $1/2$.
For each fixed list $S$ is bounded below by a positive constant, and $\int\sqrt S\,d\nu\le C_0 D$ gives integrability of $\log^+ S$ even in the presence of unit-circle nodes.
Concavity then costs at most $2\log(C_0D)$ without a node spacing assumption.
The ceiling gives $\mu L^2\le4\log(2d)$ eventually and Voutier gives $L=O((\log(3d))^2)$.
Hence $m(Q)\le\mu L^2$, $\log D=O(\log(2d))$ and (A) gives the matching upper bound for both infima.
Also $L\mu/\log(2d)\le4/L\to0$.

### Pair products and the scope of the conclusion

For each $i$, monicity gives $\alpha_i^dP(X/\alpha_i)=\prod_j(X-\alpha_i\alpha_j)$.
The diagonal supplies $P_2$, the ordered inverse pairs give exactly $d$ copies of $X-1$, and the $d(d-2)/2$ remaining unordered pairs supply $W^2$.
The signed vectors of two different such pairs differ on at most four labels.
The relation exclusion of C901 v262 applies on the strict record tail, so these products are distinct even modulo torsion.
Galois stability and integrality give the stated monic squarefree $W$.
Summing the two separate positive logarithms over all ordered pairs gives $2d\mu$ as an upper bound.

Since the class product in C345 v270 is $\alpha$ itself, the original degree applies and the labels are inverse pairs.
Within a block the alternating group is transitive on unordered pairs for the eventual block sizes, and in different blocks the two actions are independent.
Each of these permutations in the label image lifts to the splitting group, and distinct unordered label images give distinct product values regardless of signs.
This gives $d^2/(\log(3d))^{424}\ll D_x\le d^2$ for the indicated off-diagonal noninverse product.
The placewise inequality gives $h(x)\le 2\mu/d$.
On a subsequence with $n=O(d/\mu)$, one has $n\log(2D_x)/D_x=O((\log(3d))^{428}/d)=o(1)$.
Hence $k=\lfloor D_x/(4n)\rfloor\ge D_x/(8n)$ eventually, $2kn<D_x$ and both nonzero rows of degree at most $n$ are nonvanishing at $x$.
In C904 v279 (4) the field is $\mathbb Q$, joint primitivity removes the finite coefficient contribution and the coefficient of $H(0)$ is at least $1/2$.
The integral $H(0)$ is nonnegative since it dominates the measure of either nonzero integer row.
The error is at most $4n\log(2D_x)/D_x+8nh(x)=O(1)$.
Since $M/(1+X)\to\infty$ and $Y<X$, the forward bound in (A) forces $H(0)\to\infty$, contradicting bounded image height.
This excludes every bounded subsequence of $n\mu/d$.

A failure of the unrestricted gap would supply shrinking strict records by the strict decreases of the degree minima.
For any fixed positive proportion the lower bound excludes the proposed smaller cost on a subsequence.
The interpolation attains order $\log(2d)$ and supplies no construction of smaller order.
The fixed partial degrees in C901 v628 enter only as a comparison.

### Sources and limits

I found the source attribution adequate for the uses checked.
I used Den09 v1 §1 for total measure, Smy08 v2 (1)–(5) for absolute height, Hay59 Part I §1.2 (1.2) for the centered formula with boundary zeros, and Vou96 Corollary 2 for $d h(\alpha)=\mu>2/(\log(3d))^3$ at degree $d\ge2$.
The disputed height sentence in Den09 and the resultant assertion in Smy08 play no role.
I accepted Voutier's inequality at the recorded statement depth and used the cited local source inspections without reopening the original publications.
The interpolation identities and product multiplicities follow from the direct calculations above.

The mathematical bodies of C345 v1012 and C901 v628 through the last text line with one final LF match the SHA-256 values in R2390 and R2402 respectively.
I used the proved fixed inputs at their checked interfaces without repeating every transitive proof.
The fraction estimate and the final height contradiction use the relative charge with the arithmetic Jacobian, asymmetric height and Witt limitations recorded in R2390.
In particular the Jacobian input has statement and applicability evidence, the asymmetric estimate uses the independent covering bound, and the Witt inputs retain the export and external verification qualifications.
I performed no formal verification.
The weighted estimate (B) and both comparisons in (2) are independent of that relative charge.
The proof of (1) combines (B) with the image identification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1014 Comparison of powers](../../claims/Yin_C_G0345_v1014.md#origin) | I checked how a single deleted factor leaves the other powers in the remaining measure. |
| [Finding](#finding) | [C345 v1014 Simultaneous returns](../../claims/Yin_C_G0345_v1014.md#statement) | I checked the quantifiers, normalizations, admissible agreements, weights and both infima. |
| [Finding](#finding) | [C345 v1014 Power polynomials and interior means](../../claims/Yin_C_G0345_v1014.md#inputs) | I checked the degrees, first varying index, derivative hypotheses and both inequalities in (A). |
| [Finding](#finding) | [C345 v1014 Counting agreements](../../claims/Yin_C_G0345_v1014.md#zeros) | I checked the initial orders, Jensen losses, the pointwise error on line 166 and the integrated bound (B). |
| [Finding](#finding) | [C345 v1014 Matching multiplicities](../../claims/Yin_C_G0345_v1014.md#matching) | I checked poles, signs, local orders, overlapping pairs and the fraction of total measure. |
| [Finding](#finding) | [C345 v1014 Positive proportion](../../claims/Yin_C_G0345_v1014.md#lower) | I checked the integer endpoints, density and eventual lower constant. |
| [Finding](#finding) | [C345 v1014 Integral interpolation](../../claims/Yin_C_G0345_v1014.md#upper) | I checked the nodes, exact values, integrality, cancellation, singular integrals and cost of the constructed map. |
| [Finding](#finding) | [C345 v1014 Products of conjugates](../../claims/Yin_C_G0345_v1014.md#pairs) | I checked the factorization, multiplicities, orbit sizes, height error and degree divergence. |
| [Finding](#finding) | [C345 v1014 Remaining construction](../../claims/Yin_C_G0345_v1014.md#scope) | I checked the sufficient condition, the missing construction and the limits inherited by the additional conclusions. |
| [Finding](#finding) | [G0002 common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted total measure with the conditional record reduction only. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and the norm descent for every positive power. |
| [Finding](#finding) | [C345 v919 Primitive pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the coprime jointly primitive pair, full polynomial, positive content and finite fibers. |
| [Finding](#finding) | [C345 v919 Content estimate](../../claims/Yin_C_G0345_v919.md#content) | I checked the determinant and discriminant bound used in the interior estimate without a measure ceiling. |
| [Finding](#finding) | [C345 v993 Circle comparison](../../claims/Yin_C_G0345_v993.md#common) | I checked continuity, integrability and the direction of radial monotonicity. |
| [Finding](#finding) | [C345 v1003 Forward estimate](../../claims/Yin_C_G0345_v1003.md#statement) | I checked (1) with the powered source and its actual primitive output. |
| [Finding](#finding) | [C345 v1003 Source distances](../../claims/Yin_C_G0345_v1003.md#distances) | I checked the discriminant average and the two exceptional index bounds used before (12). |
| [Finding](#finding) | [C345 v1003 Derivative maximum](../../claims/Yin_C_G0345_v1003.md#local) | I checked both conditions in (6) and the almost everywhere interpretation at zeros. |
| [Finding](#finding) | [C345 v1003 First derivative](../../claims/Yin_C_G0345_v1003.md#first) | I checked the first term after exchange, content control and iteration at successively smaller depths. |
| [Finding](#finding) | [C345 v1003 Interior estimate](../../claims/Yin_C_G0345_v1003.md#rows) | I checked (11) and (12) with order one at every required depth before the presentation threshold. |
| [Finding](#finding) | [C345 v1005 Conjugate image](../../claims/Yin_C_G0345_v1005.md#statement) | I checked the exponent order and the power preservation case of (1). |
| [Finding](#finding) | [C345 v1005 Image identification](../../claims/Yin_C_G0345_v1005.md#labels) | I checked that the label argument leaves exactly the original power or its inverse at every return. |
| [Finding](#finding) | [C345 v1012 Relative charge](../../claims/Yin_C_G0345_v1012.md#statement) | I checked the strict record hypothesis and the denominator in (3) for arbitrary returns. |
| [Finding](#finding) | [C345 v1012 Single deletion](../../claims/Yin_C_G0345_v1012.md#cost) | I checked additivity after deleting one copy and uniform divergence for varying powers. |
| [Finding](#finding) | [C345 v1012 Source limits](../../claims/Yin_C_G0345_v1012.md#scope) | I checked which conclusions inherit the external verification qualifications. |
| [Finding](#finding) | [R2390](Yin_R_G2390_v1.md#finding) | I checked the reviewed mathematical revision, single deletion and evidence limits for the relative charge. |
| [Finding](#finding) | [C901 v262 Squarefree product](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the exclusion of short signed relations and the distinct unordered noninverse pairs. |
| [Finding](#finding) | [C345 v270 Alternating actions](../../claims/Yin_C_G0345_v270.md#statement) | I checked the singleton classes, block size, independent actions and original degree at ceiling one. |
| [Finding](#finding) | [C345 v270 Block action](../../claims/Yin_C_G0345_v270.md#partition) | I checked the use of the product action on separate label blocks. |
| [Finding](#finding) | [C904 v279 Height inequality](../../claims/Yin_C_G0904_v279.md#statement) | I checked (4) for the coprime pair over the rationals with jointly primitive integral coefficients. |
| [Finding](#finding) | [C904 v279 One variable](../../claims/Yin_C_G0904_v279.md#one) | I checked the independent powers, the coefficient of the joint height and the size of the error. |
| [Finding](#finding) | [C901 v628 Two directions](../../claims/Yin_C_G0901_v628.md#statement) | I compared the fixed partial degrees before monomial substitution with the growing maps here. |
| [Finding](#finding) | [R2402](Yin_R_G2402_v1.md#finding) | I checked the fixed revision and the precise comparison scope of the earlier review. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms, the scalar, multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [Den09 degree correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the height argument uses division by degree. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the degree, nontorsion hypothesis, strict inequality and total measure in Corollary 2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula after removing the initial monomial and the boundary convention. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, field independence and place weights in the product inequality. |
