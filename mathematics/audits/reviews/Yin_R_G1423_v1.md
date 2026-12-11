---
author: Yin
---

# Independent review of the arithmetic differences of a Boyd width density

<a id="finding"></a>
## Recovery of the poles and preservation under power substitution

At 2026-12-11 09:39 UTC an agent for Yin independently reviewed the five sections of the proposed G0147 v169.
The reviewer received the fixed candidate and its scope without proof-development discussions, author explanations or an earlier finding on this argument, and had no part in its development.
The pole counts, absolute term estimates and realizations on both prescribed sides hold with the stated quantifiers.

In the representation of G0147 v160 the mass is \(2(q+1)\) and \(K\) is the Herglotz transform of half this measure.
Its boundary real part away from the finitely many atoms is half the continuous density, and reality identifies \(K(1/z)\) there with \(\overline{K(z)}\).
Thus the displayed sum is the density as a rational identity, also when the two summands originally had poles at torsion points.
After shifting by the least exponent the two nonzero endpoint coefficients have equal absolute value by symmetry, and this integer is at most the multiplicative width \(w<2\).
Every monic irreducible factor of the resulting polynomial normalized by its leading sign has integral coefficients and unit constant term.
By Kronecker and multiplicativity, \(w>1\) requires a nontorsion factor, and removing torsion factors and repeated copies gives \(1<M(Q)\le w\).

