---
author: Yin
---

# Independent review of sparse multiples for the inverse Gram form in C986 v27

<a id="finding"></a>

## Conclusion and scope

At 2026-12-29T20:09 UTC I found no gap in the finite estimate, the shrinking-measure consequence or the final dimension argument of [C986 v27](../../claims/Yin_C_G0986_v27.md#statement).
I checked the entire candidate, SHA-256 13B54FDBB7E6046C5E95B1B6B1529DA62BC7064F96CDC9FD619BE03F1496A344.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the assignment, fixed candidate and startup facts and reported my first findings from the candidate before consulting the cited mathematics, source records, assessments or prior reviews.
I used no development discussions, author defenses, drafts or strategy documents.

The threshold in (1) is uniform over the stated \(P,G_0,C,L,F\), including \(C=1\), repeated cyclotomic factors and arbitrarily distant exponents.
The finite proof assumes \(P\mid F\) and \(R\le d\), while the upper bound for multiples of \(B\) needs neither a large degree nor a cost bound.
The shrinking-measure assertion allows all the data to vary and assumes only bounded \(\mu R\) in addition to the stated input hypotheses and \(0<\mu\to0\).
This intermediate result supplies no construction of an additional independent polynomial and leaves the full positive gap question open.

## The gap estimate and the integral lift

For a nonzero nontorsion root of a primitive irreducible factor of degree \(q\le d\), the absolute height is the total logarithmic measure divided by \(q\), including the leading coefficient in the measure.
Voutier's Corollary 2 gives \(\lambda>2/(q\log^3(3q))\) for \(q\ge2\), and a nonzero nontorsion rational has height at least \(\log 2\).
For a nonzero value at a cut, the two expressions contribute at most \(u\lambda\) and \(-v\lambda\) on their respective sets of places by the product formula for the root.
The coefficient cost is at most \(\log M\) in total because the archimedean weights sum to one and integers have modulus at most one at every finite place.
The product formula for the value therefore gives the stated gap inequality even for nonmonic factors.

At order \(j<r\) all terms involving positive powers of the block offsets disappear by the induction hypothesis.
Only local degrees bounded by \(K d^7\) enter the length estimate, so its logarithm is \(O_K(d\log d)=o(d^3\lambda)\) uniformly up to \(r=2d\).
A common shift makes every exponent nonnegative without changing any gap or vanishing at the nonzero root.
Each prefix then vanishes, also when differentiation annihilates one side.
Taking differences and using the nonzero diagonal \(\beta^j\) in the passage from ordinary to Euler derivatives proves the multiplicity claim.
Primitivity passes rational divisibility to integer divisibility after clearing denominators.

Solving \(C(S)y=a\) from the left uses the leading coefficient one and gives integer entries, with \(y=a\) for \(C=1\).
The shift represents multiplication by \(X\) in the negative exponent convention.
In (3) the row projection uses \(c_{-t-i}\), and setting the new summation index to \(-t-i-j\) exchanges the two factors in the autocorrelation.
Only finitely many windows give a nonzero projection even if the lift has an infinite right tail.
Both ends of \(B\) are nonzero, so every fit extends bilaterally and is killed by \(f(S)\) at the internal positions for \(f\).
Counting each output \(L-\deg f\) times and using \(\ell(f)^2\le2d\|f\|_2^2=O(d^3)\) proves (4) by integrality and \(R\le d\).

The cofactor \(G_0/C\) is integral and \(W=J(C_0/C)A\).
All positive-degree irreducible factors of \(J\) satisfy the gap hypotheses since the cyclotomic factors have been removed, \(J(0)\ne0\), \(\deg G_0<d\) and \(\deg J<2d\).
Its content divides each block coefficient, so applying primitive divisibility to the blocks divided by this content recovers the full \(J\).
In exact linear division at degree \(s\), the recurrence from the leading end for \(|\beta|\le1\) or the constant end for \(|\beta|>1\) sums at most \(s\) contributions of modulus at most the input maximum.
Each quotient stays within its block because the two end coefficients are nonzero.
Thus fewer than \(2d\) divisions at degrees \(O(d^7)\) give (5) with no dependence on the original span.
After \(d\) zeros there are enough initial values for \(c_0=\deg C_0<d\).
Each reciprocal series coefficient used in the next \(d^8\) entries has at most \((1+d^8)^{c_0}\) contributions of modulus one, even for repeated roots.
Summing at most \(d^8\) inputs preserves the exponential bound, and (5) itself suffices for \(C_0=1\).

## The cost of the selected positions

The selected positions in each component have span at most \((5d-1)5d^6\).
Since consecutive components are separated by more than \(5d^6\), the two margins of \(2d^6\) leave disjoint intervals of length below \(L/2\) for large \(d\).
The left margin lies in the preceding run of zeros and the right endpoint falls within the next \(d^8\) positions for large \(d\).
The stated prime factor estimate gives \(O(n^{1/14})\) divisors with an absolute constant, since only finitely many small primes contribute bounded extra factors.
Hence at most \(O(d^{5/2})\) moduli are forbidden, leaving a common \(T\) for the selected positions in each component.

The sample displacement is at most \((d^3-1)2d^3<2d^6\).
Every earlier nonzero sample in this interval would have been selected in the same component, contradicting distinct residues.
Reversing the columns makes \(Y\) triangular with diagonal \(y_{a_j}\), so \(|\det Y|\ge1\).
The columns of \(V\) are evaluations of translates in one bilateral solution space of dimension \(h\), even if some sampled modes coincide.
Orthogonal row rotation preserves the absolute determinant and both Frobenius norms.
Bounding the volume by the product of row lengths and averaging the squares of the last \(m-r\) rows gives
\[
 \|Y-V\|_{\mathrm F}^2\ge(m-r)
       \exp\!\left(-\frac{2r\log\|Y\|_{\mathrm F}}{m-r}\right).
\]
Here \(r<2d\), \(m=d^3\) and \(\|Y\|_{\mathrm F}\le m\exp(O(d\log d))\), so the lower bound is \((1-o(1))m\) uniformly.
Each sample occurs at most \(m\) times, and the same best fit on \(I\) serves all disjoint residue classes.
This proves \(e_I(y)\ge s/2\).

For any finite collection the sum of errors on intervals contained in one window is bounded by the error of that window by restriction of its fit.
Each interval occurs at least \(L/2\) times, giving \(\sum_I s(I)\le4R\) by (3), also for the full collection.
Since \(4R<5d\), neither an infinite component nor infinitely many nonempty components can survive.
The resulting finite list gives the integral Laurent quotient \(H\).

## Norm, limits and inputs

For any finite quotient list the total squared norm over the windows is \(L\|H\|_2^2\).
The complementary projection has \(h\) orthonormal directions, each giving a list of norm at most \(\ell(H)\) by the triangle inequality for translates.
This gives the unrestricted upper bound and the lower bound in (1) after \(\ell(H)^2\le4R\|H\|_2^2\).
The zero input has \(R=0\) and \(H=0\).

The [adopted line estimate](../../claims/Yin_C_G0986_v24.md#decision-extra) uses exactly the present cofactor bound, cyclotomic divisor, window length, Laurent domain and form.
I checked its mathematical text against the digest and coverage in [R2742](Yin_R_G2742_v1.md#finding) and used C986 v24 (1) to exclude any subsequence with \(P\nmid F\).
Bounded degree and bounded measure would leave only finitely many monic integer polynomials, so positive measure tending to zero forces \(d\to\infty\).
Voutier gives \(R=O(\log^3(3d))\le d\) eventually.
Since \(h<2d\), the relative loss \(4hR/L\) is \(O(d^{-7})\) and the absolute error is \(O(d^{-6})\) by (1), including zero values without dividing by \(R\).
At each integer width \(M>h\), the nonzero constant term of \(B\) forces any Laurent quotient of an ordinary multiple to be ordinary.
Its degree is below \(M-h\), so the indicated shifts span all such multiples and have cost at most one for the same \(B,L\).
This excludes a further independent polynomial with bounded \(\mu R\) along a shrinking sequence even for varying widths.

I found no unresolved source or applicability issue at this scope.
I used the recorded source inspections for the height conventions, Voutier's author edition and Hungerford's content lemma.
I checked the local product formula argument and the multiplicity and projection comparisons directly.
The gap threshold in C147 v311 is \(O_K(d\log^9(3d))\) at \(D=d\) and \(J=\max(1,\log(Kd^4))\), hence its finer blocks may also be combined at the cuts used here.
I did not re-audit the external proofs, the underlying pressure theorem of C986 v24, its cycle conclusion or the unrelated assertions of the comparison Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v27 statement](../../claims/Yin_C_G0986_v27.md#statement) | All input hypotheses and quantifiers, (1), the unrestricted upper bound, the shrinking sequence and (2). |
| [Finding](#finding) | [Gap proof](../../claims/Yin_C_G0986_v27.md#gaps) | Uniform height and length comparison, arbitrary translations, all prefix cuts and multiplicities through twice the degree. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0986_v27.md#lift) | Integral solution, (3)–(5), content, nonmonic division and recovery after zeros with repeated factors. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0986_v27.md#progressions) | Margins, common modulus, triangular determinant, sampled rank, uniform loss and separate residual costs. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0986_v27.md#norm) | Arbitrary collections of intervals, finite support, both norm bounds and the dimension argument at every integer width. |
| [Finding](#finding) | [C986 v24](../../claims/Yin_C_G0986_v24.md#statement) | Normalization and first implication for all permitted Laurent inputs on the line. |
| [Finding](#finding) | [Selected line estimate](../../claims/Yin_C_G0986_v24.md#decision-extra) | Acceptance of (1) with the specified proof and review. |
| [Finding](#finding) | [R2742](Yin_R_G2742_v1.md#finding) | Matching digest and independent coverage of the line estimate and its pressure input. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#gaps) | Comparison with its order formula, cutoff and removal of offsets in Euler derivatives. |
| [Finding](#finding) | [C345 v250](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra, Proposition 2.3, pp. 270–271, and the scope of the integral unit argument. |
| [Finding](#finding) | [C345 v929](../../claims/Yin_C_G0345_v929.md#gap) | Finite-place coefficient bound and use of both expressions in the product formula. |
| [Finding](#finding) | [C933 v167](../../claims/Yin_C_G0933_v167.md#scales) | Projection (5), lag reversal and restriction to contained intervals for the new row matrix. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, local weights and absolute height for primitive minimal polynomials. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion roots of individual degree at least two, including nonintegral roots. |
| [Finding](#finding) | [Author edition](../literature/Vou96/readme.md#edition) | Recorded version and locators for the normalization and corollary. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and passage from rational to integral divisibility by a primitive product. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and scope of the full question only. |
