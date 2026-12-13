---
author: Yin
---

# Independent review of consecutive Taylor blocks and earlier Euler orders in C917 v82

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(7) and the stated applications at their exact scopes.**
I found no mathematical gap in the [fixed candidate](../../claims/Yin_C_G0917_v82.md#statement), lines 1–150, SHA-256 `153B97071606DAC882B287AA1B1C03DEADECCEAB07FD7432E568AD9B5FC2DDC9`.
The two blocks use a single volume of the actual derivative.
The two conclusions in (6) use different information about the earlier roots, and the second requires the full grids in this argument.
This finding makes no adoption decision and gives no completion verdict on [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

At 2026-12-13T02:55 UTC I reviewed this proof as a separate Codex agent for Sheng Yin, the record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I formed my findings from the proof and its necessary mathematical inputs before consulting prior findings.
I checked the dependency arguments below directly, including the parts of v81 used here.

### First difference, extrapolation and (3)

All series in the logarithmic difference have constant term one before taking logarithms.
Thus \(G/H=1+cz^n+O(z^{n+1})\), and \(F-R\) begins with \((nc/t)z^n\).
The finite divisor and \(H(0)=1\) determine \(H=\prod_{x\in Z}(1-z/x)^{m_x}\) for \(m_x=\operatorname{ord}_x H\), including negative and zero values.
Indeed the quotient has no finite zero or pole and is constant.
For \(k\ge1\) this gives \([z^k]R=-\sum_x m_x\bar x^k/t\) since \(x^{-1}=\bar x\).
The positive starting index matters because the formula need not hold at zero.

For a start \(s\ge1\) take \(v_x=-m_x\bar x^s/t\).
The consecutive vectors are \(Uv,U_+v\), where \(U=V_l^*\) and stacking \(U\) above \(U_+\) gives \(V_{2l}^*\) in v80.
Distinct nodes and \(l\ge r\) give full column rank from the first \(r\) rows.
With \(A=U^*U\) this yields \(EU=U_+\) and \(EE^*=U_+A^{-1}U_+^*\).
For \(B=U_+A^{-1/2}\) and each \(\lambda>0\), \(B\) maps the \(\lambda\)-eigenspace of \(B^*B\) onto that of \(BB^*\) with inverse \(B^*/\lambda\).
The remaining zero eigenvalues give factors one, so
\[
 \det(I_l+EE^*)=\det(I_r+B^*B)
 =\det\!\left(A^{-1/2}(A+U_+^*U_+)A^{-1/2}\right)
 =\Delta_{2l}/\Delta_l .
\]
This checks (3) including \(l=r>0\).
For \(r=0\), \(H=1\), \(E=0\) and both determinants are one.

### Triangular block and (4)

Column \(j\) of \(D\) starts at \(s=n-l-j\).
All its indices lie in \([n-2l+1,n-1]\), strictly positive even at \(2l=n\).
These coefficients of \(F\) agree with \(R\), so extrapolation gives the \(R\) column starting at \(n-j\).
Consequently \((C-ED)_{ij}=[z^{n+i-j}]\left(F-R\right)\), zero for \(i<j\) with diagonal \(nc/t\).
In particular the complex determinant is exactly \((nc/t)^l\).

Write \(N=n+l\).
The stack in (4) selects columns \(0,\ldots,l-1\) of \(T_N(F)\) and, in that order, rows \(n,\ldots,N-1\) followed by \(n-l,\ldots,n-1\).
The rows are distinct and the stack uses ordinary transposes.
The coordinate inclusion and the row projection with permutation both have \(l\)-th exterior norm one.
In singular vector bases the exterior map acts by products of \(l\) singular values, with largest product \(\prod_{j\le l}s_j(T_N(F))\).
For the wide matrix \([I_l,-E]\) that product uses every row singular value and equals \(\sqrt{\det(I_l+EE^*)}\).
Submultiplicativity gives the first inequality of (4).
The volume of \(C_N(F,1)\) is \(\prod_{j\le N}\sqrt{1+s_j(T_N(F))^2}\), which bounds the selected product even for singular \(T_N(F)\).
This gives the second inequality with a single \(g_N(F)\) and no count of minors.

### Height input and (1)–(2)

For [v79 (4)](../../claims/Yin_C_G0917_v79.md#actual) differentiation gives \(F=(\partial\log X-\partial\log Y)/(bt)\).
A root \(\rho\) contributes \(z/(z-\rho)\) before signs, repetitions and scaling.
Taking each actual pole once gives \(F=P/Q\) coprime with \(Q(0)=1\) and \(m(Q)\le M\), since interior depths are counted with multiplicity in \(M\).
In particular \(M\ge0\).
The zero function uses \((0,1)\).

For \(J(w)=(1+w)/(1-w)\) the two expressions for the root term are \((1-J(z/\rho))/2\) outside or on the circle and \((1+J(\rho/z))/2\) inside.
On the circle the latter kernel is the conjugate of \(J(\bar\rho z)\).
The four unsigned sums split by polynomial and side have nonnegative real part in the disk since \(\Re J(w)=(1-|w|^2)/|1-w|^2\).
Together with the absolute constant their values at zero sum to
\[
 \frac{\deg X+\deg Y+|\deg X-\deg Y|}{2bt}\le V/t .
\]
Write \(Z_i\) for the five groups before signs and conjugations.
Cauchy–Schwarz and nonnegative real parts give \(1+|F|^2\le1+5\sum_i|Z_i|^2\le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2\) almost everywhere.
Each \(1+\sqrt5 Z_i\) has no open-disk zero or pole.
Subtracting the polynomial Jensen formulas bounds its mean log modulus by \(\sqrt5 Z_i(0)\), with integrable boundary singularities of zero depth.
Factoring \(|Q|\) from the pair norm gives \(h_2(P,Q)\le M+\sqrt5 V/t\).

The [upper estimate of v77](../../claims/Yin_C_G0917_v77.md#corner) holds for every \(N\ge1\).
At power one in [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) the positive Laurent polynomial with values \(|P|^2+|Q|^2\) has reciprocal conjugate root pairs after clearing its pole.
Taking the exterior roots with multiplicities and adjusting the positive scale gives a factor \(L\) zero-free on the closed disk, with \(\log|L(0)|=h_2(P,Q)\).
Constant data use a constant factor.
Orthogonality and truncation make \(C_N(P/L,Q/L)\) a contraction.
The triangular factors in
\[
 C_N(F,1)T_N(Q)=C_N(P,Q)=C_N(P/L,Q/L)T_N(L)
\]
have determinant moduli one and \(|L(0)|^N\), respectively.
Thus \(g_N(F)\le N\epsilon(t)\) without a length condition involving the degrees of \(P,Q\).

Taking logs of (4), dividing by \(l\) and inserting (3) proves (1).
For \(l=\lfloor n/2\rfloor\) we have \(l\ge1\), \(n\le2l+1\) and \((n+l)/l\le4\), including \(n=2,3\).
Use \(t=W\ge1\), \(V/W\le1\) and the upper side of v80 (4) at \(m=l\) when \(l\ge2r\).
This gives exactly (2).
No integrality of \(H\), bound on its multiplicities or lower bound for \(|c|\) enters either finite estimate.

### Angular comparison from v80

The arcs are half-open modulo one, in turns, with integer \(1\le k\le r\), length \(k/l\) and at least \(k\) distinct nodes.
Only disjoint families contribute, so \(\sum k\le r\) regardless of excess nodes.
There is no gap or cluster separation hypothesis.

I checked the constant \(15\) by following [grid completion](../../claims/Yin_C_G0917_v80.md#grid) and [divided differences](../../claims/Yin_C_G0917_v80.md#differences).
For \(l\ge2r>0\) the rotated grid can avoid the nodes with \(\prod_i|z_i^l-e(l\theta)|\ge1\) by the unit modulus of the constant coefficient.
An unused predecessor was available throughout the forward assignments.
Hence each run of \(k\) occupied positions puts its \(k\) assigned nodes strictly between that predecessor and the last position, including across the cut.
This gives \(r\le K=\sum k^2\le\mathcal P_l(Z)\).
Appending the unused rows costs at most \(l^{(l-r)/2}\) in volume, and the full grid volume is \(l^{l/2}\).

In the ratio of square Vandermonde determinants, differentiation at each grid root supplies \(l\).
For different runs the cyclic order is \(z_i,y_i,z_j,y_j\), so the diagonal product dominates \(|z_i-y_j||z_j-y_i|\).
Within one run the grid chord at offset \(d\) is at least \(4d/l\) since \(d<k\le l/2\), and each cross distance is at most \(2\pi k/l\).
Extract the product \(D_*\) of \(l|z_i-z_j|/k\) over all within-run pairs.
The remaining losses per run in the lower estimate have logarithms bounded by \(k^2\) for the \(k/d\) factors, \(2k^2\) for the powers of \(\pi\) and \(2k^2\) for the individual displacements.
Indeed \(\sum_{d=1}^k\log(k/d)\le k\) by integration and \(k\log(2\pi k)\le2k^2\).
This gives \(\sqrt{\Delta_l}\ge l^{r/2}D_*\exp(-5K)\).

At length \(2l\) the divided differences of orders \(j=0,\ldots,k-1\) divide the volume by the within-run distances.
Their generating functions \(w^j/\prod_{i=1}^{j+1}(1-x_iw)\) give row norms at most \(\sqrt{2l}\binom{2l}{j}\) by coefficient counting.
Using \(\prod_{j<k}j!=\prod_{p<q}(q-p)\) for positions \(1,\ldots,k\) leaves cost at most \(k^2+\binom k2\log2\le2k^2\) after extracting \((l/k)^{\binom k2}\).
Restoring the distances gives \(\sqrt{\Delta_{2l}}\le(2l)^{r/2}D_*\exp(2K)\).
The same \(D_*>0\) cancels even with arbitrarily close distinct nodes.
Squaring gives \(r\log2+14K\le15\mathcal P_l(Z)\) as the upper bound for the log ratio.
For \(r=0\) both sides vanish.

### Full grids, signed exponents and (5)–(6)

In [v22](../../claims/Yin_C_G0917_v22.md#euler) division by the previously fixed factors preserves integrality for either sign of each exponent.
The negative of the next residual coefficient determines the exponent uniquely, with only finitely many factors affecting each degree.
At an occupied \(n\), \(G/H=1-e_nz^n+O(z^{n+1})\), hence \(c=-e_n\) and \(|c|\ge1\).
At a primitive \(d\)-th root the signed order of \(H\) is \(\sum_{j<n,\ d\mid j}e_j\).
Its vanishing removes that node from the divisor but permits keeping it in \(Z\).
For the full union \(a\le r\le S\), since distinct orders have disjoint primitive sets and a grid of order \(q\) has \(q\) nodes.

For \(1\le r\le l\) the [discriminant argument of v81](../../claims/Yin_C_G0917_v81.md#discriminant) applies to these full grids.
At a step adjoining \(z^q-1\) to a monic lcm \(A\), put \(J=\gcd(A,z^q-1)\) monic and \(C=(z^q-1)/J\), of degree \(k\).
The factors are integral by monic division into primitive root sets.
For the product \(D\) of squared pair distances, the extra cross product between \(A/J\) and \(C\) has modulus at least one since multiplication by \(C\) modulo \(A/J\) has nonzero integer determinant.
Thus
\[
  D(AC)/D(A)\ge D(z^q-1)/D(J)\ge q^q/q^{q-k}=q^k .
\]
Differentiation gives the numerator and the square Vandermonde row norms bound the denominator.
This includes empty factors and \(k=0\).
Summing over \(a\) steps with \(\sum k=r\) and using convexity including \(0\log0=0\) gives \(\log\Delta_r\ge\sum k\log k\ge r\log(r/a)\).

At length \(j\ge r\), the nonconstant coefficient constraint for a vanishing polynomial with constant one uses \(U=\operatorname{diag}(z_i)V_j\).
The least squared norm is \(1+\mathbf1^*(UU^*)^{-1}\mathbf1=\Delta_{j+1}/\Delta_j\) by the orthogonal solution and adjoining the constant column.
Thus \(\Delta_l\ge\Delta_r\), also immediate by adding positive semidefinite column products.
The upper Gram bound \(\Delta_{2l}\le(2l)^r\) now gives (5) from (1), including \(r=l\) without the angular restriction \(l\ge2r\).
When \(a=r=0\) the ratio in (1) is one and no logarithm of \(a\) is taken.

Put \(L_n=\log(n/W)\to\infty\) and \(K_n=4(M+\sqrt5)=O(1)\).
Then \(n\to\infty\), \(2l/n\to1\), and \(r=o(n)\) gives \(l\ge2r\) eventually.
An empty prefix would force \(L_n\le K_n\), so eventually \(a>0\).
Using \(|e_n|\ge1\) and \(x\log(1/x)\le1/e\) for \(x=r/(2l)\) gives
\[
 \frac{\mathcal P_l(Z)}{nL_n}\ge\frac{2l}{15n}\left(1-\frac{K_n}{L_n}\right),
 \qquad
 \frac{r\log a}{nL_n}\ge\frac{2l}{n}\left(1-\frac{K_n+1/e}{L_n}\right).
\]
These simultaneous bounds give (6), and \(r/n\to0\) forces \(\log a/L_n\to\infty\).
The first bound applies afresh to the surviving nodes alone if their own count is \(o(n)\), even without sparsity of the full union.
The successive lcm estimate used for the second bound does not follow by deleting canceled nodes.

### Arithmetic progressions and (7)

For the complete progression \(q_j=q_0+hj\), \(0\le j<a\), take \(h>0\) after sorting.
Then \(aR_*\le2S\), so \(S=o(n)\) gives both \(r=o(n)\) and \(l\ge8aR_*\) eventually.
This is the hypothesis on the arc scale in [v81 (6)](../../claims/Yin_C_G0917_v81.md#lines).
I checked that estimate directly.

Lift each arc with \(k\ge2\) to \([\alpha,\alpha+k/l)\), \(0\le\alpha<1\), and represent \(k\) distinct selected points by \(p/q_j\), allowing a numerator to increase by \(q_j\) across zero.
The length is at most \(1/8\).
Spacing gives \(k\le a+Sk/l\), hence \(k\le8a/7\) and \(R_*k/l\le1/7\).
No grid can contribute twice.
The integer pairs \((j,p)\) lie in a sheared rectangle of area \(aR_*k/l\le k/8\).
For \(k\ge3\) a noncollinear hull triangulated with all the points has at least \(k-2\) triangles of area at least \(1/2\), impossible since \((k-2)/2>k/8\).
Two points already specify a line.

Write \((d,u)\) for its primitive direction with \(1\le d<a\).
The strip gives \(|u-\alpha hd|<1\), so \(0\le u\le hd\).
The constant \(v=hdp-uq_j\) is nonzero since the fractions differ, and \(v\equiv-uq_0\bmod h\).
The extreme indices differ by \(sd\) with \(s\ge k-1\), so \(|v|s/(q_-q_+)<k/l\) gives \(|v|\le2R_*^2/l\).
For \(g=\gcd(h,q_0)\), at most \(4R_*^2/(lg)\) nonzero signed multiples of \(g\) are possible.
Each allows at most \(gd+1\le2gd\) values of \(u\) in its residue class modulo \(h/g\), including modulus one.
For fixed \(d,u,v\), \(dp-uj=(v+uq_0)/h\) restricts \(j\) to one class modulo \(d\) and fixes the lifted \(p\).
Disjointness prevents reuse of a pair, so the sum of the counts at this triple is at most \(\lceil a/d\rceil\le2a/d\).
Squaring this bound and summing over at most \(8dR_*^2/l\) triples per \(d\) gives
\[
 \mathcal P_l(Z)\le r+32a^2R_*^2H_a/l ,
\]
where the singleton arcs cost at most \(r\).
For \(a=1\) only singletons occur under this scale condition.

Consequently the angular term of (2) is at most \(15r/(2l)+960 S^2 H_a/l^2\), since \(15\cdot32\cdot4/2=960\).
After division by \(L_n\), the bounded term, the singleton term and the contribution from the one in \(H_a\le1+\log a\) all tend to zero.
Thus \(1-o(1)\le960(n/l)^2 S^2\log a/(n^2 L_n)\), giving (7) with \(960\cdot4=3840\).
In terms of \(S,a\), (6) alone gives a lower bound with \(S/n\) in place of \((S/n)^2\) by \(r\le S\).
The extra factor \(S/n\to0\) makes (7) stronger at this scope.
A sparse selection from a longer progression need not satisfy the index range used in the area and line counts.

For comparison with the actual \(r\) in (6), I also checked that \(r\) is at least a fixed positive fraction of \(S\) here.
This check is independent of the derivation of (7).
Divide all orders by \(g\) first, which divides both \(r\) and \(S\) by \(g\) since the original grids are full inverse images under \(z\mapsto z^g\).
Reuse \(q_j,h,R_*,S,r\) for the reduced data.
Then \(\gcd(q_j,h)=1\), so any two orders have gcd dividing their index difference.
If \(q_j\) has a prime divisor \(p\ge a\), every point shared with earlier grids has numerator divisible by \(p\), costing at most \(q_j/a\) points.
Otherwise the shared points are imprimitive and their number is at most \(\sum_{p\mid q_j}q_j/p\) over prime divisors.
For \(p<a\) the indices with \(p\mid q_j\) occupy at most one class modulo \(p\).
Each suffix of length \(s\) contains at most \(s/p+1\) such indices, so summing the increasing weights by their successive increments gives \(\sum_{j:\,p\mid q_j}q_j\le S/p+R_*\).
Hence \(S-r\le S/a+3S/4+R_* H_a\) using \(\sum_{m\ge2}m^{-2}\le1/4+\int_2^\infty x^{-2}\,dx\).
By (6), \(a\to\infty\), and \(R_*/S\le2/a\), so \(r\ge S/8\) eventually also before rescaling.
Thus (7) even forces \(r\log a/(nL_n)\to\infty\) in this progression regime.

### Original orbit and the comparison with formal examples

For the unrotated pair in [v79](../../claims/Yin_C_G0917_v79.md#powers), use \(b=p^k\), \(p\) prime, \(k\ge1\), and every conjugate of the nontorsion algebraic unit of degree \(d\) and positive total log measure \(\mu\).
Each \(F_j=\prod_\beta(1-\beta^jz)\) is integral by symmetry, has constant one and degree \(d\), and has measure \(j\mu\) even if some powers coincide.
I checked the [v41 application](../../claims/Yin_C_G0917_v41.md#applications) through [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed).
The map raising the full roots to their \(p\)-th powers has integral coefficient polynomials \(c_i^p+pH_i(c)\) by elementary symmetry and reduction modulo \(p\).
It fixes integral vectors modulo \(p\) and raises every positive congruence depth by at least one by binomial expansion.
Iteration and reversal give \(F_{pb}\equiv F_b\bmod p^{k+1}\).
Division in the required orientation gives \(F_{pb}/F_b=1+p^{k+1}Z_0\) for \(Z_0\in z\mathbb Z[[z]]\).
The multiplier of \(Z_0^j\) in the \(b\)-th root has valuation \(j-v_p(j!)\ge1\) for \(j\ge1\), since \(1-ib\) is a unit at \(p\) and \(\sum_{s\ge1}\lfloor j/p^s\rfloor<j\).
At other primes the recursion divides by a unit.
Thus the unique rational-coefficient root with constant one is integral, including at \(p=2\).

The full lists \(X=F_{pb}\), \(Y=F_b\) give \(V=2d/b\) and \(M=(p+1)b\mu\).
The assumptions \(b\to\infty\) and \(M=O(1)\) imply \(\mu\to0^+\).
If \(d\) stayed bounded on a subsequence then each coefficient of the monic minimum would be bounded in absolute value by the corresponding binomial coefficient times \(\exp\mu\).
Finitely many such integral polynomials cannot have positive measures tending to zero.
Thus \(d\to\infty\), and \(n\ge d\) gives \(n/W\ge d/\max(1,2d/b)=\min(d,b/2)\to\infty\).
Neither degree preservation nor the small fixed window of the difference theorem in v41 is needed.
The order must still be occupied and the applicable sparsity condition must hold.

For the comparison in [v81](../../claims/Yin_C_G0917_v81.md#block) take \(t\to\infty\) consecutive orders starting at \(Q=1024Lt\), with \(N=LtQ\) and \(L=\max(2,\lceil(\log t)^{1/4}\rceil)\).
Then \(S=o(N)\) and \(Q+t-1<2Q\le N\), so all primitive nodes survive for arbitrary nonzero signed exponents.
For each reduced \(0\le u/d<1\) with \(d\le t\), the congruence \(uq\equiv-1\bmod d\) supplies at least \(k_d=\lfloor t/d\rfloor\) such nodes with angles \(u/d+1/(dq)\).
They lie in the arcs from \(u/d+1/(d(Q+t))\) of length \(k_d/(128(N+r))\).
Indeed \(k_d\ge t/(2d)\) and \(N+r\le2N\) give length at least \(1/(512dLQ)\), whereas the spread from the left endpoint is at most \(t/(dQ(Q+t))<1/(1024dLQ)\).
The right endpoints precede \(u/d+1/(dt)\), ensuring disjointness up to \(1/1\).
The divisor identity \(\sum_{d\mid j}\varphi(d)=j\) and \(\sum_{j\ge1}j^{-2}\le2\) give \(\sum_{d\le t}\varphi(d)k_d^2\ge t^2H_t/8\).

I checked the lower scale in [v80](../../claims/Yin_C_G0917_v80.md#lower) used only for this comparison.
With total degree \(N+r\), the Jensen disk of radius \(k/(N+r)\) covers each designated chord of length at most \(2\pi k/(128(N+r))\).
For a constant-one admissible polynomial of squared norm \(X_0\), normalizing the norm to one leaves nonconstant squared norm \(1-1/X_0\le\log X_0\).
Translation costs at most \(\exp(2k)\) in squared norm by the Taylor coefficient bounds.
After damping by \(\exp(-3k)\), summing the nonconstant contributions once per count costs at most \(2\log X_0/(\exp(1)-1)\).
The complement cancels the arc length term from \(\log u\le u-1\).
Since \(2\log(128/(2\pi))-3-2\exp(-3)>1+2/(\exp(1)-1)\), the lower estimate gives
\(\log E_N\ge t^2 H_t/(1024(N+r))\ge H_t/(2^{21}L^2)\to\infty\).
The determinant average at \(\lfloor N/2\rfloor\) also dominates this log energy by the successive ratios and nesting of predictor spaces.

In the finite extension \(G=H(1-z^N)\), at least \(N-S\) of the new roots lie outside every old grid.
Each forces a zero of multiplicity at least \(b\) in any \(X\) with \(X/Y=G^b\).
Thus \(V/N\ge1-S/N\) there.
The infinite example is supplied only as a formal germ.
The comparison proves no sparsity for the original orbits, and none of these necessary conditions settles the unrestricted problem.

### Review correspondence and source completeness

After the independent checks I compared [R1607](Yin_R_G1607_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1613](Yin_R_G1613_v1.md#finding) and [R1614](Yin_R_G1614_v1.md#finding) with the selected decisions in [v77](../../claims/Yin_C_G0917_v77.md#decision-finite-taylor-volumes), [v79](../../claims/Yin_C_G0917_v79.md#decision-rational-log-derivative-discrepancy), [v80](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) and [v81](../../claims/Yin_C_G0917_v81.md#decision-consecutive-crowding).
The v77 range clarification and v79 and v80 attributions are consistent with the arguments checked here.
For v81 the four added source lines and assessment leave the mathematics unchanged.
Omitting only those additions in memory reproduced the candidate SHA-256 `64A413B06EB19427C517D2DE17B8B45A65F9875669127FC07CCAADB9884B0CED` of R1614.
The word “pending” in v81 line 13 is stale in light of the v80 decision.
I also compared the specific Euler and powering steps with [R1522](Yin_R_G1522_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding).
These checks use no later C917 argument.

I used the recorded [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 centered formula (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and [DR10 scalar attribution](../literature/DR10/Yin_U001.md#dr10-u001) at the scopes above.
The powering and extraction steps match [MP10, Theorem 1.1(ii), p. 184](../../claims/Yin_C_G0345_v206.md#congruence) at exponent parameter \(k+1\) and the [PS24 witness-one case](../../claims/Yin_C_G0858_v4.md#root-test).
The checked attributions in R1613 and R1614 apply to the square Vandermonde, cyclic quadrilateral, monomial divided differences, positive definite row Gram bounds, monic discriminant and Euler recursion.
In particular the square minor at v82 line 57 uses [Kra99 (2.1)](../../claims/Yin_C_G0917_v80.md#determinant), the row bound at line 117 uses [LS20 (1)](../../claims/Yin_C_G0917_v80.md#differences), and the convention at line 102 agrees with [Sok12](../../claims/Yin_C_G0917_v81.md#prefix) with \(c_q=-e_q\).

**Attribution follow-up.**
For the singular-value steps at lines 71–73 and 85–92 I checked [Joel A. Tropp, *ACM 204: Matrix Analysis*, Caltech CMS Lecture Notes 2022-01, Notation and §2.5, Proposition 2.36, printed p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), Winter 2022, DOI [10.7907/nwsv-df59](https://doi.org/10.7907/nwsv-df59).
The notation gives the rectangular unitary singular value decomposition and the proposition states the distinct-index products for square operators.
It applies directly to \(T_N(F)\).
For the wide map the same calculation in orthonormal wedges of the two singular bases gives zero on products using a kernel vector and the product of all \(l\) positive singular values on the remaining basis wedge.
The fixed candidate has no explicit locator for that classical step.
The reference is available for citation and bibliography follow-up by the responsible author.
I found no unresolved mathematical premise.
I checked the specified passages and project arguments without auditing entire external works or performing proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v82 statement](../../claims/Yin_C_G0917_v82.md#statement) | Entire candidate at the stated hash, all hypotheses, (1)–(7), applications, comparisons and limitations. |
| [Finding](#finding) | [v82 two blocks](../../claims/Yin_C_G0917_v82.md#blocks) | Complete extrapolation, (3), all indices, triangular determinant, (4), height and angular deductions of (1)–(2). |
| [Finding](#finding) | [v82 earlier orders](../../claims/Yin_C_G0917_v82.md#orders) | Entire statement and proof of (5)–(7), including empty, full and surviving sets, growth of the order count and the progression threshold. |
| [Finding](#finding) | [v82 orbit](../../claims/Yin_C_G0917_v82.md#scope) | Both applications, full degrees and measures, divergence of the scale, required sparsity and limits of the example. |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Truncated multiplication, basis, stacked volume, singular values and height normalization. |
| [Finding](#finding) | [v77 upper bound](../../claims/Yin_C_G0917_v77.md#corner) | Factorization and contraction for every positive length, including the zero derivative. |
| [Finding](#finding) | [v77 exterior norm](../../claims/Yin_C_G0917_v77.md#singular) | Triangular multiplier and singular vector product argument only. |
| [Finding](#finding) | [v79 hypotheses](../../claims/Yin_C_G0917_v79.md#statement) | Integral root, complex input polynomials, total measures and scales. |
| [Finding](#finding) | [v79 actual derivative](../../claims/Yin_C_G0917_v79.md#actual) | (4) at arbitrary positive scale, pole costs, five groups and boundary poles. |
| [Finding](#finding) | [v79 full powers](../../claims/Yin_C_G0917_v79.md#powers) | Unrotated lists, growth of degree, occupied orders and surviving primitive classes. |
| [Finding](#finding) | [v80 statement](../../claims/Yin_C_G0917_v80.md#statement) | Distinct circle nodes and the comparison ranges invoked by v82 and the example. |
| [Finding](#finding) | [v80 prediction](../../claims/Yin_C_G0917_v80.md#energy) | Constant-one squared norm and total versus multiplier degree. |
| [Finding](#finding) | [v80 Gram determinants](../../claims/Yin_C_G0917_v80.md#vandermonde) | Row orientation, exponents, length and empty convention. |
| [Finding](#finding) | [v80 disjoint arcs](../../claims/Yin_C_G0917_v80.md#occupancy) | Half-open intervals, turns, prescribed counts, excess nodes and supremum. |
| [Finding](#finding) | [v80 bounds](../../claims/Yin_C_G0917_v80.md#comparison) | (2), upper side of (4) and (1) for the comparison example only. |
| [Finding](#finding) | [v80 interpolation](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde, rank, least norm, ratios and monotonicity. |
| [Finding](#finding) | [v80 grid](../../claims/Yin_C_G0917_v80.md#grid) | Rotated assignment, cyclic order, product comparison and lower volume cost. |
| [Finding](#finding) | [v80 differences](../../claims/Yin_C_G0917_v80.md#differences) | Triangular differences, Gram upper estimate, cancellation and constant 15. |
| [Finding](#finding) | [v80 lower bound](../../claims/Yin_C_G0917_v80.md#lower) | Translated Jensen estimate, summation and constant at scale 128 times total degree. |
| [Finding](#finding) | [v81 statement](../../claims/Yin_C_G0917_v81.md#statement) | Full-grid discriminant, progression occupancy and consecutive example at the uses below. |
| [Finding](#finding) | [v81 grids](../../claims/Yin_C_G0917_v81.md#grids) | Full union, primitive sets, simple roots and harmonic numbers. |
| [Finding](#finding) | [v81 discriminant](../../claims/Yin_C_G0917_v81.md#discriminant) | Integrality and the intermediate lower estimate for the square determinant for arbitrary full orders. |
| [Finding](#finding) | [v81 increments](../../claims/Yin_C_G0917_v81.md#absolute-discriminant) | Disjoint factors, integral cross product, lcm increments and convexity including zero increments. |
| [Finding](#finding) | [v81 progression](../../claims/Yin_C_G0917_v81.md#progression) | Complete index interval, largest order and sum. |
| [Finding](#finding) | [v81 lifted arcs](../../claims/Yin_C_G0917_v81.md#lines) | (6) at the precise threshold, wrap, spacing and area. |
| [Finding](#finding) | [v81 count](../../claims/Yin_C_G0917_v81.md#count) | Primitive directions, signed offsets, residue classes, disjoint use and constant 32. |
| [Finding](#finding) | [v81 blocks](../../claims/Yin_C_G0917_v81.md#block) | Primitive-block case of (2), divergent prediction cost and determinant comparison. |
| [Finding](#finding) | [v81 arcs](../../claims/Yin_C_G0917_v81.md#arcs) | First offset, reduced fractions, separation and harmonic lower bound. |
| [Finding](#finding) | [v81 Euler examples](../../claims/Yin_C_G0917_v81.md#euler) | Comparison only, survival of primitive nodes and limits on what the examples imply. |
| [Finding](#finding) | [v81 finite extension](../../claims/Yin_C_G0917_v81.md#prefix) | Signed multiplicities, discrepancy and cost of the new order in the full germ. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Existence, uniqueness and first difference after truncation for integral series. |
| [Finding](#finding) | [v41 lists](../../claims/Yin_C_G0917_v41.md#statement) | Unit minimum, full conjugate lists and prime-power convention. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Integral root and measures with both correction products one. |
| [Finding](#finding) | [v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16), division in either orientation and prime-power extraction. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar spectral factor at power one. |
| [Finding](#finding) | [C345 v351](../../claims/Yin_C_G0345_v351.md#area) | Triangulation with all selected lattice points only. |
| [Finding](#finding) | [C147 v77](../../claims/Yin_C_G0147_v77.md#determinant) | Finite prediction convention for the squared modulus weight only. |
| [Finding](#finding) | [C904 v176](../../claims/Yin_C_G0904_v176.md#integrality) | Successive factor removal only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) for all powered roots before coefficient reversal. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient map and lifting positive congruence depth. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence at the companion matrix and MP10 attribution. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, scaled binomial coefficients and recursion at other primes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and boundary zeros for polynomial factors. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factorization and root pairing for attribution. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor partition and cyclotomic integrality for positive integer orders. |
