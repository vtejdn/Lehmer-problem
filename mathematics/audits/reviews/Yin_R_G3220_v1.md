---
author: Yin
---

# Independent review of additive translations and packing in orders

## Finding

I found no mathematical gap in the complete working [C1023 v5](../../claims/Yin_C_G1023_v5.md#statement), including (1) through (12) and the stated limitations.
The common packing hypothesis on strict records suffices for (4) and the uniform bound on the normalized smoothed sums.
The hypothesis remains open, and the examples in (5) rule out its extension to the indicated larger class.
This finding concerns the intermediate Claim alone and gives no Task verdict.

At 2027-01-01T07:56 UTC I reviewed the full file for Sheng Yin in a fresh isolated Codex context delegated by the responsible main agent.
The SHA-256 of the entire working file was `745B78DFC6BAB8C94B02658478ECF824675ADBBF46E17FE3D8F1A18F29593BA7`.
I had no role in developing or repairing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its local inputs before consulting prior decisions or review conclusions.
I received no development dialogue or author defense.
I then checked the six fixed Claim decisions, their relevant review findings and the cited source evidence at the interfaces below.

### Normalizations and smoothing

With Haar probability, removing the zeros at the origin preserves the integral.
The centered Jensen formula adds $\log(1/|\beta|)$ for each interior zero of the remaining polynomial to the logarithm of its absolute constant term.
Boundary logarithms are integrable and contribute zero correction.
This gives the total $m(P)$ with $\log|a|$ and multiplicities, including the empty sum for a constant.
For $x\ne0$ the height convention gives $d h_{\rm W}(x)=[K:\mathbb Q(x)]m(P_x)$ for the primitive minimal polynomial.
For an order element all finite contributions vanish, and $2\log^+r\le(r^2-1)_+$ gives $2d h_{\rm W}(x)\le D(x)$.

The powers of a separating element of the order have an invertible embedding matrix by the Vandermonde determinant.
Its columns lie in the span of the basis columns, and the scaled real and imaginary rows keep full rank.
They count a complex pair twice in both the squared norm and the excess.
Completing the square in each coordinate of variance $v_d=1/(2\pi d^2)$ gives the factor $(1+2sv_d)^{-d/2}$ and Gaussian rate $s/(1+2sv_d)>0$ on this lattice.
This proves convergence also in degree one.
Block orthogonality and Gaussian invariance give both evenness and invariance under the roots of unity of the order.

For (6), if $D(x)\le T$, the expected change in excess is at most $2\sqrt{(d+T)/(2\pi d)}+1/(2\pi d)$ by Cauchy–Schwarz.
Convexity and monotonic decrease of the exponential give the stated uniform lower bound.
On the initially expanding blocks, bounding the cross term below by $-\|y_v\|^2/d-d\|Z_v\|^2$ loses at most $\sum_v b_v/d=1$ from the thresholds.
The Gaussian moment of the remaining loss is $(1-s(d-1)/(\pi d^2))^{-d/2}$, bounded for large $d$ at fixed $s$.
The rate $s(1-1/d)$ then dominates $s_0=(s+1)/2$.

In C1023 v2 the normalized distance product over all pairs of $N=\lceil4d\log(2d)\rceil+1$ distinct points of length at most $U$ is at least $e^{-UN(N-1)}$.
Fix an infinite place of degree $g$.
The finite factors are at most one, and the row norm bound gives at most $N^{N/2}$ at every other infinite place before local weighting.
Thus a cell at the chosen place containing $N$ points must have diameter $\eta$ with $\eta^g\ge e^{-2U}N^{-(d-g)/(N-1)}\ge e^{-2U-1}$.
Separate inversion of the exterior points permits $O(e^{2U})$ smaller cells in the two unit balls.
Taking $U=u/2$ gives the count $O(d\log(2d)e^u)$ for $D\le u$.
Consequently the shells in (8) have ratio in the majorant $e^{-(s_0-1)}<1$ and initial exponential $e^{-(s-1)d/32}$.
Absorbing $d\log(2d)$ gives the claimed exponent $(s-1)/64$ uniformly in the field and order.

### Inversion and translations

For three or four signed nonzero integral entries of sum zero, clearing denominators makes $\Delta$ integral even with repetitions.
If $\Delta\ne0$, its absolute norm is at least one.
At each embedding the ratio in the proof is positive, since embeddings are injective.
Subtracting the conjugate sum leaves terms of magnitude $2\sinh t_j$, and multiplying the factors $|u_j|/\max(1,|u_j|)^2$ gives $e^{-t_\sigma}$.
Superadditivity bounds the ratio by $1-e^{-2t_\sigma}$, so $t_\sigma>0$.
The average of $t_\sigma$ equals $2U-d^{-1}\sum_j\log|N(z_j)|\le2U$.
The average logarithm of the ratio is at least $-2U$, while concavity and increase of $\log(1-e^{-2t})$ bound it above by $\log(1-e^{-4U})$.
Thus $X=e^{2U}$ satisfies $X^2-X-1\ge0$.
Each entry from $S$ has height at most $1/32$, so even four give $X\le e^{1/4}<\varphi$.
This proves the inversion step for every required sign pattern without a unit assumption.

For a common sum $h\ne0$, the reciprocal identity gives $h/(ab)=h/(ce)$, hence the same product and the same quadratic with multiplicities.
The correspondence $x\mapsto(x+h,-x)$ counts a diagonal pair once and each other pair twice.
Outside these pairs the two possible large entries contribute at most twice (8) by translation and $f\le1$, independently of $h$.
The distinct omitted indices $0,-h$ contribute exactly $2f(0)f(h)$.
The cancellation of $h$ explains the exclusion of zero shift.

For $h\in S\cap R^\times$, inversion of $x+h-y=0$ forces $y^2=xh$ and hence $(x/h)^2+x/h+1=0$.
The inverse of $h$ in the order puts this primitive cube root in $R$.
Conversely each of the two roots gives $x=\omega h$ and $y=-\omega^2h$, with both weights equal to $f(h)$.
Their squares exchange the two choices, proving the dichotomy in (2).

### Both packing restrictions and the conditional conclusions

The squared triangle bound gives $Q(x,y)\le2D(x)+2D(y)$ for the common angle, and phase reversal gives symmetry.
For units with $D(x),D(y)\le T$ and nontorsion quotient, each $z=\pm x/y$ has infinite order and height at most $T/d$ by inversion and subadditivity.
In C345 v730 the auxiliary product has exponent $m(m-1)/2$ at $\Phi_1$ and degree $m(m^2-1)/6$.
The unit circle Vandermonde bound $m^{m/2}$ extends by reversal with this degree charge.
The other finite deficits are nonnegative, so isolating $\Phi_1$ and multiplying by $d$ gives $d\log m/(m-1)+(m+1)T/3$ as an upper bound on $\log|N(1-z)|$.
This uses the original field degree even for a proper subfield, and $|N(y)|=1$ removes the denominator.
For $X=\sqrt{d\log d}$ and $m=1+\lceil X\rceil$, the bounds $m\le2d$, $m-1\ge X$ and $m+1\le4X$ apply already at $d=2$.
The resulting $(2+4T/3)X$ suffices for both signs in (3).

The coefficient bound $2\binom ji$ at measure at most $\log2$ gives attainment through every bounded degree.
For any $0<m(F)<\log\theta_0$, the first minimum at most $m(F)$ occurs after degree zero and is a strict decrease.
The strict bound $m(P)<\log2$ forces unit content and absolute leading coefficient one.
Removing a zero root or taking a proper factor of positive measure would contradict the strict decrease.
The nonzero constant coefficient has modulus less than two, so the chosen monic minimizer gives a unit in its own order.
Smyth's strict threshold applies to this irreducible polynomial and gives inverse pairing without fixed points.

For the single root supplied for each record, summing the exponential increments of the positive logarithmic radii bounds $D(\alpha^j)$ below by $2j\mu$ and above by $e^{2j\mu}-1$.
The product of one plus each increment equals $e^{2j\mu}$ and includes only nonnegative cross terms.
The same powers from zero through $J$ therefore meet both restrictions simultaneously.
An expanding conjugate excludes torsion quotients between distinct indices and separates all $J+1$ orbits of size $w_R$.
Equation (6) bounds their total contribution below by a positive constant times $w_R(J+1)$.
Since $\log(1+T)/(2\mu)<J+1\le H$, the asserted lower bound follows for records and then for all positive measures by the first decrease and the cutoff.

For the smoothed count, C1023 v2 uses minimal length $\lambda=\mu$ since every nontorsion field element has a primitive minimal polynomial of degree at most $d$ and positive measure, including elements with denominators.
For an independent pair the rank two product estimate with joint degree at most $d$ gives $\lambda\ell_K(x)\ge c_{\rm prod}(2)d/\log^{212}(3d)$.
In a dependent pair write $x^a=\zeta\alpha^b$ with $a>0$, $\gcd(a,b)=1$ and $\zeta$ torsion.
Choosing $br+at=1$ gives $(x^r\alpha^t)^a=\zeta^r\alpha$ and hence length $\lambda/a$ for $x^r\alpha^t$, forcing $a=1$ by minimality.
Multiplication by $\alpha^{-j}$ recovers exactly the roots of unity in the order from each power coset.
The bound on the complement in (3) of v2 at $s_0$ decays with exponent $-2(s_0-1)L$, where $L\ge c\sqrt d/\log^{106}(3d)$ dominates $\log d$ eventually.
By (4) of v5 the main term is bounded by $1+2\sum_{j\ge1}e^{-2s_0j\mu}$ with $\mu$ uniformly positive.
Equation (7), the bounded zero term and finiteness of the remaining records in bounded degree give the claimed bound on $B(d^{-2})/w_R$.

### Powers of one root and the two control families

For $n=2^k\ge2$ the shift by one is Eisenstein at two since the reduction is $X^{2n}$ and the constant term is $-2$.
In the factorization of C147 v179 the product of the two positive factors decreases to its first crossing with $3x^{2n}$, and the reverse triangle inequalities exclude roots of smaller modulus.
Equality in the reverse triangle inequalities on its circle requires both powers $n-1,n+1$ to have zero phase.
These exponents are coprime, giving a unique smallest root in modulus and by inversion a unique largest one.
Transitivity would transport any collision of positive powers of distinct conjugates to a collision involving the largest one.
This proves full degree for every positive power, and the real embedding gives $w_{R_n}=2$.
The exterior root satisfies $\alpha_n^{n-1}<4$, giving the two-sided logarithmic radius bound by inversion.
Reciprocity and the first nonconstant degree $n-1$ in $P_n$ give (10) by the logarithmic derivative.

For $1\le q=p-j\le L$ the squared distance at phase displacement $\delta_\beta$ is $(u+v)^2-4uv\sin^2(\delta_\beta/2)$.
With $a=L\log4/(n-1)\le1$, positive excess is at most $8e^2a$ and requires $\sin^2(\delta_\beta/2)<2e^4a$.
The sine lower bound and $n/(n-1)\le2$ give exactly the radius in (11).
The floor defining $M$ keeps that radius at most $\pi/M$ and gives $M\asymp\sqrt{n/L}$ uniformly for large $n$.
Since $Mq\le(\pi/b)\sqrt{nL}=O(n^{2/3})<n-1$ eventually, subtracting the vanishing trace for every $1\le m<M$ costs at most $4mq\log4/(n-1)$ in the normalized mean.
This proves (12).

The Fejér expansion at index $M-1$ has constant coefficient one and average at most $1+O(M^2q/n)=O(1)$ for every common angle.
For $0<|t|\le\pi/M$ the numerator of the sine quotient is at least $(M|t|/\pi)^2$ and the denominator is at most $M(|t|/2)^2$.
The kernel is nonnegative everywhere and at least $4M/\pi^2$ on the entire arc, including its center where it equals $M$.
At most $O(n/M)$ embeddings can contribute, and multiplying by $O(L/n)$ gives $O(L^{3/2}/\sqrt n)$ before taking the supremum.
For the finitely many smaller $n$ the triangle bound is uniform in the angle.
Factoring out the unit $\alpha_n^j$ and interchanging the two products leaves $q$ evaluations at $\zeta^q=\mp1$, each of modulus at most six.
Both norms are nonzero integers since $\alpha_n>1$.
Thus for all sufficiently large $n$ one and the same set of $L+1$ powers works for $L=\lfloor c_Tn^{1/3}\rfloor$ with $Cc_T^{3/2}\le4T$ and $0<c_T\le1$.
The logarithmic norm bound is $o(\sqrt{2n\log(2n)})$, and the maximum of $Q$ tends to zero when $L=o(n^{1/3})$.

For the measure limit in C147 v179, the damped logarithms have a constant upper bound and an integrable lower bound by $|1-re^{iw}|^2\ge r|1-e^{iw}|^2$ for $1/2\le r<1$ and logarithmic integrability at the zeros of the analytic boundary factors.
Periodicity keeps only frequencies $n\ell$.
For the two perturbed phases the second derivative stays away from zero near $0,\pi$ and the first derivative stays away from zero elsewhere.
Removing intervals where the first derivative has magnitude at most $(n\ell)^{-1/2}$ and integrating by parts on the remaining pieces gives the uniform $O((n\ell)^{-1/2})$ bound.
The correction is $O(n^{-3/2}\sum_{\ell\ge1}\ell^{-3/2})$, sufficient for $\mu_n\to\log2$.
Thus (7) and $D(\alpha_n^j)\ge2j\mu_n$ give a bounded geometric majorant for the nonnegative powers even as $D(\alpha_n^L)$ diverges at the stated fixed positive $c_T$.
The estimate covers those powers only, and the limiting measure exceeds the record cutoff.

For $d=2^k$ the odd powers of a primitive $2d$-th root give all $d$ embeddings.
Orthogonality of their geometric sums gives $\|\iota x\|^2=d\sum_l m_l^2$ in the power basis.
The $2d$ signed coordinate vectors are precisely the roots of unity, and every other nonzero vector has $D\ge d$.
This group has no element of order three, so (2) gives zero main term for every shift in $S$.
With $q=e^{-s_0d}$ the normalized upper comparison in v1 is at most $\exp(2dq/(1-q))/(1-q)=1+O_s(dq)$.
Removing the exact torsion contribution of one before applying (7) to the rest gives $(B(d^{-2})-f(0))/w_R=f(1)+O_s(de^{-s_0d})$.
Its positive lower bound and $f(0)\le1$ yield growth proportional to $d$ before normalization.
The estimate at each nonzero shift leaves the number of shifts carrying appreciable weight uncontrolled.

### Source evidence and review scope

The local source evidence suffices for the stated uses.
I used the recorded primary inspections at the cited editions and passages, without a new audit of the original papers.
Den09 supplies the integral, Hay59 supplies the centered formula with the boundary argument, and BGH21 supplies the degree normalization that avoids the height issue in Den09.
The BZ97 attribution uses the integer zero and $\log H=h_{\rm W}$.
The candidate proves the required integral cases locally and derives the kernel estimates from the DTU17 convention.
I accepted Smy71 at its strict threshold, Mil22 for the cyclotomic degree and AD99 Theorem 1.6 for two independent coordinates at the recorded statement scopes.
The determinant proof in v2 also avoids the ambiguous sentence about positive rationals in LM04.
The earlier findings listed below served to check coverage of the fixed inputs after my own mathematical checks.
For v1 and v2 of C1023 the bytes preceding the assessment history with the separating blank line removed reproduce the working hashes in those findings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v5 context](../../claims/Yin_C_G1023_v5.md#origin) | I distinguished the two earlier counts from the question about translations. |
| [Finding](#finding) | [C1023 v5 statement](../../claims/Yin_C_G1023_v5.md#statement) | I checked the total measure, embedding weights, domains, uniformity and quantifiers in (1) through (5). |
| [Finding](#finding) | [C1023 v5 smoothing](../../claims/Yin_C_G1023_v5.md#smoothing) | I checked Gaussian convergence, torsion symmetry, (6), (7) and the uniform tail in (8). |
| [Finding](#finding) | [C1023 v5 inversion](../../claims/Yin_C_G1023_v5.md#inversion) | I checked the cleared norm and concavity proof of (9) for signed triples and quadruples. |
| [Finding](#finding) | [C1023 v5 translations](../../claims/Yin_C_G1023_v5.md#overlap) | I checked uniqueness with repetition, the omitted indices, the two tails and both cube root cases. |
| [Finding](#finding) | [C1023 v5 packing](../../claims/Yin_C_G1023_v5.md#packing) | I checked both signs, the common power set, the floor, the record reduction and the smoothed bound under the hypothesis. |
| [Finding](#finding) | [C1023 v5 phase count](../../claims/Yin_C_G1023_v5.md#arcs) | I checked (10) through (12), the kernel scale, the frequency range and uniformity before taking the supremum. |
| [Finding](#finding) | [C1023 v5 norms and weights](../../claims/Yin_C_G1023_v5.md#norms) | I checked the resultant signs, simultaneous growth range, smaller scale limit and geometric series. |
| [Finding](#finding) | [C1023 v5 torsion normalization](../../claims/Yin_C_G1023_v5.md#cyclotomic) | I checked the exact small set, absence of triangles and the error after removing torsion. |
| [Finding](#finding) | [C1023 v5 limits](../../claims/Yin_C_G1023_v5.md#limits) | I checked the distinction between individual shifts, power weights and the open packing bound on records. |
| [Finding](#finding) | [C1023 v1 coordinates](../../claims/Yin_C_G1023_v1.md#statement) | I matched the real and complex blocks and the nonzero sum divided by the order torsion count. |
| [Finding](#finding) | [C1023 v1 lattice](../../claims/Yin_C_G1023_v1.md#lattice) | I checked the integral basis argument giving a full lattice and finite torsion. |
| [Finding](#finding) | [C1023 v1 powers](../../claims/Yin_C_G1023_v1.md#powers) | I checked both bounds on the excess in (1), disjoint torsion orbits and the first strict decrease. |
| [Finding](#finding) | [C1023 v1 reciprocal examples](../../claims/Yin_C_G1023_v1.md#shallow) | I matched the family, its range and the geometric comparison for powers. |
| [Finding](#finding) | [C1023 v1 cyclotomic comparison](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the integral coordinates, orthogonality and the remainder in (4) at the reduced rate. |
| [Finding](#finding) | [C1023 v2 height lengths](../../claims/Yin_C_G1023_v2.md#statement) | I checked the ambient degree factor and the definitions of the separation parameters. |
| [Finding](#finding) | [C1023 v2 order sums](../../claims/Yin_C_G1023_v2.md#orders) | I matched (3) to the order generated by the selected record root and the fixed rate above one. |
| [Finding](#finding) | [C1023 v2 count](../../claims/Yin_C_G1023_v2.md#count) | I checked the normalized Vandermonde bound and cell count at length at most half the excess cutoff. |
| [Finding](#finding) | [C1023 v2 separation](../../claims/Yin_C_G1023_v2.md#direction) | I checked the rank two exponent and the coprime exponent argument for dependence. |
| [Finding](#finding) | [C1023 v2 tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked the integral height inequality, order intersection and complementary shell estimate. |
| [Finding](#finding) | [C1023 v2 gap implication](../../claims/Yin_C_G1023_v2.md#gap) | I used the positive lower bound to control both the power series and its remainder. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and strict decrease over all integer polynomials and the reciprocal unit conclusion below the cutoff. |
| [Finding](#finding) | [C904 v272 height argument](../../claims/Yin_C_G0904_v272.md#height) | I checked the hyperbolic sine bound and the mean inequality adapted to integral entries. |
| [Finding](#finding) | [C904 v272 reciprocal sum](../../claims/Yin_C_G0904_v272.md#reciprocal) | I checked the equal pair sums identity with a nonzero common sum. |
| [Finding](#finding) | [C345 v730 norm inequality](../../claims/Yin_C_G0345_v730.md#statement) | I checked the coefficient of the first cyclotomic deficit in (1) for both nontorsion units. |
| [Finding](#finding) | [C345 v730 auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the degree, determinant, finite signs and the norm with ambient multiplicity. |
| [Finding](#finding) | [C147 v179 family](../../claims/Yin_C_G0147_v179.md#family) | I checked irreducibility, the extremal root, all power degrees and the radius bound. |
| [Finding](#finding) | [C147 v179 power sums](../../claims/Yin_C_G0147_v179.md#windows) | I used the exact initial vanishing from the logarithmic derivative. |
| [Finding](#finding) | [C147 v179 limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the damped series and uniform estimate sufficient for convergence of the logarithmic measure. |
| [Finding](#finding) | [Den09 v1 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I matched Section 1 on pages 1–2 to natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction after removal of monomial factors. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor in the reported normalization issue. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) and the integrable boundary zeros. |
| [Finding](#finding) | [BGH21 v5 height](../literature/BGH21/Yin_U001.md#normalization) | I matched Section 2 on page 4 to local weights and the leading coefficient. |
| [Finding](#finding) | [BZ97 Corollary 2.1](../literature/BZ97/readme.md#sum) | I checked the zero sum specialization on page 105 with the height convention on page 103. |
| [Finding](#finding) | [DTU17 v3 kernel](../literature/DTU17/readme.md#edition) | I matched the index on page 15 to the normalized square of the sum of $M$ terms in radians. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10 for a primitive root of order twice a power of two. |
| [Finding](#finding) | [AD99 inspection](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published edition and the scope of the inspected Theorem 1.6. |
| [Finding](#finding) | [AD99 product bound](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I matched the height product and joint degree to the separation argument in v2. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the agreement of the total measure and primitive polynomial convention used in v2. |
| [Finding](#finding) | [LM04 Theorem 1](../literature/LM04/Yin_U001.md#lm04-u001) | I checked the unshifted counting comparison with the height threshold $\exp(u/(2d))$. |
| [Finding](#finding) | [LM04 determinant](../literature/LM04/Yin_U001.md#vandermonde) | I checked the determinant method underlying the partition in v2. |
| [Finding](#finding) | [LM04 qualification](../literature/LM04/Yin_U001.md#rational) | I checked why the sentence on page 277 has no bearing on the local proof. |
| [Finding](#finding) | [R3204 v1](Yin_R_G3204_v1.md#finding) | I checked the v1 coverage of the lattice, the reciprocal family and the cyclotomic count. |
| [Finding](#finding) | [R3209 v1](Yin_R_G3209_v1.md#finding) | I checked the v1 coverage of powers, the record reduction and both control families. |
| [Finding](#finding) | [R3206 v1](Yin_R_G3206_v1.md#finding) | I checked the v2 coverage of the height normalization, order intersection and gap implication. |
| [Finding](#finding) | [R3207 v1](Yin_R_G3207_v1.md#finding) | I checked the v2 coverage of the partition, separation, tail and normalized bound. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the portion on C933 v35 concerning attainment and reciprocity of records. |
| [Finding](#finding) | [R2182 v1](Yin_R_G2182_v1.md#finding) | I checked the portion on C904 v272 concerning the reciprocal identity, height estimate and BZ97 attribution. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I checked the portion on C345 v730 concerning the auxiliary polynomial and complete norm. |
| [Finding](#finding) | [R1436 v1](Yin_R_G1436_v1.md#finding) | I checked the portion on C147 v179 concerning the family, power sums and convergence estimate. |
