---
author: Yin
---

# Sharp expansion at the least observation count for a reciprocal polynomial

## Finding

At 2027-01-01T11:03 UTC I found no mathematical gap in the full statement and proof of [C1026 v2](../../claims/Yin_C_G1026_v2.md#statement) under its stated hypotheses and quantifiers.
The fixed working file had SHA-256 `9582274B525676D02EAF8FD6B749C2DCD72A78AF88C05C6F29C10B51FC5FE993`.
This is an independent intermediate proof review for Sheng Yin by a separate AI reviewer with no role in developing the proof.
I read the candidate and the mathematical inputs with assessment histories withheld and formed my initial findings before consulting prior decisions or review findings.
I then checked the relevant input selections, the cited norm argument following the older assessment section, the source inspection limits and the earlier findings at their actual interfaces.
I used no development dialogue or author defense.
This finding concerns this revision alone and makes no Task decision.

### Restriction and sharpness

Reciprocity and monicity give constant coefficient one.
Inversion has no fixed point, and conjugation preserves each of the three root sets.
The total logarithmic measure gives $|q|=a=e^\mu>1$.
Evaluation sends the column matrix to the diagonal with entries $P'(x)$.
Taking absolute determinants gives $\sqrt\Delta\,|\det V_\Omega|=\Delta$, proving (5).
Telescoping gives invariance of $B$, and the eigenvector equation for multiplication forces all its pairings outside inverse pairs to vanish.
Each of the exterior and interior observation matrices is a square invertible Vandermonde matrix at $k$ observations.
Fewer rows would leave a nonzero exterior vector of zero length.

On the full space and on the sum of the two spaces off the circle, the ratios $x^k$ and $x^{-k}$ differ for an exterior root.
The difference of the two row squares therefore has one direction of each sign, and multiplication has determinant of modulus one.
This proves the singular pair assertion and identifies $E$ with the logarithm of the norm in each problem.
On $U$ one can prescribe $Du$ independently of the neutral coefficients by solving the exterior Vandermonde system.
Taking $Du=0$ forces $b_z>0$, and each conjugate pair contributes $2|F(z)|^2/b_z$ to the squared dual norm of $\ell_k$.
The trace change is $L-2$ and the squared determinant is $a^2$.
There is just one squared singular value above one and at most one below one.
A missing lower value contributes a factor one and trace change zero, including when $\dim U=1$.
Thus the larger value is $R(L)\ge a^2$, and $1-a^2/t^2>0$ for $t\ge a^2$ gives (7) and the precise inequality of v1.

Since the poles of $1/F$ lie strictly outside the closed disk, the two constant term computations using (8) give $Tf=e_0/q$ and $Tf^*=e_k/q$ for either sign of $q$.
The corner correction gives $Mf=-(q/R)e_0-Re_k$ and $f^{\mathsf T}Mf=-L$.
The leading block $N$ is positive definite because it is the corresponding block of $cT$ with $c>0$.
The last entry of $qf-f^*$ vanishes, and its first $k$ entries solve $Nv=ce_0$ with $v_0=q^2-1$, proving (10).

The first $k$ entries of the exterior pair columns evaluate polynomials of successive degrees $0,\ldots,k-1$ with nonzero leading coefficients at distinct traces.
The resulting $k$ matrices span the kernel of the nonzero functional $S\mapsto f^{\mathsf T}Sf$ on the $(k+1)$-dimensional symmetric Toeplitz space.
The neutral terms account for exactly $L-L_0$, so (11) has a unique solution respecting conjugation.
If any exterior weight $t_x$ vanished, the real monic polynomial on the remaining exterior support would have degree below $k$.
Its padded column would give a nonpositive value for $N+I$ by (11), including the empty support case with polynomial one.
This proves invertibility of every pair block.

A real exterior pair gives one negative direction and a nonreal pair of conjugate exterior roots together with their inverses gives two.
The neutral part is positive, so $B$ has exactly $k$ negative directions.
The two eliminations of the block matrix give $B\oplus N$ and $H\oplus(-I)$, proving strict positivity of $H$.
Inverting the inverse-pair blocks gives $DB^{-1}D^{\mathsf T}=-I-N$ and $DB^{-1}\ell_k^{\mathsf T}=-m$.
Substitution in (12) gives the trace change
$$
L-2-(1-q^2/R^2)(N^{-1})_{00}
=L-2-(q^2-1)/R=R+R^{-1}-2 .
$$
Here $1-q^2/R^2=c/R$, so the larger full squared singular value is exactly $R$.
Omitting the neutral terms leaves every step valid for the restricted rows.

For fixed weights the metric on $U$ is fixed, and the unique expanding singular line there has a real generator $w$ with $\ell_k(w)\ne0$.
Equality of the two norms makes $w$ a full maximizing vector.
Its equation tested against $v_y$ makes the degree $k$ polynomial $J$ vanish on all exterior roots, hence $J=\ell_k(w)F$.
At $y=1/x$ its value is nonzero and (14) determines $b_x$ because the coefficient $u_x$ of this same $w$ must be nonzero.
This proves uniqueness for every $k$, including the restricted minimizer.
The identity $L_0-1-a^2=\sum_{j=1}^{k-1}p_j^2$ gives precisely the stated equality case for $E_*\ge\mu$.
For $s>0$ all finite weights increase $L$, and sending them all to infinity gives the unattained real infimum.
For $s=0$ the unique restricted optimum is already the full real optimum.

### Determinants and integral approximation

The two fixed diagonal restrictions bound all mixed entries by Cauchy–Schwarz.
With bounded expansion the kernel of any limiting restriction is invariant under $A$.
A nonzero complexified kernel would contain an eigenvector $v_x$, contradicting the unchanged positive pairing $\sum_{j=0}^{k-1}|x|^{2j}$ with $v_{\bar x}$.
Consequently every accumulation point for $\varepsilon(H)\to0$ is positive definite and minimizes the restricted norm by continuity.
Uniqueness gives convergence of the entire restriction to $H_*$.

For $s>0$, (7) forces each $b_z$ to tend to positive infinity since $F(z)\ne0$.
Dividing the neutral columns and rows by their respective $\sqrt{b_z}$ removes the mixed block in the limit and leaves the inversion permutation in the neutral block.
Its absolute determinant is one, so the bilinear change of basis costs precisely $\Delta$ and the scaling restores $\prod_z b_z$.
This proves (15) along every feasible sequence, enough for the lower limit by taking near minimizers.
The arithmetic and geometric means applied to the $s$ positive numbers $|F(z)|^2/b_z$ give (16).
The targets $s|F(z)|^2/\varepsilon$ respect conjugation and yield equality in (7) and (16) at the prescribed minimizer, giving exactly (3).

For the integral step, inversion fixes the trace field and moves $\alpha$, proving the quadratic extension and the degree $g$ of the trace field.
The powers of the integral trace through degree $g-1$ thus span a full order.
In the complexified trace pairing only evaluation at $x$ survives on $v_x,v_{1/x}$, giving the factor $P'(x)P'(1/x)$ once.
The trace form is integral on the original order, and $D$ is integral there.
The places in v1 have total weights $k$ off the circle and $g-k$ on it, counting complex places twice.
The weighted logarithms sum to $k\log\rho-(g-k)k\log\rho/(g-k)=0$.
The full order unit lattice gives bounded logarithmic errors, and additive rounding after division by the actual complex unit values and derivative factors gives (17) simultaneously with a constant independent of the targets.
The neutral targets $\rho^{-1-k/(g-k)}$ dominate their errors for every $k<g$.
The neutral scaling commutes with $A$ and gives a positive limiting direct sum with a neutral isometry.
Thus the integral expansion approaches $E_*$ without attaining it, and every positive tolerance admits a minimum determinant by well ordering.

At $(b_*,0)$ all inverted exterior entries are nonzero and $N$ is positive definite.
The trace formula $-M_{kk}+m^{\mathsf T}N^{-1}m-(N^{-1})_{00}$ equals $R_H+R_H^{-1}$ for nearby positive neutral reciprocals and extends smoothly with value greater than two at the limit.
The larger root is smooth there, so the derivative bounds for $\Phi$ hold on a smaller fixed neighborhood.
At fixed target reciprocals the minimizer is interior in the independent real coordinates of $b$, so the first variation in those coordinates vanishes.
For fixed $\kappa$ the rounding costs $O_P(\varepsilon^{2t})$ in that variation and $o_{P,\kappa}(\varepsilon)$ from the reciprocal neutral coordinates since $tk/(g-k)<1$.
The open interval $1/2<t<(g-k)/k$ exists exactly when $k<2(g-k)$.
The slack $\kappa\varepsilon$ absorbs both errors, and the determinant factor $(1-\kappa)^{-s}$ tends to one after taking the upper limit.
For $2(g-k)\le k<g$ the determinant conclusions cover existence of the minimum and the lower bound on its scaled lower limit.

### The arithmetic boundary without neutral roots

When $s=0$ the entry bound applies to the whole form, giving finiteness of the integral set even without an expansion cutoff.
At a hypothetical integral optimum the rational matrix $H^{-1}A^{\mathsf T}HA$ has rational trace, so the two exceptional eigenvalues satisfy a rational quadratic with constant term one.
The expanding line is defined over the joint splitting field, and (14) gives its exact support $\Omega_+$.
Its conjugates lie on at most two simple eigenlines because the matrix is rational.
Transitivity forces the union of the supports to have size $2k$, so the two size $k$ supports are disjoint and the Galois action preserves or exchanges the two factors.

The exchange negates the nonzero real algebraic integer $q-1/q$, whose square is therefore a positive rational integer that cannot be a rational square.
After extracting its squarefree part $D_0>1$, every coefficient of $(F-G)/\sqrt{D_0}$ is rational by the same sign action.
The square of each denominator in lowest terms divides $D_0$, proving integrality.
The exchange changes $W$ by $(-1)^{k^2}$, so $W^2/D_0^k$ is rational and the product formula with $J_0$ makes it a nonzero algebraic integer.
Thus $|W|^2\ge D_0^k$.
The Hermitian Gram determinant is $\Delta\det H$.
The two diagonal block determinants are squared absolute Vandermonde determinants with product $\Delta/|W|^2$.
Eliminating the first positive block can only decrease the determinant of the second, giving $\det H\le D_0^{-k}<1$ in contradiction to positive integrality.

Averaging the strict sign identity $z^{-k}P(z)=|F(z)|^2/q$ leaves the middle coefficient plus $2\Re z^k$.
Both extrema occur, forcing $|P_k|\ge3$ by integrality.
Now $L_0=a|P_k|$ and $R_*/a>1$ give $R_*/a\ge(3+\sqrt5)/2$, yielding the first bound of (4).

### Uniform expansion and strict records

Equation (18) follows from $R_*+a^2/R_*=L_0$.
It gives $\mu\le\delta$ and $\delta\le 2\sqrt e\,\sinh(1)E_*$ for $E_*\le1$.
Together with $k/d\le1/2$ this covers both large parameter cases.
At $r=8\delta<1/64$ the center spacing for $k\ge2$ exceeds twice the disk radius, and $k=1$ has a single center.
The binomial remainder is at most $e^r-1-r<r/2$.
Orthogonality on the rotated $k$-th roots applies separately to every Taylor coefficient since all exponent differences have magnitude below $k$.
Summing the resulting root mean squares with weights $(r/k)^\ell$ bounds (19) by $e^r\delta$.
The bad fraction is at most $e^{2r}/16<1/2$, so the strict disk comparison counts one zero with multiplicity per good disk and yields $|x^k+\sigma|\le e^r-1\le2r$.

Reflection and the sign put these points within $2r$ of one in the closed disk.
The boundary square and its Poisson average give nonnegativity of $K_M$ everywhere there.
The geometric series for each interior point converge absolutely, and $2jr\le1/4$ for $j<M$ gives $K_M\ge M/2$ on the selected points.
For distinct powered roots the monic powered polynomial has nonzero integer discriminant.
In the logarithmic sum of C1006 v10 the diagonal costs at most $d\log d$ and the ordered distances contribute at most zero.
Reflection uses the nonnegative disk product $(1-|z_i|^2)(1-|z_l|^2)$ on the same side and equality across the circle.
Damping costs $\frac12\log(1/\rho)$ per ordered off-diagonal pair by $(1-\rho)(1-\rho|u|^2)\ge0$.
Each radial logarithm occurs $2(d-1)$ times and the sum of those logarithms before repetition is $k\mu$.
This verifies (20) for the full power list with absolute convergence at $\rho=1-1/d$.

Irreducibility and positive measure give degree $d\ge2$ and a nonzero nontorsion root.
Voutier's bound gives $\delta\ge\mu>2/\log^3(3d)$, hence $M\le d$ eventually and $\sqrt{d\log d}=O(d\delta)$ with absolute constants.
For $j<M\le d$ one has $\rho^{-j}\le e$, so weighted Cauchy–Schwarz costs at most an absolute multiple of $M$ times the square root of (20).
The lower count $kM/4$, the floor bound $1/M\le16r$ and absorption of $C_3\sqrt{dk\mu}$ into $k/2+C_3^2d\mu/2$ give $k/d\ll E_*$.
The same height estimate and $E_*\ge\mu$ cover the bounded degrees.

The minima in C933 v35 include the leading coefficient and all integer competitors.
The constant polynomial two gives a ceiling under which the coefficient at degree $j-i$ of a degree $j$ competitor has modulus at most $2\binom ji$.
At a strict decrease below $\log 2$ the leading coefficient has modulus one.
A zero root could be removed, and a proper factorization would yield a lower degree positive competitor by additivity.
Smyth's strict threshold then gives reciprocity on a shrinking tail.
For any degree drop from $K=\mathbb Q(\alpha)$ to $L=\mathbb Q(\alpha^n)$, all extensions of an embedding of $L$ give the same modulus of $\alpha$.
Their product and the multiplicity of the embeddings of $\mathbb Q(\gamma)$ for $\gamma=\mathrm N_{K/L}\alpha$ give $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$.
This contradicts strict minimality even at equality of measures, so all powers preserve degree on the same tail.
In particular a family with $E(H)=O(\mu)$ would give $k/d=O(\mu)$ and eventually $3k<d$.
The argument supplies a necessary condition and leaves the existence of such a family open.
The constants for the order, the neighborhood for derivative bounds and the accuracy threshold in the determinant limit can all depend on the fixed polynomial.

### One exterior root and source scope

For $k=1$ the restricted construction gives $N=1$, $t_\lambda=-1$ and the identity Gram matrix in the two columns, so $D_*=1$ for either sign of $\lambda$.
The cutoff derivatives at $t=a^2$ have ratio $4(1-a^{-2})/(1-a^{-4})=2a/c_0$.
Dividing the constant of (3) by $(2a/c_0)^s$ gives the displayed Salem constant with the signed real parts, consistent with the diagonal sign change for $P(-X)$.
For $X^2-3X+1$ the pairing is $-5h$, the optimum has $h=1/5$ and determinant $1/5$, and the entries $2h,3h$ force integral $h$ outside the positive interval $(0,2/5)$.

I found the local source evidence sufficient for the stated uses.
The integral convention comes from Den09 and the root sum follows from the centered formula in Hay59 after removing zeros at zero, with integrable boundary logarithms.
I accepted the order lattice, disk comparison, height bound and strict reciprocity theorem at the inspection depths recorded below.
The Galois argument and the kernel calculation also give the needed facts directly.
I checked the cited local evidence without a fresh audit of the external originals or Voutier's numerical verification.
The earlier project findings below concern the input versions only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1026_v2.md#origin) | I identified the exterior inequality of v1 and the extension problem at the least observation count. |
| [Finding](#finding) | [C1026 v2](../../claims/Yin_C_G1026_v2.md#statement) | I checked all real and arithmetic hypotheses, both optimizations, the determinant quantifiers and both uniform bounds. |
| [Finding](#finding) | [Exterior restriction](../../claims/Yin_C_G1026_v2.md#restriction) | I checked (1), (5)–(7), the singular pair, conjugation factors and the one-dimensional convention. |
| [Finding](#finding) | [Toeplitz moments](../../claims/Yin_C_G1026_v2.md#moments) | I checked (8)–(11), the kernel dimension, uniqueness of the moments and the exclusion of zero coefficients. |
| [Finding](#finding) | [Positive extension](../../claims/Yin_C_G1026_v2.md#attainment) | I checked the inertia, inverse, trace identities (12)–(13) and attainment with or without neutral coordinates. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_G1026_v2.md#unique) | I checked every exterior coordinate in (14), the free infimum and the equality condition for the measure. |
| [Finding](#finding) | [Determinant limit](../../claims/Yin_C_G1026_v2.md#compact) | I checked compactness, the invariant kernel test, convergence to the unique restriction and both constants in (15)–(16). |
| [Finding](#finding) | [Integral approximation](../../claims/Yin_C_G1026_v2.md#integral) | I checked (17), existence for every positive tolerance, smooth extension, stationary variation, the strict exponent range and the order of limits. |
| [Finding](#finding) | [Integral obstruction](../../claims/Yin_C_G1026_v2.md#galois) | I checked finiteness, the support orbit, the squarefree divisor and the Hermitian determinant contradiction. |
| [Finding](#finding) | [Middle coefficient](../../claims/Yin_C_G1026_v2.md#middle) | I checked the strict sign, averaging, integer endpoint and golden ratio constant. |
| [Finding](#finding) | [Coefficient scale](../../claims/Yin_C_G1026_v2.md#scale) | I checked (18)–(19), the large parameter cases, disjoint disks and the strict zero count for all positive $k$. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G1026_v2.md#energy) | I checked kernel positivity, the height cutoff, (20), absorption and independence of the constants from the polynomial. |
| [Finding](#finding) | [One exterior root](../../claims/Yin_C_G1026_v2.md#single) | I checked the restricted determinant, cutoff conversion, both signs and the empty integral example. |
| [Finding](#finding) | [Scope on records](../../claims/Yin_C_G1026_v2.md#limits) | I checked the simultaneous power condition, the necessary count and the fixed polynomial limitation. |
| [Finding](#finding) | [C1026 v1](../../claims/Yin_C_G1026_v1.md#statement) | I matched the observation convention, (2), the cutoff and constant in (5) and the negative root substitution. |
| [Finding](#finding) | [Invariant pairings](../../claims/Yin_C_G1026_v1.md#orbit) | I checked the rank obstruction and evaluation normalization reused in the real setting. |
| [Finding](#finding) | [Exterior inequality](../../claims/Yin_C_G1026_v1.md#exterior) | I compared the restricted trace and determinant with the sharp value proved in v2. |
| [Finding](#finding) | [Trace forms](../../claims/Yin_C_G1026_v1.md#rounding) | I verified (8)–(9) for one integral form on the original order with target-independent errors and checked the quadratic example. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G1026_v1.md#upper) | I matched the fixed polynomial upper limit and the neutral multiplicities after changing the cutoff. |
| [Finding](#finding) | [C926 v48](../../claims/Yin_C_G0926_v48.md#statement) | I used the metric singular values and total positive logarithms as definitions. |
| [Finding](#finding) | [C1006 v10](../../claims/Yin_C_G1006_v10.md#statement) | I matched (6) at exponent $k$ with distinct powers, the original total measure and radius one minus the reciprocal degree. |
| [Finding](#finding) | [Power discriminant](../../claims/Yin_C_G1006_v10.md#energy) | I checked the integral discriminant, the reflected distances and every multiplicity in the logarithmic sum. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and simultaneous degree preservation on a shrinking tail. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the norm and embedding multiplicities needed in the strict record argument. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the arXiv v1 definition in Section 1 on pages 1–2 with Haar probability and natural logarithms. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root sum including the leading coefficient, multiplicities and zeros at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I matched the centered formula (1.2) and the boundary argument in the TIFR edition on pages 3–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 discriminant convention in the author preprint v2 for both monic root lists. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the degree and conjugate conditions for a single positive exterior root with neutral roots. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | I used Theorem 1.1 and the inspected proof in Section 3 on pages 3–7 for the full order with complex places counted twice. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I matched the printed pagination to the 2022 Kea Books edition. |
| [Finding](#finding) | [Mil22 orbits](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and conjugate statements of Theorem 3.10 and Remark 3.14 on pages 44–46 at statement scope. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I applied Corollary 7.44 on pages 83–84 of the May 2023 notes with strict boundary inequality and multiplicity as in the inspected argument-principle proof. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I matched the Fejér kernel with index $M-1$ to Section 2.1 on page 15 of arXiv v3. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | I matched the author manuscript arXiv v1 and the page of Corollary 2. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 on page 4 at statement scope for the total measure of a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169–175 and the scope of the constant endpoint qualification. |
| [Finding](#finding) | [R3272](Yin_R_G3272_v1.md#finding) | I compared the trace factors, full order and two approximation scales for C1026 v1. |
| [Finding](#finding) | [R3273](Yin_R_G3273_v1.md#finding) | I checked the coverage of complex phases and target independence in C1026 v1. |
| [Finding](#finding) | [R3015](Yin_R_G3015_v1.md#finding) | I compared the reflected discriminant estimate and ordered pair count for C1006 v10. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the record reduction and strict degree contradiction in C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for the direct embedding product in C231 v1. |
| [Finding](#finding) | [R1860](Yin_R_G1860_v1.md#finding) | I checked the coverage of the metric conventions of C926 v48. |
