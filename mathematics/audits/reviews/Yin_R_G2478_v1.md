---
author: Yin
---

# Entry bounds for two lattices of the same irreducible Salem action

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:56 UTC I completed an isolated independent review for Sheng Yin of the entire [C959 v11 submission](../../claims/Yin_C_G0959_v11.md#statement) before assessment.
Its SHA-256 was `8014192EB33EA7130C6F89CD35DD1AA463552F85AE2006687DBD813B10440A99`.
I worked in a separate Codex context and had no role in developing the argument.
I first read the fixed proof, its necessary mathematical inputs and the linked edition note.
I reported my initial findings before consulting dependency decisions, prior reviews, the cited research context or the original source pages.
I received no draft, proposer discussion or defense.

**The first lattice admits \(B=O(q^2)\) in dimension \(q+6\), while the second forces \(\log B\ge q^{1/6-o(1)}\) in every dimension, even for an involution on the orthogonal complement.**
Both admit \(c\le3\log\lambda\) at size \(5n+2\) in the projection test with the complement fixed pointwise.
The measures tend to \(\log 7\), and the first lattice itself prevents inferring the same lower bound for a free choice of lattice from \(P\).
This finding concerns the intermediate claim alone.

### The two forms and the small extension

A prime factor congruent to three modulo four of \(12u^2-1\) avoids every prime dividing \(u\) and makes three a nonzero square.
The block determinant \(49-48=1\), its preservation of the plane with form \(\operatorname{diag}(1,-3)\), and the parity of the two changed coordinates give an isometry of \(L\).
Eliminating the shift contributes \(X^{q-1}\), giving \((X^q-7)(X-7)-48\).
The sign change between seven and eight supplies a real exterior root and contraction by inverse powers makes the full real expanding space isotropic.
Its dimension is at most one, so reciprocity accounts for every root off the circle.
The equation gives \(0<\lambda-7<55/7^q\).
For a torsion root, the norm bound forces \(\zeta^q=-\zeta\), hence \(\zeta^2=1\), but \(P(1)=-12\) and \(P(-1)=16\).
The factor containing \(\lambda\) needs its reciprocal by the absolute constant term, and the bounded integral power polynomials of any remaining factor would force torsion.

Pairing with \((e_i,1),(0,2)\) gives \(x_i-3t,6t\in\mathbb Z\).
The first-coordinate sum and the last coordinate of the displacement have the same parity on this dual, and each first-coordinate difference is integral.
Since \(\det G=P(1)=-12\), inclusion of the displaced dual in \(L\) is equality.
This proves unimodularity, and adjunction gives \(K^\top=G(I-A^{-1})^{-1}=G-K=-KA\).
After partial summation the final two equations have constant coefficients and determinant \(-12\), giving polynomial bounds for the inverse of \(I-A\) in the initial basis.

In the embedding, the two coefficients of \(w\) on \(f,e\) differ by two, giving orthogonality to each \(v_i\) and square \(q+4-(q+7)=-3\).
They are both half-integral, so integrality after recovering \(t\) and all \(x_i\) is precisely the parity condition.
The projection of an integral vector pairs integrally with the embedded lattice, allowing the same displaced-dual calculation.
The embedding and projection each have norm \(O(q)\), and the shift and fixed plane block have bounded operator norm.
For the projected negative coordinate, the positive part has norm \(\sqrt q/2\) while the last coordinate is \((q+11)/12\).
Thus the normalized vector tends to \(\tau\) in \(H\), the scalar tends to seven, and \(\operatorname{arcosh}7<3\log 7\) leaves a strict margin.

### The weight bound and the change of lattice

For a square frequency \(j\) and a square test index \(h\), the pairing \(i\mapsto-j/(hi)\) preserves the exponent and reverses the character without fixed points.
At zero frequency the changed variable gives the minus sign since \(-1\) is a nonsquare.
Grouping terms in the product of the two Gauss sums by ratios gives \(q\ne0\) in characteristic three.
The correlation therefore has a nonzero constant Fourier coefficient and no others, so all \(q\) differences occur after deleting one supported coordinate.
Reindexing gives the other class as well.

I checked the Eindhoven copy of van Lint and MacWilliams against the edition note.
Definition 1 on p. 731 and Lemma 3 on p. 732 allow the zero-sum subcode over \(\mathbb F_3\) at prime length \(q\) with three a square.
The sign convention on frequencies can interchange the two equivalent codes.
Section IV on p. 733 uses the inversion with coordinate signs, and Theorem 2(i) on p. 734 applies to both larger codes.
This confirms the attribution independently of the local proof.
I did not audit the entire article or pursue priority.

The three coprime components include the full double root at one.
The polynomial correction squares the error ideal, and \(x+y-1\) is a unit for two lifts of the same idempotent.
Thus inversion exchanges the lifted nontrivial components exactly.
The quotient shift and fixed last line give ranks \(k,k,2\), even if the component at one has a nontrivial Jordan block.
Lifting projected bases works by their joint determinant modulo three.
Adjunction for \(K\) pairs the two nontrivial components only with each other.
The restrictions before division by \(h\) make all pairings multiples of \(h^2\) and give index \(h^{2k+2}=h^n\).
The scaled lattice is invariant in both directions and has integral unimodular \(K\) and unchanged symmetric determinant and signature.
The first \(k\) independent rows remain independent on the larger summand, so two further rows suffice.
The resulting triangular basis has determinant one after scaling, and its inverse has polynomial bounds since the strictly lower block part has cube zero.

### The minimum and the two pairings

For \(v\in\Lambda\setminus L\), clearing the least power \(3^j\) leaves a nonzero residue in the plus summand because the minus and zero components vanish modulo \(3^{m+j}\) and \(3^j\), respectively.
The fixed last line cannot contain it, so the Fourier bound gives \(H[v]\ge\sqrt q/h^2\).
For \(v\in L\cap\Lambda\) only the rank two summand contributes to the Gram matrix modulo \(h\).
Integral lifts of the two rectangular factors have product of rank at most two, giving divisibility by \(h^{b-2}\) for every minor of order \(b\).
For \(v\ne0\), irreducibility over \(\mathbb Q\) makes the first \(b+1\le n\) iterates independent.
The radical has dimension at most one, so some such minor is nonzero even when the restricted form is singular.
Taking \(b=\lfloor\sqrt{\log q}\rfloor\) gives
\[
  \log H[v]\ge (1-2/b)\log h-2b\log C-b^{-1}\log(b!)
             \ge (\log q)/6-O(\sqrt{\log q}).
\]
Here \(C\) is absolute since the cyclic shift is isometric for \(H\) and only the fixed plane block changes its norm.

On the real eigenplane the two null lines pair nontrivially and give the scalar \(\beta\) in the mixed pairing.
The positive complement then gives \((\beta-1)|[y,y]|\le2D_1\) and \([z,z]\le D_1+|[y,y]|\).
Uniformity follows from \(7<\lambda<8\) and \((\beta-1)[\tau_2,\tau_2]\le7-\beta\), so \(H_t[\tau]=1+2[\tau_2,\tau_2]\) stays bounded.
Cauchy–Schwarz in the splitting along \(t\) bounds \(H\) by a constant times \(H_t\).
The ratio of two nonzero null coordinates changes by a factor \(\lambda^2\) per step while the product is fixed.
Balancing them bounds the squared norm by a constant times the absolute product.
A single nonzero component can instead be contracted in the appropriate direction, and a zero plane component requires no change.
The complementary contribution is constant under every iterate.

### Uniform separation and common dimension

The square of the saturation index divides twelve, so multiplication by two puts the saturation in the prescribed lattice.
Since \(P(\pm1)\ne0\), \(I-M^2\) has exactly the embedded rational image even with an involution on the complement.
Independent images of \(n\) coordinate vectors ensure that distinct sums give a nonzero displacement.
A collision at times zero through three puts all four differences in positive coordinates, where their common norm is at most \(2\sqrt s\).
Thus the doubled displacement and its next iterate have norms at most \(8\sqrt s\), giving the two pairing bounds \(64s\).
The minimum exceeds every fixed multiple of \(s\) eventually because \((\log q)^{2/3}\) dominates \(\sqrt{\log q}\).
The iterate argument therefore rules out every collision.

The last row and column identities give off-diagonal block norms \(\sqrt{a^2-1}\) and positive block norm \(|a|\) for last entry \(a\).
The operator norm is at most \(2B\) independently of \(N\).
The label count implies \(12\log B\ge s\log(n/s)-2\log s-O(1)\), yielding (1).

In the projection test take \(a=r=1,\ b=0,\ R=P\).
Squarefreeness gives an invertible Vandermonde matrix, and inverse conjugation permutes the roots with one transposition, giving negative index one in the power sum test.
Both actions are semisimple and have no fixed vector.
The graph displacement is integral by unimodularity for either prescribed \(K\).
The fixed lifts survive each of the \(n-1\) removals, with four squares representing \(m-1\) at a step of square \(-m\).
I checked Theorem 3.3.5 on p. 51 of Fuk19 for \(m>1\) and used zero for \(m=1\), without auditing the theorem's proof.
The final standard basis gives size \(5n-2\).
The four additional positive coordinates in the frame construction give \(5n+2\).
For rank one the leading coefficient is a nonzero multiple of the target null vector, and projection kills its added fixed coordinate.
Rational approximation followed by clearing common denominators preserves integral conjugacy and the embedded lattice up to transport.
The limiting scalar is \(\beta\), so the cost tends to \(\log\lambda\) for each fixed \(q\).
The small extension can instead be padded by fixed positive directions.
I checked the cited earlier constructions at these interfaces and did not reassess their other conclusions or either Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison question](../../claims/Yin_C_G0959_v11.md#origin) | Prescribed irreducible lattice versus a separate cyclotomic summand. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0959_v11.md#statement) | Unbounded primes, both forms, input sizes, projection costs, arbitrary extensions and the involution variant. |
| [Finding](#finding) | [Action](../../claims/Yin_C_G0959_v11.md#action) | Prime construction, isometry, Salem polynomial, dual, bilinear identities and inverse bounds. |
| [Finding](#finding) | [Small extension](../../claims/Yin_C_G0959_v11.md#small) | Primitive integral embedding, norm estimate and normalized projection. |
| [Finding](#finding) | [Weight](../../claims/Yin_C_G0959_v11.md#weight) | Both classes, inversion, Gauss sum and correlation over characteristic three. |
| [Finding](#finding) | [New lattice](../../claims/Yin_C_G0959_v11.md#change) | Lifts, ranks, adjoints, invariant scaling and polynomial basis bounds. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0959_v11.md#minimum) | Least denominator, integral iterates, nonzero minors and explicit logarithmic loss. |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_G0959_v11.md#orbit) | Uniform comparison of metrics and balancing including both null cases. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0959_v11.md#labels) | Saturation, rank, four times, dimension-free count and common size. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0959_v11.md#scope) | Same rational action, lattice inclusions and limits for the measure problem. |
| [Finding](#finding) | [Power polynomials](../../claims/Yin_C_G0959_v5.md#statement) | Finiteness for a monic integral factor with all roots on the circle. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0959_v10.md#statement) | Role of the separate prime cyclotomic factor only. |
| [Finding](#finding) | [Earlier minimum](../../claims/Yin_C_G0959_v10.md#code) | Location of the large minimum on the positive summand. |
| [Finding](#finding) | [Adjunction](../../claims/Yin_C_G0959_v10.md#forms) | Bilinear identities for a fixed-point-free isometry. |
| [Finding](#finding) | [Sparse sums](../../claims/Yin_C_G0959_v10.md#separation) | Integral labels and the operator norm bound with one negative coordinate. |
| [Finding](#finding) | [Projection test](../../claims/Yin_C_G0959_v7.md#test) | Admissibility and scalar cost for a single irreducible factor. |
| [Finding](#finding) | [Size convention](../../claims/Yin_C_G0959_v7.md#size) | One copy with no auxiliary moving factor. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0959_v7.md#upper) | Negative index and projection onto the moving space. |
| [Finding](#finding) | [Standard lattice](../../claims/Yin_C_G0959_v7.md#graph) | Graph, displacements, fixed lifts, removal and size for either form. |
| [Finding](#finding) | [Real target](../../claims/Yin_C_G0959_v7.md#real) | Single negative unit in the expanding and contracting plane. |
| [Finding](#finding) | [Integral isometries](../../claims/Yin_C_G0959_v7.md#frames) | Four added coordinates and nonzero leading term at rank one. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0959_v7.md#limits) | Common denominators, transport, projection and convergence for each prime. |
| [Finding](#finding) | [Exterior count](../../claims/Yin_C_G0959_v6.md#signature) | Pairing of the two reciprocal eigenlines. |
| [Finding](#finding) | [Paired blocks](../../claims/Yin_C_G0959_v6.md#planes) | Scalar compression on the negative line. |
| [Finding](#finding) | [Four squares](../../claims/Yin_C_G0959_v3.md#splitting) | Lagrange theorem as used in the fixed complement. |
| [Finding](#finding) | [Quadratic residue codes](../literature/vLM78/readme.md#edition) | Eindhoven edition, printed pages 730–734, subcode, inversion and Theorem 2(i). |
| [Finding](#finding) | [Earlier graph review](Yin_R_G2473_v1.md#finding) | Independent coverage of the graph and frame construction in v7. |
| [Finding](#finding) | [Earlier comparison review](Yin_R_G2477_v1.md#finding) | Coverage of the positive block and the dimension-free separation in v10. |
