---
author: Yin
---

# Coefficient images at multiples of a prime period in C933 v155

## Finding

At 2026-12-27T04:50 UTC I found no mathematical gap in the [statement and complete argument of C933 v155](../../claims/Yin_C_G0933_v155.md#statement), including (1)–(13), the quadratic example and the scope of the descent.
I reviewed all 354 lines of the working file `mathematics/claims/Yin_C_G0933_v155.md`, whose 19,190 bytes had SHA-256 `47B2C4D216E01F1976D86FD66B3653C506FCB630B0035B16EC8B9BBB43851136`.
The result determines the attainable classes and gives upper bounds on their orders under the additional degree hypotheses.
The descent alone gives no construction of short representatives on shrinking records.

Sheng Yin is the human author of this record.
I was a separate agent in a fresh context and had no role in developing the proof.
I formed my initial findings from the fixed candidate and the relevant mathematical sections of its cited inputs with assessment histories withheld.
I then checked the selected input decisions, the corresponding findings at the interfaces used below and the two cited source units.
I received no development dialogue or separate defense.
This review concerns the intermediate claim alone and gives no Task verdict.

### One coefficient and its annihilator

For every \(q\)-th root \(\omega\), the order of \(z\omega\) equals \(n\operatorname{ord}(\omega)\) by coprimality.
Thus \(P(z\omega)\ne0\), and summing \(\omega^{j-k}\) over all \(q\) roots recovers the coefficient for \(0\le j,k<q\) with the factor \(1/q\).
Evaluation at one has kernel \(J\), so the term of order \(n\) vanishes in (1).

The kernel of \(V\mapsto (T-1)V\bmod(T^q-1)\) on \(O[T]\) is \((S)\) by cancellation before passing to the quotient.
Since \(S\) is monic, this identifies \(J\) with a free \(O\)-module of rank \(q-1\).
Over \(\mathbb C\) each root of \(S\) contributes one eigenvalue \(P(z\omega)\), including roots of every nontrivial order dividing \(q\).
The adjugate on this module clears \(f^{-1}J\) into \(J\) by the nonzero determinant (3).

The inclusion \(fJ\subseteq J\) gives \(J\subseteq f^{-1}J\).
Each coefficient modulo \(O\) is an \(O\)-linear map from \(f^{-1}J/J\) into the finite module \(\delta_{n,q}^{-1}O/O\).
Multiplication by \(T\) is an automorphism of both lattices cycling the coefficients, so all these images are the same \(O\)-submodule \(B_{n,q}\).
Consequently a scalar \(a\in O\) killing one image makes every coefficient of \(af^{-1}J\) integral.
Evaluation at one still vanishes because \(p\ne0\), giving \(af^{-1}J\subseteq J\).
The reverse implication follows by taking coefficients.
Equivalently \(aJ\subseteq fJ\), and testing the generator of \(O[T]/(S)\) gives \(a\in(f,S)\cap O\).
This also places the determinant in \(I\).

### Recovering all classes and representatives

The matrix of the top coefficient pairing has determinant \(\pm1\) by reversing its columns, including for \(n=2\).
This proves (5) over \(\mathbb Q\) and gives a perfect additive pairing modulo every \(m\ge1\) after writing the second variable as \(v/m\).
For a finite \(O\)-submodule \(B\) killed by \(m\), orthogonality of \(a\) to \(B\) gives \(\ell(uab)\in\mathbb Z\) for every \(b+O\in B\) and \(u\in O\) since \(ub+O\) still belongs to \(B\).
Thus its orthogonal complement equals \(\operatorname{Ann}_O(B)/mO\).
The same test on \(U/mO\) gives \(U^{-1}/O\), since \(m\in U\) already puts every such representative in \(m^{-1}O\).
The character sum gives \(|H^\perp|=m^{n-1}/|H|\) on either side, so double orthogonality recovers \(H\) by inclusion and equality of orders.
Every nonzero ideal contains a nonzero principal ideal of finite index and hence some \(mO\).
These facts give both assertions of (6) and rule out any loss in passing from the annihilator to the image.

Intersecting \(I^{-1}\) and \(p^{-1}O\) in \(F\) imposes \(b(I+pO)\subseteq O\), and both fractional ideals contain \(O\).
This proves (2), including the cardinality.
The class of \(1/p\) generates \(M\), so \(M\subseteq B_{n,q}\) exactly when \(I\subseteq pO\), also for a unit \(p\).
An integral correction \(v\) at position \(k\) is obtained from \(fv(T^k-T^j)\) with \(j\ne k\), possible even for \(q=2\).
Evaluation of \(fU+SV\) at one gives the sufficient condition \(q\in pO\).
For \(py,qy\in O\), the numerator in (7) is integral and has value zero at one.
The identity \(fS=pS\) gives \(y(S-q)\) after division, with \(q-1\) coefficients equal to \(y\) and constant coefficient \((1-q)y\).
A cyclic shift realizes any one requested position.

### Resultant and simultaneous sums

Degree preservation separates the \(d\) powered conjugates, and each supplies \(q\) simple lifts since the conjugates are nonzero.
Removing the original roots leaves \(d(q-1)\) roots of the monic integral \(D_q\).
The leading factors of the twists multiply to \((-1)^{d(q-1)}\), so \(D_q(z)\in I\).
The differentiation used in C933 v105 requires only this factorization and separability.
At \(\alpha\) it gives the nonzero product of \(q\alpha^{q-1}\) and the derivative quotient.
The absolute norm of that quotient is the ratio of the two absolute polynomial discriminants, hence \(b_q^2\) by the determinant of the change of power basis.
The unit contributes absolute norm one and \(q\) contributes \(q^d\), giving (8).
Squaring the product of the \(d\) Vandermonde row bounds gives \(d^d\exp(2q(d-1)\mu)\) with the total natural logarithmic measure.
The original absolute discriminant is at least one.
Multiplication by \(D_q\) modulo the monic \(P\) has cokernel of order (8), and evaluation at \(z\) maps it onto \(O/(p,D_q(z))\).
Since \(D_q(z)\in I\) and the admissible image contains \(OY\), these comparisons give (9).

For a class in \(C_n\), choose a decomposition in the sum of the \(B_{n,q}\).
For each summand the common coefficient image supplies a numerator in its own \(J\) at the prescribed position.
These choices can be made simultaneously because the summands have separate numerators.
For a nonempty sum one integral correction in a single summand realizes any prescribed representative of the total class.
Repeated uses of a fixed \(q\) combine by shifting to one position and adding the numerators.
This assertion requires no common numerator across distinct auxiliary integers and prescribes only one coefficient per summand.

The product of the \(D_q(z_n)\) kills each summand, so it kills the total even when the individual terms lie outside \(M_n\).
On \(M_n\), the map \(b\) from \(\ker(ab)\) into \(\ker a\) has kernel \(\ker b\), giving the product bound on kernel orders without a coprimality requirement on these endomorphisms.
Multiplication by \(p_n\) identifies \(M_n\) with \(O_n/p_nO_n\), where equality of kernel and cokernel orders gives exactly the factors in (11).
The empty product acts as the identity and the empty sum has order one.

For fixed \(q\) the quotient at \(n\) imposes \(\Phi_n=0\) on the same ring \(\mathbb Z[X]/(P,D_q)\).
For distinct primes \(n,n'\), the element \(\Phi_{n'}(z_n)=(1-z_n^{n'})/(1-z_n)\) is integral with absolute norm one because the numerator and denominator are conjugate.
This verifies integral comaximality in the precise case of C919 v1 (3) used here.
The Chinese remainder map is onto the product for the primes using \(q\), so the product of their quotient orders divides \(q^d b_q^2\) with all prime multiplicities.
Thus (10) counts \(d\log q+2\log b_q\) once per distinct auxiliary integer, and the mean estimate follows for nonempty \(\mathcal N\).

### Length and the strict record range

In C933 v154 (3) one can choose an integer congruent to \(py\) modulo \((z-1)O\) since the residue ring is \(\mathbb Z/n\mathbb Z\).
Dividing it by \(P(1)\ne0\) gives the constant frequency for a lift with the specified \(y\).
The shift acts on \(y\) by \(z\), and the quotient by constant points sends \(H_x\) onto \(OY\).
Its kernel on \(H_x\) is also the kernel of \(\sigma-1\), proving \(|H_{(\sigma-1)x}|=|OY|\).
When \((z-1)y\in O\) and \(y\notin O\), the nonzero constant difference has order \(n\), and a translated full grid gives \(L(y)\ge(n^2-1)/(12n)\).
Multiplying by \(\mu\) excludes this case eventually if \(n\mu\to\infty\) and \(\mu L(y)\) stays bounded.

Otherwise the difference is nonconstant and the zero constant frequency gives the displayed rational lift by inversion.
Centering can only decrease its squared norm \(L((z-1)y)\le4L(y)\).
For the centered rational lift, nonconstancy forces a nonzero primitive Fourier coefficient at a prime period.
Irreducibility then gives rank at least \(n-1\).
I checked the estimate underlying C933 v152 (9), including the use of one finite image for both column bounds.
For columns with a large entry, the average decoding error is at most \(1/16\) for a suitable subset, so concavity of binary entropy gives (4) of C933 v152.
For the small independent columns, the rounding entropy per selected row is at most \(2^{-24}/B\) against bit entropy at least \(2^{-12}/B\).
Taking the maximum of the two lower bounds controls the full rank with the stated \(\log^2(2B)\) loss.
Here \(B=\max(1,4L(y))\) dominates the centered energy, so \(\log|OY|\gg(n-1)/(B\log^2(2B))\).
The bounds \(B=O(1/\mu)\) and \(\log(2B)=O(W)\) give (12).

On shrinking strict records, finiteness at each bounded degree forces \(d\to\infty\).
Strict decrease below \(\log 2\) forces irreducibility and makes every root an algebraic unit.
If the field of a positive power were proper, the relative norm would have smaller degree and positive measure at most \(\mu\), since all extensions of an embedding have equal root moduli.
This contradiction works for every power of the same record.
Voutier gives \(n\mu\to\infty\) and \(W=O(\log\log(3d))\) in the stated range.
Under (13), \(q\le n\) eventually, and the monotonicity of \(\log(td)/t\) bounds \(dW^2\log(qd)/(n\mu)\) by a constant depending on \(\epsilon\) times \((\log\log(3d))^2/\log^{18+\epsilon}(3d)\).
The remaining term of (9) divided by \(n\mu/W^2\) is \(2q(d-1)W^2/n=o(1)\).
This contradicts (12), as does the stated small total cost for sums because \(OY\subseteq C_n\).
The separate comparison with C933 v151 (1) follows from \(e_n(P)\le 2n\lambda_n(P)/(n-1)\) in C933 v154 (6), including empty minima.
The proof of (13) is independent of that comparison.

### The two periods in the example and the scope of the bound

The two positive reciprocal roots of \(X^2-3X+1\) remain distinct under every positive power.
At period five the relation \(t^2+t=1\) gives \((3-t)(4+t)=11\), so \(11/p=-z^{-1}(4+t)\).
Each real value occurs twice, giving \(|\operatorname{Nm}p|=121\) and \(1/p\notin O\).
The numerator in (7) yields \(1/p\) at all ten nonconstant positions, and every contributing root has order \(55\).
The sum and product of \(3-t,3-t'\) are \(7,11\), so the inverse squares sum to \(27/121\).
The two trace lengths are \((2/5)(27/121)=54/605\) and \((2/5)(7/11-27/121)=20/121\).
The absolute norm \(5/121\) of the difference proves nonintegrality.
In increasing powers of \(z\) the coefficients of \(11(z-1)y\) are \((-3,-1,0,1,3)\) with zero sum.
Since \(\operatorname{Tr}(z^i)=5\mathbf 1_{5\mid i}-1\), inversion reverses the indices modulo five and gives \(11u=(-3,3,1,0,-1)\).
Applying the forward shift polynomial gives \((-1,0,0,0,1)\), and \(3/11<1/2\) confirms the centered energy \(20/121\).

Finally \(Sg=g(1)S\) in \(R_F\) and \(S(1)=q\).
Thus the numerator \((q-S)A\) lies in \(J\) and its coefficient after division is \(qy_k(A)-A(1)/p\).
The order estimate requires admissibility of this difference and leaves the original-period term unrestricted.

### Input evidence and limits

The selected decisions for the cited claim versions cover the interfaces checked above.
For the comparison with C933 v151 I used its prime-period statement at the scope of [R2250](Yin_R_G2250_v1.md#finding) and [R2251](Yin_R_G2251_v1.md#finding).
I checked the quoted implication and its hypotheses, leaving the full proof of that comparison theorem to those reviews.
The earlier common-input relation supplies context only.

I found the source evidence sufficient for both direct external uses.
Milne's Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10 on pp. 83–84, gives irreducibility over \(\mathbb Q\) and degree \(n-1\) for prime \(n\).
The Mil22 unit records inspection of the first proof.
Voutier's author manuscript, Section 1, Corollary 2, gives \(d\,h(\alpha)>2/\log^3(3d)\) for a nonzero nontorsion number of degree \(d\ge2\).
Here \(d\,h(\alpha)=\mu\), and I used the Vou96 unit at its accepted statement scope.
I relied on the cited source inspections and did not re-audit the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v155 question](../../claims/Yin_C_G0933_v155.md#origin) | I checked the distinction between attainable classes and short representatives. |
| [Finding](#finding) | [C933 v155 statement](../../claims/Yin_C_G0933_v155.md#statement) | I checked the ring hypotheses, coefficient normalization in (1), exact image in (2) and full coverage criterion. |
| [Finding](#finding) | [C933 v155 annihilator](../../claims/Yin_C_G0933_v155.md#annihilator) | I checked the cyclic module, determinant with all multiplicities, integrality at one and both directions of (4). |
| [Finding](#finding) | [C933 v155 pairing](../../claims/Yin_C_G0933_v155.md#pairing) | I checked (5)–(6), double orthogonality for submodules, the intersection in (2) and arbitrary integral corrections. |
| [Finding](#finding) | [C933 v155 construction](../../claims/Yin_C_G0933_v155.md#construction) | I checked divisibility, the numerator in (7), its value at one and every shifted position. |
| [Finding](#finding) | [C933 v155 order](../../claims/Yin_C_G0933_v155.md#order) | I checked the twist sign, powered roots, norm and discriminant factors in (8) and every inequality in (9). |
| [Finding](#finding) | [C933 v155 sums](../../claims/Yin_C_G0933_v155.md#average) | I checked simultaneous choices, admissibility of the total, repeated and empty sums, product kernels and the cost per auxiliary integer in (10)–(11). |
| [Finding](#finding) | [C933 v155 length](../../claims/Yin_C_G0933_v155.md#length) | I checked the grid, difference, subgroup order, energy and all sequence estimates in (12)–(13), including the sum and theorem comparisons. |
| [Finding](#finding) | [C933 v155 example](../../claims/Yin_C_G0933_v155.md#example) | I checked the degree, divisibility, root orders, embedding multiplicities, two traces, lift, recurrence and centered energy. |
| [Finding](#finding) | [C933 v155 scope](../../claims/Yin_C_G0933_v155.md#limits) | I checked the subtraction of the original frequency and the precise admissibility requirement. |
| [Finding](#finding) | [C933 v154 common input](../../claims/Yin_C_G0933_v154.md#relations) | I checked the common numerator in (12) as context for the question. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational cyclotomic degree used in the power basis, embeddings and primitive rank. |
| [Finding](#finding) | [C933 v105 cofactor](../../claims/Yin_C_G0933_v105.md#adjugate) | I checked the derivative identity at the auxiliary exponent and the assumptions needed for that calculation. |
| [Finding](#finding) | [C147 v227 conductor](../../claims/Yin_C_G0147_v227.md#conductor) | I checked the common field and the squared index in the absolute norm in (17). |
| [Finding](#finding) | [C904 v57 discriminants](../../claims/Yin_C_G0904_v57.md#lattice) | I checked the power basis determinant and the squared Vandermonde row estimate at the auxiliary exponent. |
| [Finding](#finding) | [C919 v1 quotient](../../claims/Yin_C_G0919_v1.md#finite-quotient) | I checked the monic coprime pair, multiplication determinant and evaluation quotient in (1). |
| [Finding](#finding) | [C919 v1 product](../../claims/Yin_C_G0919_v1.md#interval) | I checked the distinct prime hypothesis, comaximality and divisibility in (3) for each fixed auxiliary integer. |
| [Finding](#finding) | [C933 v154 Fourier map](../../claims/Yin_C_G0933_v154.md#fourier) | I checked the lift convention, surjectivity and kernel counts in (1)–(4) for the prescribed representative. |
| [Finding](#finding) | [C933 v154 difference](../../claims/Yin_C_G0933_v154.md#difference) | I checked (6)–(7), the translated grid, nonconstant difference and trace normalization. |
| [Finding](#finding) | [C933 v152 cyclic span](../../claims/Yin_C_G0933_v152.md#statement) | I checked the centered lift, natural logarithms and energy parameter in (1). |
| [Finding](#finding) | [C933 v152 finite image](../../claims/Yin_C_G0933_v152.md#image) | I checked the finite group and row hypotheses of (2) and the entropy bound in (3). |
| [Finding](#finding) | [C933 v152 decoding](../../claims/Yin_C_G0933_v152.md#decoding) | I checked the sampled error bound and conditional entropy estimate in (4). |
| [Finding](#finding) | [C933 v152 rounding](../../claims/Yin_C_G0933_v152.md#rounding) | I checked entropy recovery and the exponential tail and rounding costs in (5)–(8). |
| [Finding](#finding) | [C933 v152 combination](../../claims/Yin_C_G0933_v152.md#combination) | I checked the basis split and the cyclic specialization giving (1). |
| [Finding](#finding) | [C933 v152 primitive rank](../../claims/Yin_C_G0933_v152.md#primitive) | I checked the nonconstant rational point hypothesis and the prime rank and order bound in (9). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), unbounded degree, unit condition and preservation of all power degrees by norm descent. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the total measure, its degree hypotheses and its use at the lower endpoint. |
| [Finding](#finding) | [C933 v151 comparison](../../claims/Yin_C_G0933_v151.md#statement) | I checked the range, quantifiers and nonconstant minimum in (1) for the separate comparison only. |
