---
author: Yin
---

# Independent review of term bounds for equations on a rational graph

<a id="finding"></a>
## Compression, orders of the Wronskians and a pole of high multiplicity

At 2026-12-11 08:52 UTC an agent for Yin completed an independent review of the complete proposed G0147 v158, including the attribution of the projective height bound.
The reviewer received the frozen candidate and the review scope without development dialogue, an author explanation or an earlier finding on this proof, and took no part in its development.
The two term estimates and their applications to powers, derivatives and the polynomial Fermat quotient follow with the stated uniformity.

For a rational presentation, each term of \(HA-QB\) arising from a left exponent \(a\) is supported in \([a,a+D]\), even if the corresponding polynomial has vanishing constant coefficient.
The sum over a connected component therefore vanishes separately.
One side cannot be empty in that component since multiplication by \(H\) or \(Q\) is injective and terms on each individual side have distinct exponents.
Each gap between adjacent left endpoints is at most \(D\), so the original terms in the component have span at most \((k-1)D\).
The identity \(HA_0=QB_0\) and coprimality force \(B_0\) to vanish at each nonzero pole with at least the pole multiplicity.
Translating all terms until their least exponent is zero preserves those orders.
For the resulting annihilator \(U\) with \(s\) terms, the mean of \(|U|^2\) is \(\sum|u_i|^2>0\), while the sum of its absolute Fourier coefficients is at most \((\sum|u_i|)^2\le s\sum|u_i|^2\).
Equation (2) of G0345 v186 applies with a single complex polynomial because every conjugate is a zero of \(U\).
This gives \(m\ge cd/(Ts^2)\) and yields the claimed linear presentation bound after inserting its span \(T\).

In the implicit equation, taking a smallest dependent subset of the evaluated monomials gives a relation unique up to scalar, with every coefficient nonzero.
Proportionality of two monomials would give \(R^{b_i-b_j}=c z^{a_j-a_i}\).
Taking the order at one nonzero finite pole forces \(b_i=b_j\), following which the powers of \(z\) force \(a_i=a_j\).
Consequently \(t\ge3\) and every omission leaves a basis of the same \((t-1)\)-dimensional space.
For any such basis, the filtration by Laurent order at zero has one-dimensional or zero successive quotients and zero intersection, so a constant change of basis produces distinct leading exponents.
The determinant of their Euler derivatives has leading coefficient equal to the product of their leading coefficients times the Vandermonde determinant.
This includes exponent zero, whose zeroth derivative supplies the constant term.
Each omitted-column Wronskian is thus nonzero, and the basis changes multiply it by a nonzero constant.

At zero the Euler derivative is \(z\,d/dz\), and at infinity it is \(-w\,d/dw\) for \(w=1/z\).
Neither decreases the Laurent order there.
At an ordinary nonzero finite point derivation preserves regularity, and at any of the \(N\) exceptional points its \(j\)-fold application lowers order by at most \(j\).
Omitting a column of minimum order at each place gives a total loss at most \(N\binom{t-1}{2}\) after summing the determinant estimates.
The product formula for the common Wronskian and for each individual monomial gives \(H_f=-\sum_v\min_i v(f_i)\le N\binom{t-1}{2}\).
Indeed the pole degree of \(f_i/f_j\) is bounded by \(\sum_v(v(f_j)-\min_l v(f_l))=H_f\).
For equal \(b\)'s that degree is exactly \(|a_i-a_j|\), independently of the signs and sizes of all the original exponents.

