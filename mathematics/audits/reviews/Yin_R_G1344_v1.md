---
author: Yin
---

# Review of reciprocal parents obtained from perturbations on trace lattices

On 11 December 2026 at 01:22–01:24 UTC a reviewing agent for Yin independently examined the three sections prepared for G0147 v91.
The agent took no part in developing this argument and received the fixed text and its mathematical inputs without development discussions, author explanations or previous review findings on this result.

<a id="finding"></a>
## The three family conditions and the two Boyd conclusions

### From the parent to the two lattice models

After removing all torsion roots from the original reciprocal polynomial, inversion pairs the remaining roots with their multiplicities, with no fixed points.
This makes \(Q\) monic reciprocal of even degree and constant one.
A monic parent with this complete quotient has only cyclotomic factors in addition to \(Q\).
Making both real torsion multiplicities even preserves the quotient, gives a reciprocal monic parent \(P\) of degree \(2n\), and increases its coefficient length by at most fourfold.
Pairing coefficients at distance \(j\) from its middle term gives exactly \(P(z)=z^n B(z+1/z)\) with the stated \(D_j\) coefficients and leading term \(D_n\).

The trace polynomials \(D_j\), \(j\ge1\), are monic integral by their recurrence, so the displayed basis gives the same lattice as the monomial basis in degrees less than \(n\).
The nodes are the distinct zeros of \(D_n\).
At these nodes the average cosine sum vanishes at each nonzero frequency below \(2n\), so the inner product on the basis has diagonal \(1,2,\ldots,2\).
Both multiplication maps preserve the lattice, and cyclicity of the constant vector gives the respective characteristic polynomials \(D_n,B\).
Interpolation identifies the base map with real diagonal multiplication on the nodes in the specified metric.
Only the product of \(y\) with the last vector requires a degree-\(n\) reduction, and its leading coefficient is one.
The difference matrix is thus the last coordinate functional times \(D_n-B\), valid also at \(n=1\).
The vector norm is at most \(\sqrt2\,\|P\|_1\) and the dual coordinate norm is at most one.
This proves the first implication with \(4\sqrt2 H\), and the lift of the characteristic polynomial of \(X\) gives the desired \(P\).
The nodes lie in \([-2,2]\), so the same model witnesses the third condition.

### From an arbitrary shared metric back to the parent

The image \(W\) of the difference \(E\) is spanned over the reals by images of lattice basis vectors, so \(W\cap\Lambda\) has rank \(s=\dim W\).
The monic integer polynomial \(P_{X_0}\) has constant one and all roots on the unit circle, including the double lifts of either spectral endpoint.
Kronecker gives a common torsion period for its roots.
The self-adjoint base \(X_0\) is diagonalizable in the given metric, so the operators \(D_j(X_0)\) are periodic even at the endpoints, where their spectral values are \(2\) and \(2(-1)^j\).
They have operator norm at most two and preserve \(\Lambda\) by integrality.
Consequently \(M_j=E D_j(X_0)|_W\) and \(A=E|_W\) preserve \(W\cap\Lambda\), without requiring an orthogonal projection of the ambient lattice onto \(W\).

For \(|z|<1\), the scalar identity at \(t=\zeta+\zeta^{-1}\) reads \((1+\sum_{j\ge1}D_j(t)z^j)/(1-z^2)=(1-tz+z^2)^{-1}\), including \(\zeta=\pm1\).
Left multiplication by \(E\) and restriction to \(W\) give \((\sum_{j\ge0}M_j z^j-A)/(1-z^2)\), since \(M_0=2A\).
In the factorization of the lifted matrix pencil, the finite-rank correction to the identity has image in \(W\).
The corrected identity acts as the identity on the quotient by \(W\), giving the determinant formula for arbitrary \(E\).
The \(s=0\) case has only torsion roots.

