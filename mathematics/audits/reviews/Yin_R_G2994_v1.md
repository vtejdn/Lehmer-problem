---
author: Yin
---

# Independent review of the simultaneous divided derivative estimates in C1004 v15

## Finding

At 2026-12-31T00:45 UTC I found no mathematical gap in (1) through (6) or in the accompanying arguments of [C1004 v15](../../claims/Yin_C_G1004_v15.md#statement).
This finding covers the complete working file with SHA-256 `C131BA455A4609127016487B49B21FA8FCAED7E96D9C4FA4ED3B4AF2F783A98A`.
Sheng Yin is the record author.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed candidate, the research scope and the adoption status of earlier versions.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the applicable input decisions, review passages and source evidence, including the retained C226 argument that follows its assessment history.
I used no development dialogue, author defense or prior verdict on this candidate.
This is an intermediate proof review and gives no Task verdict.

### The circle estimate

I used the total natural logarithm with the leading coefficient and probability arclength.
The unit triangular bottom block of the shift matrix gives the complementary remainder determinant in (7), including the empty determinant.
Projecting the first shift off the remaining shifts leaves a product with multiplier of constant term one, whose logarithmic measure is nonnegative.
Thus each ratio is at least $e^{2\mu}$ and $G\ge0$ even for repeated roots.

At a fixed shift the polynomials $\binom{\theta}{i}$ in $\theta$ have degrees $i$ and leading coefficients $1/i!$, giving the stated triangular change.
Their multipliers on $z^j$ are the integers $\binom ji$, so the Taylor expansion in $\omega$ gives exactly the weighted square sum by orthogonality.
Reflection of an exterior $v$ gives $|u-z|=t/|v|$ and costs at most $(1+t)^d$ in modulus.
For every factor the increment in $D(u)/D(\rho z)$ is $-(u-\rho z)\bar w_j/(1-\rho\bar w_j z)$.
The common difference allows the linear terms to sum before taking absolute values, giving $2t|S_w|$.
The quadratic terms have total mean at most $2dt^2/t=2dt$.
The bound is uniform in $\omega$ before the square average, and $\log|D(\rho z)|$ has mean zero since $\rho<1$.
This gives the cost $3dt$ in (8) even with boundary roots.

In C933 v183 the parameter $u=d$ gives the cost $E+\sigma$ by the absolutely convergent interior logarithmic series.
Its (3) gives $G\le\inf(E+\sigma)\le51199G+1/32$, so the chosen interior list exists with the stated slack.
The differentiated kernel has modulus $e^{-v}|w_j|/|1-\rho e^{-v}\bar w_jz|^2$.
Its mean is bounded by a constant times $(t+v)^{-1}$ by the small argument estimate for $1-e^{-2(t+v)}$ and exponential decay for $v\ge1$.
Concavity after integration gives $d\log(1+\sigma/(dt))$ up to an absolute factor.
Orthogonality and $m\rho^{2(m-1)}\le(1-\rho^2)^{-1}\le1/t$ yield the claimed second moment.
For $u>4d$, the event $|S_b|>u$ forces $|J|>\rho u-d\ge u/4$, so the positive real part calculation gives the weak bound with an absolute constant.
The integral of the quadratic tail from $d(1+E/A)$ equals $dE/(A+E)$ for the stated majorant.
The middle interval contributes at most a constant times $d\log(1+E/A)$, including the empty interval when $E=0$.
Multiplication by $t=A/d$ and the displacement bound now give (1) uniformly for $0<t\le1/2$.

### Shifts and compression

Each $z^aF_i$ has degree at most $d+h-1$ and quotient degree at most $h-1$ upon division by $P$.
Eliminating these quotients and expanding on the complementary monomials leaves precisely the specified minor up to sign.
Evaluation multiplies the coefficient determinant by the Vandermonde determinant.
For each difference, rotation reduces its logarithm to the integrable logarithm of a single boundary factor of mean zero.
This justifies the product integral with the denominator cost $(d+h)\mu$ and the row weight $S_J\log t$ for every nonzero minor.

Removing $z^{q_i}$ preserves the boundary modulus and leaves a polynomial even at the maximal allowed $q_i$.
The last weighted order keeps the boundary square sum at least $t^{2d}$.
The zero-free exponential therefore has modulus converging uniformly to the positive boundary norm on inner circles.
For each order the coefficients of one polynomial $Z_i$ carry the $h$ shifts.
Pointwise Cauchy–Schwarz followed by integration counts their squared coefficient norms once by orthogonality.
The first $M$ output terms with radial weights are bounded by the full integral, so passing to the boundary proves contractivity without any factor of $h$.

The inversion takes place on all degrees from zero through $M-1$ in the ring modulo $z^M$.
There $P/O$ is a unit with constant term $e^{-\mathcal H_t}$, and its inverse times each numerator column divided by $O$ gives the corresponding column of $T$.
This uses only formal inversion of $P$ at zero and allows zeros of $P$ inside the disk.
Only after this inversion are the first $h$ rows discarded.
The determinant of the square block has modulus $e^{-M\mathcal H_t}$, giving (10) with the square root.
Expanding into principal minors and then using Cauchy–Binet counts each row and column choice once, including the empty choice.

### The recurrence lattice and exact dependence

The quotient of degree below $h$ vanishes from the retained rows even for $a=h-1$.
In degree $n+d$ the product $P(Y/P)=Y$ gives the reversed recurrence, and $p_{d-j}=p_j$ converts it to the forward equation.
Since $p_0=1$, passing from $Y$ to the initial state is unit triangular over the integers.
Since $p_0=p_d=1$, the state shift and its inverse are integral.
The resulting common map onto $\Lambda_L$ acts on all remainders with the same shift $h$, leaving precisely the factors $t^i$ in (11).

For a boundary check take $P=(1-z)^2$, $h=2$, $q=(0,2)$ and $J=((1,1),(2,0))$.
The first numerator has quotient $2z+2$ and remainder $2z-2$, and the second numerator is one.
On rows two through five the two unscaled columns are $(-2,-2,-2,-2)^{\mathsf T}$ and $(3,4,5,6)^{\mathsf T}$.
Their Gram determinant is $16\cdot86-36^2=80$, agreeing after scaling with $t^6g_J^2D_4(P)=80t^6$ since $g_J=2$ and $D_4(P)=20$.

For full column rank the saturated basis $W$ stays independent modulo every prime, since a nontrivial kernel vector would give a lattice vector with nonintegral basis coordinates after division by that prime.
Thus $g_J=|\det Q|$ in $R_J=WQ$, and the scaled volume is exactly $t^{S_J}g_J$ times the volume of $\Psi W$.
For $k=d$ that last volume is $\sqrt{D_{2d}}$ without an irreducibility condition.
For $k<d$ the first filtration rank $e$ of $\Lambda_{3d}$ controls the restriction length $3d-d+e=2d+e$ in C986 v2.
The $d-e+1$ restrictions are contractions whose images of the first vertex span all initial states, since stalled growth would give a proper nonzero rational invariant space for the irreducible shift.
Projecting away previous images removes a primitive kernel of slope at least $\lambda_-$ whenever it is nonzero.
Each nonzero quotient has slope at most $\lambda_-$, and contraction and saturation can only decrease its volume.
An increment of rank zero contributes zero log volume.
Adding the quotient bounds gives $\lambda_-\ge\log D_{2d+e}/(2d)\ge\mu+G/2$ by (7), also when $e=d$.
The lower polygon gives the bound $k\lambda_-$ for the log volume of every rank $k$ sublattice.
This verifies (12) with distinct roles for $e$ and $k$.
At deficient rank both sides vanish, and summing the squared volumes over $J$ uses a subset of the minor squares in (10), proving (2).

The subspace dimension forces at least $\ell$ singular values at most $\epsilon$ by intersection with the span of larger right singular directions.
The other singular values have product bounded by the square root of the determinant with identity added, hence by (10), also at $\ell=0$ and $\ell=k$.
If the rank modulo $p$ is $u$, integral column subtractions produce $k-u$ columns divisible by $p$ while preserving every maximal minor.
At full rank the product of these prime powers divides $g_J$, so (12) forces the reverse weak inequality to (3).
A rational dependence clears to an integral one, and monic division gives an integral quotient of degree below $h$.
At the highest occupied order the distinct shifts have a nonzero polynomial sum after clearing factorials.
For $q=0$ all coefficients have degree at most $h-1$, and clearing the general negative powers costs at most $\max_i q_i$ additional degrees.

### Shrinking records and the volume ratio

Bounded degree and bounded measure bound the integral coefficients, so $d$ tends to infinity.
Removing a factor $z$ or choosing a proper factor of positive measure contradicts strictness, and the leading and constant coefficients have modulus one below $\log 2$.
Smyth's strict threshold applies eventually to the nonzero algebraic integer root distinct from one and gives reciprocity.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^n)$ each embedding of $L$ has extensions giving the same modulus on $\alpha$.
Thus the minimal polynomial of $\gamma=\mathrm N_{K/L}\alpha$ has measure $\mu/[L:\mathbb Q(\gamma)]>0$, contradicting strictness if $L$ is proper.
This supplies every power degree required in C933 v186.
Its bound uses the same $d$ shifts, with $G\to\infty$ and $G=o(d)$.
For $x=A/G\to0$ the extra term in (1) divided by $G$ is $O(x(1+\log(1+2/x)))=o(1)$.
Since $M=O(k)$, this proves (4) with the stated uniformity in $q$.

For every squarefree input in (5), evaluation at the roots diagonalizes multiplication by $zP'$ and gives absolute determinant $\Delta$ since $\prod_\alpha|\alpha|=1$.
At rank $d$ each column choice has only one row minor.
In the order-one restriction each absolute maximal minor of $R_{2d}(P)$ acquires exactly the factor $d^{-d}\Delta$ after scaling.
Cauchy–Binet gives $V_1=d^{-d}\Delta\sqrt{D_{2d}}$ and hence $d^{-1}\log V_1=-B+\mu+G/2$.
All these terms occur in $V$, so $V\ge V_1>0$.
With $M=4d$ and $A=1$ I obtain
$$
0\le d^{-1}\log(V/V_1)\le B-G+4\mathcal H_{1/d}-2\mu
\le B-G+2\mu+O(\log(2+G)).
$$
This verifies the precision in (5) without any shrinking assumption.

### The dense calibration

The trace polynomial in C345 v291 has four simple roots in $(-2,2)$ and one above two by the four successive sign changes there and the final change beyond two.
As an irreducibility check its reduction modulo two has no linear factor and has remainder $x$ modulo $x^2+x+1$.
A reducible quintic would have a factor of degree at most two.
The quadratic lifting a trace root to a root of $P_*$ has negative discriminant in an interior real embedding, so the trace degree five doubles to ten.
I get $P_*(1)=-1$ and $5^{10}P_*(6/5)=6762031$, giving $0<\log\lambda<1/4$.
Its irreducibility excludes torsion roots.
The odd lengths give monic reciprocal factors with disjoint simple zero sets by coprimality.
Since $X(1)=-1$, the roots of $U_b$ avoid $X(z^b)$, whose roots are simple because $X(0)=1$.
There are $b$ lifts per root with log modulus divided by $b$, giving total measure $\log\lambda$ and maximum absolute log modulus $(\log\lambda)/b$.

I obtain precisely the exponents $0,3,5,7,8,10,12,13,15,17,20$ with coefficient one in $P_*(-y)U_{11}(y)$.
The translates of $U_n$ from the two endpoints cover $0$ through $n+19$, and all eleven translates bound the coefficients above.
Each alternating coefficient is repeated $b$ times, so $d=br-1$ and every difference defining a nonendpoint $w_j$ is nonzero with modulus at most $22$.
The prediction bounds cost $O(\log(d+1))$ at zero and $O(b\log(r+1))$ for indices one through $b$.
For higher indices the multiplier of degree $b+1$ works because $(1+z^b)U_n(-z^b)=1+z^{bn}$.
The remaining cost is $O(d)$, proving $G=O(1)$ uniformly.

The exponents $bj+a$ with $1\le j\le r$ and $0\le a<b$ exhaust $[b,b+d]$ once.
In each block the powers of $b$ from the row factors and the Vandermonde have exponent $r+r(r-1)/2=r(r+1)/2$.
The factor $r!\prod_{j<k}(k-j)$ cancels $\prod_{i=1}^r i!$, and the column weights give $t^{r(r+1)/2}$.
This proves (13) even for $b<r$.
Multiplication by $z^b$ is unimodular modulo $P$, so deleting the final exponent normalizes the kernel vector up to sign.
At exponent $bj+a$ the coefficient of $z^bP$ is $x_{j-1}$ for every $a$, giving the same vector $v$ in each block.
Factoring the appended row as $u^{\mathsf T}\mathcal M^{-1}\mathcal M$ gives the inverse on the cofactor column with determinant factor $\det\mathcal M$.
The sum of the moduli in the first row is at most $22((1+t)^b-1)\le22(e-1)$ for $bt\le1$.
As $v_1=1$ in the one-based block ordering, this bounds $\|M_t^{-1}v\|_\infty$ from below by $1/(22(e-1))$.

The divided product rule gives the columns $Y_{ia}-Y_{i,a+1}-tY_{i-1,a+1}$ with the extra $t$ precisely at order $i-1$.
The endpoint $a=b-1$ uses shift $b$ and order zero has zero remainder.
Thus $h=b+1$ and $r\le d$ suffice, and expansion costs at most $(2+t)^d\le3^d$ with repeated columns contributing zero.
The $b$ blocks give exponent $br(r+1)/2$ in (14) and prove full rank through order $r$.

At $t=1/b$ the endpoint $b=2$ is admissible and (1) costs $O(r)$, so (2) with $M=2d+b+1$ costs $O(dr)$ in the logarithm.
The $j$-th smallest order is at least $j/(b+1)$ for every selection, including those using higher orders.
Scaling each determinant by $(b/d)^{S_J}$ before taking the Euclidean norm gives the upper exponent $d(d+1)/(2(b+1))$.
Dividing the lower and upper exponent magnitudes by $dr/2$ gives $(1+1/d)(1+1/r)$ and $b/(b+1)$ respectively.
Since $\log(d/b)=\log(r-1/b)\sim\log r$, both the $O(d)$ lower error and the $O(dr)$ upper error are negligible on the scale $dr\log r$ for every joint divergence of $b,n$.
This proves (6).

### Source scope and remaining question

I checked the cited editions and applications through the recorded local source inspections.
For Jensen's centered formula one can first remove any power of $z$ without changing the boundary modulus.
The recorded boundary-zero convention applies to the alternant, and the total logarithm excludes the normalized-height issue in Den09.
The complex minor expansion conjugates the first factor in the transpose convention of Kni14.
The inclusion of lattice bases has the orientation corrected in C933 v86 for Fuk19.
I used the fixed project inputs at the scopes listed below, including the displacement comparison and the record growth estimate.
I did not re-audit the original source proofs or the entire transitive chain of those inputs.

For $h\ge d$ the first $d$ shifts at order $d$ are a unimodular basis by invertibility of $z$ modulo $P$.
This minor has weight $t^{d^2}$, so its unit determinant alone does not give the requested lower estimate for the weighted ratio.
The dense family has fixed positive measure.
On shrinking records the proposed lower bound on a subsequence would force $\eta G\le2\mu+O(\log(2+G))$, impossible for fixed $\eta>0$.
The existence of that subsequence bound and the supply of sufficient smallness and divisibility in (3) remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1004_v15.md#origin) | I distinguished the two earlier comparisons from the estimates proved here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1004_v15.md#statement) | I checked all six conclusions with their respective hypotheses, normalizations and quantifiers. |
| [Finding](#finding) | [Circle comparison](../../claims/Yin_C_G1004_v15.md#circle) | I checked (7), the reflection, the uniform logarithmic expansion and (8). |
| [Finding](#finding) | [Integrated kernels](../../claims/Yin_C_G1004_v15.md#displacement) | I checked the cost at twice the degree, (9), both tail bounds and (1). |
| [Finding](#finding) | [Alternant](../../claims/Yin_C_G1004_v15.md#alternant) | I checked quotient elimination, the determinant sign ambiguity and the logarithmic means. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G1004_v15.md#compression) | I checked the joint multiplier norm, all shifts, the full Taylor inverse and (10). |
| [Finding](#finding) | [Recurrence lattice](../../claims/Yin_C_G1004_v15.md#lattice) | I checked (11), saturation, both lengths, the least slope, (12) and the sum proving (2). |
| [Finding](#finding) | [Dependence](../../claims/Yin_C_G1004_v15.md#dependence) | I checked the singular value and prime bounds in (3) and the order and degrees of the resulting equation. |
| [Finding](#finding) | [Record estimates](../../claims/Yin_C_G1004_v15.md#records) | I checked the record assumptions, (4), the exact first-order volume and the error in (5). |
| [Finding](#finding) | [Dense family](../../claims/Yin_C_G1004_v15.md#family) | I checked simplicity, reciprocity, degree, coefficients, root moduli and the three prediction ranges. |
| [Finding](#finding) | [Cofactor argument](../../claims/Yin_C_G1004_v15.md#cofactors) | I checked block ordering, (13), the kernel normalization, the endpoint shift and (14). |
| [Finding](#finding) | [Rate](../../claims/Yin_C_G1004_v15.md#rate) | I checked the scaling of the norm and both limiting exponents in (6). |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G1004_v15.md#limits) | I checked the unweighted basis and the conditional contradiction for every fixed positive $\eta$. |
| [Finding](#finding) | [C1004 v10](../../claims/Yin_C_G1004_v10.md#statement) | I compared the moving initial index in (1) as context only. |
| [Finding](#finding) | [C1004 v11](../../claims/Yin_C_G1004_v11.md#minors) | I compared the fixed column count and vanishing of integer minors as context only. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the complementary Gram identity for monic moduli including repeated roots. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the minimum over multipliers with constant term one and the ratio in (9). |
| [Finding](#finding) | [C933 v183](../../claims/Yin_C_G0933_v183.md#statement) | I matched the reflected pairs, conjugate constraints, energy and constants in (3). |
| [Finding](#finding) | [C933 v183](../../claims/Yin_C_G0933_v183.md#length) | I checked the length comparison and the near-minimizing interior list at parameter $d$. |
| [Finding](#finding) | [C1007 v1](../../claims/Yin_C_G1007_v1.md#derivative) | I checked the positive real part tail argument on the displaced list. |
| [Finding](#finding) | [C904 v338](../../claims/Yin_C_G0904_v338.md#compression) | I checked the analytic normalization in (3) and its extension to the full initial interval and all orders. |
| [Finding](#finding) | [C986 v1](../../claims/Yin_C_G0986_v1.md#count) | I checked the initial-state parametrization and its use for reducible moduli. |
| [Finding](#finding) | [C933 v86](../../claims/Yin_C_G0933_v86.md#sources) | I checked the basis orientation and index formula for Fuk19, Spring 2019, §1.2, Theorems 1.2.5–1.2.6, pp. 6–8. |
| [Finding](#finding) | [C986 v2](../../claims/Yin_C_G0986_v2.md#statement) | I checked the log covolume per rank and the recurrence hypotheses. |
| [Finding](#finding) | [C986 v2](../../claims/Yin_C_G0986_v2.md#spread) | I checked which rank belongs to the first filtration factor. |
| [Finding](#finding) | [C986 v2](../../claims/Yin_C_G0986_v2.md#restriction) | I checked the first inequality in (3) with source length $3d$ and target length $2d+e$. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | I checked the sign of the slope and the primitive quotient metric. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#filtration) | I checked the lower polygon bound for arbitrary rank sublattices. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness among all integer competitors, reciprocity and the relative norm argument. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#statement) | I checked the hypotheses and the two bounds in (1) on shrinking records. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#linear) | I checked the factor $1/512$ in the lower estimate used by C933 v186. |
| [Finding](#finding) | [C345 v989](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) at width $d$ for the upper estimate used by C933 v186. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#statement) | I matched the polynomial in part D with the input to the dense construction. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | I checked only the irreducible Salem input used in the control. |
| [Finding](#finding) | [C345 v291](../../claims/Yin_C_G0345_v291.md#benchmark-proof) | I checked the trace identity, root intervals and simplicity for this polynomial. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, Haar normalization and leading coefficient in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and boundary zeros in the TIFR electronic edition, Part I, §1.2, (1.2). |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked the transpose convention and all-minors expansion in arXiv v3, (1) on p. 1 and Corollary 8 on p. 16. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 as used by C933 v35. |
| [Finding](#finding) | [MS26](../literature/MS26/Yin_U001.md#ms26-u001) | I checked the recorded Lehmer factor in the inspection of arXiv v1, Table 1, p. 3, underlying C226. |
