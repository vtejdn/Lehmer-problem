---
author: Yin
---

# Independent review of integral path moments and both boundary conditions in C917 v212

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T16:39 UTC I found the full [statement](../../claims/Yin_C_G0917_v212.md#statement) supported, including the bijection, the two completion tests, the lattice correspondence and the explicit family.
I found no blocking mathematical defect or unresolved source input.
The tests decide feasibility for the specified data.
Existence for unbounded \(k\) remains open in this argument.

I reviewed for Sheng Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before opening the working file I verified SHA-256 `CFEF15596BD3CE3FF327DB4E99B964BA1307A45D1B567B50729502797117C598`.
This finding covers that text before any decision append.
I read the assignment, current rules, selected Task, joint contract and allocation, then the candidate, mathematical interfaces and cited fraction formulas.
I formed my first findings before reading the dependency decisions and earlier review verdicts.
I then compared the applicable bindings, checked further source attributions and checked the local erratum.
This is a mathematical review of the fixed argument with no Claim or Task decision.

### Recovery and integrality

The product in (7) splits into \(q_0/q_l\) and \(q_{l+2}/q_2\), including \(l=0\).
The unique shortest path supplies the diagonal entry \(\sqrt{W_l}\) in each parity basis.
For the first \(j\) even powers the Gram determinant is \(b^j(a/b)^j q_{2j}/a=a^{j-1}q_{2j}\).
Dividing only the last \(j-1\) rows by \(a\) leaves the first row of (2) with its factor \(a\) off the corner.
For the first \(j\) odd powers the factor \((b/a)^j\) cancels the entire scale and \(q_1=1\) leaves \(D_j=q_{2j+1}\).
The initial values are \(E_0=a\) by definition and \(D_0=1\) by the empty determinant convention.
Successive last diagonal cofactors \(D_{j-1},E_j\) are nonzero and recover \(n_{2j-2},n_{2j-1}\) in that order.
In particular \(D_r=1\) fixes \(q_N\), while \(E_{r+1}\) still uses \(n_{2r-1}\) and fixes \(q_{N+1}\).

The prefix recurrence has \(G_2=bx^2-aq_3\).
For \(i\ge2\) the two previous relations, with \(xG_0=q_0G_1\) at \(i=2\), reduce the numerator times \(q_{i-1}^2\) to the negative dividend in (1) times \(G_{i-1}\) modulo \(q_i\).
Cancellation uses precisely adjacent coprimality, with modulus one automatic.
Reversal sends \(w_i\) to \(w_{N-i}\) and gives multiplier \(q_{s+1}\) on the tail after deleting \(s\) vertices.
The cofactor ratio is \(R_1/(bR_0)\), and \(xR_1-bR_0=aR_2\) since \(bw_1=aq_3\).
Hence \(R_2/R_0\) has the claimed coefficients \(n_s\).
Division at infinity uses the constant term one of \(x^{-N}R_0\), so no divisibility by \(a\) has been presumed.

Conversely the returning component in \(J f_i(J)e_1\) cancels exactly, including the last step where no forward component survives.
The even orthogonality system becomes integral on division of rows \(s\ge1\) by \(a\), including its monic term.
Its determinant is \(E_j\), and the odd system with multiplier \(b/a\) has determinant \(D_j\).
The adjugates give integral \(q_i f_i\) through \(i=N\), hence (5) at \(j=r\).
For \(2\le i\le N\) the coefficient of \(x^{i-2}\) in \(q_i f_i\) is \(-q_i\sigma_i\), and \(\sigma_1=0\).
Since \(\sigma_{i+1}-\sigma_{i-1}=w_{i-1}+w_i\), clearing the two neighboring factors proves every divisibility even without the gcd test.
The two neighbors of each \(D_j\) account for every adjacent pair.
Finally \(z^{r-j}(z+1)^{2j}\) has top term \(z^{r+j}\) with coefficient one.
Descending to the middle recovers all \(r\) free coefficients integrally, including for reducible output, so the arithmetic observation has full rank.

### Lattice and doubled action

The integer moments, positive pivots and determinant one give a positive definite integral form with integral inverse.
The shift columns and the last column \(-h\) give \(MC=B=C^{\mathsf T}M\), and the last-column cofactors of \(TI-C\) give \(H\).
The vectors \(J^{2j+1}e_1\) for \(0\le j<r\) span the entire even coordinate space.
There \(V^{\mathsf T}V=M\) and \(V^{\mathsf T}J^2V=B\) imply \(VC=J^2V\).
The indicated triangular minor of \(J\) has nonzero diagonal, proving strict positivity of \(B\) for the path.
In the converse the integral cyclic basis gives the two pairings through orders \(2r-2\) and \(2r-1\), respectively.
A basis over the rationals alone would allow an index squared in the Gram determinant.
The unrestricted lattice correspondence precedes the positivity test on the operator.

I checked the block inverse and the determinant by eliminating \(zI\) over \(\mathbb Q(z)\).
In the quadratic quotient \(z^{-1}=T-2-z\), and \(P(0)=1\) expresses that inverse integrally in \(z\).
This gives surjectivity from \(\mathbb Z[z]/(P)\), and equal free ranks give injectivity.
The change of squared norm on \((0,u)\) is \(\|(C-2I)u\|_M^2\).
Thus \(A\) preserves the doubled metric only for \(C=2I\), when the action interchanges the summands up to sign.
The cited Gram estimate concerns singular expansion for an irreducible input of positive measure.
No equality with total logarithmic Mahler measure, irreducibility or preservation of degree under powers follows here.

### Odd and even boundary conditions

A prime common to \(D_j,D_{j+1}\) would pass to \(D_{j-1}\) because \(E_{j+1}\) is a unit at that prime.
Descent to \(D_0=1\) proves the necessary consecutive coprimality.
Eliminating \(L\) gives a two-by-two Schur complement with numerator entries \(F,Dy-X,Dz-Y\) and common denominator \(D\).
Taking its determinant gives (9) with exactly one factor \(D\) on the left.
At \(z=0\) this identity proves \(D\mid FY+(Dy-X)^2\) for every integer \(y\).
The remaining condition on the numerator in (10) is divisibility by \(F\) since \(\gcd(D,F)=1\).
Thus all and only the stated square roots give completions, with \(Dy-X\) ranging over every class, including the vacuous case \(F=1\).
For \(r=2\) this reduces to \(n_0z-y^2=1\), and the last moment is free for this equation alone.
For \(r=1\), outside the size range of v209, \(D_1=n_0=1,\ E_2=bn_1-a\) and the only divisibility is \(b\mid a+E_2\).
The reverse moment calculation then gives \(n_1=(a+q_4)/b\), and there are no residue primes.

The real inverse already proved makes \(B>0\) necessary before any residue choice.
With this positivity, the column permutation in (11) has sign \((-1)^{j-1}\), and the last pivot of \(B_j\) is \(K_j/K_{j-1}\).
Squaring the permuted minor yields the increment \(D_j^2/(K_{j-1}K_j)\), starting with \(n_0^2/n_1\).
Thus \(t>\gamma_r>0\) handles every even entry.
In (12) the positive denominators leave rational affine inequalities in the same \(t\), preserving strict endpoints and allowing constant inequalities.
Both distance tests in (6) must hold separately.

The coefficient rows of \(E_j,E_{j+1}\) have determinant \(K_{j-1}K_j(\gamma_j-\gamma_{j-1})=D_j^2\) for \(j\ge1\), and determinant one for \(j=0\).
At a prime dividing \(D_j\), consecutive coprimality makes both rows nonzero by the neighboring determinants, including \(D_0^2,D_r^2\) at the ends.
They therefore have one common projective zero for this index.
Condition (13) tests all indices at that prime together, even without the consecutive coprimality shortcut.
Prime powers add no gcd restriction.
The stated Chinese remainder coefficients are one at their own prime and zero at every other prime dividing \(m\), simultaneously for both coordinates.
For fixed data the modulus \(m\) is fixed, also when the product is empty and \(m=1\).
For an interior \(t_0\) the error in \(b/a\) is at most \(m/a\), so positivity and all interval conditions hold eventually even in prescribed zero coordinate classes.
For a singleton every integer representative is a positive multiple of the primitive pair, so a failed linear form stays zero modulo its prime.
An empty interval excludes all choices.
Removing a common factor divides all even entries and preserves their coprimality with adjacent odd entries.
The inverse construction restores all divisibilities, and (5) keeps both polynomials fixed throughout.

### Explicit family and scope

The neighboring integers in (14) are coprime since \(2j+1\) is a unit modulo \(j\) and \(j+1\) when these exceed one.
The affine dividend quotient is integral also for even \(i\), since \(i^2+2i-2\) is then even.
The two changed entries affect only the final two tests, preserving the residue modulo \(r\) and giving \((2r+1)(4r-1)\) at the last test.
The maximum deficit on \(r\le i\le2r-2\) is \(2/((r+1)(r+2))\), tending to zero on \(r-1\) edges.
The penultimate squared coupling is below one and the final one is \(4(N-1)/N\to4\).
The latter has only one vertex to its right, so (6) fails.

Differentiation of the generating series gives the displayed recurrence with factor \(i(i+3)/((i+1)(i+2))\) through \(i=N-3\).
Inserting the two exceptional weights gives the stated \(f_N\).
The coefficient identity for \(xS'_{N-1}-2S'_{N-2}\) reduces \(Nf_N\) to \(xS_{N-1}+(x^2-4)S'_{N-1}\).
Under \(x=u+u^{-1}\) this equals \(N(u^N+u^{-N})\) by Laurent differentiation.
Since \(2r+1=N\), the substitution gives \(P(z)=(z^N+1)/(z+1)\) identically.
Odd \(N\) permits cancellation and all remaining roots have modulus one, giving total logarithmic measure zero.
At \(r=3\) the last five vertices give squared-weight sum \(11/2\) and disjoint pair sum \(13/2\).
With multiplier two these reproduce \(R_2\).
I obtained \(H=T^3-7T^2+14T-7\), moments \(2,3,6,14,35,91\), \(D=(1,2,3,1)\) and \(E=(1,3,5,7,8)\).
The last block check gives \(3(70-36)-(28-18)^2=2\).

The exact negation of the proposed construction is that there exists an integer \(K\ge8\) such that for every integer \(k\ge K\), every admissible odd \(N\) and every edge \(c\), no integer data satisfy (3) and (6) simultaneously.
The equivalence uses one and the same list at both ends and throughout the window.
Neither this negation nor the displayed zero-measure family decides the unrestricted gap or supplies positive measures tending to zero.

### Source completeness and prior evidence

I checked the title pages and cited displays of both local originals against their bibliography entries and the Kent records for [HRV24](https://kar.kent.ac.uk/106826/) and [HRVZ24](https://kar.kent.ac.uk/103632/).
HRVZ24 gives exactly the four-term quotient with \(\tau_i=q_{i-1}\).
In HRV24 (3.54) the series starting with one is \(1/F=1-tg\), as confirmed by the successive tail determinants with terminal ratio one.
For the two divided differences of \(g=f/F\), multiplying by \(F(x)F(y)\) cancels the mixed product in the first and subtracts \(f(x)f(y)\) in the second.
The triangular convolution on each index has diagonal one on every finite section.
The first determinant is therefore \((a/b)^jD_j\).
The second eliminates the unit corner of the normalized moment matrix of size \(j+1\), giving \(a^jE_{j+1}/b^{j+1}\).
These are the odd and even determinants in (3.56) through \(j=r\).
The three initial determinants equal one, so the factors \(d_l\) recover \(a,1,b\) first and cancel in (3.55) through \(w_{2r}\).
This checks the finite formulas directly without an infinite convergence assumption or a Volterra orbit.

I verified the elementary source matches below for the adjugate, simultaneous residues, companion convention, deletion identity and Chebyshev normalizations.
The identities used in the proof are derived locally or are ordinary finite matrix arithmetic.
I found the source evidence sufficient at these scopes and did not audit the external works in full.
The pre-decision texts of v209, C910 v16 and C926 v48 match the hashes recorded in their respective reviews.
The earlier findings confirm only the listed comparisons and provenance for this review.
The endpoint sign issue recorded in `mathematics/erratum.md` concerns the estimate after (16) of v211.
Neither that estimate nor the replacement in v215 occurs in the proof reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v212.md#statement) | Entire claim (1)–(6), both directions for every \(r\ge1\), weakened gcd hypothesis, tests, lattice and family. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0917_v212.md#proof) | Prefix recurrence, (7), both triangular determinants and uniqueness through the last moment. |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0917_v212.md#integrality) | Forward and reversed division, tail ratio, both adjugates, local divisibilities without gcd, (5) and coefficient recovery. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0917_v212.md#lattice) | Both cyclic correspondences, (8), strict positivity for paths, doubled quotient, inverse, determinant and limits on the use of the metric. |
| [Finding](#finding) | [Odd closure](../../claims/Yin_C_G0917_v212.md#closure) | Coprimality descent, all completions (9)–(10), unit modulus, empty block, rank one and free last moment. |
| [Finding](#finding) | [Even closure](../../claims/Yin_C_G0917_v212.md#interval) | Necessity of positivity, (11)–(13), rational endpoints, all interval cases, simultaneous residues, scaling and fixed polynomial. |
| [Finding](#finding) | [Closed family](../../claims/Yin_C_G0917_v212.md#family) | All of (14), limiting weights, both last edges, generating identities, full output, measure and rank-three example. |
| [Finding](#finding) | [Fraction and limits](../../claims/Yin_C_G0917_v212.md#sources) | Series conventions, finite Hankel transformation, endpoint factors, source roles, comparisons and construction quantifiers. |
| [Finding](#finding) | [Path proposal](../../claims/Yin_C_G0917_v209.md#statement) | Local hypotheses, weights, (3)–(5) and size range only. |
| [Finding](#finding) | [Path division](../../claims/Yin_C_G0917_v209.md#proof) | Modular induction and full coefficient recovery, checked again in v212 including \(N=3\). |
| [Finding](#finding) | [Parity and reversal](../../claims/Yin_C_G0917_v209.md#reciprocity) | Comparison of gcd propagation, even scaling and the suffix multiplier only. |
| [Finding](#finding) | [Existence question](../../claims/Yin_C_G0917_v209.md#construction) | Unbounded integer quantifier and its negation. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_G0917_v209.md#scope) | Separation of the conventions from the unused spectral and signed measure inputs. |
| [Finding](#finding) | [Path decision](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Selection of the earlier arithmetic argument and review at the original size range. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | Earlier independent coverage of division, reversal, arithmetic normalization and construction scope only. |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Range of the deficient-rank result, used for comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension \(r\) of the reciprocal coefficient space at degree \(2r\). |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular substitution with the additional shift by two checked locally. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Full recovery versus information lost under a projection. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent review of the observation space and triangular change of coordinates. |
| [Finding](#finding) | [Gram hypotheses](../../claims/Yin_C_G0926_v48.md#statement) | Irreducibility, positive measure and singular expansion conventions only. |
| [Finding](#finding) | [Gram estimate](../../claims/Yin_C_G0926_v48.md#gram-bound) | Quantity bounded in (4), for comparison only. |
| [Finding](#finding) | [Gram decision](../../claims/Yin_C_G0926_v48.md#decision-integral-sign-and-gram-obstructions) | Selected scope of the integral metric assertion. |
| [Finding](#finding) | [R1860](Yin_R_G1860_v1.md#finding) | Earlier independent coverage of the functional and hypotheses in (4). |
| [Finding](#finding) | [Compression setting](../../claims/Yin_C_G0904_v122.md#statement) | Source trace moments and lower rank only. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0904_v122.md#hankel) | Monomial Gram matrix and compressed multiplication for an existing measure. |
| [Finding](#finding) | [Compression decision](../../claims/Yin_C_G0904_v122.md#decision-hankel-compression-descent-reviewed) | Selection of that comparison and its review. |
| [Finding](#finding) | [R0562 v1775](Yin_R_G0562_v1775.md#finding) | Independent coverage of the earlier monomial compression alone. |
| [Finding](#finding) | [HRV24](../../literature/pdf/HRV24--arxiv-v3.pdf#page=20) | Title page and arXiv:2309.02336v3, §3.4, p. 20, (3.54)–(3.56), initial determinants, series sign and both shifts. |
| [Finding](#finding) | [HRVZ24](../../literature/pdf/HRVZ24--kent.pdf#page=5) | Title page and Kent manuscript of 30 October 2023, p. 5, tau quotient between (3.11) and (3.12). |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | HRV24 and HRVZ24 entries and edition correspondence, with Kent metadata checked for identification only. |
| [Finding](#finding) | [Hun74 residues](../../literature/pdf/Hun74.pdf#page=157) | Chapter III, Theorem 2.25 and Corollary 2.26, pp. 131–132, applied coordinatewise to distinct prime moduli. |
| [Finding](#finding) | [Hun74 adjugates](../../literature/pdf/Hun74.pdf#page=379) | Chapter VII, Proposition 3.7 and Corollary 3.8, pp. 353–354, integral adjugate identity and nonsingular systems. |
| [Finding](#finding) | [Hun74 companion](../../literature/pdf/Hun74.pdf#page=384) | Chapter VII, Theorem 4.3, p. 358, transpose convention over the rationals only. |
| [Finding](#finding) | [Deletion identity](../../claims/Yin_C_G0858_v15.md#adjacent) | BDZ13, arXiv:1202.1520v2, §4, (30), p. 8, symmetric last two indices in (9) with the cross minor squared. |
| [Finding](#finding) | [R1537 source check](Yin_R_G1537_v1.md#source-completeness-and-review-limits) | Prior verification of the general deletion formula and its sign only. |
| [Finding](#finding) | [Monic recurrence](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Initial conditions and second-kind recurrence for the polynomials denoted by \(S_i\) here. |
| [Finding](#finding) | [Miy22 locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published p. 5 and the scope of the scalar convention check. |
| [Finding](#finding) | [First-kind convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, for the normalization \(2T_N(x/2)=u^N+u^{-N}\). |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and natural logarithm in the zero-measure example. |
| [Finding](#finding) | [Endpoint erratum](../../claims/Yin_C_G0917_v211.md#contradiction) | Scope of the faulty endpoint substitution after (16), excluded from v212. |
| [Finding](#finding) | [R1918](Yin_R_G1918_v1.md#finding) | Fixed finding behind the rolling erratum and separation of the shared division from the failed cubic estimate. |
| [Finding](#finding) | [Replacement passage](../../claims/Yin_C_G0917_v215.md#contradiction) | Identification of the separate endpoint estimate only, with no review or reliance on the replacement. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and the unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain, quantifiers and completion boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC simultaneous path conditions and full arithmetic observation only. |
| [Finding](#finding) | [Metric question](../../strategies/Yin_S_G0016.md#threshold) | Context of the integral metric comparison only. |
