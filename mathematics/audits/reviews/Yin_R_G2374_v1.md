---
author: Yin
---

# Independent review of the coefficient height bounds and reciprocal derivative in C944 v8

## Finding

I found no gap in (1), (2) or (3) under the stated hypotheses.
The last inequality retains the loss from the content of \(X^2Q\).
An application to a shrinking sequence still needs control of that loss and an upper bound at the same scales.
This finding covers the intermediate claim only and makes no Task determination.

I performed this review for Sheng Yin at 2026-12-27T20:06 UTC as an isolated agent with no role in developing the proof.
I checked the entire working candidate Yin_C_G0944_v8.md with SHA-256 `D30A5B11E6FD2C8776C950608E7EDEDE4209209FFCBF0BF70181161C004DD74D`.
I first examined the statement, argument and cited mathematical passages with assessment histories withheld.
After forming my initial findings I checked the relevant input decisions and source evidence.
I used no earlier proof review, development dialogue or author defense.
I checked the cited literature through the local units at the passages specified below, without independently auditing the original source proofs.

### The finite inequality

For a finite place over \(p\) of ramification index \(e\) and residue degree \(f\), the local term of a nonzero scalar \(b\) is \(-f\operatorname{ord}_\nu(b)\log p/[K:\mathbb Q]\).
This follows by multiplying the normalized log modulus by \(ef/[K:\mathbb Q]\).
The archimedean sum counts both complex embeddings, whose torus integrals agree by conjugation of the variables.
The norm identity for integers extends to quotients and cancels common scalars.
The weights above each old place sum to its original weight, so extension to a normal field introduces no factor depending on the field degree.

The box contains precisely \(k\) independent shifts spanning the kernel, since a nonzero multiplier adds its partial degrees to those of \(G\).
Nonconstancy gives \(0<k<J\), even if some \(r_i=0\).
The matrix of the \(K\)-embeddings on a power basis of \(K(t)\) is invertible by separability.
Thus the conjugate equations extend the original kernel and allow one fixed choice of \(s\) independent rows for all places.
In the reduced bases \([I\ D]\) and \(\binom{-D}{I}\), complementary minors have equal modulus by expansion along the identity entries.
The two changes of basis contribute one common scalar ratio, canceled globally by the product formula.
Cauchy–Binet and Hadamard bound the Euclidean norm of the row minors by the product of the row lengths.
The ultrametric bound uses just the row maxima.
Each conjugate coordinate has the same absolute height, and the total infinite weight is one, giving exactly \(s(\sum_i M_i h(t_i)+\tfrac12\log J)\).
A zero coordinate is allowed since every exponent is nonnegative.

After local normalization the shifts of the nonzero reduction are independent over the residue field.
Some maximal minor is a unit and all are integral, giving the \(k\)-th power of the original coefficient maximum upon rescaling.
At infinity each orthogonal projection subtracts only a combination of earlier shifts, leaving the multiplier's greatest lexicographic coefficient equal to one.
For a slice \(p\) of actual degree \(d\), the reversed polynomial \(z^dp(1/z)\) has nonzero center value equal to the leading coefficient and the same circle mean of the log modulus.
This verifies the centered Jensen hypothesis even for slices vanishing at zero.
Boundary roots are allowed, and logarithmic integrability of each nonzero coefficient polynomial excludes exceptional slices up to a null set.
Iterating the leading coefficient bound gives nonnegative mean log modulus for the multiplier.
Parseval and concavity then give the claimed lower bound on each residual length and hence \(k\mathfrak m(G)\) on the weighted log volume.
For the reverse coefficient comparison the root formula bounds a coefficient by the exponential of the slice measure times a binomial coefficient at most \(2^{r_i}\).
The chosen coefficient survives each extraction, so successive integration costs at most \(\sum_i r_i\log 2\) after weighting.
This verifies both sides of (1).

### Specialization in the last coordinate

Positive \(Z\)-degree and irreducibility give primitivity over \(K[\mathbf X]\).
For a nonmultiple \(D\) of \(Z\)-degree \(d\), Gauss's lemma gives coprimality over \(K(\mathbf X)\).
The square Sylvester map is injective there, and its \(d\) columns from \(G\) and \(n\) from \(D\) give partial degrees at most \(dr_i+nM\) in its nonzero determinant.
The adjugate identity holds over \(K[\mathbf X]\), so the common zero forces this determinant to vanish at the base even if a leading coefficient specializes to zero.
For \(d=0\) the determinant is \(D^n\).
The hypothesis over the actual varying \(K\) excludes these relations eventually for every fixed box.

With degrees fixed, \(s/k\ge n/(N+1-n)\) gives \(Ns/k\ge n\).
After division by \(L\) the base terms and fixed box costs vanish for each \(M,N\).
For \(h(\zeta)/L\le H\), the upper limit of the normalized excess in (2) is therefore at most \((Ns/k-n)H\).
Sending \(M\) to infinity first leaves \(n(n-1)H/(N+1-n)\), which tends to zero and already vanishes for \(n=1\).
The finitely many possible degree tuples cover the sequence.

### The reciprocal derivative and its content

