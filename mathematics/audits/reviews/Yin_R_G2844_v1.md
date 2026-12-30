---
author: Yin
---

# Independent review of the exterior roots forced by a single moving cluster

## Finding

I found no mathematical gap in the full [statement and proof](../../claims/Yin_C_G0997_v1.md#statement) of Yin_C_G0997_v1 at the specified working revision.
Both inequalities in (1) hold simultaneously and uniformly over the stated range, including changes of sign between inputs and unrestricted multiplicities.
The counting consequences, the Farey specialization and the exact real comparison follow at their stated scopes.
This is an intermediate proof review and makes no Claim adoption or Task decision.

I reached this finding at 2026-12-30T09:23 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in developing or repairing the proof.
I checked the complete working file through line 591 at SHA-256 `193CB46C2BE3990B90B5CCF75BE62B7DB04937BA27668F6B0ED6111359B652A4`.
I received the fixed input, the objective, the review questions and the delegated scope.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment history withheld, without proposer dialogue, defenses or prior verdicts.
I then checked the relevant fixed decisions, the source records and the scope and bindings of the cited review of the interpolation theorem.

### Traces and interpolation

The constant terms and inversion symmetry give the products with factors \(1-\beta z\), including the self-inverse roots.
An integral series with constant one has integral inverse, so cancelling its first remaining term determines an integer exponent at each index, even for negative exponents.
The negative logarithm contributes \(e_j/l\) at \(n=jl\) with the sign in (3).
Only finitely many indices enter each coefficient.

Reflection replaces the radial factor of every root by \(e^{-v_j}\), with \(\sum v_j=2\mu\) by reciprocity.
The reflected list and the original cyclotomic list are separately invariant under conjugation.
Taking real parts of the full sums therefore permits any matching and any splitting of conjugate occurrences.
The Lipschitz bound for the cosine gives \(|b_n|\le B\), and \(1-e^{-nv_j}\le nv_j\) gives \(|q_n|\le2\mu\).
In the oriented integrals for \(h_n\), replacing the inner cosine by one gives \(-\sigma an\).
The unsigned integration area is \(a\), so the error is bounded by \(an(n\rho)^2/2\) for either orientation.
Also \(a\le\rho\sum_E|\psi_j-\theta_j|\), and \(H\rho\le\sqrt{\rho/a}\) uniformly.

With the negative exponent in the Fourier transform, the antisymmetric pair divided by \(2i\) in the stated order gives \(+\sin(nt)\).
The single and double integrals thus give variations at most \(B\) for \(b_n\) and \(a\) for \(h_n/n\).
Integrating the translated Poisson probabilities with the negative sign gives \(q_n\) at cost at most \(2\mu\), including zero lengths.
These integrations can be taken against continuous test functions, with the point mass giving the endpoint at zero.
For either sampled symbol the sum of absolute second differences is at most \(\operatorname{Var}(f_j')/m\) by integrating successive first derivative differences.
This includes the jump at zero for \(j=1\).
The kernel bound in the candidate has bounded integral by splitting at angular distance \(1/m\).
The factor \(m f_2(n/m)\) takes \(h_n/n\) to \(nh_n/m\) through \(m\), and \(f_1\) supplies the other two terms.
Both symbols vanish on the nonpositive frequencies, giving (7) with no loss at \(n=m\).

### Exterior poles and the first excess of integer mass

A factor with \(w=1/\gamma\) equals \(-\gamma(z-w)/(1-\bar w z)\).
Its modulus on the circle is \(e^{u_\gamma}\), and its logarithmic derivative multiplied by \(z\) there is the positive Poisson kernel at \(w\).
Summing with repetitions and integrating proves (9).
The mean of \(D_F\) is one, giving \(\|D_F-1\|_2^2=e^{2U_F}-1\).
Expansion at zero of the negative logarithmic derivative gives precisely \(\gamma^n-\bar\gamma^{-n}\) after multiplication by \(z\).
The germ identity suffices even with interior zeros of the product.

For \(m u_\gamma<1\), the two modulations give \(e^{-s|n-m|}+e^{-s|n+m|}\).
Multiplication by \(e^{ms}\) and translation by \(e^{-i\phi_\gamma}\) supply \(e^{in\phi_\gamma}(e^{ns}+e^{-ns})\) through \(m\), at integrated variation at most \(2e u_\gamma\).
The set \(F_m\) includes all occurrences with \(m u_\gamma=1\) and satisfies \(|F_m|/m\le\mu\).
Thus \(-zD_m'/m\) supplies their part of \(D_mY_m\) through \(m\) at cost at most \(e^\mu\mu\).
The other cost is \(O(e^\mu(B+ma+\mu))\), and \(ma\le R\).
This proves (10) separately at each cutoff, including the empty product.

The essential imported estimate is C917 v109 (1).
Its hypotheses are exactly a finite signed integer list, the real octaves \((s/2,s]\) in the prefix and separate complex measures with only the positive coefficients through each cutoff prescribed.
Its large-mass threshold is uniform in the integer endpoint.
The exterior list also has conjugate symmetry, positive combined weight at every distinct base and total depth \(\mu\).
The proof uses the prescribed \(H\) independently of the horizon \(H_*\) in v109 (2).

A real octave is contained in the one with endpoint \(\lfloor s\rfloor\).
The column from \(j\) in \(Y_m\) has norm \(|e_j|(j/m)\sqrt{\lfloor m/j\rfloor}\le |e_j|\sqrt{j/m}\).
Summing the octave bounds costs at most \(V/(1-2^{-1/2})\) before the crossing.
At \(M\) the same bound holds after deleting \(e_M z^M\), since the top interval then lies in \(I_{M-1}\) or is empty for \(M=1\).
Taking the coefficient of order \(M\) in (10) isolates \(e_M\) with multiplier one.
Cauchy–Schwarz bounds the remaining coefficient by \(e^\mu O(V)\).
Thus \(V<A_M\ll V\) even for a jump at \(M=H\).

The correction \((1-D_m)Y_m\) costs \(O(\sqrt\mu V)\) in \(L^1\) and restores the entire prescribed prefix.
Here \(\sqrt\mu V\le e^{-15L/32}\), \(R\le T^{1/20}\) and \(\log(2+A_M)=T/32+O(1)\).
For fixed \(B\), the ratio of the resulting upper bound to \(\Psi(\log(2+A_M))\) is \(O((1+B+T^{1/20})(\log T)^3/T^{1/10})=o(1)\).
This contradicts (11).
The column bound through \(H\) now gives both parts of (12) by taking the last coefficient at each \(m\) and the full norm at \(H\).
In particular \(V/\sqrt H=O(a^{15/32})\) and \(V\le e^{L/32}\), without a prescribed ordering of \(a\) and \(\mu\).

### The two angular estimates

The new cutoff \(L/(2H)\) leaves omitted terms of total modulus at most \(2\mu e^{L/2}=2\sqrt\mu\) through \(H\).
For \(S=S_H\), the leading part of \(G\) is \(\sigma A\) since \(r=y-x\).
The errors in (14) follow by applying (12) to \(ny_n\), bounding the three small terms against \((\sum n^2)^{1/2}\), and using (6) coefficientwise.
Analyticity at zero gives \(\Pi_H(DG)=-\Pi_H(zD')\) on the modes \(1,\ldots,H\).
The norm of \(\Pi_H(zD')\) is at most \(H\sqrt{e^{2U_S}-1}\).
Division by \(\|A\|_2\ge aH^{5/2}/\sqrt5\) leaves \(\sqrt5 B/(aH)+o(1)<1/4\), since \(aH\ge1024(1+B)-a\).
Taking norms removes the sign.

The absolute coefficient sum of \((1-z)A\) is \(2aH^2\), so integration of the squared bound off \(|t|\le J_0/H\) costs \(O(a^2H^5/J_0)\).
Fix \(J_0\) to make the outside norm at most \(\|A\|_2/16\).
For \(L\ge8J_0\) and small \(\mu\), every retained zero is at distance at least \(L/(4H)\) from one, so on this arc its distance stays at least half the initial distance.
The latter squared is comparable to \(u_\gamma^2+\phi_\gamma^2\) uniformly up to \(|\phi_\gamma|=\pi\).
Consequently \(Q\le\epsilon H\) would bound the oscillation by \(O(J_0\epsilon)\), at most \(1/4\) for an absolute choice of \(\epsilon\).
The outside bound \(2e^\mu\le4\) then gives \(\|(D-D(1))A\|_2\le\|A\|_2/2\).
Projecting and using \(|D(1)|\ge1\) contradicts (15), also when \(S\) is empty.

For \(0<t<\pi\), the ceiling choice gives \(0<(d-1)t<\pi\le dt<2\pi\).
The sine identity cancels the value at \(e^{u+it}\), hence also at its conjugate, with all coefficients nonnegative even when \(dt=\pi\).
The linear factor covers \(t=\pi\).
The accumulated degree is at most \(2\pi\sum_F1/t\le H/8\) under the proposed failure, including multiplicities.
Normalization gives a convex average even for empty \(F\).
Translation of the sequence \(ny_n\) then gives quadratic norm \(O(HV)\) on the admissible interval.

The expanding terms from \(F\) vanish exactly, while the contracting terms from \(S\) cost at most \(2\mu H/L\).
Together with \(H(2\mu+2\sqrt\mu)\) this gives the uniform \(o(H)\) in (17).
Every remaining expanding cosine is at least \(\cos 1>0\).
At \(n_*=\lfloor3H/4\rfloor\) we still have \(n_*+b\le H\), so (17) gives \(U_{n_*}\ll H(V+B+R)\).
On \([H/4,H/2]\) the gap is at least \(H/5\) eventually, giving a factor at most \(e^{-L/10}/\cos 1\) term by term.
Since \(1/32<1/10\), this makes \(U_n=o(H)\).
For either sign the common orientation leaves absolute cluster contribution at least \((1-o(1))aH^2/16\), dominating \(BH+o(H)\).
The resulting norm lower bound divided by \(HV\) grows at least as a constant times \((aH)\sqrt H/V\).
This proves the strict second inequality without assuming a fixed sign along the sequence.

### Multiplicities, the Farey family and real coefficients

If \(Q\ge\epsilon H\), the part beyond squared distance \(2\mu/(\epsilon H)\) costs at most \(\epsilon H/2\).
Each remaining summand is at most \(2H/L\), forcing at least \(\epsilon L/4\) occurrences.
Their depths at \(c=c_0\) give \(\mu\ge\epsilon aL^2/(8c_0)\).
At successive doubled cutoffs the floors obey \(H_{j+1}\ge2H_j\).
Each occurrence contributes at most one initially and at most two in total to the normalized second sums.
There are \(\gg\log R\) cutoffs eventually for fixed \(B\), and every contributor satisfies (2).
The limits \(\rho R/a\to0\) and \(L/R\to\infty\) put these occurrences outside the cluster and above any fixed multiple of \(a\).
The two counts may involve different occurrences.

Each reduced positive angle in the Farey example contributes four folded occurrences after squaring the cyclotomic factors.
The proposed rectangle gives \(s/(4N)\le p/q\le s/(2N)\).
The union bound over common divisors loses a fraction at most \(\sum_{l\ge2}l^{-2}<1\) in the main term, with error \(O((N+s)\log(2s))=o(Ns)\).
The matching upper bound follows from \(p\le s/2\).
Thus the displacement is of order \(s^2\) and \(a\asymp Ns\rho^2\asymp(\log N)/N\) uniformly in (18), with \(\rho/a\asymp s^{-2}\).
The fixed depth and exception bounds in the stated exclusion now follow from (2).

The reciprocal conjugate quartets have product one and total exterior depth \(2k_Nv=1/\log N\).
The lower bound \(k_N\gg Ns\) implies \(v=o(a)\) and \(k_Nv^2=o(a)\).
The displaced cluster fixes \(a\) before the choice of \(K\).
The grid points lie in \((0,\pi)\) with reduced denominators from \(3\) to \(2(K+1)\le N\), and \(K\rho=o(1)\) keeps them off the cluster.
Dividing the quartet sums by \(4n\cosh(nv)\) gives precisely (20).
Since \(a=2\sum_{\Theta_E}(\psi^2-\theta^2)\), integration of \(|\sin(nt)|\le nt\) gives the bound \(na/4\) for the angular term.
The radial term costs at most \(nk_Nv^2/2\) by integrating \(\tanh x/\cosh x\le x\).

Summing the sine products over the doubled grid and dropping the two zero endpoints gives \(SS^\top=(K+1)I/2\).
The derivative of the remainder has squared entry sum at most \(K^3\|\delta\|_2^2\).
On the ball of radius \(r=4aK\) the iteration thus has Lipschitz constant at most \(4\sqrt2\,aK^2\le4\sqrt2/256<1/4\) and initial norm at most \(\sqrt2 aK<r/2\).
It stays in the ball and converges by geometric summation.
The margin \(r(K+1)\le1/32\) preserves the folded angles, and \(4\sqrt K r=O(a^{1/4})\) gives (18) for every fixed \(B>0\).
The matched power sums make the logarithm vanish through \(K\), so formal exponentiation gives exact coefficient agreement.
Multiplication at \(z,-z\) pairs each factor with its opposite and gives agreement through \(\lfloor K/2\rfloor\) in the squared variable.

### Source completeness and scope

I verified the cited editions and passages through the three local source records.
Den09 v1 supplies the total root formula including the leading coefficient and unit-circle roots, with no division by degree.
GMR18 v2 identifies the boundary formula proved locally, and Bel17 supplies the primitive-root definition and monic integrality by division in \(z^q-1\).
I found no unresolved source issue for these uses.
I did not reopen the original papers or independently audit their full proofs.

The selected quantitative decision in C917 v109 adopts R1691.
The current first 274 lines reproduce its 17,332-byte reviewed input at SHA-256 `B5524DAAF31341CAF1086ED4A67068F39EEFDEE6DF4C6C4225F0CE8EA2147CE1`.
I checked the scope of its independent coverage of (1), including the growing interpolation cost, the separate dimension estimate and the final fixed band.
I rely on that coverage for the established inequality and its underlying inputs.
I checked the new transfer and exponents directly, without undertaking a fresh audit of the earlier sieve and regularity proofs.

The introductory comparisons have the stated scopes.
In particular \(X,z^\ell Y,X-\sigma z^\ell Y\) have common gcd one after division since \(X(0)=1\) and \(\gcd(X,Y)=1\), and the first two measures vanish.
In the rational example \((1-\lambda)\cosh(gs_0)\le1+\epsilon/2\) gives \(gs_0=O(1/g)\), and the reduced denominator \(g^3\) of the coefficient at \(g-1\) costs \(3\log g\) in the leading term.
The real comparison has \(K=o(k_N)\), below the fixed fraction in the integral agreement test.
The numerical lower bound on \(\mu\) alone permits \(1/\log N\), since \(aL^2\asymp(\log N)(\log\log N)^2/N=o(1/\log N)\) at that value.

Integrality supplies the integer Euler list through the required prefix.
The real examples could be integral for only finitely many \(N\), since otherwise their equal depths \(o(a)\) would violate (2) along a subsequence.
On \(H/4\le n\le H\), removing the weight from (12) costs at most \(4/H\), giving the final root mean square bound \(O(V/\sqrt H)\).
This necessary cancellation condition leaves the full coefficient integrality problem open.
The argument supplies no matching of this kind for arbitrary shrinking records, no general obstruction to multiple exterior depths and no construction of integral polynomials with shrinking positive measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0997_v1.md#origin) | I checked the mathematical comparisons and distinguished them from the proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0997_v1.md#statement) | I checked the quantifiers, normalization, uniform cutoffs, both inequalities and their consequences. |
| [Finding](#finding) | [Reflected traces](../../claims/Yin_C_G0997_v1.md#traces) | I checked (3)–(6) for arbitrary matchings, both signs and repeated roots. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0997_v1.md#interpolation) | I checked the three representing measures and the bounded kernels giving (7). |
| [Finding](#finding) | [Pole removal](../../claims/Yin_C_G0997_v1.md#poles) | I checked (8)–(10) including the last coefficient and the cutoff depending on the scale. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0997_v1.md#crossing) | I checked the finite integer input, the possible jump, the correction and every exponent in (11)–(12). |
| [Finding](#finding) | [Angular derivative](../../claims/Yin_C_G0997_v1.md#derivative) | I checked (13)–(15), the concentration estimate and the lower bound for the Poisson sum. |
| [Finding](#finding) | [Positive average](../../claims/Yin_C_G0997_v1.md#elimination) | I checked (16)–(17), the endpoint angles, the uniform error and the contradiction for both orientations. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0997_v1.md#counts) | I checked both multiplicity bounds, the depth cost and the exclusion with bounded exceptions. |
| [Finding](#finding) | [Farey example](../../claims/Yin_C_G0997_v1.md#farey) | I checked the reduced fraction count and all scalings and quantifiers in (18). |
| [Finding](#finding) | [Real comparison](../../claims/Yin_C_G0997_v1.md#real) | I checked the grid, radii, measure and simultaneous equations (19)–(20). |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0997_v1.md#contraction) | I checked the inverse norm, ball, fixed point, displacement and both coefficient intervals. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0997_v1.md#limits) | I checked the integrality implication, the mean square condition and the remaining scope. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v198.md#gap) | I used only the formal integer recursion for a quotient of series of constant term one. |
| [Finding](#finding) | [Interpolation norm](../../claims/Yin_C_G0917_v105.md#measure) | I matched the Fourier sign, separate infima and all prescribed coefficients in (1). |
| [Finding](#finding) | [Band kernels](../../claims/Yin_C_G0917_v105.md#bands) | I checked the second difference estimate and its extension at the corner in the present proof. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0917_v105.md#indices) | I compared the octave norm argument with the weighted prefix columns computed here. |
| [Finding](#finding) | [Poisson modulation](../../claims/Yin_C_G0917_v104.md#multiplier) | I checked the two modulations and rotation for each omitted depth. |
| [Finding](#finding) | [Derivative polynomial](../../claims/Yin_C_G0917_v106.md#bounds) | I checked the finite congruence and endpoint argument in (2)–(3) with the present norm growth. |
| [Finding](#finding) | [Quantitative theorem](../../claims/Yin_C_G0917_v109.md#statement) | I applied (1) with arbitrary signed integer prefixes and checked the separate horizon in (2). |
| [Finding](#finding) | [Population](../../claims/Yin_C_G0917_v109.md#population) | I checked the role of the growing norm in the earlier occupied interval supporting (1). |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G0917_v109.md#sieves) | I checked the separate dimension and norm bounds that keep the logarithmic cost below the support scale. |
| [Finding](#finding) | [Final band](../../claims/Yin_C_G0917_v109.md#period) | I checked the fixed-band contradiction yielding the strict uniform inequality (1). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v109.md#exterior) | I compared the crossing and correction with the present prescribed horizon and threshold. |
| [Finding](#finding) | [Input decision](../../claims/Yin_C_G0917_v109.md#decision-quantitative-weighted-prefix) | I verified the selection and scope of the established integer-list estimate. |
| [Finding](#finding) | [R1691](Yin_R_G1691_v1.md#finding) | I verified the reviewed proof digest, independent relationship and coverage used for v109 (1). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithmic measure against arXiv v1, §1, pp. 1–2, as recorded here. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | I checked the boundary logarithmic derivative with repeated interior zeros against arXiv v2, p. 14, (7.2)–(7.3), as recorded here. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the recorded definition on p. 3 and integrality from Theorem 7 on p. 6 of the notes dated 12 April 2017. |
| [Finding](#finding) | [Powered lists](../../claims/Yin_C_G0993_v1.md#statement) | I checked the convention for squaring with full multiplicities. |
| [Finding](#finding) | [Rational comparison](../../claims/Yin_C_G0993_v1.md#example) | I checked the vanishing exterior contribution and denominator cost in the introductory comparison. |
| [Finding](#finding) | [Bounded length](../../claims/Yin_C_G0345_v1004.md#statement) | I checked the scope of (2) for primitive divisors of the nontorsion part in one variable. |
| [Finding](#finding) | [Aligned products](../../claims/Yin_C_G0345_v934.md#statement) | I checked the shift, constant terms and removal of the cyclotomic gcd in the comparison. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the three nonzero entries, shared gcd and zero measures of the two inputs in (1). |
| [Finding](#finding) | [Agreement test](../../claims/Yin_C_G0345_v961.md#statement) | I checked the integral hypotheses and the fixed positive fraction required by (2). |