In the \(k\)-th alternating trace formula, integrality holds for each product of cycle traces before division by \(k!\).
Choosing a fixed \(-A\) in some positions leaves the free variables multilinear in \(M_j\) and gives a uniform bound on their integer values from \(s\le r\) and \(\|M_j\|\le2C\).
For one free coordinate the slice is a real linear functional on \(\operatorname{End}(W)\) evaluated at \(M_j\), so all slices in that coordinate span dimension at most \(s^2\).
For its cycle the ambient trace has the form \(\operatorname{tr}(T D_j(X_0))\) with \(T=\iota L E\), where \(L\) is the product of the other matrices on that cycle and \(\iota\) is the isometric inclusion of \(W\).
Its rank is at most \(s\), and its trace norm is bounded by \(sC\max(1,2C)^{k-1}\).
Phases on the orthogonal spectral projections give \(\sum_t|\operatorname{tr}(T\Pi_t)|\le\|T\|_{\mathrm{tr}}\).
The normalized Fourier norm of \(D_j(t)\) as a sequence in \(j\) is at most two, also when both characters agree.
The remaining cycles are bounded scalar traces.
These estimates verify the integral-value, slice-dimension and Fourier-norm hypotheses of the rectangular decomposition independently of the dimension, period and lattice metric.

For each coordinate, interpolation of the integer values of a bounded number of basis slices gives class indicators of bounded Fourier norm.
The finite cyclic coset theorem used in G0147 v59 gives boundedly many signed progression indicators for each class.
The associated nonnegative-index generating functions are \(z^b/(1-z^a)\), so clearing every denominator occurrence, including repetitions, works also for terms with fixed matrices or no free variable.
The factor \((1-z^2)^s\) accounts for the trace resolvent at every exterior power \(k\le s\).
The remaining products have bounded coefficient length since their binomial counts and their scalar coefficients are bounded.
The formal series \(D P_X/P_{X_0}\) has integer coefficients and constant one, eliminating any denominator introduced by \(k!\).
At infinity \(P_X/P_{X_0}\to1\), so the resulting polynomial has the leading coefficient of \(D\), which is a unit.
The polynomial identity with \(P_{X_0}\) shows exact preservation of every nontorsion root with its multiplicity.
Changing the overall sign to make the parent monic proves the third implication with a length bound depending only on \(r,C\).

### The two applications to the matching associate

For the positive primitive Boyd trace measure, multiplication by \(y\) has spectrum the poles of the reduced \(R_0=C_0/B\), with the only exterior trace \(\tau+\tau^{-1}\) and \(\tau=M(D_h)\).
The cofactor formula in the direction \(e/\|e\|\) gives characteristic polynomial \(C_0/\|e\|^2\) on \(e^\perp\).
Its roots lie in \([-2,2]\) by the referenced last-gap bound and interlacing.
For an orthogonal direct sum **of lattices**, the projections onto both summands preserve \(\Lambda\), regardless of the Gram determinants.
The compression on \(\Gamma_{\mathbb R}\subseteq e^\perp\) is therefore integral and its Rayleigh quotients lie in \([-2,2]\).
The block difference from \(X_0\) has image contained in \(U_{\mathbb R}+X U_{\mathbb R}\), giving rank at most \(2r\).
Its norm is at most \(\|X\|+2\le K+K^{-1}+2\).
These bounds make the parent length uniform on \(M(D_h)\le K\), without a bound on the primitive mass.

Every nonreal circle root of the associate contributes a genuine trace pole through its positive residue, and the exterior pair gives the positive exterior trace pole.
The simple endpoint roots can cancel in \(R_0\) and are torsion.
Consequently \(P_X\) and the matching associate have exactly the same complete noncyclotomic part, including the nontorsion circle conjugates.
The associate's circle roots are simple in the presence of its exterior pair.
Multiplying a bounded-length monic parent by one \(z^b-1\) with \(b\) a common order supplies all missing cyclotomic roots with adequate multiplicity and at most doubles the length.
The quotient by \(D_h\) is then a monic cyclotomic product, preserving the measure.
On the measure interval \(M(D_h)\le2\) its number of terms has a bound depending only on \(r\), so the fixed-support theorem gives a positive gap for that rank bound.
Outputs above two can be included by reducing the gap constant.

