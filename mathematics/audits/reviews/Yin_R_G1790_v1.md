---
author: Yin
---

# Independent whole-proof review of cosine sums on complete prime power grids

## Finding

**I recommend acceptance of (1)–(4) of [G0917 v180](../../claims/Yin_C_G0917_v180.md#statement) and the stated natural-length estimates on eligible grids.**
For every prime power \(n=q^r\) with \(r\ge1\), the representation works for arbitrary finite real cosine lists, including constants represented by multiples of the period.
I found no missing mathematical premise.
My recommendation treats line 55 as a limitation on the circle approximation and includes a source attribution follow-up for lines 85–99.
Neither affects the quantitative conclusions.

At 2026-12-13T13:47 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and review instructions without proposer discussion, defense or an earlier verdict.
I checked lines 1–207 of the working file, SHA-256 `5A93C20AF4BF77701C024F9904043F78A9CE1B9F83E9041153104D9EF0D658CF`, separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my mathematical findings from the argument, its inputs and the cited character theorems before consulting other project proof reviews.
I then checked the additional attribution for the one-exception estimate.
The strategy and degree motivation in lines 7–10 carry no proof obligation here.
This finding records mathematical review only and makes no adoption or [G0001 completion](../../tasks/Yin_T_G0001_v1.md#completion-criteria) decision.

### Character bounds and the choice of prime (lines 15–34 and 57–99)

I checked [Sutherland, Lecture 19, Fall 2021, §19.4, Theorem 19.16](../literature/Sut21b/Yin_U001.md#sut21b-u001) against the 15 November 2021 original, p. 12.
It covers every nonprincipal Dirichlet character, including the imprimitive case addressed at the start of its proof.
I accept that theorem for finiteness of the maximum, including on the possible exceptional prime.
I inspected the page and did not re-audit the class number formula or the cyclotomic zeta factorization.
For a nonprincipal character of prime power modulus, its conductor is a positive power of the same prime.
Thus the primitive and given zero extensions coincide on every integer.
[CDPR16, author version of 25 February 2016, §2.3, Definition 2.5 and Theorem 2.6, p. 6](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=6) uses the primitive convention and gives exactly the separate reciprocal-logarithm and reciprocal-square-root lower bounds quoted.
I checked those statements for context only, without auditing their proofs.

For explicit constants take \(c=2^{-8}\).
A nonprincipal character has modulus \(m\ge3\), zero period sum and partial sums bounded by \(m\).
On \(1\le\sigma\le2\) the tails after the complete period \(m\) for the value and derivative cost at most \(1\) and \(\log m\), respectively, by decreasing weights.
The same summation by parts gives uniform convergence down to one since the weights at a later cutoff tend uniformly to zero.
The initial segments cost at most \(1+\log m\) and \((1+\log m)\log m\).
Thus \(|L(\sigma,\chi)|\le2U_m\) and the change from one is at most \((\sigma-1)U_m^2\).

For nonreal \(\chi\), \(\chi^2\) is nonprincipal even with the given zero extension.
At \(1+h>1\) absolute convergence permits logarithms of the Euler products.
The weight \(3+4\Re w+\Re(w^2)\) is \(2(1+\Re w)^2\) on the unit circle and three at zero.
Since \(\zeta(1+h)\le2/h\) for \(h\le1\), this gives
\[
 |L(1+h,\chi)|\ge \tfrac12 h^{3/4}U_m^{-1/4}.
\]
At \(h=cU_m^{-9}\) the surviving coefficient of \(U_m^{-7}\) is at least \(c^{3/4}/2-c=c\).
This uses the elementary part of G0917 v43 without its dyadic conductor or signed action assumptions.

For \(s\ge3\) the change in an odd square on adding \(2^{s-1}\) to its root is \(2^s\) modulo \(2^{s+1}\).
Starting at eight proves the square assertion, so every real character factors through eight for these moduli.
Evenness and nontriviality force the indicated signs, with first block \(64/105\) and every later block positive by decreasing reciprocal differences.
There is no even nonprincipal character modulo two or four.
At odd \(q\) the reduction kernel has odd order \(q^{s-1}\), and the squares modulo \(q\) have index two by the two square roots of one.
This gives at most one nonprincipal real character, with none even for \(q\equiv3\bmod4\) since the quotient by signs has odd order.

For distinct odd primes \(q,q'\le Q\), the two real nonprincipal characters have nonprincipal product modulo \(qq'\) by independent choice of residues.
The four real Euler products at \(1+h\) are positive and the prime-power logarithmic weights \((1+\chi(v))(1+\psi(v))\) are nonnegative even at either ramified prime.
If both values at one have modulus at most \(\theta=cU_Q^{-3}\), take \(h=cU_Q^{-5}\).
Since \(U_{qq'}\le2U_Q\), the product is at most
\[
 (2/h)(2\theta)^2(4U_Q)=32c<1,
\]
contradicting its lower bound one.
For each \(Q\ge2\) this gives \(\kappa_n\le256U_Q^7\) simultaneously for all prime powers \(n\le Q\) except possibly powers of one odd prime, which can vary with \(Q\).
In the dyadic and \(3\bmod4\) cases one may always use \(256U_n^7\).
For a choice between two distinct candidate primes, a prime with no relevant real character is already eligible.
Otherwise the tail bound \(2m/T\) follows by partial summation from the two endpoint bounds on partial sums.
Taking \(T>8m/\theta\) makes the error less than \(\theta/4\).
At least one partial sum passes the half-threshold test in absolute value and every passing choice has true modulus above \(\theta/4\), sufficient with an absolute constant.

Only the first paragraph of G0219 v9 at the selection anchor is needed.
For \(x\ge64\) and \(N=\lfloor x/2\rfloor\), each prime contributes at most \(2N\) to \(\binom{2N}{N}\) because each valuation summand is zero or one.
Consequently \(\pi(x)\log x\ge (x-2)\log2-\log(x+1)\ge x/4\).
Conversely, primes in \((N,2N]\) have product at most \(4^N\).
Summing over dyadic endpoints up to the first power of two at least \(x\) gives \(\sum_{p\le x}\log p\le4x\log2\).
Splitting at \(\sqrt x\) gives \(\pi(x)\le7x/\log x\).
Thus \(C=64,\ Q=64X\) work for \(X\ge64\), with at least \(X/\log X\) primes before exclusions.

### The inverse on every unit group (lines 101–148)

For each \(m=q^s>1\) dividing \(n\), the sign average and the constant average are commuting orthogonal projections with nested ranges.
Their difference \(P_m\) projects onto even vectors of sum zero, commutes with the permutations, and has counting \(\ell^1\) norm at most two.
The range vanishes for \(m=2,3,4\).
The period sum of the permutations is the all-ones matrix, so the defining series converges on this range by bounded partial sums.
In the complexification the commuting unitary permutations admit simultaneous orthonormal diagonalization.
With the column action in the candidate the vector \((\overline{\chi(v)})_v\) has eigenvalue \(\chi(l)\) for \(T_l\).
Conversely joint eigenvalues are multiplicative, with the sign acting trivially and the constant eigenspace removed.
Thus the eigenvalues of \(A_m\) there are \(L(1,\chi)\) for the even nonprincipal characters, including those descending to smaller moduli.
The inverse has Euclidean norm at most \(\kappa_n\) and preserves real vectors by uniqueness.

For a complete tail period the subtracted constant kills the projected vector.
The total absolute residual at residue \(u\) is at most \(\sum_{t\ge1}u/(tm)^2\le2/m\).
Multiplication by fixed \(v\) is bijective, so projecting last gives column norm at most \(2/\sqrt m\).
Incomplete final periods vanish in the limit.
Since \(K_m\) commutes with \(P_m\) and has absolute column sums at most \(1+\log m\), the tail of the product costs at most \(2U_m/\sqrt m\) per column.

Before folding, the coefficient in \(A_0K_m\) for \(q\nmid k\) is
\[
 \frac1k\sum_{\substack{l\mid k\\ l\le m,\ k/l\le m}}\mu_{\rm M}(l).
\]
The complete divisor sum through \(m\) leaves just the identity and no nonunit occurs.
On \(m<k\le m^2\) it suffices to bound this by \(\tau(k)/k\) in modulus.
The ordered quadruple majorant in G0917 v32 follows from
\(\binom{i+3}3-(i+1)^2=(i+1)i(i-1)/6\ge0\) at each prime exponent.
Summing three factors harmonically gives \(\sum_{k\le H}\tau(k)^2\le H(1+\log H)^3\).
For \(m\le D\le m^2\), the column at \(v\) identifies two products precisely when their residues modulo \(m\) agree.
There are at most \(3D/m\) indices per residue in \([D,2D)\).
Cauchy–Schwarz therefore bounds the squared column norm by \(6(1+\log(2D))^3/m\le48U_m^3/m\).
The final truncated block obeys the same estimate, and commuting the projection to the output can only decrease this norm.

There are at most \(1+\log_2 m\le2U_m\) blocks.
Adding the tail gives at most \(16U_m^{5/2}/\sqrt m\) per column of \(P_m-A_mK_mP_m\).
Its image lies in the invertible range, where left multiplication by the inverse gives \(A_m^{-1}P_m-K_mP_m\).
This proves (3) with constants \(16\) and \(18\), the latter by multiplying the Euclidean error by \(\sqrt{\varphi(m)}\) and adding \(2(1+\log m)\).
The zero-range convention satisfies both bounds.

### Exact samples, including the singular cases (lines 150–193)

For each \(g\mid n\) write \(m=n/g\).
The group \(k=gv\) is exactly \((v,m)=1\), including all positive \(v\) when \(m=1\).
The first equation of (4) makes the group sum zero since the even part preserves the sum and \(t^{[g]}\) has zero sum.
The coefficient of \(\log|\Phi_e|\) is
\[
 u_e=\sum_k c_k\big(\mathbf1_{e\mid k}-q^{-1}\mathbf1_{e\mid qk}\big).
\]
For \(e\mid n\) both indicators are constant within each group since \((qgv,n)=(qg,n)\).
Hence all forbidden coefficients vanish separately in each group.
The factor degrees sum to the binomial degree, giving \(D(u)\le\sum_k |c_k|(k+qk/q)\) even when different groups share factors.

Fix \(w=\zeta^g\), so \(w^m=1\).
For \(m>1\) write \(F(v)=\Re(w^v)\) and \(B=B_g\) in this paragraph, restricting all sums over \(v\) to \((v,m)=1\).
Subtracting the sum over multiples of \(q\) shows that the unit mean is
\[
 \overline F=(m\mathbf1_{w=1}-(m/q)\mathbf1_{w^q=1})/\varphi(m).
\]
Since \(F\) is even, contracting \(T_l c^{[g]}\) with \(F\) gives the same result as using \(T_l t^{[g]}\).
Thus the negative series over \(q\nmid l\) contributes
\[
 -\langle F,A_m t^{[g]}\rangle
 =-\langle F,P_m b^{[g]}\rangle
 =-\sum_v b_{gv} F(v)+B\overline F .
\]
For \(w^q\ne1\) both binomials are nonsingular, the convergent logarithmic series subtract exactly the multiples of \(q\) by matching cutoffs, and \(\overline F=0\).
For \(w\) of order \(q\) only the first binomial is nonsingular.
In its finite partial sums the multiples of \(q\) cancel against the zero group sum before passage to the limit.
The last display then contains the extra term \(-B/(q-1)\).

At a vanishing binomial of exponent \(k\), \((1-\rho^k)/(1-\rho)\to k\).
This justifies the radial constant in G0917 v176 for every fixed \(k\) without a size restriction on the grid.
The common \(\log(1-\rho)\), \(\log g\) and, where present, \(\log q\) cancel by the zero group sum.
Writing \(M_g=\sum_{(gv,n)=g}c_{gv}\log v\), the second binomial at order \(q\) contributes \(-M_g/q=B_g/(q-1)\), exactly canceling the extra term.
At \(w=1\) both vanish and the combined value is \((1-1/q)M_g=-B_g\), including the singleton group \(m=1\).
All singular evaluations thus concern finite combinations continuous after cancellation.

### Realization and degree (lines 195–207)

The representatives \(u,u+m\) remain in the same group, are distinct across pairs and give \(gv\le2n\).
For \(m=1\) they are \(1,2\) and \(t^{[n]}=0\).
Placing \(t^{[g]}(u)\) at \(u+m\) gives initial moment \(M_0\) with \(|M_0|\le(\log2)\|t^{[g]}\|_1\) after subtracting \(\log m\).
Adding \(\lambda=(-qB_g/(q-1)-M_0)/\log(1+m)\) at \(1+m\) and \(-\lambda\) at \(1\) realizes (4).
The adjustment has zero sum on that pair and the final pair sum remains \(t^{[g]}(1)\).
Every available logarithmic difference is at least \(\log2\).
The group mass is at most \(3\|t^{[g]}\|_1+4|B_g|/\log2\).
Since \(|B_g|\le\|b^{[g]}\|_1\), (3) bounds this by \(60\kappa_n U_n^{5/2}\|b^{[g]}\|_1\).
Folding does not increase total absolute mass.
The factor \(4n\) from the binomial cost and the representative bound gives (1) with constant \(240\), without a loss for the number of divisors, the original support or \(q\).

### The application and its actual dependencies (lines 36–55)

I checked [G0917 v179](../../claims/Yin_C_G0917_v179.md#statement), working SHA-256 `FBFFDC20F9F8E3BC92D1074C25DB5F3F37DC656223D8AEFADB0B8A4EAAFDD5A4`, through the required parts of (3)–(5) and the definition of the restricted kernels.
The input is monic squarefree integral of degree \(d\ge2\) with constant term \(\pm1\), \(j=p^b\) with \(b\ge1\), \(a=j/p\), distinct \(j\)-th powers, and \(j\mu\le B\) with \(B\ge1\).
Here \(\mu=m(P)\) is total logarithmic measure.
The grid requires \((n,p)=1\) and \(\beta^{jn}\ne1\) for every root.
These conditions also exclude zeros of \(F_a\) and make \(\sigma\) a permutation, so the grid inverse is \(j^{-1}\sum_{s\ge0}p^{-s}\sigma^s\).
For \(l=j,a\) reflection replaces each exterior base \(\gamma=\beta^l\) by \(1/\bar\gamma\) on the circle and extracts \(\log|\gamma|\).
The extracted constants in the difference give \((j-a)\mu\), sent to \(\mu\) by the inverse.
The reflected negative cosine coefficients have weight \(1/k\) by the real logarithmic series and conjugation symmetry.
This works factor by factor even with coincidences across lists or \(\mu=0\).

Distinctness at \(j\) implies distinctness at \(a\).
Each powered root list has an integral monic polynomial by symmetry and a nonzero integer discriminant.
G0926 v18 (4) only needs separability and the discriminant floor here.
Indeed with \(a_x=\max(1,|x|)\), \(u_x=x/a_x^2\), the normalized distance \(|x-y|/(a_xa_y)\) equals \(|u_x-u_y|\) on the same side of the circle and \(|1-u_x\bar u_y|\) on opposite sides.
The disk inequality and \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) for \(r=e^{-t}\) give the damped bound.
In the logarithmic expansion the ordered off-diagonal distances give the absolute discriminant, the radial weights cost \(2(d-1)l\mu\), and the damping costs \(td(d-1)/2\).
Each diagonal costs at most \(-\log(1-e^{-t})\).

Take \(X=n,\ W=2dn(1+B),\ N=\lceil W^6\rceil,\ t=1/N\).
Using \(1-e^{-t}\ge t/2\) and \(e^{-tk}\ge e^{-1}\) through \(N\) yields
\[
 \sum_{k\le N}|s_{lk}|^2/k\le e d A,\qquad
 A=\log(2N)+2B+1/2\le6(L_n+B).
\]
In the norm \((\sum_k k|v_k|^2)^{1/2}\), insertion at multiples of \(p^s\) costs at most \(p^{s/2}\).
Combining the two lists divided by \(jk\) and the inverse weights gives
\[
 \sqrt{\sum k b_k^2}\le\frac{2\sqrt{e d A}}{j(1-2^{-1/2})}\le32 R_n .
\]
As \(1+\log N\le6L_n\), Cauchy–Schwarz gives \(\sum |b_k|\le80 R_n\sqrt{L_n}\).
This permits \(19\,200\) in the degree bound of (2).

For the sample error let \(w\) be one reflected base.
The tail beyond \(M\ge n\) at \(z\in\Omega_n\) is at most \(2/(M|1-wz|)\) by geometric summation by parts.
After removing one nearest point, the remaining angular distances in turns at rank \(r\ge1\) are at least \(r/(2n)\), including ties.
The modulus dominates twice this distance by the triangle inequality and the unit chord bound.
Their contribution to the mean is at most \(2(1+\log n)/M\).
At the nearest point the error is at most two if \(|1-wz|\ge1/M\).
Otherwise replacing \((wz)^k\) by one costs at most \(M|1-wz|\), and \(|1-w^n|\le n|1-wz|\) gives error at most \(2+\log^-|1-w^n|\) there.
For each power the reflected grid product has log at least \(-nl\mu\) by the nonzero integer resultant before reflection.
Thus the sum of those negative parts is at most \(d\log2+nl\mu\).

For \(p^s\le W^2\), \(M=\lfloor N/p^s\rfloor\ge W^4/2\) gives mean error at most \(4d/n+l\mu\) per list.
Permutation and summation with the inverse weights give at most \(16d/(jn)+3\mu\).
For \(p^s>W^2\) the centered logarithm of each list has absolute mean at most \(2d+B\) and its partial sum costs at most \(6dL_n\), including the empty sum.
The remaining weights sum to at most \(2/(jW^2)\), so the two lists cost at most \(36d/(jn)\) more since \(B,L_n,n\le W\).
The cutoffs keep exactly those harmonics with output index \(kp^s\le N\).
This verifies the actual grid estimate without sampling a circle norm limit.
Leaving the extracted constant in the error gives at most \(52d/(jn)+4\mu\) in (2).

For fixed \(B\) and fixed comparison constants in \(n\asymp d/j\), one has \(nR_n\sqrt{L_n}\ll_B d^{3/2}j^{-2}\log(2d)\).
On eligible dyadic grids or the indicated primes with \(n\le Q\ll d\) in the prime case, the logarithmic exponent is \(1+5/2+7=21/2\) and the error is bounded since \(\mu\le B/j\).
For the prime choice use \(X=d/j\) in the interval argument, independently of \(X=n\) in the prefix.
For sufficiently large \(d/j\) removing the possible exception and \(p\) still leaves choices.
For odd \(p\) the first power of two at least \(d/j\) is below \(2d/j\).
I read “nontorsion inputs” in line 53 as lists in which every root is nontorsion.
Positive measure alone would allow a root at one, excluding every grid.

**Scope of line 55.**
The exact interpolation is for \(T_b\), with a separate real correction allowed for each period.
The proof gives no comparable uniform circle approximation for this correction and no integral rounding.
A literal reading that (2) gives no circle bound at all is too strong.
For example \(\|V_u\|_2\le D(u)\|\log|1-z|\|_2\) by splitting every cyclotomic polynomial into linear factors and using rotation invariance.
This cost-dependent bound does not establish a bounded circle error at the natural length.

### Source completeness and prior evidence

The comparison between real characters in lines 85–99 merits attribution to the Landau–Page phenomenon.
I checked [T. Tao, 254A, Notes 2, 9 December 2014, Theorem 53, Exercise 54 and Lemma 59](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/).
The proof of Theorem 53 uses the same two-character positivity with logarithmic derivatives.
Lemma 59 converts a sufficiently small value at one for a real nonprincipal character of modulus \(q\) into a real zero at distance \(O(L(1,\chi))\) from one.
The prime-modulus characters here are primitive, so two values below a sufficiently small multiple of \(1/\log(2Q)\) would violate the single-character exception in Exercise 54 at height zero.
That comparison identifies a stronger classical result.
The explicit constants above use only the candidate's direct logarithm argument.
The candidate lacks this attribution and I found no entry for the notes in the inspected bibliography.
I recommend adding the citation and bibliography entry when recording the result.
No zero-free region or unverified external estimate is needed for the proof.

I used the recorded Den09, Hay59 and Bel17 source passages for normalization, boundary means and factorization at the scopes below.
Ked07, Theorem 4, p. 3, at modulus one and exponent two also identifies the interval count asymptotically by subtraction at \(64X,X\).
The effective threshold here comes from the binomial inequalities.
I did not re-audit the underlying external proofs.

After the direct checks I compared [R1789](Yin_R_G1789_v1.md#finding) on the same v179 hash, [R1642](Yin_R_G1642_v1.md#finding) on the discriminant estimate and [R1457](Yin_R_G1457_v1.md#finding) on the prime interval.
At 2026-12-13T13:51 UTC I verified that omitting the new attribution at v179 line 208 and the appended assessment from the updated file reproduces the inspected hash exactly.
That attribution concerns a different construction and all used passages are unchanged.
The cutoff estimates, order-one adjustment, circle transfer and conditional lower comparison of v179 are unnecessary here.
I also compared the relevant passages of [R1566](Yin_R_G1566_v1.md#finding), [R1551](Yin_R_G1551_v1.md#finding) and [R1774](Yin_R_G1774_v1.md#finding) on characters, divisor sums and radial limits, and [R1751](Yin_R_G1751_v1.md#finding), [R1763](Yin_R_G1763_v1.md#finding), [R1773](Yin_R_G1773_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding) and [R1383](Yin_R_G1383_v1.md#finding) on powers, grids, real costs and Fourier conventions.
These comparisons do not extend old verdicts to changed files.
I checked the required passages directly and found no cycle.
The finding covers neither the other results of those dependencies nor proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v180 statement](../../claims/Yin_C_G0917_v180.md#statement) | All quantifiers, normalizations, exact interpolation, cost (1), character maximum, uniformity, exception and interval. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0917_v180.md#application) | Complete (2), weighted sum, error, natural length, prime and dyadic choices, input exclusions and the line 55 qualification. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0917_v180.md#characters) | All character classes, conductor, partial summation, both Euler inequalities, effective constants, single exception and finite selection. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0917_v180.md#inverse) | Both bounds of (3) on each projected group, including zero ranges, convergence, product folding and the tail. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_G0917_v180.md#layers) | Sufficiency of (4), admissibility, degree, projection, all orders of the sample and radial cancellations including the singleton. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0917_v180.md#realization) | Real representatives, logarithmic adjustment, total mass and completion of (1). |
| [Finding](#finding) | [G0917 v179 statement](../../claims/Yin_C_G0917_v179.md#statement) | Input hypotheses, grid, functions, probability norms and real admissible cost. |
| [Finding](#finding) | [G0917 v179 frequencies](../../claims/Yin_C_G0917_v179.md#frequencies) | Reflected coefficients and inverse in (3), weighted energy (4) through the required prefix. |
| [Finding](#finding) | [G0917 v179 prefix](../../claims/Yin_C_G0917_v179.md#prefix) | List, weighted sum and sample error in (5) at X equal to the period. |
| [Finding](#finding) | [G0917 v179 kernels](../../claims/Yin_C_G0917_v179.md#cutoff) | Restricted kernel definition and deletion of harmonics divisible by the prime only. |
| [Finding](#finding) | [G0917 v43](../../claims/Yin_C_G0917_v43.md#inverse) | Elementary nonreal estimate and permutation method only. |
| [Finding](#finding) | [G0917 v32](../../claims/Yin_C_G0917_v32.md#rounding) | Ordered quadruple bound for the squared divisor count. |
| [Finding](#finding) | [G0917 v176](../../claims/Yin_C_G0917_v176.md#large) | Fixed-exponent radial limit at a grid zero only. |
| [Finding](#finding) | [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Effective prime count in the opening paragraph only. |
| [Finding](#finding) | [G0926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected list and ordered-pair expansion with diagonal. |
| [Finding](#finding) | [G0926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | General separable monic estimate (4) for each powered list separately. |
| [Finding](#finding) | [G0917 v152](../../claims/Yin_C_G0917_v152.md#transfer) | Full powers, symmetry and total measure. |
| [Finding](#finding) | [G0917 v167 grid function](../../claims/Yin_C_G0917_v167.md#correction) | Sampled quotient, permutation and inverse direction. |
| [Finding](#finding) | [G0917 v167 grid product](../../claims/Yin_C_G0917_v167.md#grid) | Geometric inverse and negative parts of reflected factors, checked also for zero measure. |
| [Finding](#finding) | [G0917 v175](../../claims/Yin_C_G0917_v175.md#statement) | Real coefficients, forbidden orders and cost only. |
| [Finding](#finding) | [G0917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise part of (2) including common factors. |
| [Finding](#finding) | [G0917 v32 boundary](../../claims/Yin_C_G0917_v32.md#coordinates) | Linear factors and boundary normalization in (4). |
| [Finding](#finding) | [G0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial factorization and cosine convention in (2). |
| [Finding](#finding) | [Sut21b](../literature/Sut21b/Yin_U001.md#sut21b-u001) | Lecture 19, Theorem 19.16, nonvanishing including imprimitive characters. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, total natural logarithm and probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), centered polynomial means allowing boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6, primitive roots, factorization and degrees. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one comparison only, without an effective threshold. |
