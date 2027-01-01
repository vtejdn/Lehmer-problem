---
author: Yin
---

# Independent review of integral Lorentz isometries and stabilization in C1020 v3

## Finding

At 2027-01-01T01:55 UTC I found no mathematical gap in the full statement and argument of [C1020 v3](../../claims/Yin_C_G1020_v3.md#statement) at working-file SHA-256 `17589C90AD19787385802724869F8A2BD2F865ABF93C612CFDC0912AB088F019`.
The bound on the length of the shortened cycle is uniform for fixed $K,\Lambda$ throughout $1<\lambda\le\Lambda$.
The shortening requires the stated integral orthogonal direct sum.
The comparison for the prescribed polynomial $G_j$ applies to every presentation in (1).

I conducted this review as a separate agent for Sheng Yin in a fresh context and took no part in developing the proof.
I first read the candidate, the mathematical portions of its dependencies and the cited source statements and formulas with Claim assessment histories withheld.
After forming my initial findings I checked the selected C1020 v1 decision, the corresponding parts of R3115 and the source inspection records against those uses.
I used no development dialogue or author defense.
This review concerns an intermediate Claim and gives no Task verdict.

### The pencil and its spectrum

For $h=1$ the determinant of $I+T$ is $-2^n$.
In each minor of order $n$, subtracting the first row from all the others supplies a factor $2^{n-1}$, enough for integrality of $2(I+T)^{-1}$ even at $n=1$.
The two matrices $T\pm I$ have equal Gram matrices for $D$, and taking the determinant of $I-M=2(I+T)^{-1}$ gives $-2$.
Conversely, clearing $I-M$ on the right and its transpose on the left in the skew-adjointness equation leaves $2(D-M^\top DM)$.
The identity $I+T=-\operatorname{adj}(I-M)$ now gives integral entries and skew symmetry of $DT$ forces diagonal entries one in $I+T$.
Modulo two the adjugate has rank at most one, so its diagonal forces every entry to be one.
The inverse substitutions recover $h=1$, and the scalar multiplying $\det(zI-M)$ is $2^{-n}\det(D)2^{n+1}/(-2)=1$.

I rechecked the relevant part of C1020 v1 with $h=1$, $t=1/r$ and its $U=-R$.
Doubling modulo $B_0\mathbb Z^n$ has image of size $\det B_0/2^{n-1}$ because $B_0$ has rank one modulo two.
Eliminating $B_0$ in $D+A$ gives $f(1)=1+2/q$.
For the complex pencil variable, a singular spatial block requires a negative real squared parameter and hence a point on the circle.
Away from singularities the imaginary part of $G(s)$ equals $\operatorname{Im}(s)\sum_\theta c_\theta/|1+\theta s|^2$ with strictly positive multiplier.
On the nonnegative axis $G$ increases from zero with positive derivative and passes one before $s=1$.
Both inverse images of $t^2$ give simple roots since the changes of variable have nonzero derivative there.
Negative $s$ gives only circle points and the omitted $z=-1$ lies on the circle.

The mixed products give $(1+t)w^\top\eta=1+t\|w\|^2$, hence $\|\eta-w\|^2=2/(\lambda q)$.
The Schur complement of $B_0$ in $I+T$ is $-2/q$, and $B_0^\top B_0^{-1}=-R$ gives the sign in (7).
In particular $p=q+1$ and $qw$ is integral.
Since $r-1\ge 2/(\Lambda-1)$, multiplying (8) by $\sqrt q$ gives $\sqrt q\ll_\Lambda\|v\|$ using $q,\|v\|\ge1$.
The border matrix alone has Euclidean operator norm $\|v\|$, and $\|w\|\le\sqrt3$ gives the stated bound on $\|v\|$.
The eigenvalue map $(1+z)/(1-z)$ gives $-r,r$ and $i\cot(\theta/2)$, with $1$ excluded.
The reciprocal eigenlines are distinct null lines with nonzero pairing, and their plane has invariant positive orthogonal complement.
A future null eigenvector with positive eigenvalue fixes the time orientation of the isometry.
Writing $y=y_H+y_P$ in the plane and its complement, the difference between the two sides of (9) is $\langle Ty_P,Ty_P\rangle+r^2\langle y_P,y_P\rangle\ge0$.

For $0<x<1$ the parameter changes sign from the convention in v1, which transposition removes in both the determinant and the quadratic value.
Subtracting $f(u)$ from $f(1/r)$ gives the factor $1-r^2u^2$ times a weighted average of $(1+u^2\theta)^{-1}$ with weights $c_\theta/(r^2+\theta)$ summing to one.
Each even principal determinant of $C$ is an odd positive integer by the square-zero property of the all-ones matrix modulo two in even size and the conjugate eigenvalue pairs.
The even binomial sum including the empty minor gives exactly the prefactor $(1+x^n)/(1+u)$ in the lower bound.
This also covers $x=\lambda^{-1}$ and a spectrum with no circle points.

### Realization and exact shortening

I accept Gross and McMullen's Theorem 1.2 at the cited GM02 author-copy statement on printed page 1.
The prescribed irreducible monic reciprocal $S$ has both absolute endpoint values one and $2s=2$ roots off the circle.
The signature $(8k+1,1)$ has the required sum, lower bounds, parities and difference divisible by eight.
The displayed odd vector has square $-8k+8k+1=1$, and projection onto it splits off an integral unit line.
Its characteristic congruence makes the complement even and the unit determinant of the split line leaves the complement unimodular.
The theorem supplies the exact polynomial on that complement.
Using the split line and $\ell-1$ further lines for the signed cycle gives $S(z)(z^\ell+1)$ and value $-2$ at one.

For general $L_0$, surjectivity of $I-M_0$ and the even norm of each image force $L_0$ to be even.
If every added vector had zero time coordinate, the integral splitting would put $e_0$ in this even lattice.
Thus at least one added line survives.
A signed permutation under the determinant hypothesis can have no positive cycle and exactly one negative cycle.
Since $Q_\ell^\ell=-I$, the restriction of $T$ equals $\sum_{i=1}^{\ell-1}Q_\ell^i$ on the added summand.
In orbit order with the sign change at the wrap, every principal subsequence keeps ones below and minus ones above the diagonal.
Restoring signs multiplies transition signs along each skipped arc, preserving product $-1$ even for one surviving vector.
The zero-time vectors occupy distinct signed spatial axes, so orthogonal compression leaves $T$ on $L_0$ unchanged and takes a principal submatrix of $C$.
The inverse Cayley transform then gives the same $M_0$ and the shorter cycle, with no invariance assumption on the deleted lines.

### Projection and repeated coordinates

After deletion, independent sign changes conjugate the cycle and give $X^\top X=I+bb^\top$ with all $b_j$ positive integers.
The projections of $e_0$ are $-b$ in the added coordinates and a timelike $y$ of square $-1-\sigma$ in the old summand.
Time orientation gives $\langle y,My\rangle\le\langle y,y\rangle$, and (9) bounds the other old contribution from below.
The total squares of $(M-I)e_0$ and $Te_0$ are $2(p-1)=2q$ and $\|v\|^2$, respectively.
Consequently $\|(I-Q_\ell)b\|^2\le2q$ and $\|T_Q b\|^2\le\|v\|^2$.
Orthogonality gives the same displacement norm for the inverse cycle.
Pairing $(I-Q_\ell)^\top b$ with $(I+T_Q)b$ gives $2\sigma$ and skew symmetry removes the mixed term in the second squared norm.
Consequently (11) and (8) give $\sigma\ll_{K,\Lambda}n^2$.

Along a putative sequence with $n/d\to\infty$, the upper tail of the time coordinates has size $O_{K,\Lambda}(n^{1/2})$ and small multiplicities below the cutoff account for at most $n^{7/8}$ members.
Within a large group the differences from a fixed member have norm squared two and mutual product one.
Coincident supports give even products, and a triangle of supports excludes a fourth pair.
The resulting common signed coordinate gives (12) including the fixed member.
If two groups shared an index, choosing different second indices would give two differences with product $\pm1$ across orthogonal groups.
This proves disjointness of the sets $I_\beta$ without requiring disjoint supports for the vectors $s_\beta$.
Squaring (12) gives (13), and $X^\top\xi=b$ yields the residual Gram matrix $I-bb^\top/(1+\sigma)$.
Applying the contraction to a group average and subtracting the mean signed axis gives (14).

### The case of nonzero square

If a positive fraction of members have $c_\beta\ne0$ in large groups, (13) and (14) force $|\xi_i|\ge1/(2\beta)$ on their disjoint index sets.
The unit norm bound on $\xi$ discards at most $4a^2n$ such members below $a\sqrt n$, and the bound on $\sigma$ discards $O_{K,\Lambda}(n/A^2)$ above $A\sqrt n$.
Fixed cutoffs thus retain a positive fraction and force $\sigma\gg n^2$.
Comparison by (14) at bounded ratios puts nonzero entries of $s_*$ on this entire union.
Since $\|s_*\|^2=O(n)$, a bounded nonzero integer $L$ repeats on at least $\gamma n$ indices for some fixed $\gamma>0$.

For each fixed $D_1$, (14) bounds $\|s_\beta-(\beta/\beta_*)s_*\|$ by $O_{D_1,a}(n^{-1/16})$ for every large group with $\beta\le D_1\sqrt n$.
The repeated entries bound the distance of $L\beta/\beta_*$ to an integer by $O(n^{-9/16})$ at these fixed cutoffs.
For a closest integer $h_\beta$, multiplication by $\beta_*=O(\sqrt n)$ gives $|L\beta-h_\beta\beta_*|=O(n^{-1/16})$, so the integer difference vanishes.
The corresponding integral vector difference $Ls_\beta-h_\beta s_*$ has norm tending uniformly to zero and therefore vanishes.
The line through $u_*$ is chosen before varying $D_1$.
Taking the upper limit of the omitted fraction and then letting $D_1$ grow gives $|I^c|=o(n)$.

All vectors of the old real summand restrict on $I$ to multiples of the same column with entries $-\epsilon_j\beta/\beta_*$.
The normalized vector $z=Ty_0/b_0$ is spatial since it is orthogonal to $y_0$ and to the added summand.
The $y_0$ coefficient of $Tz$ is $b_0$ and its time coordinate is $b_0\sqrt{1+\sigma}$.
Subtracting the squared time contribution from $\|Cz\|^2$ gives a Lorentz square at least $-b_0^2$, proving (15).
Both $z_I$ and $(Cz)_I$ lie on the specified line, so projection onto it kills $C_{I,I}z_I$ even if $z_I=0$.
The other blocks contribute at most $K\sqrt{|I||I^c|}$ on $I$ and $K\sqrt{n|I^c|}$ off it by their Frobenius norms.
This contradicts $\|Cz\|\ge r\sqrt\sigma\gg n$ and controls the possible interactions with all omitted groups.

### The null case and uniformity

The additional exclusions cost $O(n^{3/4}\log n)$ members by summation over distinct positive integer times.
For every remaining pair the two terms in the parenthesis of the null comparison are each at most $1/32$.
Hence the nonnegative integer $-2\langle u_\beta,u_{\beta'}\rangle$ is at most $1/2$ and vanishes.
Primitivity on the common future ray gives positive integral $k_j$, and (13) forces $s_I=0$.
In particular $H^2\ge n-o(n)$ even with repeated times.

For both signs the time coordinate is $p$ by isometry, and the spatial component along $s/a$ is $p-L_\pm/a$.
Removing its square leaves at most $2pL_\pm/a$ on $I$.
The displacement coefficients there are $k_j(a-L_\pm)+\epsilon_j(d_\pm)_{i_j}$.
The triangle inequality followed by division by $aH(1+\sqrt{L_\pm/a})$ gives (17) since $q\le p$.
The primitive future null vectors $u,Mu$ cannot be proportional because that would give a fixed vector.
Thus $c\ge1$ by integrality.
The auxiliary null pair has negative pairing $-(p+1)$, and the perpendicular remainder has square $2a_1a_2/(p+1)$.
Cauchy–Schwarz on the positive complement with coefficient pairs $(a,L_+)$ and $(L_-,a)$ gives (18).

For large $H$ one can absorb $2\sqrt{2p}/H$ into $\sqrt p/2$, leaving either $p\le64a^2$ or $p\ge a^2H^4/64$.
In the first range (11) gives $\|v\|^2\ge2\sigma^2/q-\sigma\gg a^2H^4$ since $\sigma/a^2\ge H^2$.
In the second range $q\ge p/2$ and (8) give the same order of lower bound with dependence on $\Lambda$.
Equation (17) and $d_+=qw$ give $\|w_I\|\ll q^{-1/2}+1/(aH)$.
For $q\le a^2H^2$ integrality gives $\|w_I\|_1\le q\|w_I\|^2=O(1)$.
For larger $q$ the bound follows from $\sqrt{|I|}\le H$.
The remaining coordinates contribute $o(\sqrt n)$ since $\|w\|\le\sqrt3$.
The entry bound on $I+C$ now implies $\|v\|^2=o(n^2)$, contradicting the lower bound in both ranges.

This excludes unbounded $n/d$ after precisely the zero-time deletions.
For fixed $0<x_0<1/\Lambda$ the product $ru$ exceeds one by a uniform positive amount.
The shortened spatial dimension is $O_{K,\Lambda}(d)$ and every circle root of $S$ remains, giving the cotangent bound in (4).
Dividing the interval bound by $1+x_0^{\ell'}\le2$ gives the lower bound of order $d^{-2}$.

### Prescribed factors and measure

Row subtraction gives the displayed inverse of $B_0$ and yields $w=e_1-e_2+e_j$, $q=h=1$ and the signed shift $R$.
Expanding the rank-one change away from the finite singular set yields a polynomial identity everywhere.
The support differences give the four distinct residues $1,2,j-2,j-1$ even at $j=5$, with products $-2,1,-1,2$ and final product $-3$ at $j$.
Expansion gives $F_j$, including the two contributions at degree three when $j=5$.
The values of $(A_1,A_2)$ at $3$ and $7/2$ are $(-1,-11)$ and $(27/8,-153/8)$.
Uniqueness of the exterior root and $F_{j+1}(\lambda_j)=(1-\lambda_j)A_2(\lambda_j)>0$ give the strictly decreasing sequence.
The minimal polynomial has unit constant term in absolute value, forcing the unique interior root among the conjugates.
All other conjugates occur in nonreal reciprocal pairs, and the trace of the exterior pair lies strictly between three and four, excluding degree two.

The two inclusions of $D_8$ of index two give covolume one for $E$, and the pairing and square of $u_8$ give even integrality.
I checked $J_4^2=-3I$, the column sums $(-2,2,2,2)$ and the row sums $(4,0,0,0)$ of $H_4$.
The square and skew symmetry of $J_4$ give $U_8^\top U_8=I$ and $U_8^2-U_8+I=0$.
The two block sums have matching parity, and the total output sum is even also in the half-integral case.
Together with $U_8u_8\in D_8$ and $U_8^{-1}=I-U_8$ this gives an automorphism of order six with characteristic polynomial $\Phi_6^4$ and determinant one for $I-U_8$.
The first spatial part has square eight and pairs to three with each of the other eight, which have square two and pair to one at distinct indices.
Their time coordinates yield a unimodular Lorentz Gram matrix, so integral orthogonal expansion gives a basis at each iteration.

I use the natural logarithm and Haar probability of Den09 v1, pages 1–2, and accept the centered Jensen formula in Hay59, Part I, Section 1.2, pages 3–4, (1.2).
The source unit distinguishes the centered formula and boundary argument from the malformed electronic theorem display.
Both polynomials have center value one, and the interior correction cancels the interior logarithm in the factorization of the center value.
Circle zeros have integrable logarithms and contribute zero, leaving the leading term $\log|1|$ and the single exterior term $\log\lambda_j$.
I found the cited source evidence adequate for these uses and the GM02 application.
I used the recorded edition and passage checks without independently auditing the external proofs.

For $G_j$ the spatial dimension is $9j$, and $x=1/2$ gives $u=1/3$ and $1-r^2u^2>5/9$.
Both cubics equal $-3/8$ there, so comparison of $(3/8)(1+2^{2-j})(3/4)^{4j}$ with (2) gives (5) with an absolute constant.
For the fixed even realization with $b$ order-six summands, (4) uses rank $d+8b$ independently of the direct cycle length.
The factor $\Phi_6(x_0)^{4b}$ decays exponentially, which contradicts that lower bound along any bounded-entry subsequence.
Even if the cycle shares roots with $\Phi_6$, the specified integral splitting survives a change of basis and the characteristic polynomials multiply with multiplicity.
The small-angle obstruction follows from $|\theta\cot(\theta/2)|\to2$.
The two obstructions in the final section are conditional, and the argument leaves unrestricted choices of extra factors and the general Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1020 v3 inputs](../../claims/Yin_C_G1020_v3.md#origin) | I distinguished the v1 identities used here from the motivation in v2. |
| [Finding](#finding) | [C1020 v3 statement](../../claims/Yin_C_G1020_v3.md#statement) | I checked all quantifiers, (1) through (5), the realization and both families. |
| [Finding](#finding) | [Cayley correspondence](../../claims/Yin_C_G1020_v3.md#cayley) | I checked the two integral transforms, parity, signs and characteristic polynomial. |
| [Finding](#finding) | [Time displacement](../../claims/Yin_C_G1020_v3.md#estimates) | I checked (6) through (9), the cone orientation and spectral bounds. |
| [Finding](#finding) | [Interval estimate](../../claims/Yin_C_G1020_v3.md#values) | I checked the change of parameter, nonnegative weights of sum one and even principal minors. |
| [Finding](#finding) | [Even complement](../../claims/Yin_C_G1020_v3.md#realization) | I checked the GM02 hypotheses, characteristic vector and integral splitting. |
| [Finding](#finding) | [Cycle shortening](../../claims/Yin_C_G1020_v3.md#deletion) | I checked nonempty retention and exact compression for arbitrary signs and skipped arcs. |
| [Finding](#finding) | [Time coordinates](../../claims/Yin_C_G1020_v3.md#projection) | I checked both displacement estimates, (11) and the uniform second moment bound. |
| [Finding](#finding) | [Repeated times](../../claims/Yin_C_G1020_v3.md#groups) | I checked the common coordinate argument, disjoint index sets and (12) through (14). |
| [Finding](#finding) | [Nonzero square](../../claims/Yin_C_G1020_v3.md#nonzero) | I checked uniform rounding, the order of the cutoffs, (15) and all cross terms. |
| [Finding](#finding) | [Null direction](../../claims/Yin_C_G1020_v3.md#null) | I checked the harmonic tail, common primitive ray and both signs in (17). |
| [Finding](#finding) | [Null displacement](../../claims/Yin_C_G1020_v3.md#separation) | I checked (18), both displacement ranges and the deduction of (3) and (4) using integrality. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G1020_v3.md#family) | I checked the determinant, endpoint signs, distinctness, reciprocity and minimum degree. |
| [Finding](#finding) | [Order six](../../claims/Yin_C_G1020_v3.md#six) | I checked lattice preservation, the basis, both measures and the bound in (5). |
| [Finding](#finding) | [Scope of stabilization](../../claims/Yin_C_G1020_v3.md#limits) | I checked the varying cycle length, prescribed summands and conditional obstructions. |
| [Finding](#finding) | [C1020 v1 statement](../../claims/Yin_C_G1020_v1.md#statement) | I matched the odd pencil, positive leading coefficient and reciprocal pair at $h=1$. |
| [Finding](#finding) | [C1020 v1 index](../../claims/Yin_C_G1020_v1.md#index) | I checked the doubling map and the scalar relation in (4) of v1. |
| [Finding](#finding) | [C1020 v1 roots](../../claims/Yin_C_G1020_v1.md#roots) | I checked (8) and (9) of v1, the poles, the exceptional point and simplicity. |
| [Finding](#finding) | [C1020 v1 mixed products](../../claims/Yin_C_G1020_v1.md#chains) | I checked the identities through (10) of v1 with $t=1/r$. |
| [Finding](#finding) | [C1020 v1 decision](../../claims/Yin_C_G1020_v1.md#decision-rational-row-count) | I checked the selection of these inputs after forming my findings. |
| [Finding](#finding) | [R3115 input review](Yin_R_G3115_v1.md#finding) | I compared the prior coverage of the v1 index, root count and mixed products with the inputs used here. |
| [Finding](#finding) | [GM02 edition](../literature/GM02/readme.md#author-copy) | I checked the date and page correspondence recorded for the author copy. |
| [Finding](#finding) | [GM02 inspection](../literature/GM02/Yin_U001.md#gm02-u001) | I checked the recorded depth of the source inspection for Theorem 1.2. |
| [Finding](#finding) | [GM02 definition](../literature/GM02/Yin_U001.md#unramified-reciprocal) | I checked the absolute values required at both endpoints. |
| [Finding](#finding) | [GM02 Theorem 1.2](../literature/GM02/Yin_U001.md#unimodular-realization) | I checked realization of the unchanged polynomial for the indicated signature and root count. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | I checked the recorded edition and inspection of Section 1 of the preprint. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm and probability normalization. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked how the leading coefficient and interior correction give the root sum. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses, sign, multiplicities and boundary zeros in the cited Jensen formula. |