When the primitive mass \(\|e\|^2\) is bounded, \(ee^\flat\) is an integral rank-one endomorphism because the primitive moment pairing is integral.
Its norm equals \(\|e\|^2\).
Both \(X\) and \(X+ee^\flat\) therefore have bounded rank and norm differences from the same \(X_0\).
The determinant lemma gives \(P_{X+ee^\flat}/P_X=1-\langle e,(yI-X)^{-1}e\rangle=1-R_0(y)\) with \(y=z+z^{-1}\), since the equal lift degrees cancel the powers of \(z\).
Using the two cleared representations over \(P_{X_0}\) gives the claimed \(P/Q=(D_1V_2-D_2V_1)/(D_1V_2)\), with \(P(0)=0\), \(Q(0)=1\).
At every nontorsion point \(Q\) has exactly the local multiplicity of \(P_X\).
The reduced trace fraction has a pole there whenever \(Q\) vanishes there, with the full lifted multiplicity because the map to \(y\) is unramified away from \(z=\pm1\).
Hence common factors of \(P,Q\) have only torsion roots.
For \(R=gP/Q\) the seed inversion uses \((1-nz)Q-zgP\), whose number of terms is at most \(2\#Q+\#P\), even when \(n\) and \(g\) are unbounded.
New common zeros in that inversion satisfy \(z^2=1\) unless they were already common to \(P,Q\).
The resulting cyclotomic multiplier gives the output multiple \((1-z^2)Q\) up to sign and the stated seed term bound by reversal.
This last conclusion uses the additional mass bound, while the gap for the complete matching output uses only the rank of its summand.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Trace parents and Boyd summands](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace models and parent](../../claims/Yin_C_G0147_v91.md#equivalence) | Three existential family conditions, parity normalization, orthogonal interpolation basis, degree one, rank-one norm and the trace lift. |
| [Finding](#finding) | [Lattice resolvent](../../claims/Yin_C_G0147_v91.md#resolvent) | Endpoint frequencies, shared image lattice, fixed and variable matrices in the determinant slices, trace norm, periodic denominators, integrality and complete multiplicities. |
| [Finding](#finding) | [Orthogonal summand](../../claims/Yin_C_G0147_v91.md#summand) | Arbitrary integral orthogonal decomposition, uniform positive gap, complete cyclotomic multiple and second comparison with bounded primitive mass. |
| [Finding](#finding) | [Original periodic matrix criterion](../../claims/Yin_C_G0147_v59.md#equivalence) | Original-root comparison and its arbitrary finite-order invariant metric. |
| [Finding](#finding) | [Alternating cycles and slices](../../claims/Yin_C_G0147_v59.md#slices) | Integer cycle products before division by \(k!\), slice span and normalized Fourier bounds. |
| [Finding](#finding) | [Rectangular decomposition](../../claims/Yin_C_G0147_v59.md#parent) | Integer interpolation, congruence-class denominators and clearing with repeated factors. |
| [Finding](#finding) | [Finite abelian coset theorem](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Uniform signed coset decomposition on one finite cyclic group at fixed Fourier norm, as used in the rectangular decomposition. |
| [Finding](#finding) | [Integral symmetric base](../../claims/Yin_C_G0147_v71.md#statement) | Prior orthonormal-basis case with arbitrary trace endpoint multiplicities. |
| [Finding](#finding) | [Compressed trace resolvent](../../claims/Yin_C_G0147_v71.md#determinant) | Lifted pencil and the finite-rank determinant correction. |
| [Finding](#finding) | [Positive primitive trace lattice](../../claims/Yin_C_G0147_v88.md#lattice) | Integral pairing, cyclic trace vector, cofactor and compression to its perpendicular space. |
| [Finding](#finding) | [Exterior pair and circle preimages](../../claims/Yin_C_G0147_v78.md#positive) | Simplicity of circle roots, positive residues away from endpoints and the exterior pole. |
| [Finding](#finding) | [Matching seed inversion](../../claims/Yin_C_G0147_v83.md#clearing) | Torsion cancellations, normalized seed denominator and the same multiplier for the matching output. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Uniform positive Mahler gap at a fixed bound on the number of nonzero integer coefficients. |
