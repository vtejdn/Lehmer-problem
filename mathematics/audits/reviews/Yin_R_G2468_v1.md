---
author: Yin
---

# Bordered realizations of Salem polynomials with quotient one

<a id="finding"></a>
## Independent finding

At 2026-12-28T08:51 UTC I completed an independent mathematical review for Sheng Yin of the full [statement and proof](../../claims/Yin_C_G0959_v3.md#statement) in the unassessed file with SHA-256 `D255E60A75B76BACCA7435844F6015C54BE9BC23C0909E1E47F5E1DEA1F95906`.
I worked as an isolated agent with no role in developing the proof.
I formed and reported my first findings from the fixed text and its mathematical inputs before consulting the earlier Claim decisions or comparing the cited passages with the local originals.
I used no development discussions, author defenses or prior review verdicts to establish the result.

The argument proves the statement for every Salem number of degree at least four.
The rank, positive form, integral congruence class, exponent and optional cyclotomic factor can all be fixed for that number before taking the limit.
I found no unresolved mathematical or source dependency within this scope.

### From the form to the infimum

I checked the Schur complement and pole expansion in the first version.
The decomposition into skew blocks gives poles in \([-2,2)\) with positive weights summing to \(\ell/d\).
The sign at two and strict increase to the right give one simple zero \(L>2\), with all the other zeros between poles.
The zeros of the cleared factors lie on the unit circle in the original variable.
Thus \(L=\lambda+\lambda^{-1}\), and evaluating the pole sum there gives \(\ell/d\ge L-2\).

Since \(S(1)<0\), the sign of \(\det G_0\) forces \(\det K_0=1\).
Four added unit forms give \(G(e,e)=-8m+2(4m-1)=-2\) and even integral pairings with \(e\).
The resulting projection onto \(\mathbb Z e\) splits the lattice, forces opposite off-diagonal blocks and gives \(u^\top\operatorname{adj}(B)u-d=1\).
Each added operator contributes exactly one factor \(z+1\).

For general \(k\), the two factors \(-1/(2k)\) in the cofactor identity come from the coordinate functional and the inverse Gram matrix.
The constant and linear terms in \(z^{-1}\) of the scaled resolvent use \(I-M\) and \(I-M^2\), respectively.
Inverting the pole expansion gives the matching coefficients \(d,\ell\).
Writing \(Y=G(y,y)\) and \(r_j=G(y,M^jy)\), I obtain
\[
4k^2\bigl(\ell-\delta(d+1/k)\bigr)=Y-r_2+\delta(Y+r_1).
\]
Here the null eigenlines pair nontrivially, and their contribution uses \(-G(h,h)=2k+Y\).
This gives both squares in (3) with the stated normalization.

Differences of sufficiently separated members of a convergent subsequence modulo the lattice give unbounded positive times with absolute error tending to zero.
Only the vanishing positive projection of the original vectors enters (3), since the new coordinates have operator \(-I\).
Meanwhile \(d/(2m_j)\to 1+\cosh(\log\lambda)>0\).
The split positive complement has fixed covolume and integral Gram entries.
The reduced basis product bound and the lower bound one on every length give finitely many Gram matrices by Cauchy–Schwarz.
Selecting one recurring matrix preserves congruence of the entire forms and both limits, so the lower bound is the infimum.

### Ideal and prime choices

Gross and McMullen's special case has \(s=1\) and signature difference \(2g-2\) divisible by eight.
The inverse of \(I-M_0\) is then integral and its adjoint is the complementary operator, giving both required form identities.
Their symmetric ideal pairing provides the comparison for the general construction.

For the nonsymmetric trace form the two dual conditions agree because \((1-\bar\alpha)/(1-\alpha)=-\bar\alpha\) is a unit.
The marked real coefficients of the symmetrization are positive and the split pair contributes exactly one negative square.
At ramified primes the proposed relative trace matrix has determinant \(-1\), also a unit in residue characteristic two.
The base different and the ratio of the two anti-invariant generators have even valuation upstairs.
Consequently the parity remaining in (5) is precisely that of \(v_{\mathfrak P}(1+\alpha)\).

In (6) the desired split prime represents \([\mathfrak t\mathfrak b^{-1}]\), so dividing by its norm contribution leaves a principal ideal with a generator positive at the marked places.
A quadratic extension outside the ray field permits this class together with trivial restriction to \(E\).
Inside the ray field, the chosen inert prime cancels the sole possible nontrivial restriction and finite ramification is absent.
Total ramification at \(r\) excludes containment for the cyclotomic summand, where \(1+\zeta_r\) is a unit.
The two uses therefore leave only the specified squarefree factors.

The Galois argument sending one selected neutral root to \(\lambda\) forces its exponent in a torsion relation to vanish, since its inverse was excluded.
This works for all \(\lambda>1\) in the stated Salem configuration.
Each nonzero Fourier frequency remains irrational after division by two and every rational progression shift.
The prime rotation theorem for sine and cosine, positive density in the fixed class and uniform approximation thus give the required open box, including when \(g=2\).

After factoring each value of \(T\) into real linear factors, exactly \(gh-\sum_i\lfloor r\theta_i\rfloor\) of the \(gh\) factors are negative.
This count is odd, while the discriminant of \(X^s-1\) for each odd prime \(s\mid T(2)\) and the eighth roots of unity give \(T(2)^h\equiv1\bmod r\).
Thus the absolute norm is \(-1\bmod r\) and some prime factor has norm \(p^f\equiv-1\bmod r\).
Its reduction \(\eta\) has order \(r\), with \(\eta^{p^f}=\eta^{-1}\ne\eta\).
The degree bound from \(S(\eta)=0\) excludes every fixed bad \(p\) once \(r\) is large.
At such a good prime the orders generated by \(\lambda\) and \(\zeta_r\) are locally maximal, so both evaluations give the entire residue field \(\mathbb F_p(\eta)\).
Inversion stabilizes both kernels and acts nontrivially on the common field, proving inertness in both quadratic extensions.

### Integral gluing and scope

Double duality gives a perfect discriminant pairing, and the adjoint rule with Chinese remaindering separates the lines at distinct fixed primes in both orders.
For the paired inert lines, applying the operator identity inside the finite field traces gives \(\bar c_i=-c_i\bar\eta\).
The ratio \(-c_1/c_2\) is therefore a norm, and its preimage gives a stable isotropic graph of the required order.
For scalar action \(-1\) the pairing is symmetric, and the nonsingular alternating remainder after splitting off lines admits a half-dimensional isotropic subspace even at two.
For each line the decreasing coprime pairs give positive trailing minors with first two values \(p,s\), taking the empty minor as one.
The first dual vector therefore generates a group of order \(p\) with coefficient cancelling the original one, including \(p=2\).
The order of the combined subgroup is the square root of the order of the discriminant group.
Its preimage makes the form integral and unimodular while preserving the operator and signature over the rationals.

Finite ramification removes the extra class condition, and the additional unit condition on \(1+\lambda\) removes all the scalar factors before splitting.
The forward sequence implication chooses the approximation separately for each \(S\), with ratio less than \(\delta+1/j\) at index \(j\).
Conversely the irreducible factor of the exterior root must contain its reciprocal by the unit constant term, and a quadratic factor would force \(L\ge3\).
Thus the roots are eventually Salem when \(\ell/d\to0\).
This equivalence constructs no sequence tending to one and gives no uniform rank bound or Task completion.

### Source checks

I compared the six sources cited directly in the reviewed proof with their local editions at the passages specified below.
I also read the two short arguments in Fukshansky on printed pages 46–48 and 51–52.
I accept the established external results at their stated scopes without a fresh audit of their proofs or earlier inputs.
I checked the two earlier Claim arguments only at the indicated interfaces.
The historical attribution of angle independence uses the existing [Dubickas reading](../literature/Dub23/Yin_U001.md#dub23-u001), with no direct examination of Salem's book.
I found the citations sufficient for the uses here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0959_v3.md#statement) | All Salem degrees at least four, fixed factors and forms, both limits and the infimum. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0959_v3.md#splitting) | Determinant sign, integral negative summand and quotient one. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0959_v3.md#cost) | Equations (2) and (3) for every positive integer quotient, approximation and fixed positive Gram matrix. |
| [Finding](#finding) | [Unramified case](../../claims/Yin_C_G0959_v3.md#unramified) | Special signature, inverse operator and ideal comparison. |
| [Finding](#finding) | [Trace form](../../claims/Yin_C_G0959_v3.md#ideal) | Both fields, signature, dual and parity at every finite prime. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0959_v3.md#norm) | Sign restrictions, both containment cases and the prescribed cyclotomic prime. |
| [Finding](#finding) | [Common prime](../../claims/Yin_C_G0959_v3.md#prime) | Prime distribution, norm sign and congruence, exclusion of bad primes, involutions and actions. |
| [Finding](#finding) | [Gluing](../../claims/Yin_C_G0959_v3.md#gluing) | Perfect pairings, orthogonality and the graph for the optional inert pair. |
| [Finding](#finding) | [Scalar action](../../claims/Yin_C_G0959_v3.md#minus) | Alternating part, continued fractions, dyadic case and final lattice. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0959_v3.md#limits) | Ramified specializations, both directions of the sequence criterion and remaining limits. |
| [Finding](#finding) | [Bordered pencils](../../claims/Yin_C_G0959_v1.md#construction) | Hypotheses, notation, exterior root and measure inequality. |
| [Finding](#finding) | [Pole expansion](../../claims/Yin_C_G0959_v1.md#poles) | Schur complement, weights, simple exterior root, lower bound and expansion at infinity. |
| [Finding](#finding) | [Angle independence](../../claims/Yin_C_G0417_v3.md#salem-joint-phase-density) | Local torsion exclusion without any upper bound on the Salem number. |
| [Finding](#finding) | [Fukshansky edition](../literature/Fuk19/readme.md#edition) | Spring 2019 Math 195 notes, with the two relevant statements checked directly below. |
| [Finding](#finding) | [Four squares](../../literature/pdf/Fuk19.pdf#page=55) | Theorem 3.3.5 for the positive integer \(4m-1\). |
| [Finding](#finding) | [Product bound](../../literature/pdf/Fuk19.pdf#page=51) | Theorem 3.2.1, equation (3.5), with Definition 3.2.1 and the covolume convention of Definition 1.2.2. |
| [Finding](#finding) | [Realization](../literature/GM02/Yin_U001.md#unimodular-realization) | Theorem 1.2 on printed page 1 of the 2002 author copy, including existence of the given signature. |
| [Finding](#finding) | [Ideal comparison](../literature/GM02/Yin_U001.md#ideal-trace-pairing) | Symmetric pairing (4.1) and sign convention on printed pages 10–12. |
| [Finding](#finding) | [Different](../literature/Con26g/Yin_U001.md#con26g-u001) | Conrad, Definition 4.1 on page 9, inverse trace dual only. |
| [Finding](#finding) | [Ray classes](../literature/Mil96/Yin_U003.md#mil96-u003) | Version 4.03, Chapter V, pages 148–149 and 156–158, signs, arithmetic Frobenius and no ramification outside the modulus. |
| [Finding](#finding) | [Chebotarev](../literature/KW22/Yin_U001.md#kw22-u001) | First display on page 1 of preprint v2 for each fixed compositum and the fixed cyclotomic progression. |
| [Finding](#finding) | [Prime rotations](../literature/GT12/Yin_U001.md#gt12-u001) | Published Theorem 7.1 on page 560, circle specialization and progression restriction. |
| [Finding](#finding) | [Classical attribution](../literature/Dub23/Yin_U001.md#dub23-u001) | Existing statement comparison for the joint angle property only. |
