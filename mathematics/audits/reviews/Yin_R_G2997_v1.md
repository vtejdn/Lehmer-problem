---
author: Yin
---

# Independent review of rational approximation from an initial differential equation

## Finding

I found no mathematical gap in the full argument of [C1004 v17](../../claims/Yin_C_G1004_v17.md#statement), including the separate arc criterion, the counterexample and the conditional rank obstruction.
I reviewed the entire working file with SHA-256 `7BC13409DEF5C1B81801C0F924CCF18E382B384257054C382ED2472DF37C0CD0` at 2026-12-31T00:56 UTC.
Sheng Yin (Yin) is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
The assignment supplied the fixed candidate, earlier adoption notices, the research context and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, then compared the fixed input decisions, findings and local source evidence.
I used no development dialogue, drafts or author defenses.
This finding covers the intermediate result only and makes no Task decision.

### The deformed contour and the integer minors

Expanding the square in the Fejér kernel gives the coefficient \(1-j/q\) at each frequency of absolute value \(j<q\), with the indicated rotation.
On the closed complement of the marked arc the geometric sum gives the bound \(1/(q\sin^2(\alpha/2))\), so \(\Re J<-1/2\) there for the chosen \(q\).
The identity \(|1+\epsilon J|^2=1+2\epsilon\Re J+\epsilon^2|J|^2\) gives uniform strict contraction for small positive \(\epsilon\).
It persists over a short radial interval, including both endpoint rays.
At \(b=0\) the factor \(|z|^{-m_0}\) is at most one on those segments and the complement.
On the outer arc the remaining factor is bounded independently of \(m_0\), so one can fix \(m_0\ge q-1\) large enough for strict contraction there too.
Continuity on the finitely many compact parametrized pieces then allows a fixed \(b_0>0\), including the new parts inside the unit circle.
Since \(J(0)=0\), \(V\) is monic.
For a common upper bound \(0<\rho<1\) in (7), the bounded remainder power in \(Q_j\) gives (8) with \(c=-\log(\rho)/m_0\).
The disk \(|w|\le e^{b_0}\) gives a finite \(K\) for the other estimate.

The column change is unit triangular over \(\mathbb C\), so it preserves the value of the original integer determinant.
The monomial \(w^v\) extracts \(p_{\nu+v}\) with \(dz/z\), and \(N+t-2\le d\) eventually since \(k=o(d)\).
Only the integral with \(f\) on the marked arc moves, by holomorphy on the intervening closed sector away from zero.
The integral of \(U\) on the complement and that of \(U-f\) on the original arc use their respective bounds at radius \(e^{-b}\).
The paths have uniformly bounded logarithmic length and \(|z^{-\nu}|\le e^{bN}\le e^{B\sigma k}\).
For every changed column, \(\eta k/2\le j<\eta k\).
Choosing \(\eta\) first and then \(\sigma\) as in the proof leaves losses of at least \(c\eta k/4\) and \(Ck/2\) in the two exponents before the uniform \(o(k)\) errors.
These constants depend only on the fixed sector and \(B,C\).
Every determinant term uses exactly \(\lfloor t/2\rfloor\) such entries.
Since \(\log(t!)=o(kt)\), the bound tends to zero uniformly over row sets, forcing each original integer minor to vanish without summing over the row sets.

The dependence can be chosen over \(\mathbb Q\) and scaled to integers.
The argument uses \(e_j\ne0\), allows \(e_0=0\) and gives \(1\le j<t\) since \(p_0\ne0\).
For a rectangle with \(u+v-1\le N\), a column \(m\ge j\) uses the recurrence at \(0\le i+m-j\le N-1\).
If there are at most \(j\) columns the rank bound already holds.
Reversing the relation gives \(D_0(0)=e_j\), \(A_0(0)=p_0e_j\) and zero coefficients in \(UD_0\) from \(j\) through \(j+N-1\).
The common divisor is a unit at zero over \(\mathbb Q\), so reduction and scalar normalization preserve agreement through order at least \(N\) and both degrees remain below \(t\).
This proves the criterion along the whole sequence satisfying (4) and its stated size hypotheses.

### Small integral operators and successive factors

For the reciprocal roots the exterior logarithmic sum is \(m(U)-\log|U(0)|\le H\), and both integral endpoint moduli lie in \([1,e^H]\).
In each squarefree layer the leading coefficient costs at most \(2(d-1)H\) in the logarithm of the ordered distance product by the nonzero integer discriminant.
Reflecting the roots costs at most another \(2(d-1)H\).
With \(\rho=1-1/d\), the diagonal and smoothing terms therefore give the \(O_{H,l}(d\log d)\) squared sum in v14.
Extracting a fixed frequency and restoring exterior powers costs \(O_{H,l,j}(\sqrt{d\log d})\) in total.
Cauchy–Schwarz against \(\sum_{j\ge1}\rho^j/j=\log d\) and extraction of \(d+1\) coefficients give (9).
These estimates precede any equation for \(U\).

Each polynomial \(\theta^i U\) has degree \(d\), and the logarithmic derivative estimate counts its roots with multiplicity.
For \(Y=TU\ne0\), the half moment bound and telescoping give \(O(\log d)\) for the integral of \(\log^+|Y/U|\).
Removing \(z^q\) preserves the boundary modulus.
At radius \(R=e^{-H}/2\) the Poisson density is at most three, the interior denominator roots are at distance at least \(R\), and their total logarithmic depth is at most \(H\).
Thus the denominator correction is \(O_H(1)\) and the numerator correction enters with a minus sign.
Cauchy extraction costs \(R^{-j}d^{A_*}\) for the coefficient at index \(j\) of \(F_0=z^{-q}Y/U\).
The first coefficient of \(Y\) costs an additional factor \(|U(0)|\).
For \(F_i=z^{-q}(\theta-q)^iY/U\) the recursion \(F_{i+1}=\theta F_i+(\theta U/U)F_i\) gives (10) with the same base exponent for every fixed window and derivative order.

In the truncation at \(m_d=\lceil\delta d\rceil\) each nonzero pivot multiplier is the first occupied coefficient of a full output.
The bounded number of invertible rational row operations therefore preserves integral polynomial bounds.
Distinct pivot orders give independence even over \(\mathbb C\).
The prescribed dependence leaves a zero row of outputs modulo \(z^{m_d}\) with a nonzero operator, since action on monomials separates the shifts and the powers of the exponent.
This also covers \(m_d>d+h\).

At each continuing step \(q_j=o(d)\), so (11) gives excess order tending to infinity.
The minimum in (12) ranges over further infinite subsequences and arbitrary fixed bounds, exactly excluding every lower order competitor required by v11.
Each previous product has bounded degrees and polynomial length by the product rule.
For \(c_0=U(0)\), the transformed numerator coefficient at \(q_j+v\) is multiplied by \(c_0^v\), and the denominator series has constant one.
The transformed centered quotient is \(c_0 F_i(c_0z)\), so each fixed window has the required integer coefficients and unchanged exponent.
Inverse substitution with bounded degree clearing and the shift by \(q_j=O(d)\) preserve the operator bounds and minimality in both directions.
After returning to the original variable, v11 suppresses the lower terms in (13) by \(d^{-(t_j-i)/2+o(1)}\), with \(q_j/d\to0\).

Right division takes boundedly many rational operations and Euler derivatives in bounded degree, preserving polynomial bounds on numerator and denominator lengths.
Clearing on the left makes both terms of the remainder identity polynomial operator outputs of excess order tending to infinity, by (11) and (12) respectively.
A recurring nonzero remainder would have smaller order on a further subsequence.
Thus division is eventually exact, and \(L_{j+1}Y_{j+1}=E_jL_jY_j\) preserves the prescribed truncation.
Each step drops the residual order by at least one.
A nonzero multiplication of bounded degree cannot satisfy (11) at \(q_j=o(d)\).
Starting at \(q_0=0\), after one to \(r\) factors the output vanishes or its initial index has positive limiting ratio to \(d\), giving a fixed \(\lambda>0\).

In the normalized product each derivative falling on a coefficient gains \(d^{-1}\), with bounded degrees and convergent coefficient vectors.
Writing \(P_*=\prod_j\ell(b_{j,t_j})\), one gets \(b_p/P_*\to\prod_jg_j\ne0\) and \(b_i/(d^{p-i}P_*)\to0\) for \(i<p\).
The leading limit has positive length, which justifies division by \(\ell(b_p)\) in (14) without a rate assumption on \(q_j/d\).

### The sector and the original equation

The limiting polynomial \(g\) is nonzero at some point of the unit circle.
Convergence in bounded degree gives \(|b_p|\gg\ell(b_p)\ge1\) on a fixed larger sector where a logarithm exists.
By (14), \(M=o(d)\), and \(Z=M+\log(d+1)+\log\ell(U)\) satisfies \(1\le Z=o(d)\).
Thus \(k=\lceil\sqrt{dZ}\rceil\to\infty\), \(k/d\to0\) and \(Z/k\to0\).
The last row of (15) costs \(O(M^{i+1-p}M^{p-i})=O(M)\) per coefficient, including when \(p=1\).
With \(b=k/d\) the residual on the marked arc costs at most \(d^{O(1)}\ell(U)e^{-\lambda k}\), also valid for zero residual.

On the convex logarithmic rectangle the homogeneous iterated integrals converge locally uniformly by the factorial bound.
Their sum has norm at most \(O(d^p\ell(U))\exp(O(M))=\exp(o(k))\) on the smaller rectangle.
The comparison on each vertical half of the inner arc has zero initial discrepancy and incurs at most a fixed length times \(\exp(O(M))\) times the forcing bound.
The iterated remainder tends to zero for each member before taking the sequence limit.
The first component therefore satisfies (4) with \(B=1\) and \(C=\lambda\).
The sector and \(\lambda\) can depend on the further subsequence chosen from any given infinite subsequence.
The criterion gives \(n=N=\lfloor\sigma d\rfloor\ge(\sigma/2)d\) eventually, with both degrees \(O(k)=o(d)\).

Return to the given complex operator \(L\) of actual order \(s\).
Multiplication alone would give order at zero at most \(h\) since \(U(0)\ne0\), so eventually \(1\le s\le r\).
As \(D(0)\ne0\), every Euler derivative preserves the order bound \(n\) for \(U-A/D\).
The guaranteed order for \(L(A/D)\) is therefore at least \(\min(\lceil\delta d\rceil,n)\).
With \(a'=\deg A\) and \(e=\deg D\), the displayed recursion for \(P_i\) increases degree by at most \(e\).
Each summand \(a_iP_iD^{s-i}\) has degree at most \(h+a'+se=o(d)\).
The cleared numerator must vanish, since its order is at least \(\min(\delta,\sigma/2)d\).

At a root \(x\) of \(D\) the coprime numerator is nonzero and \(x\ne0\).
For a pole of order \(v\), passage from derivative \(i\) to \(i+1\) multiplies the leading Laurent coefficient by \(-(v+i)x\ne0\).
The unique possible term of order \(v+s\) forces \(a_s(x)=0\).
Thus the original degree bound \(h\) controls all distinct poles and every conjugate orbit, since \(D\) is rational even when \(a_s\) has complex coefficients.
When \(h=0\) the denominator is constant.
Conjugation gives \(D\theta D^{-1}=\theta-(\theta D)/D\) with the second term acting by multiplication.
For the squarefree product \(J\), the logarithmic derivative has numerator degree at most \(\deg J\) over \(J\).
Differentiating \(F/J^i\) adds at most \(\deg J\) to its numerator degree over \(J^{i+1}\), as do multiplication by this logarithmic derivative and passage to the new common denominator.
Thus (17) has top coefficient \(J^sa_s\ne0\) and degrees at most \(h+s\deg J\le(s+1)h\), independent of pole multiplicities.

### All places and the two scope tests

Since \(a'<n\), any prime dividing the content of \(D\) divides every coefficient of \(A\), contradicting joint primitivity.
The two disjoint supports in \(UD=A+z^n W\) give (18), and \(W(x)=-x^{-n}A(x)\ne0\) at each denominator root.
For \(|x|_v>1\) this identity gives the saving \((n-a')\log|x|_v\).
For \(|x|_v\le1\) direct evaluation of \(W\) suffices.
Both evaluations cost at most \(\log\ell(U)+\log\ell(D)\) at infinity and zero at finite places by integrality.
Subtracting the norm identities (16) of C904 v275 for numerator and denominator of \(W(x)\) gives the product formula with the local degree weights, including complex weight two before division by the field degree.
The archimedean weights sum to one after division.

For nonconstant \(D\) take a root of maximum absolute logarithmic height \(u\).
Gauss's lemma leaves only a sign outside the primitive factorization, giving \(m(D)\le eu\) with multiplicity and leading coefficients included.
Combining the local sum with \(\log\ell(D)\le e\log2+m(D)\) gives
\[
 (n-a'-e)u\le \log\ell(U)+e\log2=o(d).
\]
The left coefficient is eventually at least \(\sigma d/4\).
Consequently \(u=o(1)\), and every primitive factor has measure at most \(hu=o(1)\).
Degree at most \(h\) and measure at most one give length at most \(2^h\exp(1)\), a finite set of integral possibilities.
This forces eventual zero measure for every factor.
A primitive constant already has modulus one.
The nonzero integral endpoints of \(D\) now have modulus one, and simultaneous sign normalization gives \(D(0)=1\) and \(A(0)=U(0)\).
Formal division is integral at every index, and (9) and (18) bound the sum of the three logarithmic lengths by \(o(d)\).

The counterexample satisfies (1) with \(r=4,\ h=0,\ l=2,\ H=0\) for every fixed \(\delta>0\).
Both binomials have simple roots of unity and the four distinct exponents are killed by the stated Euler polynomial.
There are finitely many pairs at each degree and infinitely many with each fixed \(j\ge3\).
Given a common \(\gamma>0\), fix \(j>1/\gamma\) with \(j\ge3\).
Then \(m=d/j<n\) and eventually both putative degrees are below \(m\), so the coefficient at \(m\) of \(UD-A\) is \(-D(0)\ne0\).
Even (2) alone with the required coprimality forces \(D(0)\ne0\), since a vanishing constant would also give \(z\mid A\).
This disproves the full sequence strengthening.

Shrinking strict records are eventually monic irreducible units and squarefree, with \(m(U)=\mu_d>0\) minimized over all nonzero integer polynomials through degree \(d\).
For \(M=N\), the rectangle in v17 has \(u+v-1=M\) and exactly the dimensions of C345 v987 (7) for either parity.
Taking \(\epsilon=\sigma/2\) there gives \(s_M\gg_\sigma d\mu_d/\log(2d)\).
The arc criterion gives \(s_M<\lceil\eta k\rceil\), hence \(s_M<\eta k\) by integrality.
The explicit second lower bound follows from the minimum estimate in v987.
For \(k=\lfloor d/\log^5(2d)\rfloor\) the ratio to that lower scale is \(O(1/(\log d\,(\log\log d)^3))\) and (9) costs \(O(\log^6 d/\sqrt d)\) relative to \(k\).
Hence the stated obstruction applies at that example scale.
The constructed \(k=o(d)\) alone leaves the comparison open, as well as uniform bounds on \(m(A)\) and on the joint height.

### Source evidence and review limits

I found the cited local source evidence sufficient at the stated interfaces.
I used Den09 v1, Section 1 for the root formula and Smy08 v2, printed pages 322–327 for \(h_{\rm abs}(x)=m(F_x)/\deg F_x\), avoiding the normalization error identified in Den09.
DTU17 v3, Section 2.1, page 15 identifies the kernel of index \(q-1\) whose expansion is proved locally.
I accept Hun74, Lemma III.6.11 over \(\mathbb Z\) and the Vou96 bounds used within C345 v987 at the recorded statement scopes.
I relied on the local inspections without reopening the publications or independently auditing their original proofs.

The mathematical bodies of the seven directly cited Claims through their final prose newline matched the working digests in their selected findings.
I compared [R2985](Yin_R_G2985_v1.md#finding), [R2986](Yin_R_G2986_v1.md#finding), [R2987](Yin_R_G2987_v1.md#finding) and [R2991](Yin_R_G2991_v1.md#finding) for the operator estimates and division arguments.
I checked [R2203](Yin_R_G2203_v1.md#finding) for the local norm identity, [R1890](Yin_R_G1890_v1.md#finding) for the strict minimum and [R2283](Yin_R_G2283_v1.md#finding) for the accepted rank bound.
The comparison uses those findings only at the indicated interfaces.
The global decomposition in v12 supplies context for the one-sided operations checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v17.md#origin) | I checked the comparison with the global two-end argument and the scope of the initial equation. |
| [Finding](#finding) | [C1004 v17](../../claims/Yin_C_G1004_v17.md#statement) | I checked (1)–(3), the variable coefficients, the subsequence quantifiers, the normalization and the equation for the numerator. |
| [Finding](#finding) | [Arc criterion](../../claims/Yin_C_G1004_v17.md#arc) | I checked the separate sequence hypotheses, the constants and all conclusions (4)–(6). |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G1004_v17.md#contour) | I checked the endpoints, the order of choices and the two uniform estimates (7)–(8). |
| [Finding](#finding) | [Hankel minors](../../claims/Yin_C_G1004_v17.md#minors) | I checked the unit triangular column change, partial deformation and both exponential losses for arbitrary selected rows. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G1004_v17.md#recurrence) | I checked the index range in every rectangle and the reduced integral pair at zero. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1004_v17.md#elimination) | I checked (9)–(10) and the bounded integral relation in the given truncation. |
| [Finding](#finding) | [Successive factors](../../claims/Yin_C_G1004_v17.md#factor) | I checked minimality on subsequences, the integer series substitution, right division, termination and (11)–(14). |
| [Finding](#finding) | [Local solution](../../claims/Yin_C_G1004_v17.md#sector) | I checked the choice of scale, the analytic system (15), the bound (16) and the resulting agreement length. |
| [Finding](#finding) | [Original equation](../../claims/Yin_C_G1004_v17.md#poles) | I checked the numerator order and degree, the pole count, conjugacy and the coefficient degrees in (17). |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G1004_v17.md#height) | I checked primitivity, (18), the product formula, absorption of the denominator length and all conclusions of (3). |
| [Finding](#finding) | [Range](../../claims/Yin_C_G1004_v17.md#scope) | I checked the fixed-index counterexample, the rank obstruction, the example scale and the remaining limits. |
| [Finding](#finding) | [C1004 v12 comparison](../../claims/Yin_C_G1004_v12.md#statement) | I distinguished its global equation and endpoint restrictions from the one-sided hypotheses here. |
| [Finding](#finding) | [C1004 v14 estimates](../../claims/Yin_C_G1004_v14.md#bounds) | I checked both estimates in (3), the moving coefficient argument and the integral substitution before imposing an output relation. |
| [Finding](#finding) | [C1004 v5 layers](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected distance and smoothing inequalities used within the bounded measure extension. |
| [Finding](#finding) | [C1004 v10 logarithms](../../claims/Yin_C_G1004_v10.md#height) | I checked the positive logarithm and Poisson comparison with the reduced radius of v14. |
| [Finding](#finding) | [C904 v337 half moment](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the disk averages with repeated roots for the logarithmic derivatives used in v10. |
| [Finding](#finding) | [C1004 v10 centered derivatives](../../claims/Yin_C_G1004_v10.md#centered) | I checked the recursion and the common exponent for fixed windows. |
| [Finding](#finding) | [C1004 v10 elimination](../../claims/Yin_C_G1004_v10.md#elimination) | I checked the pivots and invertibility for the restriction to the first coefficients. |
| [Finding](#finding) | [C1004 v11](../../claims/Yin_C_G1004_v11.md#statement) | I checked (1)–(4) for the scaled series, arbitrary competing bounds, and the limit for \(q_j/d\to0\). |
| [Finding](#finding) | [C1004 v12 division](../../claims/Yin_C_G1004_v12.md#factor) | I checked the right division argument with a prescribed residual order in place of exact annihilation. |
| [Finding](#finding) | [C1004 v12 composition](../../claims/Yin_C_G1004_v12.md#symbols) | I checked passage from normalized Euler operators to the product of their commuting limits. |
| [Finding](#finding) | [C1004 v14 multiplier](../../claims/Yin_C_G1004_v14.md#multiplier) | I checked the local evaluation method and the additional length cost for growing denominator degree. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree weights in (16) and subtraction for a nonzero quotient. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the competitors in (9), attainment, irreducibility and unit endpoints below the constant ceiling. |
| [Finding](#finding) | [C345 v987 minimum](../../claims/Yin_C_G0345_v987.md#absorb) | I checked the bound for the minimum through each degree, including content and small degrees. |
| [Finding](#finding) | [C345 v987 ranks](../../claims/Yin_C_G0345_v987.md#ranks) | I checked the reversed coefficients of a dependence and the use of (7) at the increasing end for a fixed positive fraction. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable total logarithm with multiplicities and leading coefficient. |
| [Finding](#finding) | [Den09 height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed height sentence supplies no step. |
| [Finding](#finding) | [DTU17 v3](../literature/DTU17/readme.md#edition) | I checked the Fejér kernel index and the change from turns to angles on page 15. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, the finite contributions and the division by degree. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the application of Gauss's lemma to a product of primitive integer factors. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the Theorem and Corollary 2 at the statement scope used in the rank estimate. |