The nonempty group of terms at the highest \(R\)-exponent has distinct powers of \(z\), so its coefficient \(L\) is nonzero.
Some lower group must occur since a nonzero Laurent polynomial in \(z\) alone cannot vanish identically.
After division by the highest power, each lower term has order at least the multiplicity of a given nonzero pole, because its remaining factor is \(z^{a_i}\) times a positive power of \(R^{-1}\).
Hence the same \(L\) vanishes to at least this order at every such pole, and in particular on the complete prescribed orbit.
Its span is at most \(N\binom{t-1}{2}\) by the pair bound, and \(s\le t\le k\).
Applying the complex annihilator estimate again gives \(m\ge c'd/(Nk^4)\).

The projective height estimate is also the genus-zero case of Corollary I to Theorem A of Brownawell and Masser, with the \(N\) points enlarged by zero and infinity.
Minimal dependence over \(\mathbb C\) supplies their hypothesis on every proper subset.
The review compared the definition of height and the hypotheses on printed p. 427 and the Wronskian argument on pp. 428–429 with the published text as transcribed in the author's copy.
The displayed inequality of Corollary I is absent from that transcription, so the coefficient and the cardinality factor were checked separately in Brownawell's polynomial statement A on p. 5 of his Oberwolfach account.
Clearing denominators and removing the common polynomial factor leaves all finite zeros in a set of size at most \(N+1\), giving exactly the bound above.
The candidate gives its own verification for the graph functions. [Published article](https://doi.org/10.1017/S0305004100066184) · [Author's copy](https://www.academia.edu/100186029/Vanishing_sums_in_function_fields) · [Brownawell's polynomial statement](https://oda.mfo.de/bitstream/handle/mfo/883/full-text.pdf?isAllowed=y&sequence=1#page=5)

For every integer \(p\ge2\), the increase in absolute logarithmic height excludes overlap between the conjugates of \(\alpha\) and their \(p\)-th powers, even when some powered conjugates coincide.
Keeping the entire powered multiset gives degree \(d\).
Both \(P_{[p]}/P\) and \((P_{[p]}-P)/(pP)\) have \(D=d\), \(N\le2d\), and poles at the entire orbit.
The same estimates hold for \(z^jP^{(j)}/P\) because \(P^{(j)}\ne0\) has degree less than \(d\), \(1\le j\le d\), and each orbit point is nonzero.
For a prime \(p\), Frobenius gives integrality of \(\delta_pP\), and evaluating its numerator at \(\beta\) gives \(P(\beta^p)\ne0\).
The conjugates are simple roots of \(P\), so the normalized Fermat quotient has poles of order exactly \(p\), with \(D\le pd\) and \(N\le pd+d\).
A Laurent polynomial with \(s\) terms and a zero of order at least \(s\) at \(\beta\ne0\) would give \(s\) homogeneous equations from derivative orders \(0,\ldots,s-1\).
Their matrix is the Vandermonde on its exponents times an invertible diagonal matrix.
The denominator or highest coefficient thus has \(s\ge p+1\), giving \(p+1\le k\).
Inserting this inequality gives \(m\gg k^{-4}\) in the linear case and \(m\gg k^{-5}\) in the implicit case, uniformly over the prime.
The earlier coefficient-length criterion serves as a comparison only.
The review used the established width theorem at its complex full-orbit interface and did not undertake formal verification or a fresh audit of its underlying phase estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Term bounds](../../claims/Yin_C_G0147_v158.md#bounds) | Both absolute inequalities for complex presentations and Laurent equations, unrestricted exponents, full orbit, term counts and the exponent-independent application to powers. |
| [Finding](#finding) | [Linear compression](../../claims/Yin_C_G0147_v158.md#linear) | Disjoint cross-product supports, nonvanishing of both component polynomials, length of their exponent interval and all required poles. |
| [Finding](#finding) | [Wronskian and polar coefficient](../../claims/Yin_C_G0147_v158.md#implicit) | Minimal constant dependence, nonzero proportional minors, local valuations at all places, projective height, exponent differences and pole multiplicities. |
| [Finding](#finding) | [Arithmetic differences](../../claims/Yin_C_G0147_v158.md#differences) | Powered multiset difference for every integer \(p\ge2\), ordinary derivatives through order \(d\), Frobenius for prime \(p\), distinct zero and pole bounds, and the Vandermonde lower bound at a pole of order \(p\). |
| [Finding](#finding) | [Quadratic width estimate](../../claims/Yin_C_G0345_v186.md#statement) | Equation (2) with one complex polynomial of degree its shifted span vanishing on the complete orbit, together with the autocorrelation bound by its number of terms. |
| [Finding](#finding) | [Autocorrelation estimate](../../claims/Yin_C_G0345_v186.md#comparison) | Constant Fourier coefficient and coefficient sum for a squared complex circle modulus. |
| [Finding](#finding) | [Brownawell–Masser height bound](../literature/BM86/Yin_U001.md#minimal-relation) | Source comparison for the genus-zero projective height bound under minimal constant dependence, with zero and infinity among the allowed places. |
| [Finding](#finding) | [Coefficient-length criterion](../../claims/Yin_C_G0147_v154.md#ratios) | Scope of the comparison concerning integer inputs and common cyclotomic multiples. |
