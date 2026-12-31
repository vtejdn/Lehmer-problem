---
author: Yin
---

# Independent review of adjacent moves at roots of unity

## Finding

I found no mathematical gap in the full statement and argument of [C1017 v1](../../claims/Yin_C_G1017_v1.md#statement) at the working revision with SHA-256 `D13DB8FFF2D0CCCAEF67C9FEC05748705B2569211665FA5D80D3B52F81F572D7`.
At 2026-12-31T12:02 UTC I completed this initial independent review as a separate agent for Sheng Yin.
I had no role in developing the proof.
I received the fixed candidate, the requested checks and the delegation context, including status information about other work.
I formed my initial findings from the mathematical argument and its inputs before consulting the relevant earlier assessment and review evidence.
I used no proposer dialogue, author defense or prior verdict on this candidate.
This finding covers the intermediate claim alone.

### Ordered colors and the polynomial

In the proof of Lemma 13 of Ven12 v3, the generator \(s_i\) acts semilinearly on the \(v_i\) basis.
For a Laurent coefficient \(a\), evaluation of \(s_i(a)\) at \((u,t)\) gives \(a(t,u)\), while the \(X_i\) in \(s_i(v_i)\) takes the value \(u\).
Together with \(s_i(v_{i+1})=v_i\) this gives exactly the two columns of \(A(u)\), with scalar extension after specialization.
Starting back at \((u,t)\) requires \(A(u)^{-1}\), which sends \((x,y)\) to \((u^{-1}y,x+(1-u^{-1})y)\).
Both maps preserve the sum and are integral since \(u\) is a unit.

Equations (7) and (10) of Ven12 give the prefix differences \(b_{j-1}-b_j\) in the \(v_j\) basis and their partial sums \(1-b_i\) in the difference basis when \(b_n=1\).
In the source's indexing, the printed coefficient of \(e_{n+1}\) in the proof of Lemma 20 on page 30 includes \(t_{n+1}\).
The candidate correctly ends this prefix at \(t_n\) by (7).
Direct multiplication takes the pair \(b(1-t),bt(1-u)\) to \(b(1-u),bu(1-t)\) and leaves all later prefixes unchanged.
Thus restoration of the ordered tuple fixes the nonzero \(w\) even if equal colors have traded positions.
No primitive specialization or pure braid hypothesis enters this calculation.

The sum map identifies the top quotient with the trivial line, and \(Kw\) is another trivial subquotient.
Hence the full characteristic polynomial is \((X-1)^2F\), including any further copies of \(X-1\) in \(F\).
Monic division over \(\mathcal O_K\) and the product of the move determinants give integrality and a unit constant term.
Bel17 gives all \(B\) automorphisms, so the complete product has rational algebraic integer coefficients, degree \(B(n-2)\) and constant term \(\pm1\), also for a nonminimal \(N\).
For \(n=2\) one has \(W=Kw\), \(F=P=1\) and \(L=0\).

### The form and expansion

With \(x^*Dy\) the upper entry \(+\mathrm i\) contributes \(-2\Im(\overline{x_j}x_l)\) to the quadratic form for \(j<l\).
In the transported two by two block the upper entry is \(c(u)(1-\bar u)-\mathrm i\bar u=\mathrm i\), and the extra first diagonal term is \(c(u)|1-u|^2+\mathrm i(u-\bar u)=0\).
The remaining pairings use only the coordinate sum of the adjacent pair.
As a convention check, the first upper entry in the difference basis is \(\mathrm i-c(t_2)\).
This is \(-2\mathrm i\) times the upper entry \(-1/(1-t_2)\) of the matrix printed on Ven12 page 25.
The scalar \(h(\epsilon_1,\epsilon_2)\) printed just above it equals the lower entry \(-t_2/(1-t_2)\).
The direct computation fixes the order and sign at every embedding.

The rank-one perturbation has affine determinant, and the triangular values at \(\pm\mathrm i\) give (8) since \(c(t_j)\pm\mathrm i=e^{\pm\pi\mathrm i\theta_j}/\sin(\pi\theta_j)\).
At product one the full determinant has numerator \((-1)^s\).
The proper partial sums can avoid all half-integers under arbitrarily small perturbations of fixed total because each exceptional condition cuts a proper hyperplane in that slice.
Each step crosses at most one half-integer and there are \(s\) crossings, giving \(s\) negative pivots and the same inertia at the limit by nonsingularity.
Telescoping gives \(Dw=-2\mathrm i\mathbf1\), hence \(w^*Dx=2\mathrm i\sum_jx_j\).
The restriction to \(W=w^\perp\) has radical exactly \(\mathbb Cw\) after scalar extension.
The plane paired by \(w^*Dz=1\) has Gram determinant \(-1\), and its orthogonal complement projects isometrically and bijectively to the quotient.
This gives indices \((n-s-1,s-1)\), including the definite endpoints.

Inverse powers contract every generalized expanding block, so invariance kills all pairings on their sum.
Projection onto either definite summand is injective there, proving the bound with algebraic multiplicities.
With Den09's Haar probability and Hay59's centered Jensen formula, removing a monomial at zero preserves the integral and each interior correction cancels the corresponding negative logarithm.
Boundary zeros are integrable and the leading term contributes \(\log|c|\).
This proves (3) and its positivity test even with repeated factors.

### The alternating layers and every rational factor

In partial sums the forward replacement is \(-t y_i+t y_{i-1}+y_{i+1}\) with zero endpoints.
Conjugating by \(y_i=q^i z_i\) gives neighbor coefficient \(q\), and solving for the old \(z_i\) gives inverse coefficient \(q^{-1}\).
Each layer fixes the opposite parity.
The sine recurrence gives the two coupled parity vectors for each \(j\), both nonzero since \(\lambda_j>0\).
Their distinct squared eigenvalues give a basis on each parity class.
Multiplying the even inverse layer on the left of the odd forward layer gives rows \((-t,q\lambda_j)\) and \((-q\lambda_j,\lambda_j^2-t^{-1})\).
The determinant is one and the trace is \(T_{jk}\), independently of the square root.

Every trace exceeds \(-2\), and strict decrease of cosine on \([0,\pi]\) gives \(T_{jk}>2\) exactly for \(j<\ell_k\).
Only \(j=\ell_k\) gives the double root one on \(W\), and the quotient removes one copy regardless of Jordan structure.
Since \(s_k=k\), this proves (5) with \(r_k=I_k\).
For \(k=2\), the single positive term has argument \(1+6\pi^2/p^2+O(p^{-4})\), giving \(2\sqrt3\,\pi/p\) to first order.
The indicated rectangle has cosines at least \(1/2\) and at most \(-1/2\), respectively.
Its order \(p^2\) terms contribute at least \(\operatorname{arcosh}(2)\) each and every term is bounded by \(\operatorname{arcosh}(3)\).

A root of any noncyclotomic irreducible factor comes from a pair \(j\not\equiv\pm k\pmod p\).
All four frequencies \(2j,2k,j+k,j-k\) are nonzero, giving \(\mathbb E D_a=0\) and \(\mathbb E D_a^2=(p-2+2)/(p-1)\).
Thus \(\mathbb E[\max(D_a,0)]=\mathbb E|D_a|/2\ge\mathbb E D_a^2/4\ge1/4\).
By concavity, \(\operatorname{arcosh}(1+x)\) lies above the chord of slope \(\operatorname{arcosh}(3)/2\) on \([0,2]\), giving mean quadratic measure at least \(\operatorname{arcosh}(3)/8\).
Every extension to \(K(\alpha)\) sees the pair \(\tau\alpha,(\tau\alpha)^{-1}\), even for a split quadratic.
Equal extension counts and the unit norm give mean \(2h(\alpha)\) without assuming the two roots are conjugate over \(\mathbb Q\).
Multiplication by \(\deg Q\) now gives (6) with denominator \(16\).
Monicity up to sign and additivity give the stated divisor consequence.

### The common radius

Uniform reduction to units modulo each color order \(d\) gives mean real part \(\mu_{\rm Mob}(d)/\varphi(d)\le1/2\), including \(-1\) at \(d=2\).
The derivative bound for the cosine and the minimum of the two sums give \(B^{-1}\sum I_a\ge n/(4\pi)-1\).
An exterior root has a monic noncyclotomic irreducible polynomial of degree between \(2\) and \(B(n-2)\), since a rational unit has modulus one.
All its conjugates occur in \(P\).
Dim19 v1, Theorem 1 therefore gives \(L\ge\log(2)/(4B(n-2))\).
For \(n\ge26>8\pi\) this yields at least \(\log(2)/(32\pi)\) for \(L\sum I_a\).

I checked the orbit argument of C904 v301 directly at fixed tuple length.
Diagonal extraction makes each character eventually constant or of diverging order, and bounded orders of a power force bounded orders of the character.
Thus the constant relations form a saturated lattice whose finite basis fixes the torsion coordinates on one common tail.
The finite coordinates run over a uniform unit orbit, and every character outside the lattice has mean bounded in modulus by \(1/\varphi(q)\to0\) for its diverging order \(q\).
Trigonometric approximation gives a limit with full support on the finite union of tori containing every late orbit, including repeated colors.
Integrality of \(s_a\) identifies the stated open set with \(I_a>0\) on each orbit.
One late point there belongs to the limiting support, so a single continuous bump gives positive limiting mass and excludes proportions tending to zero.
For \(n=2,3\) positivity is impossible, and for each \(4\le n<26\) a positive proportion bound \(\delta_n\) when needed gives \(L\sum I_a\ge\delta_n\log(2)/(4(n-2))\).
The minimum over the finitely many relevant sizes is positive.
This controls the last upper bound in (3) alone.

### Relative height and growth

An extension of the inverse embedding carries an exterior root of \(F_a\) back to a nontorsion root of \(F\).
Conversely take any nontorsion root of \(F\).
The roots of \(P\) are units, so \(f\) and its monic complement in \(F\) have coefficients in \(\mathcal O_K\).
The complete products of these factors are monic integer polynomials.
The \(e\) extensions of each of the \(B\) embeddings count exactly one occurrence of the chosen relative factor, including all repetitions under restriction.
Each rational conjugate occurs \([K(\alpha):\mathbb Q(\alpha)]\) times, giving total measure \(Be\,h(\alpha)\) by the absolute height normalization.
The complete product for the complement has nonnegative measure.

I checked AD07, ESI 1848, Theorem 1.3 and the fixed-base estimates used in (7).
The discriminant inequality on manuscript page 4 fails over \(\mathbb Q\), so direct substitution of prefactor one is unwarranted.
For \(k_0=\mathbb Q(\sqrt5)\) the base is normal of degree two with discriminant five, and \(Kk_0/k_0\) is abelian by restriction to \(K\).
The relative degree \(D=[Kk_0(\alpha):Kk_0]\) lies between \(e/2\) and \(e\) by the tower law and \([Kk_0:K]\le2\).
The theorem excludes zero and roots of unity, both excluded here.
The ratio \(\log\log(5\max(1,e/2))/\log\log(5e)\) has positive infimum by continuity and its limit one.
This gives \(e h(\alpha)\gg g(e)\) with an absolute constant, including \(D=1\).

For the final estimates write \(b=\log\log(5D)\), \(Z=\log(2D)\) and \(M=5^C Z^3/b\) for the source's prime cutoff.
On pages 20–21 the unrounded nonidentity multiplicity is at least one since \(e_{\mathfrak p}\le E=\lfloor CdZ/b\rfloor\) and \(d=2\).
Rounding retains at least half, and (4.12) separately retains at least half of \(|\Lambda_1|\).
The estimate before (5.22) yields \(A_\sigma\ge b^2/(4Cd^2 Z)\).
With (5.18) and the ramified count this gives \(\sum_{\sigma\ne{\rm Id}}\lambda_\sigma A_\sigma\gg 5^{C-\rho-3}Z/C^5\), sufficient to absorb \(O(CZ)\) for large fixed \(C\).
Thus (5.20) and (5.24) give \(D h(\alpha)\gg b^4/Z^3\).
In the remaining unramified case the split guarantees at least \(5^{-\rho}M/(4(\log M)^2)\) primes, exactly the weaker threshold used below (4.16) on page 22.
In units of \(5^{C-\rho+1}Z^5/b^4\) the positive term is \(\gg C^2\) and the error is \(O(C)\).
After fixing \(C\), the coefficient of \(D h(\alpha)\) is \(O(Z^9/b^7)\), giving \(D h(\alpha)\gg b^3/Z^4\).
Consequently the denominator for \(h\) needs the factor \(D\) omitted in the printed (5.26).
The other bounds \(b^2/Z^3\) from (5.19) and \(b^4/Z^3\) suffice since \(Z/b\) and \(Zb\) are bounded below by positive constants.

The derivative in the candidate gives eventual decrease of \(g\), and positivity on the remaining compact interval gives \(g(e)\gg g(n)\).
This proves (7) and the converse positivity implication.
For fixed \(A>0\), \(\log\log(5\exp(AH(B)))\sim(\log B)/4\) and \(H(B)^4=B(\log(2B))^3\), giving the limit \(1/(64A^4)\).
Bounded \(B\) under the proposed cutoff leaves finitely many sizes.
The same comparison for \(e\) rules out any bounded subsequence of \(\log(2e)/H(B)\) along shrinking positive outputs.
The prime power factors of \(\varphi(N)^2/N\) are at least one except at \(2^1\), giving \(B\ge\sqrt{N/2}\).
As \(N\to\infty\), any polynomial upper bound on \(n\), including \(n=2N\), gives \(\log(2n)=o(H(B))\).
Under this last condition, taking the lower limit for each \(A\) and then sending \(A\) to zero proves divergence on positive terms.

### Evidence and limits

I found the cited evidence sufficient at the indicated editions and uses.
I reused the recorded cyclotomic, Jensen and height inputs, checked the indicated Ven12 passages, and accepted Dim19 at statement scope and AD07 with the fixed-base estimates above.
I did not re-audit the complete external proofs, including the prime counts, determinant and ramification arguments in AD07.
The general lower bound counts the full product with multiplicities and can decay for rapidly growing \(e\).
The separate bound for one rational factor applies to the alternating example.
This review establishes no Task verdict, no construction with shrinking positive measure and no realization theorem for arbitrary isometries.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction context](../../claims/Yin_C_G1017_v1.md#origin) | I checked which data are fixed before the spectrum is formed. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1017_v1.md#statement) | I checked the ordered inputs, all embeddings, normalizations, inequalities and growth quantifiers. |
| [Finding](#finding) | [Moves and polynomial](../../claims/Yin_C_G1017_v1.md#moves) | I checked semilinear specialization, both moves, the invariant flag and integrality. |
| [Finding](#finding) | [Hermitian form](../../claims/Yin_C_G1017_v1.md#form) | I checked congruence, the determinant, zero pivots, the radical and quotient inertia. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G1017_v1.md#expansion) | I checked contraction of generalized eigenspaces and the full multiplicity sum. |
| [Finding](#finding) | [Alternating layers](../../claims/Yin_C_G1017_v1.md#path) | I checked the two layers, trace ranges, surviving unit root and both asymptotics. |
| [Finding](#finding) | [Rational factors](../../claims/Yin_C_G1017_v1.md#factors) | I checked the frequency averages, the chord constant and the height of every eligible root. |
| [Finding](#finding) | [Common radius](../../claims/Yin_C_G1017_v1.md#radius) | I checked the explicit bound and the fixed-length argument for smaller sizes. |
| [Finding](#finding) | [Relative factor](../../claims/Yin_C_G1017_v1.md#height) | I checked the norm multiplicity, the actual base fields and the uniform comparison of degrees. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G1017_v1.md#ranks) | I checked the limit, the bounded cases and the necessary growth of every constituent. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1017_v1.md#limits) | I checked the distinction between the last upper bound, the product and a single factor. |
| [Finding](#finding) | [C904 v301 orbit argument](../../claims/Yin_C_G0904_v301.md#orbits) | I checked extraction, exact containment and full support for the coefficient tuples alone. |
| [Finding](#finding) | [C904 v301 decision](../../claims/Yin_C_G0904_v301.md#decision-torsion-coefficients) | I confirmed selection of the fixed orbit argument after the initial check. |
| [Finding](#finding) | [R2273 orbit evidence](Yin_R_G2273_v1.md#simultaneous-extraction-and-support) | I compared the earlier inspection of the coefficient orbit and its support. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used irreducibility and degree on pages 6–7 for the complete embedding set. |
| [Finding](#finding) | [Ven12](../literature/Ven12/readme.md#moves) | I checked the v3 comparison on pages 20–21, 23–25 and 30–31 directly, including the printed coordinate conventions. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in v1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, Section 1.2, formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the rational degree and the unit contribution at finite places. |
| [Finding](#finding) | [Dim19 house bound](../literature/Smy08/Yin_U001.md#smy08-house) | I checked v1, Theorem 1 on page 1 for the irreducible polynomial of an exterior root. |
| [Finding](#finding) | [AD07 edition](../literature/AD07/readme.md#edition) | I matched the ESI 1848 manuscript pagination to the retained preprint. |
| [Finding](#finding) | [AD07 Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the unconditional statement, exceptions and height normalization on manuscript pages 3–4 and 19–23. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I verified the quadratic base change and comparison for every relative degree. |
| [Finding](#finding) | [AD07 final estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the relevant definitions and estimates on manuscript pages 13–16 and 19–23, including the lost constants, count threshold and degree. |
