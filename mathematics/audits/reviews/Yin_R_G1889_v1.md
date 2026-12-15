---
author: Yin
---

# Independent review of the sign changes, residue forms and resultants in C345 v944

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T14:09 UTC I found the [three tests in C345 v944](../../claims/Yin_C_G0345_v944.md#statement) supported with their stated hypotheses, constants and limits.
The proof gives necessary conditions on a single integer construction.
It leaves the existence of shrinking inputs open.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the fixed path and digest, Task context, requested checks and the edition identification for Mil22.
Before inspection I verified the 26,331-byte working file against SHA-256 `B06B8A3FAD797FCD252B959940EA0861C6A64BD113F9EE89DB536F316A4B2223`.
This finding covers that text before any decision append.
I read the applicable rules and Task materials, then the candidate and the necessary mathematical passages of v938 and v941.
I formed my first findings before consulting the earlier assessment decisions or project review findings.
I then compared the selected findings and their bindings, the sources and the comparisons below.
No local mathematics erratum file was present.
I make no Claim assessment or Task completion decision.

### Reconstruction and crossings

The recurrence with sum \(X-3\) and product \(2\) gives integral monic \(Q_j,J_j\) of degrees \(j,j-1\) for \(j\ge1\), including their polynomial values at the endpoints.
The transform doubles constants and preserves each positive leading degree and coefficient, so it is injective.
The negative powers of \(A(s)U(X(s))\) are exactly \(p_{d-j}s^{-j}\) for \(1\le j\le d\), allowing zero coefficients.
Every contribution contains at least \(j\) factors \(2/s\).
Replacing those terms by \(2^{-j}p_{d-j}s^j\) preserves the reflected sum and the constant, giving (1) with \(H\) monic integral of degree \(3d\).
The coefficient of \(J_d\) in \(V\) is \(2^{-d}p_0=b_0\).
For fixed \(U\), \(b_{d-1}\) occurs in \(V\) only in the \(J_1\) coefficient, with multiplier \(2^{d-1}\).
Thus each \(\lambda_u\) is a nonzero linear functional, and (2) selects its sign according to the affine value \(R(u)\).
The test uses the whole word and the actual quotient.

On the circle the geometric sum bounding \(|B|\) is less than \(r^{2d}\) since \(r^d\ge1024\) and \(1/(r-1)<3\).
Strict disk comparison puts all roots of \(A\) inside, with \(A(\pm r)>0\).
For \(k\) roots inside and none on the circle, the argument increments of the linear factors sum to \(2\pi k\).
Starting at a real value forces at least \(2k\) distinct passages through levels \(\pi/2+j\pi\).
Each interior \(X\) has two preimages, so degree gives \(2d\) simple interior roots of \(R\).
For a v938 integer input this count gives at least \(3d-2\) distinct interior roots of \(P\).
The endpoint values of \(H\) are negative by its even degree and one simple exterior root on each ray.
Since \(P(0)=R(0)>0\) and \(P\) is monic, the two additional intervals \((0,a),(b,\infty)\) exhaust the degree.
This supplies simplicity and disjointness for the shrinking assertion.

Under the prescribed root locations, \(2\Re H=P\) and \(\Im H=r\sin\theta\,W\) on the upper semicircle.
At an interior zero of \(P\) the argument derivative is \(P'/W\) when defined, with the same sign on the other semicircle.
Since \(W(u)=2V(u)\), (2) and (3) require all \(2(3d-2)\) passages to be defined and positive.
Their signed count is twice the winding number, by counting crossings of the successive levels of a continuous argument.
The disk condition therefore forces both inequalities.
Conversely they exclude every boundary zero and give \(3d-2\) roots inside with multiplicities.
The negative values of \(U\) at \(a,b\) give \(H(\pm r)<0\), forcing the remaining two roots to be simple and on opposite exterior rays.

### The last moment and the limiting proportion

Multiplying the partial fractions for \(V/U\) by \(U\) gives agreement at all \(d\) distinct nodes in degree below \(d\), even for a zero residue.
With \(s=r/z,\ q=rz\), the numerator \(s-q\) cancels the scale \(r/z\) in \(X-u\) and leaves \(1-z^2\).
The sign at \(q\) gives \(A(q)-H(q)/U(X)\).
Regularity of \(H(rz)\) and the leading term \(r^dz^{-d}\) of \(U(X)\) show that the coefficients through degree \(d-1\) are exactly those of \(B(rz)\).
The geometric expansions give \(D_0=1\) and \(D_j(w+w^{-1})=w^j+w^{-j}\) for \(j\ge1\), also formally outside the interval.
This verifies every moment in (8).

For (4) only the first crossing inequality is required in addition to the stated root and radial restrictions.
Simplicity of \(R\) makes a change equivalent to an odd count in the open gap.
One separator per change of sign of \(\lambda_u\) on the interior list, together with the two exterior zeros of \(F_k\), gives (10) with either common sign.
Even at the maximum \(k=(d-3)+2=d-1\), all the needed moments are available.
Symmetry of the Laurent coefficients gives one \(h_m D_m\) for each \(m>0\).
The weighted absolute sum over both positive and negative exponents bounds the moment and is submultiplicative.
Each factor costs at most \(r+r^{-1}+19/18+18/19<17/4\), giving (11) also for the empty product.

At each step \(E_c-E_y=z(y-c)\) contributes one more denominator and one more linear factor to the remainder in (12).
The exterior numerators vanish there.
At \(\rho=9/10\) the inverse factors have absolute series norms at most \(100\) for interior coordinates and \(400\) at either exterior coordinate, including equality in the parameter cap since \(\rho e^{t_\pm}\le19/20\).
The term of index \(j\), including the final remainder at \(j=k\), has \(j+1\) denominators with at most two exterior ones.
For the remainder (10) and (11) bound the sum of absolute numerators by \(C^k\).
Thus the norm is at most \(2\cdot16\cdot100\sum_{j=0}^k(765/2)^j\le6400\cdot384^k\).
Its single degree \(d-1\) contribution is \((9\sqrt2/10)^{d-1}\).

For either sign write \(t=t_\sigma,\ h=\eta_\sigma,\ m=3d-2\).
Simultaneous reflected zeros give \(t=h\).
Otherwise every interior factor has distance ratio greater than \(e^t\) by the squared difference \((e^{2t}-1)(2-|\alpha|^2)>0\), and the opposite exterior factor has ratio greater than one.
The equal absolute values of \(H\) then give \(|e^t-e^h|\le e^{-mt}(e^h-e^{-t})\).
For \(t\ge h\) the difference is bounded by \(2te^{-mt}\), and for \(h\ge t\) by \((1-e^{-2t})/(e^{mt}-1)\).
Both bounds are at most \(2/m\), uniformly even near zero.
Hence both \(t_\pm\) eventually meet the cap along every shrinking sequence.
Taking logs of (4) leaves only an \(O(1/d)\) error after division by \(d\log384\).
I checked the strict inequality \(162^{25}>384^2\,100^{25}\) in integer arithmetic.
It is equivalent to \((9\sqrt2/10)^{25}>384\), giving (5).

### Residues, strictness and common zeros

For a root \(v\) of \(R\), take the upper semicircle preimage \(s\) with \(X(s)=v\).
The argument derivative of \(A\) is a sum of strictly positive real parts since \(\Re(s/(s-\alpha))\ge r(r-|\alpha|)/|s-\alpha|^2\).
Here \(\Re A=R/2\) and \(\Im A=r\sin\theta\,S_A\ne0\), so differentiation gives \(R'(v)/S_A(v)>0\).
Thus \(a_v>0\).
The interior residues of \(W/P\) are \(w_u>0\) and \(a_v+\delta_v>0\) by division by the corresponding squared denominators.
The direction of the bound on \(2V(v)\) reverses with the sign of \(R'(v)U(v)\), at nodes depending on the same \(B\).

Subtracting \(S_A/R\) gives the proper fraction \(2V/(RU)\) with residues \(w_u,\delta_v\).
Its leading term \(2b_0X^{-2d-1}\) ensures a nonempty list after all zero residues are omitted and gives vanishing moments of orders \(0,\ldots,2d-1\).
With fewer than \(2d\) changes, the oriented product having one root in each gap of opposite signs would make every surviving summand positive in (14).
A gap can contain a deleted node without affecting this contradiction.
Each exterior entry still present is extreme, so deleting both costs at most two changes in total.
At least \(2d-2\) changes remain, and each negative entry accounts for at most two.
Only \(\delta_v\) can be negative there, proving \(|\mathcal N|\ge d-1\).

For nonzero \(f\) of degree below \(d\) vanishing at both exterior nodes, (14) applies to \(f^2\) of degree at most \(2d-2\).
If the left form in (6) vanished, positivity of the interior weights would give \(d\) distinct zeros of \(f\).
Consequently the sum with weights \(-\delta_v\) on \(\mathcal N\) dominates a strictly positive quantity after the other nonnegative terms are retained on the left.
At least one such \(f(v)\) is nonzero and \(a_v>-\delta_v\) at each of these nodes, giving strict upper comparison.
The space has dimension \(d-2\) by divisibility by the two distinct exterior factors.
No exterior sign or small parameter bound enters (6).

At \(x_\sigma\), \(R>0\) and \(U'\) and \(s_\sigma-q_\sigma\) both have sign \(\sigma\).
Thus \(w_{x_\sigma}\) has the sign of \(H(s_\sigma)=-H(q_\sigma)\).
On either exterior ray monicity and even degree give positivity beyond the unique simple root and negativity between the circle and that root.
This proves (15), with \(t_\sigma=\eta_\sigma\) precisely when both evaluations and \(V(x_\sigma)\) vanish.
Under the root and crossing assumptions \(W\) is nonzero at every root of \(R\) and every interior root of \(U\).
The only possible common zeros of \(P,W\) are therefore exactly those exterior cancellations, with no assertion that one occurs.

### Determinants and reduction at two

The successive monic products in (16) form a triangular change of basis even for repeated roots.
Multiplication by \(X\) has the roots on the diagonal in that basis, so applying \(G\) gives the monic resultant with multiplicities, including zero for common factors.
Taking remainders in the columns gives \(M_T(G)=M_T(1)C_T(G)\), since polynomial parts make no contribution at \(X^{-1}\).
Reading the top remainder coefficient gives an integral matrix \(M_T(1)\) with unit diagonal after column reversal and zeros above it.
This accounts for the sign \((-1)^{n(n-1)/2}\).

For simple nodes, division of \(f(X)^2-f(\xi)^2\) by \(X-\xi\) gives the stated residue form.
On the intersection of the two hyperplanes in degree below \(3d\), positivity follows by the count of distinct roots, and \(P/(X-\xi)\) isolates every interior node for the converse.
For \(M_R(UW)\) the polynomial part again disappears and the weights are \(U(v)^2(a_v+\delta_v)\).
Here \(R/(X-v)\) isolates each node.
This checks the two positivity tests separately from the determinant of \(M_R(W)\).

Multiplying \(J_j\) by \(s+q\) gives \(Q_j+2sqJ_{j-1}\), including \(j=1\).
Summing over the positive indices in (17) leaves \(R-2b_0\) in place of the full transform.
In the free rank-\(2d\) quotient by \(R\), the class of the whole product \((X-3)S_A\) has unique half \(D\) reducing to \(1\).
Neither division of the polynomial before projection nor inversion of \(X-3\) is justified or needed.

Reflection gives \([s^{-i}]U(X(s))=2^i u_i\), hence \(2^{-j}p_{d-j}\equiv u_j\bmod 2\) even at \(j=d\).
Substitution gives \(U(1+s)\) modulo two, and the recurrence gives \(\overline J_j=(X-1)^{j-1}\).
This proves (18) in the polynomial ring before either quotient is taken.
In the quotient by \(R\) it gives \(D_W\equiv U+(X-1)V\equiv U(1)\bmod2\).
At \(X=3\) opposite powers cancel for odd indices and give \(2(-2)^m\) for index \(2m\), so \(R(3)\equiv2b_0\bmod4\).
The degree \(2d\) gives the positive sign in \(\operatorname{Res}(R,X-3)=R(3)\).
Taking determinants as in (20) therefore gives
\[
 v_2(\operatorname{Res}(R,W))=2d-1+v_2(\det m_{D_W}).
\]
The last valuation is zero for odd \(U(1)\) and at least \(2d\) for even \(U(1)\), since the reduced matrix is respectively the identity or zero.

In the quotient by \(\overline U\), (18) gives inverse \(X-1\) for \(\overline V\) in the odd case.
In the even case \(X^j\overline V=\overline V\) for all \(j\ge0\), so subtracting the first column from each other column yields \(d-1\) factors of two.
The multiplicity product for \(P=RU\) adds \(d+v_2(\operatorname{Res}(U,V))\) to the first valuation because \(W\equiv2V\bmod U\).
This gives exactly \(3d-1\) or at least \((4d-1)+d+(d-1)=6d-2\), respectively.
No coprimality, simplicity or crossing is used for this table, and the determinant identities allow \(+\infty\).

### Source checks and limits

I found adequate support for the mathematical inputs.
The pre-assessment texts of v938, v940 and v941 match the digests in R1881, R1883 and R1885.
For v942, removing the documented TeX thin space in the coefficient notation reproduces the R1884 digest.
I checked the v938 interfaces and the separate v941 fixed-degree calculation directly.
The empty-gap observation in v938 follows from the opposite derivative signs and equal signs of \(R\) at the ends.
The interval theorem of v940 and the recovery theorem of v942 concern their respective large-degree, small-parameter regimes.
The latter compares words at a fixed \(U\).
Neither periodicity nor the Fourier classification is used to prove the three tests.
The comparisons with C904 and C917 concern moment coordinates, Laurent coefficients, sign multipliers and residue matrices only.

I checked the retained Sha23 passages and accept the disk count with multiplicities for the two entire polynomials above.
In the published Ked26, setting \(s=w-1\) gives \(X-w-2=2/s\), so (4.3) at equal indices and (5.2) at \(n=k\) give the reflected sum, including twice the constant.
The open-disk hypothesis fails for \(H\).
The proof uses the direct crossing count of v938 and avoids the phase and specialization issues in Ked26-U001.
I checked the retained Nat26 (18.12.7) for \(x=y/2\in[-1,1]\) and \(|z|<1\).
I also checked the publication page and Proposition 4.35(b) of the 2022 Kea Books edition of Mil22.
Over \(\mathbb Q\) the first leading coefficient is one and repeated roots occur with their multiplicities.
The convention for \(G=0\) is explicit in v944.

For attribution, the interpolation after multiplication by \(U\) is the distinct-node formula in Nat26 §3.3(i) with \(n=d-1\).
The simple-pole matrix expansion agrees with HR08, (7.7)–(7.9), after discarding polynomial parts and cancelling removable poles.
The matrix size is at least the reduced denominator degree and zero weights can be omitted.
HR08's full positive definiteness criterion at the reduced degree does not supply the restriction to the two hyperplanes.
These classical comparisons supplement the local derivations and supply no extra premise for repeated roots.
I did not audit the external works in full or perform proof-assistant verification.

For the preliminary exclusion at fixed \(U\), \(|R(u)-Q_{2d}(u)|\le 2(r^d-1)/(r-1)\) follows from the two boundary evaluations.
Only strict domination fixes a sign by this test.
Allowing both signs elsewhere can only enlarge the possible lists, so failure even at the maximum excludes every disjoint word satisfying (2).
A surviving list need not be realized by one word.
Neither this test nor the valuation table gives a denominator detection theorem from partial observations.

For every \(D_0\) and every \(\varepsilon>0\), the proposed supply requires some even \(d\ge20\) above \(D_0\) and one admissible integer pair with both \(\eta_\pm<\varepsilon\).
By v938 the two exterior contributions to the monic reciprocal quotient are positive and tend to zero on such a shrinking sequence.
The exact negation requires some \(D_0,\varepsilon>0\) forcing \(\max(\eta_+,\eta_-)\ge\varepsilon\) for every such pair at every eligible degree above \(D_0\), possibly vacuously.
This would exclude only this mechanism.
Neither alternative for these inputs follows here, and the unrestricted total logarithmic Mahler measure problem remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v944 statement](../../claims/Yin_C_G0345_v944.md#statement) | Full hypotheses, reconstruction (1), root locations, equivalence of (2)–(3) with the disk condition and shrinking sequences. |
| [Finding](#finding) | [Changes of sign](../../claims/Yin_C_G0345_v944.md#changes) | Parity of gap counts, hypotheses for (4) and the precise lower limit (5). |
| [Finding](#finding) | [Both forms](../../claims/Yin_C_G0345_v944.md#forms) | All weights, size of the negative set and strict comparison (6) on the full indicated space. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0345_v944.md#valuations) | Both columns and both parities in (7), zero convention and conditional common zeros. |
| [Finding](#finding) | [Origin and dependencies](../../claims/Yin_C_G0345_v944.md#provenance) | Role of the complete word, earlier transform, dyadic argument and comparisons. |
| [Finding](#finding) | [Moment recovery](../../claims/Yin_C_G0345_v944.md#proof) | Partial fractions, reflected sign, scale, all coefficients in (8)–(9) and the nonzero linear functionals. |
| [Finding](#finding) | [Separators](../../claims/Yin_C_G0345_v944.md#separators) | Exterior zeros, common orientation, (10)–(12), absolute series estimates, constants and limiting threshold. |
| [Finding](#finding) | [Residue comparison](../../claims/Yin_C_G0345_v944.md#comparison) | Phase derivative, signs, (13)–(14), removed entries, count of changes and both strict inequalities. |
| [Finding](#finding) | [Exterior signs](../../claims/Yin_C_G0345_v944.md#exterior) | Both rays, equality in (15), simultaneous reflected zeros and the vanishing criterion. |
| [Finding](#finding) | [Integral forms](../../claims/Yin_C_G0345_v944.md#determinants) | Both identities (16), multiplicities, column reversal, polynomial parts and both positivity equivalences. |
| [Finding](#finding) | [Two quotient rings](../../claims/Yin_C_G0345_v944.md#dyadic) | All steps of (17)–(20), order of division and reduction, determinant factors and multiplicativity. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v944.md#scope) | Fixed-sign exclusion, comparisons, simultaneous existence, its exact negation and limits for G0001. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional scope of the earlier construction. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, interval, reflection, monic resultant and total measure conventions. |
| [Finding](#finding) | [v938 integer inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Admissible pairs, simple exterior roots, quotient, parameter bounds and shrinking hypothesis. |
| [Finding](#finding) | [v938 source use](../../claims/Yin_C_G0345_v938.md#provenance) | Algebraic specialization and limits on the winding precedent. |
| [Finding](#finding) | [v938 disk count](../../claims/Yin_C_G0345_v938.md#proof) | Strict boundary estimate, multiplicities, real-part zeros, endpoints, simplicity and disjointness. |
| [Finding](#finding) | [v938 inverse](../../claims/Yin_C_G0345_v938.md#reconstruction) | Integral Laurent correction (7), unique reconstruction, degrees and triangular coefficients. |
| [Finding](#finding) | [v938 crossings](../../claims/Yin_C_G0345_v938.md#crossings) | Both directions of (9) for the stated integer data and simplicity of both exterior roots. |
| [Finding](#finding) | [v938 radial comparison](../../claims/Yin_C_G0345_v938.md#radial) | Uniform absolute error for each sign, including simultaneous zeros and both orders of the parameters. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Only the positive exterior contributions and their limit in the reciprocal quotient. |
| [Finding](#finding) | [v938 gaps](../../claims/Yin_C_G0345_v938.md#oscillation) | Sign reversal of the correction across an empty interior gap for comparison. |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Joint quantifiers and effect of excluding this construction. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selection of the fixed construction and R1881 for these interfaces. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent coverage of the v938 inputs above, including the source qualifications. |
| [Finding](#finding) | [v941 notation](../../claims/Yin_C_G0345_v941.md#statement) | Same reflected correction and normalization of the coefficient indices. |
| [Finding](#finding) | [v941 fixed-degree statement](../../claims/Yin_C_G0345_v941.md#dyadic-statement) | Congruence and both resultant alternatives in (4) without root hypotheses. |
| [Finding](#finding) | [v941 reduction](../../claims/Yin_C_G0345_v941.md#dyadic) | Reflection, reduction in the polynomial ring, determinant and inverse or congruent columns. |
| [Finding](#finding) | [v941 decision](../../claims/Yin_C_G0345_v941.md#decision-fourteen-periods) | Separate fixed-degree assertion and selection of R1885. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Independent coverage of v941 (4) and its proof, including repeated roots. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope for Yin. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and total logarithmic measure, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 requirement of full arithmetic data as context. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Scope of the prescribed factor and two exterior roots. |
| [Finding](#finding) | [Integral perturbation](../../strategies/Yin_S_G0019.md#prescribed-factor) | One word for both crossings at the same quotient. |
| [Finding](#finding) | [v940 interval](../../claims/Yin_C_G0345_v940.md#statement) | Fixed closed inner interval and eventual uniform bounded period for comparison only. |
| [Finding](#finding) | [v940 decision](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Selection of the interval result and R1883. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Independent coverage of the interior interval assertion only for this comparison. |
| [Finding](#finding) | [v942 recovery](../../claims/Yin_C_G0345_v942.md#statement) | Evaluation at one fifth and eventual prefix determination for one fixed quotient. |
| [Finding](#finding) | [v942 decision](../../claims/Yin_C_G0345_v942.md#decision-recover-suffix) | Selection of R1884 and the documented spacing change. |
| [Finding](#finding) | [R1884](Yin_R_G1884_v1.md#finding) | Independent coverage of the fixed-quotient comparison with its thresholds. |
| [Finding](#finding) | [C910 v16 hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Restrictions on the reciprocal seed excluded from this use. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank as motivation only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent scope of the rank comparison. |
| [Finding](#finding) | [C904 v203](../../claims/Yin_C_G0904_v203.md#moments) | Comparison with the unscaled residue coordinates and constant moment. |
| [Finding](#finding) | [R562 v1916](Yin_R_G0562_v1916.md#finding) | Earlier independent coverage of the moment coordinates only. |
| [Finding](#finding) | [C904 v207](../../claims/Yin_C_G0904_v207.md#short) | Sign orientation and Laurent coefficient estimate for comparison only. |
| [Finding](#finding) | [R562 v1920](Yin_R_G0562_v1920.md#finding) | Earlier independent coverage of that comparison with its own hypotheses. |
| [Finding](#finding) | [C917 v12 signs](../../claims/Yin_C_G0917_v12.md#shears) | One linear factor per change of sign, without the power-pair assumptions. |
| [Finding](#finding) | [C917 v12 matrix](../../claims/Yin_C_G0917_v12.md#index) | Comparison with the moment form at simple poles. |
| [Finding](#finding) | [R1231](Yin_R_G1231_v1.md#finding) | Earlier independent coverage of the sign multiplier and residue representation. |
| [Finding](#finding) | [Sha23 unit](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities for the entire polynomials. |
| [Finding](#finding) | [Sha23 winding](../../literature/pdf/Sha23.pdf#page=81) | May 2023 notes, Theorem 7.43, p. 81, count with orders. |
| [Finding](#finding) | [Sha23 disk theorem](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44, pp. 83–84, statement and homotopy argument. |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Journal edition and page correspondence. |
| [Finding](#finding) | [Ked26 specialization](../literature/Ked26/Yin_U001.md#ked26-u001) | Equal indices, reflected sum and disk restriction. |
| [Finding](#finding) | [Ked26 phase qualification](../literature/Ked26/Yin_U001.md#phase) | Exclusion of the cited branch and real-part zero count. |
| [Finding](#finding) | [Ked26 display qualification](../literature/Ked26/Yin_U001.md#specialization) | The display after (5.7) is outside the use here. |
| [Finding](#finding) | [Ked26 (4.3)](../../literature/pdf/Ked26.pdf#page=9) | Printed p. 8, algebra at equal indices. |
| [Finding](#finding) | [Ked26 (5.2)](../../literature/pdf/Ked26.pdf#page=10) | Printed p. 9, specialization of the polynomial and hypothesis of Lemma 5.1. |
| [Finding](#finding) | [Nat26 generating function](../../literature/pdf/Nat26/section-18-12-20261103.html#E7) | DLMF 1.2.8, (18.12.7), interval, disk, constant and factor two. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Recorded DLMF 1.2.8, (3.3.1)–(3.3.2), distinct nodes and uniqueness for attribution. |
| [Finding](#finding) | [HR08 source note](../literature/HR08/readme.md#selected-hankel-factorization-inspection) | Chemnitz preprint, Laurent indexing and simple poles only. |
| [Finding](#finding) | [HR08 convention](../../literature/pdf/HR08.pdf#page=39) | Section 7, p. 39, first negative Laurent coefficient. |
| [Finding](#finding) | [HR08 factorization](../../literature/pdf/HR08.pdf#page=42) | Proposition 7.8, (7.7)–(7.9), reduced proper fractions and simple poles for attribution. |
| [Finding](#finding) | [HR08 positivity](../../literature/pdf/HR08.pdf#page=43) | Corollary 7.12, full form at the reduced degree for comparison. |
| [Finding](#finding) | [Mil22 editions](../literature/Mil22/readme.md#editions) | Identification of the book pagination. |
| [Finding](#finding) | [Mil22 edition](../../literature/pdf/Mil22.pdf#page=4) | Kea Books, 2022, publication page. |
| [Finding](#finding) | [Mil22 product](../../literature/pdf/Mil22.pdf#page=82) | Proposition 4.35(b), printed p. 72, monic first polynomial over the rationals and multiplicities. |