At a root \(\beta\) of \(Q\), the polynomial \(Q(z)^p\) vanishes to order \(p\).
If \(Q(\beta^p)=0\), the other polynomial \(Q(z^p)\) vanishes to order exactly one since \(p\beta^{p-1}Q'(\beta^p)\ne0\).
At every remaining root it is a unit.
Taking the difference therefore leaves precisely the asserted orders, including order one for an overlap when \(p=2\).
Cancellation removes exactly \(e_p\) degrees from the denominator, and the leading monomials of the two numerator terms cancel before reduction.
The degree is \(pd-e_p\) and the number of distinct nonzero finite zeros and poles is at most \(pd+d\).
The pole set contains every root of \(Q\) and determines the squarefree monic polynomial uniquely.
No argument excluding power relations inside a single irreducible orbit has been applied to different orbits here.
All these counts hold at composite powers, and the additional Frobenius divisibility holds at primes.

Both forms of annihilator supplied by G0147 v158 vanish at all the poles of the same rational function to their respective pole orders.
The reduced denominator divides the compressed denominator, while at a pole every term below the largest \(R_p\)-exponent gains at least one positive power of \(R_p^{-1}\) after division.
Thus a single nonzero Laurent polynomial supplies the order \(p-1\) on every orbit even when the representation has arbitrary complex coefficients or negative exponents.
Each \(P_i\) meets the unit and nontorsion hypotheses of the simultaneous Euler derivative estimate of G0147 v167.
Its absolute constant is independent of the orbit, so summation retains \(\sum_i d_i=d\) and \(\sum_i\log M(P_i)=\log M(Q)\).
Using the common span bound \((k-1)pd\) or \(\binom{k-1}{2}(p+1)d\), respectively, cancels \(d\) and leaves a ratio at least \(1/2\) or \(1/3\) for every integer \(p\ge2\).
The inequalities for \(\log w\) follow in the indicated direction, independently of the norm or the atomic part.

For a nonzero nonnegative Laurent density \(D\), its integer mean \(S\) is strictly larger than \(|[z]D|\) because the density is positive on an arc on which the first character varies.
At \(q\ge\max(1,S-1)\) the atomic mass \(b=2(q+1)-S\) is an integer at least \(S\).
The \(\epsilon\)-rotated uniform group has Fourier moments zero off \(n\mathbb Z\) and \(\epsilon^j\) at \(jn\).
Thus the first nonconstant coefficient of \(K\) is \(a_\epsilon=[z]D+\epsilon b\) at index \(n\), with sign \(\epsilon\).
The other moments have absolute value at most the total mass.
Writing \(r_0=(q+2)^{-1}\), evaluation of \(1-z-zK\) at \(r_0\) gives \(-a_\epsilon r_0^{n+1}+O_q(r_0^{2n+1})\).
Convergence of its derivative near \(r_0\), followed by inversion of its simple positive root, gives \(x_{n,\epsilon}-(q+2)\sim a_\epsilon r_0^n\).
The inverse quotient agrees with the center through degree \(n-1\), since both denominators are units at zero.
Choosing \(n\) after the side, radius and prefix at each fixed \(q\) proves their simultaneous prescription, with no uniform asymptotic in \(q\) needed.
G0147 v160 supplies actual cyclotomic first-return seeds of that norm approaching each derived parameter from both sides.
The width is that of the derived quotient, as in the earlier localization of G0147 v162.

Under \(z\mapsto z^n\), roots of unity have only torsion preimages and the nonzero nontorsion roots have \(n\) distinct nontorsion preimages.
The selected monic squarefree part is consequently \(Q(z^n)\), even when a rational irreducible factor splits after substitution.
The differences become \(R_p(z^n)\) for all \(p\) at once, and the \(p\)-power of a preimage lies in the new root set precisely when the \(p\)-power of its image lies in the old one.
Both the overlap count and the total count scale by \(n\).
For presentations in the reverse direction, collecting \(z\)-exponents by residue modulo \(n\) gives \(A_r(y)=R(y)B_r(y)\) in each class, where \(y=z^n\).
Any class with \(B_r\ne0\) thus gives a presentation of the original function with no increase in total terms.
The same residue decomposition works in an implicit Laurent equation because the substituted function and all its integer powers lie in \(\mathbb C(z^n)\).
Within each nonempty class the exponent pairs \((a,b)\mapsto((a-r)/n,b)\) stay distinct, preserving a nonzero equation.
Forward substitution embeds each support injectively, giving equality of both minima, separately for each \(p\).

For \(1<M(P)<\theta\), the integer leading and trailing coefficients after removing powers of \(z\) are units.
The remaining nontorsion irreducibles, with every occurrence retained, each have measure strictly below Smyth's threshold and are reciprocal.
For block heights \(h_i/\ell_i,h_j/\ell_j\) the ratio in that order is \((h_i/h_j)(\ell_j/\ell_i)\).
If the old ratio is rational then the valuations at the two new primes are \(-1,+1\), while multiplying an irrational ratio by a nonzero rational preserves irrationality.
Thus heights cannot coincide across blocks or have a positive integral ratio in either direction.
Within a block every root has the same positive height, excluding any proper positive power from that block.
Unramified substitution and the distinct block heights give a squarefree product even with repeated original factors.
Haar invariance gives \(M(B)=M(P)\), while reciprocity makes the roots of \(B(1/z)\) the same as those of \(B\).
Taking the radical in the density \(B(z)B(1/z)\) therefore recovers exactly \(B\), and \(M(P)^2<2\) since \(1<\theta<\sqrt2\).
After any further power substitution the absence of overlaps persists simultaneously for every \(p\), so all poles have full order.
Integrality gives the reverse spectrum inclusion.
The review checked Smyth's reciprocal threshold and the Kronecker and height conventions against the indicated source records, using the established project inputs at the interfaces below without a new audit of their external proofs or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Arithmetic differences of the density](../../claims/Yin_C_G0147_v169.md#difference) | All norms and integer powers, absolute presentation bounds, reconstruction from poles, small-measure spectrum, prescribed side and prefix, and the full-order realization for all powers. |
| [Finding](#finding) | [Density and poles](../../claims/Yin_C_G0147_v169.md#poles) | Herglotz normalization and atomic cancellation, integral unit factors, common-root multiplicities, rational degree and the count of nonzero finite places. |
| [Finding](#finding) | [Bounds on every orbit](../../claims/Yin_C_G0147_v169.md#support) | The same annihilator on all irreducible factors, summation, degree cancellation, both exponents and independence of the power. |
| [Finding](#finding) | [Realizations near an integer center](../../claims/Yin_C_G0147_v169.md#realizations) | Integral moments, signed displacement, both levels of approximation, squarefree pullback, residue-class descent, equality of minimum term counts and scaled overlaps. |
| [Finding](#finding) | [Spectrum with full pole orders](../../claims/Yin_C_G0147_v169.md#spectrum) | Repeated factors, disjoint blocks under all proper powers, exact measure, reciprocal density, all sufficiently large norms and converse containment. |
| [Finding](#finding) | [Width spectrum](../../claims/Yin_C_G0147_v160.md#spectrum) | Meaning of a derived quotient at a fixed absolute seed norm, and scope of the width assignment. |
| [Finding](#finding) | [Inverse quotient](../../claims/Yin_C_G0147_v160.md#parametrization) | Half-mass convention, integral Laurent density and torsion part, positive simple pole parameter, rational reconstruction and exact width. |
| [Finding](#finding) | [Pure first-return completions](../../claims/Yin_C_G0147_v160.md#completions) | Actual norm-preserving return sequences on both sides of the pole parameter of each chosen derived quotient. |
| [Finding](#finding) | [Localization of the width](../../claims/Yin_C_G0147_v162.md#construction) | Center germ, effect of changing the first Herglotz coefficient and conversion of the simple disk zero into the signed displacement of its reciprocal. |
| [Finding](#finding) | [Euler derivative estimate](../../claims/Yin_C_G0147_v167.md#projection) | Common support, complex coefficients, full orbit of each unit and the gain linear in the common vanishing order. |
| [Finding](#finding) | [Compressed denominator](../../claims/Yin_C_G0147_v158.md#linear) | Annihilator divisible by the reduced denominator with at most \(k\) terms and span at most \((k-1)\deg R_p\). |
| [Finding](#finding) | [Implicit polar coefficient](../../claims/Yin_C_G0147_v158.md#implicit) | A nonzero coefficient vanishing to the full order at every pole, with the span bound from a minimal constant relation. |
| [Finding](#finding) | [Kronecker and height conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total and degree-normalized logarithmic measures, endpoint bounds and characterization of measure-one integral factors. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict reciprocal threshold for the monic irreducible minimum of a nonzero algebraic integer other than one. |
