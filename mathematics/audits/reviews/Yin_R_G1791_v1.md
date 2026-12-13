---
author: Yin
---

# Independent whole-proof review of one real correction on the circle and a prime power grid

## Finding

**I recommend acceptance of [G0917 v181](../../claims/Yin_C_G0917_v181.md#statement) at its stated scope.**
I found no mathematical gap or unresolved necessary premise in (1)–(5) or the assertions about available periods and costs.
For each eligible prescribed grid the construction gives one finite real list for both norms.
The correction agrees exactly with the common cosine polynomial \(T_b\) on the grid.
The logarithmic input still incurs the truncation error and the constant \(\mu\).
This finding makes no adoption or Task decision.

I reviewed the proof for Sheng Yin, the human record author, at 2026-12-13T13:55 UTC as a separate Codex reviewer outside proof development and repair.
I received the fixed candidate and review instructions without proposer discussion, defense or earlier verdict.
I examined all 204 lines of the 9,870-byte working file, SHA-256 `8F240D68361913E456245F34DC1CF0F48FC2CA74A95760B9AB1104E29D73DCFD`, separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the proof and the mathematical inputs before consulting prior project findings.
The strategy suggestion in line 8 supplies no premise.

Here are explicit permissible bounds for (1), with \(\Lambda=32+2\log C_0\).
\[
 \begin{aligned}
 \|h-\mu-V_u\|_2 &\le 28\,000+24\Lambda^2,\\
 \|h_{j,n}-V_u\|_{1,n} &\le 52d/(jn)+4\mu,\\
 D(u)&\le 2^{49}\Lambda
       \big(n\kappa R L^4+\kappa^3 R^3 L^{14}\big).
 \end{aligned}
\]
The following checks give the constants and their uniformity.

### Common input and the circle construction (lines 15–23 and 48–61)

I used the full list of a monic squarefree integer polynomial of degree \(d\ge2\) with constant term \(\pm1\), \(j=p^b\) for a prime \(p\) and \(b\ge1\), \(a=j/p\), \(B\ge1\) and \(j\mu\le B\).
The prescribed length is \(n=q^r\) with \(q\ne p\) prime and \(r\ge1\), and \(\kappa=\kappa_n\le C_0L^7\) with \(C_0\ge1\) fixed.
Distinct \(j\)-th powers imply distinct \(a\)-th powers by raising to \(p\).
Each list separately has an integral monic polynomial by symmetry and absolute discriminant at least one.
For \(l=j,a\) the condition \(\beta^{jn}\ne1\) for every root excludes every zero of \(F_l\) on the grid.
The substitution by \(p\) is an isometry on the circle and permutes this grid since \(p\ne q\).
Thus the inverse is \(j^{-1}\sum_{s\ge0}p^{-s}\sigma^s\) on both spaces.
No disjointness between lists, irreducibility, reciprocity, positive measure or distinctness after reflection is used.

I checked [v179 (3)–(5)](../../claims/Yin_C_G0917_v179.md#frequencies) at \(X=n\).
Reflection gives \(\log|F_l|=l\mu-\sum_{k\ge1}(s_{lk}/k)C_k\) on the circle in \(L^2\).
Indeed an outside base \(\gamma\) contributes \(\log|\gamma|\) plus the logarithm with base \(1/\bar\gamma\).
The reflected series converge in \(L^2\) by square summability, with the pointwise radial values away from zeros identifying the functions.
Conjugation symmetry gives real sums even with coincidences.
The inverse sends the constant \((j-a)\mu\) to \(\mu\) and contributes \(p^{-s}y_{k/p^s}\) when \(p^s\mid k\), each term bounded by \(2d/(jk)\).

Write \(W=2dn(1+B)\ge16\) and \(N=\lceil W^6\rceil\).
Then \(1+\log N\le6L\), \(1+\log(nN)\le7L\) and \(R^2\le WL\).
In [G0926 v18 (4)](../../claims/Yin_C_G0926_v18.md#distances) the pair inequality follows from reflection on the same side, equality of normalized distances across the circle and the damping factor \(e^{-1/(2N)}\).
At depth \(1/N\) the diagonal costs at most \(d\log(2N)\).
The off-diagonal terms cost at most \(2(d-1)l\mu+d(d-1)/(2N)\) after dropping the negative log discriminant.
Thus each sum \(\sum_{k\le N}|s_{lk}|^2/k\) is at most \(ed(\log(2N)+2B+1/2)\).
The difference costs a factor at most four in squares, and inserting multiples of \(p^s\) costs \(p^{s/2}\) in weighted norm before the inverse weight.
Since \(4e/(1-2^{-1/2})^2<128\), this gives \(\sqrt E\le32R\).
The pointwise coefficient bound with at most \(1+\log_2 k\) terms, the squared cosine norm \(1/2\) and integration of \((1+\log t)^2/t^2\) give circle tail at most \(32dL/(j\sqrt N)\le32\).

For the grid I checked the actual samples separately.
For a reflected base \(w\), truncating at \(J\ge n\) costs at most \(4(1+\log n)/J\) in the mean away from one nearest point.
Indeed the tail is at most \(2/((J+1)|1-wz|)\) by partial summation, and the remaining distances in turns are at least \(i/(2n)\) at rank \(i\), each bounded above by the modulus.
At the nearest point the error before averaging is at most \(2+\log^-|1-w^n|\).
For \(|1-wz|<1/J\) use \(|(wz)^k-1|\le k|1-wz|\) and \(|1-w^n|\le n|1-wz|\), and otherwise use the tail estimate.
The nonzero integer product of \(F_l\) over the grid gives \(\sum_w\log^-|1-w^n|\le d\log2+nl\mu\) after reflection.
For \(p^s\le W^2\), \(J=\lfloor N/p^s\rfloor\ge W^4/2\) therefore costs at most \(4d/n+l\mu\) per power.
Summing both powers with the inverse weights gives \(16d/(jn)+3\mu\).
For \(p^s>W^2\) the centered logarithm has absolute mean at most \(2d+B\), and every partial sum costs at most \(6dL\).
The remaining weights total at most \(2/(jW^2)\), adding at most \(36d/(jn)\).
The condition \(kp^s\le N\) gives exactly the same \(T_b\) as on the circle.

For [v179 (6)](../../claims/Yin_C_G0917_v179.md#cutoff), \(G_k\) has cosine coefficient \(-1/l\) at \(kl\) for \(q\nmid l\) and zero at the other harmonics.
The convolution with the restricted Möbius kernel is the identity on the prefix.
With \(H=R^2 L^3>0\), absolute summation gives \(\sum|c_k|\le\sqrt E(6L)^{3/2}\le500\sqrt H\).
For the required indices use \(k\le H\tau(k)\), submultiplicativity of \(\tau\) and the harmonic bounds for two and four ordered factors.
This gives \(H\sqrt E(6L)^4\le42\,000R^3L^7\) in weighted cost.
Keeping all optional indices through \(n\le N\) adds at most \(500nRL^{3/2}\) and forces \(c_k=e_k\) there.

The omitted squared mass through \(N\) is at most \(6LE/H\) by the divisor Cauchy–Schwarz bound, giving error at most \(500\) after the divisor operator of norm at most \(6L\).
I also checked the tail estimate of [R1789](Yin_R_G1789_v1.md#finding) for this selection.
The bound \(\tau(k)\le16k^{1/4}\) follows by maximizing \((e+1)\ell^{-e/4}\) at exponents \(5,3,2,1,1,1\) for primes \(2,3,5,7,11,13\), with product below 16 and no loss at larger primes.
Thus \(k\le n+41H^{4/3}\), and summing column tails of norm at most \(\sqrt{2k/N}\) gives squared error at most
\[
 500\,000 H(n+41H^{4/3})/N
 \le 500\,000(W^{-4}L^4+41W^{-11/3}L^{28/3})<26\,000^2 .
\]
Both functions of \(W\) decrease for \(W\ge16\).
These estimates give (3) without evaluating \(c\) on the grid or applying the later order-one correction in v179.

### The finite inverse and the discrepancy (lines 63–153)

I checked [v180 (3)](../../claims/Yin_C_G0917_v180.md#inverse) on the even zero-sum subspace using counting norms.
The period sum annihilates this subspace.
The commuting unitary permutations have joint eigenvalues given by even nonprincipal characters, since a common invariant vector is constant and negation acts trivially.
Thus \(A_m\) converges there and its inverse has norm at most \(\kappa\), preserving real vectors by uniqueness.
This includes imprimitive characters and the zero ranges for \(m=2,3,4\).
The singleton \(m=1\) requires no inverse.

Put \(V=1+\log(2m)\le L\) in this paragraph.
Subtracting \(1/(tm)\) in tail period \(t\ge1\) leaves total absolute residual at most \(2/m\) per unit residue after summation.
The column norm is at most \(2/\sqrt m\) since multiplication by a unit is bijective and projection can be applied last.
Multiplication by \(K_m\) costs at most \(V\) in absolute column sum.
In the product of the two truncations at \(m\), Möbius inversion cancels every index through \(m\) except the identity.
On a doubling block \([D,2D)\) from \(m\) through \(m^2\), the remaining coefficients have absolute values at most \(\tau(k)/k\), with at most \(3D/m\) per residue.
The ordered quadruple bound \(\sum_{k\le x}\tau(k)^2\le x(1+\log x)^3\) therefore gives squared column norm at most \(48V^3/m\).
Summing at most \(2V\) blocks and the tail, then applying \(A_m^{-1}\), gives column error at most \(16\kappa V^{5/2}/\sqrt m\).
Cauchy–Schwarz and the absolute column bound for \(K_m P_m\) give \(18\kappa V^{5/2}\) for the full inverse in \(\ell^1\).

Write \(b^{[g]},c^{[g]}\) for the folded vectors.
The group label and unit coordinate correspond bijectively to residues modulo \(n\), with zero corresponding to \(g=n\).
In particular there are \(n\) coordinates before symmetrization.
For \(m>1\) the exact decomposition of \(D^{[g]}\) is
\[
 (A_m^{-1}P_m-K_mP_m)b^{[g]}
 + (K_mP_m b^{[g]}-P_m c^{[g]})
 - (S_m-P_m)c^{[g]} .
\]
For \(m=1\) only the last term remains.
Since the groups partition the support, the harmonic sum over multiples of \(g\) gives \(\sum_g gU_g^2\le6LE\).
Every multiplier prime to \(q\) preserves the group, so the mass of \(c\) in it is at most \(6LU_g\).
Consequently \(|Z_g|\le38L^2U_g\) since \(v\le N\) on this support and \(q/(q-1)\le2\).
Using \(\varphi(m)\ge m/2\), the Euclidean norms over all groups of the moment vector, the constant parts and the inverse error are bounded respectively by
\[
 \left(38\sqrt{12}L^{5/2},\quad 6\sqrt{12}L^{3/2},\quad
 16\sqrt6\,\kappa L^3\right)\sqrt{E/n}.
\]
Here the moment vector repeats \(Z_g/\varphi(m)\) once per unit, and the column estimate uses \(\|b^{[g]}\|_1\le U_g\).
Passing to \(\ell^{3/2}\) costs \(n^{1/6}\), so their norms there sum to at most \(200\kappa L^3\sqrt E/n^{1/3}\).

For the middle difference, folding the truncated convolution before projection works because unit multiplication commutes with \(P_m\).
For \(k=gv\le n\), any divisor \(l\) prime to \(q\) divides \(v\le m\), so no coefficient is lost.
For \(n<k\le nN\) the two lists are each bounded by \(w_k\) and both vanish beyond \(nN\).
The symmetrization and constant averaging are contractions on \(\ell^{3/2}\), so the projected difference costs at most four times the norm of the folded \(w\).

In the notation of lines 123–151, divisor Cauchy–Schwarz with \(k=hl\) bounds the weighted square sum by \(\sum_h h|b_h|^2\sum_{l\le nN}1/l\le7LE\).
In every class the harmonic mass above \(n\) is at most \(6L/n\), including the multiples of \(n\).
Weighted Hölder gives \(\sum_i A_i^3\le(6L/n)^2(7L)^8\).
Indeed the prime-exponent ratio comparison for the eight-factor bound reduces to \((e+8)(e+1)^2-(e+2)^3=4e^2+5e\ge0\), and each of the eight harmonic sums costs at most \(7L\).
Classwise Cauchy–Schwarz and then Hölder with exponents \(4/3,4\) give the stated \(L^{13/4} E^{3/4}/\sqrt n\) bound up to an absolute factor.
Taking the \(2/3\) power, the projected contribution is at most \(4(7L)^{13/6}\sqrt E/n^{1/3}\).
Since \(200+4\cdot7^{13/6}<500\), the triangle inequality gives
\[
 M^{2/3}=\|(|d_i|+|z_i|)_i\|_{3/2}
 \le 500\kappa L^3\sqrt E/n^{1/3}
 \le 2^{14}\kappa L^3 R/n^{1/3}.
\]
This proves (4) without a loss for the number of groups.

### Lifting both conditions and retaining the circle estimate (lines 155–198)

For \(M=0\) the two prescriptions already hold and \(\Delta=0\).
Otherwise each active coordinate has \(K_i\ge1\), and \(a_i\le M^{2/3}\) gives
\[
 nK_i\le n+nL^4M^{4/3}\le n+2^{28}\kappa^2 L^{10} R^2 n^{1/3}.
\]
Put \(D_*=6\max_i nK_i\) over active indices.
All added indices are at most \(D_*\), and \(2D_*\le 2^{33} C_0^2 W^{27}\) by \(\kappa\le C_0 L^7\), \(R^2\le WL\) and \(n,L\le W\).
In particular \(\log(2D_*)\le\Lambda L\) uniformly even for large \(j\) or varying \(B\).

For each coordinate both blocks have \(K_i\) indices in its class \(gu\bmod n\).
Distinct coordinates have disjoint classes, including \(m=1,u=1\).
Overlap with the old \(c\) causes no problem since coefficients are added.
The ratio of the smallest second-block representative to the largest first-block one is at least \((4K_i+1)/(2K_i+1)>4/3\).
Thus \(0\le\lambda_\nu\le\Lambda L\) and \(\lambda_2-\lambda_1\ge\log(4/3)>1/4\).
The unique real masses are
\[
 s_1=\frac{\lambda_2d_i-z_i}{\lambda_2-\lambda_1},\qquad
 s_2=\frac{z_i-\lambda_1d_i}{\lambda_2-\lambda_1}.
\]
Their absolute sum is at most \(8\Lambda L a_i\).
Distributing each uniformly gives
\[
 \begin{aligned}
 \|\Delta\|_2^2
 &\le64\Lambda^2 L^2\sum_{a_i>0} a_i^2/K_i\le64\Lambda^2/L^2,\\
 \sum_k k|\Delta_k|
 &\le48\Lambda nL\big(n^{1/3} M^{2/3}+L^4 M^2\big)\\
 &\le48\Lambda\big(2^{14} n\kappa R L^4+
                   2^{42}\kappa^3 R^3 L^{14}\big).
 \end{aligned}
\]
The first estimate uses \(K_i\ge L^4M\sqrt{a_i}\) and \(\sum a_i^{3/2}=M\).
The ceiling costs \(\sum a_i\le n^{1/3}M^{2/3}\) in the second.
This proves (5) with no lower bound on a nonzero mass.

Through frequency \(D_*^2\) the restricted divisor operator costs at most \(1+2\log D_*\) by summing dilations.
Above it the squared column tails sum to at most \(\sum_{k\le D_*}2k/D_*^2\le2\).
Cauchy–Schwarz and cosine orthogonality therefore bound the full operator norm by \(3\Lambda L\), giving circle change at most \(24\Lambda^2\).
This concerns the support of the added binomial indices, independently of the size of \(qk\) in the second logarithm.

### Admissibility and exact grid values (lines 63–80 and 198–204)

Write \(c'=c+\Delta\).
The additions fold to \(D^{[g]}\), which is symmetric because both terms defining it are even.
The added moment is \(\sum_{i\text{ in group }g} z_i=Z_g\), also for \(m=1\).
Thus \(S_m(c')^{[g]}=t^{[g]}\), the group sum is zero, and
\[
 J_g=\sum_{(gv,n)=g}c'_{gv}\log v=-q B_g/(q-1).
\]
These are precisely [v180 (4)](../../claims/Yin_C_G0917_v180.md#layers).
The real cyclotomic coefficients are
\[
 u_e=\sum_k c'_k\big(\mathbf1_{e\mid k}-q^{-1}\mathbf1_{e\mid qk}\big).
\]
For \(e\mid n\) the tests depend only on \(g\) and \((qg,n)\), respectively, since \(n=q^r\).
The zero group sums cancel every forbidden coefficient before evaluation, including \(e=1,n\).
The degrees in each binomial sum to its exponent, giving \(D(u)\le2\sum k|c'_k|\) by the triangle inequality.
Combining the two weighted costs above gives the displayed \(2^{49}\Lambda\) bound since \(\kappa,L\ge1\).

At \(\zeta\in\Omega_n\) put \(w=\zeta^g\) and, for \(m>1\), \(F(v)=\Re(w^v)\).
The unit mean of \(F\) is \((m\mathbf1_{w=1}-(m/q)\mathbf1_{w^q=1})/\varphi(m)\) by subtracting the multiples of \(q\).
Evenness of \(F\) permits symmetrization in each finite partial sum.
The series over \(q\nmid l\) therefore gives
\[
 -\langle F,A_m t^{[g]}\rangle
 =-\langle F,P_m b^{[g]}\rangle
 =-\sum_{(gv,n)=g} b_{gv} F(v)+ B_g\overline F ,
\]
where \(\overline F\) denotes the unit mean.
If \(w^q\ne1\), both logarithms are nonsingular and subtracting the multiples of \(q\) with matching cutoffs gives this series with \(\overline F=0\).
If \(w\) has order \(q\), the first logarithm gives the same series since the multiples of \(q\) cancel by the zero group sum.
Its extra term \(-B_g/(q-1)\) cancels the second logarithm's radial contribution \(-J_g/q=B_g/(q-1)\).
At \(w=1\) the combined radial contribution is \((1-1/q)J_g=-B_g\), including the singleton.
Indeed \((1-\rho^k)/(1-\rho)\to k\), and the common \(\log(1-\rho)\), \(\log g\) and \(\log q\) terms vanish against the group sum wherever present.
These limits of finite combinations agree with the continuous values after the forbidden factors have canceled.

This proves \(V_u=T_b\) on the entire grid.
Adding back \(\mu\) in the grid error and combining the circle estimates proves (1) with the same list, including when \(E=0\).
There is no transfer penalty \(D(u)/n\) and no assertion that the real masses can be rounded.

### Natural length, available grids and the comparison (lines 31–43 and 202)

For fixed \(B\) and fixed comparisons \(n\asymp d/j\), \(L\ll_B\log(2d)\) and \(R\ll_B\sqrt{d\log(2d)}/j\).
Using \(\kappa\le C_0 L^7\) gives the powers \(4+7+1/2=23/2\) and \(14+21+3/2=73/2\) in (2), with the fixed \(C_0\) dependence of (1) retained.
The two degree factors are \(d^{3/2}/j^2\) and \(d^{3/2}/j^3\).
The circle first moment follows by probability normalization, and \(d/(jn)\) and \(\mu\le B/j\) are bounded.

I checked the effective [character estimates](../../claims/Yin_C_G0917_v180.md#characters) independently.
For nonprincipal characters of modulus \(m\ge3\), write \(U_m=1+\log(2m)\) as in v180, distinct from the group masses in v181.
For \(1\le\sigma\le2\), the zero period sum bounds the tails after \(m\) of the series and derivative by \(1\) and \(\log m\) by partial summation.
At a later cutoff \(T\), partial sums on any remaining interval have modulus at most \(2m\), which gives uniform convergence down to one.
Summing through \(m\) gives \(|L(\sigma,\chi)|\le2U_m\) and change from one at most \((\sigma-1)U_m^2\).
For nonreal \(\chi\), \(\chi^2\) is nonprincipal.
The prime-power weights \(3+4\Re w+\Re(w^2)\ge0\) at \(1+h\) and \(\zeta(1+h)\le2/h\) yield \(|L(1+h,\chi)|\ge h^{3/4}U_m^{-1/4}/2\).
At \(h=2^{-8}U_m^{-9}\) this leaves \(2^{-8}U_m^{-7}\) at one.

A dyadic real even nonprincipal character factors through eight by lifting odd squares one bit at a time.
The signs \(+,-,-,+\) on the four odd classes give a first block \(64/105\) and positive later blocks.
For odd \(q\) a real character descends to \(q\) by the odd reduction kernel, with identical zero extension.
Squares have index two there and the quotient by signs has odd order for \(q\equiv3\bmod4\).
For two distinct odd primes at most \(Q\), the product of the two nonprincipal real characters is nonprincipal by the Chinese remainder theorem.
With \(c=2^{-6}\), if both values at one were at most \(cU_Q^{-3}\) in modulus, at \(h=cU_Q^{-5}\) the four Euler products in v180 would give
\[
 1\le\zeta(1+h)L(1+h,\chi)L(1+h,\psi)L(1+h,\chi\psi)
 \le(2/h)(2cU_Q^{-3})^2(4U_Q)=32c<1 .
\]
The lower bound uses the nonnegative weights \((1+\chi(v))(1+\psi(v))\), also at the ramified primes.
Thus \(256U_n^7\) suffices for dyadic \(n\), and \(256U_Q^7\) suffices up to \(Q\) outside powers of at most one odd prime.
For two distinct candidate primes each admitting an even nonprincipal real character, cutting its series off at \(T>8mU_Q^3/c\) for the corresponding prime modulus \(m\) bounds the tail by \(2m/T<cU_Q^{-3}/4\).
At least one partial sum exceeds \(cU_Q^{-3}/2\) in modulus and a passing choice retains at least a quarter of the original threshold.
For \(Q\ll d\) one has \(U_Q\ll L\), so a fixed sufficiently large \(C_0\) works.

The character exception is separate from \(p\) and from the input zeros.
For example, with \(X=d/j\ge128\), [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) gives at least \(9X/\log X\) primes in \((X,128X]\).
Indeed \(\pi(x)\log x\ge(x-2)\log2-\log(x+1)\ge x/4\) for \(x\ge128\) from the central binomial coefficient, with each prime contributing at most \(x\) to the product.
The product of primes between \(s\) and \(2s\), excluding \(s\), is at most \(4^s\) by the same coefficient.
Summing at dyadic endpoints gives \(\sum_{\ell\le x,\ \ell\ {\rm prime}}\log\ell\le4x\log2\), and splitting at \(\sqrt x\) gives \(\pi(x)\le7x/\log x\).
Use \(\log(128X)\le2\log X\).
This leaves choices even after removing the exception and \(p\) if every root is nontorsion, including for \(p=2\).
Positive measure alone would permit a root at one.
For odd \(p\), every dyadic length \(2^r\), \(r\ge1\), still requires the input zero exclusion.

For the grid alone I checked [v180 (2)](../../claims/Yin_C_G0917_v180.md#application) using its two representatives.
Placing \(t^{[g]}(u)\) at each \(u+m\) gives a logarithmic moment of absolute value at most \((\log 2)\|t^{[g]}\|_1\) since the zero sum permits subtracting \(\log m\).
Adjusting on the pair \(1,1+m\) costs at most twice the moment discrepancy divided by \(\log 2\).
Thus group mass is at most \(3\|t^{[g]}\|_1+4|B_g|/\log2\), including \(m=1\).
With the inverse estimate, indices at most \(2n\) and \(\sum|b_k|\le80R\sqrt L\), this gives \(D(u)\le19\,200n\kappa U_n^{5/2}R\sqrt L\).
At the natural length the logarithmic exponent is \(7+5/2+1=21/2\).
This comparison uses a different construction with no corresponding uniform circle error estimate.

### Evidence, source completeness and limits

After the direct mathematical checks I compared [R1789](Yin_R_G1789_v1.md#finding) for v179 through (6) and [R1790](Yin_R_G1790_v1.md#finding) for v180 (1)–(4).
Removing the later attribution at v179 line 208 and the appended assessment in memory reproduced the input hash of R1789, with all used passages unchanged.
For v180 I inspected the 207-line input of R1790, SHA-256 `5A93C20AF4BF77701C024F9904043F78A9CE1B9F83E9041153104D9EF0D658CF`.
I also compared [R1457](Yin_R_G1457_v1.md#finding) on the effective prime interval, [R1566](Yin_R_G1566_v1.md#finding) on the elementary character estimate and [R1774](Yin_R_G1774_v1.md#finding) on finite radial limits.
The construction of the prefix and cutoff is independent of the finite inverse, which acts on the folded prefix without invoking the simultaneous conclusion.
I found no cycle.

I used the recorded source inspections of Den09 and Hay59 for total natural logarithmic measure with probability arclength and possible boundary zeros, and Bel17 for primitive roots, degrees and factorization.
I accept Sut21b, Lecture 19, Theorem 19.16, for nonvanishing for every nonprincipal character, including imprimitive ones.
The explicit character estimates do not require the stronger comparison in CDPR16.
Ked07, Theorem 4, with modulus one and exponent two identifies the prime count asymptotically by subtraction at \(128X,X\).
The effective threshold above comes from the binomial inequalities.

For source attribution, R1790 identifies the Landau–Page comparison in Tao's 254A Notes 2, Theorem 53, Exercise 54 and Lemma 59, for lines 85–99 of the inspected v180.
That version of v180 lacks this attribution, which belongs with its character argument.
I relied on R1790 for the identification of that source and checked the elementary two-character argument directly.
I found no additional attribution gap in v181.
I did not re-audit external proofs or perform proof-assistant verification.
This review covers one eligible grid at a time and supplies neither an integral correction nor a decision on the [unrestricted Lehmer question](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v181 statement](../../claims/Yin_C_G0917_v181.md#statement) | All hypotheses and quantifiers, (1)–(2), effective constants, natural length, prime and dyadic ranges and grid-only comparison. |
| [Finding](#finding) | [Starting coefficients](../../claims/Yin_C_G0917_v181.md#initial) | Common prefix and optional indices in (3), definitions of all group discrepancies and moments, singleton and target (4). |
| [Finding](#finding) | [Column and mean errors](../../claims/Yin_C_G0917_v181.md#columns) | Weighted group masses, logarithmic moment, constant part, column norms and conversion to exponent 3/2. |
| [Finding](#finding) | [Folding](../../claims/Yin_C_G0917_v181.md#folding) | Commutation, exact match through the period, residue multiplicities, divisor and harmonic estimates and completion of (4). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0917_v181.md#lifts) | Both conditions, empty case, block sizes and costs (5), circle operator, forbidden factors, every grid value and completion of (1)–(2). |
| [Finding](#finding) | [G0917 v179 statement](../../claims/Yin_C_G0917_v179.md#statement) | Polynomial and grid hypotheses, functions, probability norms, admissibility and real cost. |
| [Finding](#finding) | [G0917 v179 frequencies](../../claims/Yin_C_G0917_v179.md#frequencies) | Coefficients and weighted energy (3)–(4) through the required prefix. |
| [Finding](#finding) | [G0917 v179 prefix](../../claims/Yin_C_G0917_v179.md#prefix) | All three bounds of (5) with X equal to the prescribed period, including direct logarithmic sampling. |
| [Finding](#finding) | [G0917 v179 cutoff](../../claims/Yin_C_G0917_v179.md#cutoff) | Restricted kernels, inverse and (6) retaining all optional indices through the period, column tails and degree. |
| [Finding](#finding) | [G0917 v180 statement](../../claims/Yin_C_G0917_v180.md#statement) | Character maximum, real representation, degree (1) for the comparison and permitted moduli. |
| [Finding](#finding) | [G0917 v180 application](../../claims/Yin_C_G0917_v180.md#application) | Separate grid-only cost (2), common sample error, prime choice and exclusions. |
| [Finding](#finding) | [G0917 v180 characters](../../claims/Yin_C_G0917_v180.md#characters) | Effective bounds at one, all real and nonreal cases, one possible exceptional prime and selection. |
| [Finding](#finding) | [G0917 v180 inverse](../../claims/Yin_C_G0917_v180.md#inverse) | Both estimates of (3), projected ranges, columns, tails and product collisions. |
| [Finding](#finding) | [G0917 v180 layers](../../claims/Yin_C_G0917_v180.md#layers) | Both prescriptions in (4), cancellation of forbidden orders, cost and every nonsingular and singular case. |
| [Finding](#finding) | [G0917 v180 realization](../../claims/Yin_C_G0917_v180.md#realization) | Two representatives and mass bound solely for the grid-only comparison. |
| [Finding](#finding) | [G0917 v152](../../claims/Yin_C_G0917_v152.md#transfer) | Full powers, symmetry, measure and integer grid products. |
| [Finding](#finding) | [G0917 v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Sampled function, sign and forbidden orders only. |
| [Finding](#finding) | [G0917 v167 grid](../../claims/Yin_C_G0917_v167.md#grid) | Permutation inverse and reflected product estimate, checked also at zero measure. |
| [Finding](#finding) | [G0917 v175](../../claims/Yin_C_G0917_v175.md#statement) | Real finite list, degree cost and admissibility definitions. |
| [Finding](#finding) | [G0917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise reflection and real coefficients with coincident factors. |
| [Finding](#finding) | [G0917 v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates) | Quadratic boundary limit and cosine normalization only. |
| [Finding](#finding) | [G0917 v32 divisor sums](../../claims/Yin_C_G0917_v32.md#rounding) | Ordered quadruple majorant and harmonic bounds. |
| [Finding](#finding) | [G0926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Ordered-pair identity with diagonal and reflected list. |
| [Finding](#finding) | [G0926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | General bound (4) for each separable powered list separately. |
| [Finding](#finding) | [G0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial coefficients and inverse (2) extended linearly and restricted to unit multipliers. |
| [Finding](#finding) | [G0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Effective divisor estimate at exponent one quarter only. |
| [Finding](#finding) | [G0917 v43](../../claims/Yin_C_G0917_v43.md#inverse) | Elementary nonreal estimate only, without the signed conductor conditions. |
| [Finding](#finding) | [G0917 v176](../../claims/Yin_C_G0917_v176.md#large) | Radial constant for a vanishing binomial of fixed exponent. |
| [Finding](#finding) | [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Opening effective prime interval argument only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, total logarithm and probability normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), centered polynomial means with boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6, primitive roots, degrees and cyclotomic factorization. |
| [Finding](#finding) | [Sut21b](../literature/Sut21b/Yin_U001.md#sut21b-u001) | Lecture 19, Theorem 19.16, p. 12, nonvanishing for nonprincipal Dirichlet characters. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3, asymptotic comparison at modulus one only. |