Substituting \(x=\beta^{v-u}\) and \(y=\beta^u\) gives \(Ay+c+B/y=0\) and \(R=Py-P^*/y\) at \(x\).
The discriminant has pole coefficient \(-4ab\ne0\) at zero, excluding a square in \(\mathbb Q(X)\).
The two generic derivative values differ by \((Y_1-Y_2)(PB+P^*A)/B\), with nonzero \(X\)-coefficient \((u+v)ab\) in the numerator factor \(PB+P^*A\).
Their sum times \(AB\) is \(-c(PB-P^*A)=-cwab(X-X^{-1})\).
Their product times \(AB\) is \(P^2B^2+(P^*)^2A^2-PP^*(c^2-2AB)=Q\).
The coefficients of \(X^{\pm2}\) in \(Q\) are both \((u+v)^2a^2b^2\), since \(PP^*\) has exponents only from \(-1\) to \(1\).
Thus the generic derivative values are nonzero and the scaled reciprocals remain distinct conjugates.
At the given point the growing degree excludes zeros of \(AB\) eventually, and \(R\ne0\) permits the reciprocal substitution with the displayed positive middle sign.

The \(Z^2\) coefficient of \(G_0\) has nonzero constant and fourth degree terms in \(X\), so the bidegree is exactly \((4,2)\).
Any common factor in \(X\) would have a nonzero root \(\epsilon=\pm1\) by the middle coefficient.
Then \(AB=0\) implies \(a\epsilon=-b\), giving \(P=P^*=-wb\) and \(Q=-c^2w^2b^2\ne0\).
This verifies primitivity over \(\mathbb Q[X]\) and hence polynomial irreducibility.

The coefficients of \(X^2AB\) have gcd \(\gcd(ab,a^2+b^2)=1\).
The three powers of \(Z\) separate the integer coefficients, giving
\[
  \operatorname{cont}(G_0)=\gcd(q^2 C_Q,J_0q\,cwab,J_0^2).
\]
Primes dividing \(q\) have valuation zero in this gcd by coprimality, and every other valuation is bounded by that of \(C_Q\).
The primitive coefficient maximum therefore gives \(h_{\rm pr}(G_0)\ge 2\log q+\log\|X^2Q\|_\infty-\log C_Q\).
Each of the four summands of \(R\) has height at most \(\log v+L+v h(\beta)\), including the inverse powers by the product formula.
The sum costs at most an additional \(\log 4\), so \(h(J_0/(qR))\le\log\max(J_0,q)+h(R)=O(L)\).
The base has height \(wh(\beta)=o(L)\) and growing degree over \(\mathbb Q\).
Consequently (2) applies with \(n=2\), and dividing the height comparison by two yields (3) for all the stated coprime scales.

### Boundary examples

For fixed \(n\), the coefficient of \(X\) in \(Z^n-AX\) is a unit over \(\mathbb Q[Z]\), proving irreducibility.
Roots of unity of growing degree satisfy the base condition and have height zero.
They preserve the local moduli of \(A\), so \(n h(\zeta)=h(Ax)=\log A=h_{\rm pr}(G)\).
For \(Z-1+A(X-1)\) the primitive coefficient maximum is \(A+1\) for positive \(A\).
Both heights at \((1,1)\) vanish and \(X-1\) is a relation in the box that cannot be divisible by the defining equation of positive \(Z\)-degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v8 context](../../claims/Yin_C_G0944_v8.md#origin) | I checked the use of earlier methods and the comparison with the independent monomial hypothesis. |
| [Finding](#finding) | [C944 v8 statement](../../claims/Yin_C_G0944_v8.md#statement) | I checked the quantifiers, field and height conventions, and all three bounds. |
| [Finding](#finding) | [C944 v8 evaluation](../../claims/Yin_C_G0944_v8.md#evaluation) | I checked the kernel after scalar extension, complementary minors and row costs at every place. |
| [Finding](#finding) | [C944 v8 local bounds](../../claims/Yin_C_G0944_v8.md#volume) | I checked reduction, residual norms, logarithmic integrals and coefficient extraction. |
| [Finding](#finding) | [C944 v8 specialization](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the resultant, the fixed box quantifier and the successive limits for varying fields. |
| [Finding](#finding) | [C944 v8 derivative equation](../../claims/Yin_C_G0944_v8.md#quadratic) | I checked the trace and product, specialization, reciprocal substitution and polynomial irreducibility. |
| [Finding](#finding) | [C944 v8 integer scales](../../claims/Yin_C_G0944_v8.md#scales) | I checked the bidegree, integer content, height budget and factor of two. |
| [Finding](#finding) | [C944 v8 examples](../../claims/Yin_C_G0944_v8.md#limits) | I checked equality, the extra base relation and the limits of the application. |
| [Finding](#finding) | [C345 v997 shift volumes](../../claims/Yin_C_G0345_v997.md#volume) | I checked the lexicographic residual argument for the lower bound in (9) at each infinite place. |
| [Finding](#finding) | [C345 v997 complementary minors](../../claims/Yin_C_G0345_v997.md#minors) | I checked the complementary bases and the weighted scalar cancellation for the unscaled rows. |
| [Finding](#finding) | [C345 v929 determinant](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the complementary minor identity for a full row rank matrix and a kernel basis. |
| [Finding](#finding) | [C345 v929 kernel](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the Sylvester column count and adjugate argument as used with several base variables. |
| [Finding](#finding) | [C904 v279 conventions](../../claims/Yin_C_G0904_v279.md#statement) | I checked the local conventions in (1) and confirmed that the list estimate requiring (2) is used only for comparison. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding multiplicities and norm equality in (16) underlying the product formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height and primitive polynomial normalization in arXiv math/0701397v2, equations (1)–(5), as recorded in this unit. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with boundary zeros as recorded for the TIFR electronic edition, Part I, Section 1.2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I accepted the integrability of the log modulus for nonzero Laurent polynomials stated in arXiv 0905.0604v1, Section 1, at the unit’s recorded scope. |
