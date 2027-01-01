---
author: Yin
---

# Small divided derivatives on full power orbits in C933 v257

## Finding

At 2027-01-01T22:55 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v257.md#statement), its entire argument or the final comparison of units.
The count, common divisor and dyadic coefficient estimates hold under the stated sequence hypotheses.
This is an intermediate proof review.
It makes no Task decision and leaves the unrestricted Mahler measure problem open.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I checked the entire 17,415-byte working file Yin_C_G0933_v257.md at SHA-256 `B20642E6078279FFF007B378B8A64BE5B755D7BCB5A35B1A989F55DA446AF1E7`.
I received the fixed locator, digest, research scope and questions to test.
I first checked the candidate and the relevant mathematical passages before assessment histories, including the general determinant statement in C230 v1.
I formed my initial findings before consulting prior decisions, review findings or source inspections.
I then checked the input decisions and cited findings, the source evidence and the determinant proof that follows the older assessment block in C230.
I used no development dialogue or author defense.

### Records and parameters

For a fixed degree bound, the coefficient bounds at multiplicative measure at most two give a finite set of competitors containing the constant two, so the positive minima are attained and \(d\) tends to infinity along the assumed sequence.
Below \(\log 2\), a zero at the origin could be removed and a proper factorization would give a lower degree positive competitor by additivity.
The nonzero constant coefficient has absolute value at most \(e^\mu<2\), so the monic irreducible polynomial defines a unit.
Positive measure excludes torsion.
Eventually \(e^\mu\) is below the strict Smyth threshold in C933 v35, and inverse pairing without fixed points gives even degree.
For \(L=\mathbb Q(\alpha^q)\subseteq K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) give the same modulus on \(\alpha\).
Thus for \(\gamma=N_{K/L}\alpha\) we have \(\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)\), where \(P_\gamma\) is the minimal polynomial.
A proper subfield would give a smaller degree with positive measure at most \(\mu\), contradicting strict decrease even at equality.

Every powered list therefore consists of \(d\) distinct conjugates of a unit and has total measure \(q\mu\).
Different exponents have different positive measures and hence coprime minimal polynomials.
This gives a squarefree monic integral \(T\) of degree \(sd\), with unit constant term, no torsion roots and total measure \(\lambda\).
Equation (1) of C933 v245 applies as soon as \(\lambda\le1\), uniformly in the number of factors.
Its lower bound diverges and the integral discriminant gives \(E\le\log n\).
Thus \(\log n/\sqrt E\ge\sqrt{\log n}\) eventually, even rounding has negligible relative cost, \(k=o(\log n)\) and \(kE/\log n\sim\sqrt E\).
In particular \(t=kE/2-(\log n)/2-\log 2\sim kE/2\).

### The determinant and the count

For \(l=k-a\), division by the monic polynomial \(T^a\) identifies all integral multiples of degree below \(kn\) with the \(nl\) free integral coefficients of \(H\).
The divided derivative matrix is the transpose of the matrix in C230 v1 (2).
In its Taylor expansion the first surviving orders within each block are a permutation of \(0,\ldots,l-1\).
The within-block Vandermonde cancels, leaving one factor \((y-x)^{l^2}\) per unordered pair up to sign and absolute determinant \(\Delta(T)^{l^2/2}\).
No derivative factorial remains.
Multiplication by \(T^a\) shifts the orders by \(a\) and has triangular blocks with diagonal \(T'(x)^a\), contributing \(\Delta(T)^{al}\).
The \(n\) rows at each order \(j\) contribute \(n^{-nj}\), and each of the \(bl\) conjugate row pairs contributes \(1/2\) on taking real and imaginary parts.
With \(\sum_{j=a}^{k-1}j=l(k+a-1)/2\) this gives
\[
 V_a=2^{-bl}\exp\!\left(\frac{nl}{2}\bigl(\log n-(k+a)E\bigr)\right).
\]
In particular the real map at \(a=0\) is invertible, so bounded coordinates give finitely many lattice points.

There are \((n-2b)l\) intervals of length \(R\) and \(bl\) disks of area \(\pi R^2/4\).
Integration over a fundamental cell counts the product volume once, so the mean translate count is \((\pi/2)^{bl}(2e^{aE/2})^{nl}\).
Subtracting a single chosen point preserves distinctness and bounds every complex modulus by \(R\).
The lower orders vanish automatically.
At \(a=l=k/2\) the exponential contribution is \(nk^2E/8\) in the logarithm, proving (2) and ensuring a nonzero witness even though zero is counted.

### Separate minima and the signed quadratic form

Monic division gives integral quotients by the product of the common powers, and truncation at \(k\) gives precisely the gcd with \(T^k\).
For \(r_i<k\) only the witness for that index must attain the minimum.
The quotient \(D_i\) is nonzero modulo the irreducible \(F_i\), and its multiplication determinant is a nonzero integer.
The first surviving coefficient at a root is \(F_i'(x)^{r_i}D_i(x)\prod_{h\ne i}F_h(x)^{r_h}\), including for \(r_i=0\).
The product over the orbit costs at most \(R^dn^{dr_i}\).
Taking logarithms gives \((Mr)_i\ge dt\) with the stated signs.
Each cross resultant occurs twice in the ordered discriminant, giving \(\mathbf 1^\top M\mathbf 1=nE\).

The nonpositive off-diagonal entries give \(z^\top Mz\ge |z|^\top M|z|\).
For \(w(x)=|z_i|\) on the \(i\)-th orbit, both weighted radial sums with \(w\) and \(w^2\) vanish orbit by orbit.
In C933 v236 (10) the off-diagonal linear term is exactly \((\sum w)\sum ws_x-\sum w^2s_x\).
The positive kernel series there converges absolutely with damping \(b=e^{-2/n}\), and \(|1-b\xi|^2\ge b|1-\xi|^2\) costs at most \(1/n\) off the diagonal.
This calculation uses distinct points and nonnegative weights with the two cancellations, so no orbit size condition enters.
At \(v=1/n\) the diagonal cost after subtracting \(\log n\) is at most \(\log 2\) per squared weight.
The mass term is at most \(n\|z\|_\infty^2\), and the half sum of radial differences is bounded by \((\sum w)\sum w|s_x|\le2n\lambda\|z\|_\infty^2\).
This gives (7).

The multiplier \(k-r_i\) gives zero weight to every row with \(r_i=k\).
For \(z=r-k\mathbf 1/2\), symmetry cancels both mixed terms, giving
\[
 t(kn-\deg C)\le(k\mathbf 1-r)^\top Mr
 =k^2nE/4-z^\top Mz .
\]
Since \(\|z\|_\infty\le k/2\), (7) gives exactly the first line of (3).
Dividing by \(tkn\) bounds the missing fraction by \(1/2+o(1)\).
Multiplication by \(C\) injects the space of quotients of degree below \(kn-\deg C\), giving the stated dimension bound.

### The first window and the coefficient bound

The first \(s\) odd integers sum to \(s^2\), so the example satisfies \(\mu 2^J s^2\le\mu^{1/4}\).
The level \(J\) where the multiplicities are measured and the entry level \(j_*\) have different roles.
For \(\mu<1\), minimality gives \(j_*\ge1\) and \(2^{j_*-1}\mu<1\le2^{j_*}\mu\), hence \(1\le m(F_*)<2\).
All hypotheses on the starting unit in C147 v258 hold by the record argument.
Theorem 1 permits the prescribed exponent one in \(W_p=F_*G^p\), even with additional copies, and imposes no upper bound on \(D=(d+p\deg G)/d\).
Its \(h\) is the unscaled \(\log\ell(W_p)\) here.

Each distinct odd part contributes a separate maximum of at least \((J+1)p^2v_i^2\).
Coefficient convolution gives \(\log\ell(W_p)\le\log\ell(F_*)+p\log\ell(G)\).
After division by \(p^2\), the right side of the theorem multiplied by \(d\log 2\) is bounded by
\[
 3(d/p+\deg G)\bigl(\log\ell(F_*)/p+\log\ell(G)\bigr).
\]
Taking \(p\) to infinity for each fixed record, list and \(G\) proves (8), also for constant \(G\) where every \(v_i\) vanishes.
The resulting inequality has no residual dependence on the rate of that limit.

For \(C\mid G\) we have \(v_i\ge r_i\).
For \(C'\mid C\) dividing \(G\) with \(\deg(C/C')\le\eta kn\), the retained exponents sum to at least \(\deg C/d-\eta sk\), uniformly over these choices.
In either case Cauchy's inequality gives \(\sum_i v_i^2\ge(1/4-o(1))sk^2\).
The retained degree is eventually positive, so dividing (8) using \(\deg G<ksd\) yields the coefficient \(1/12\).
A nonzero combination keeps the strict degree bound and divisibility over \(\mathbb Q\) through content removal, and monic division restores an integral quotient.

### Remainders and scope

Exact order \(r\) at \(F\) gives \(H(x)=A^{[r]}(x)/F'(x)^r\ne0\) by the same first coefficient calculation.
Equality of the two nonzero principal ideals gives a unit \(\beta\).
Its embedding logarithms sum to zero, so half their absolute sum equals their positive sum.
Each conjugate occurs \([K:\mathbb Q(\beta)]\) times because \(x\) generates \(K\).
This gives the displayed measure identity including the possibility of zero.
A positive value below \(\mu\) would violate the degree minimum.
No such pair is produced, and (4) leaves extraction after substantial division open.

### Sources and prior coverage

I found the source evidence sufficient for each use.
I used the cited local inspections for Den09 v1 §1, Hay59 Part I §1.2 (1.2), Smy08 v2 §9, Mat96 in Russian on pp. 416–417, JT26 v1 §2 and the Smy71 threshold on p. 169 used through C933 v35.
With Haar probability, removing the power at zero leaves the boundary mean unchanged.
Jensen's interior corrections cancel the negative root logarithms, boundary zeros are integrable and the leading coefficient remains.
The monic discriminant, resultant, coefficient length and divided derivative conventions agree throughout.
I checked Fuk19, Spring 2019, §1.3, printed pp. 10–11 directly.
Theorem 1.3.1 gives the lattice difference argument for the unit lattice.
The candidate supplies the general translate count by integration.
I relied on the recorded source inspections for the other passages without a fresh audit of the original proofs.

The pre-assessment bodies of C933 v35, v245, v236 and C147 v258 with a single terminal line feed match the respective digests in R1890, R2921, R2908 and R2082.
I verified that their selected decisions adopt the independently reviewed arguments at the scopes used below.
I used the established discriminant and dyadic theorems at those scopes without repeating their full upstream audits.
C230 v1 selects R515's self-review.
I checked its general determinant formula directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v257 motivation](../../claims/Yin_C_G0933_v257.md#origin) | I checked the mathematical question and the separation between supply and coefficient cost. |
| [Finding](#finding) | [C933 v257 statement](../../claims/Yin_C_G0933_v257.md#statement) | I checked all sequence assumptions, definitions, conclusions (1)–(4) and the uniform loss allowance. |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G0933_v257.md#powers) | I checked coprimality, total measure, deficit growth and even rounding. |
| [Finding](#finding) | [Supply](../../claims/Yin_C_G0933_v257.md#supply) | I checked the real covolume (5), lattice count, finiteness and nonzero witnesses. |
| [Finding](#finding) | [Minimum orders](../../claims/Yin_C_G0933_v257.md#orders) | I checked the gcd, individual witnesses, resultant integrality and every available row in (6). |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0933_v257.md#degree) | I checked the signed form (7), the saturated rows, completion of the square and dimension. |
| [Finding](#finding) | [Dyadic powers](../../claims/Yin_C_G0933_v257.md#dyadic) | I checked the growing example, first entry, limit (8), both constants, primitive parts and uniformity. |
| [Finding](#finding) | [Remainders](../../claims/Yin_C_G0933_v257.md#limits) | I checked the exact order identity, principal ideals, embedding multiplicities and the remaining obstruction. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility, reciprocity, the norm descent and the degree bound for unit ratios. |
| [Finding](#finding) | [C933 v245 deficit](../../claims/Yin_C_G0933_v245.md#statement) | I applied (1) to the entire squarefree product with its total measure. |
| [Finding](#finding) | [C230 v1 statement](../../claims/Yin_C_G0230_v1.md#statement) | I checked the general identity for distinct nodes with arbitrary positive multiplicities. |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the divided Taylor columns in (2) and their transposition with equal multiplicities. |
| [Finding](#finding) | [C933 v236 weights](../../claims/Yin_C_G0933_v236.md#split) | I checked the ordered distance sum and squared weight normalization. |
| [Finding](#finding) | [C933 v236 kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked (10) at depth one over the full degree with constant weights on each unit orbit. |
| [Finding](#finding) | [C147 v258 Theorem 1](../../claims/Yin_C_G0147_v258.md#statement) | I checked the window, prescribed exponent, unrestricted degree ratio and the maximum for each odd part in (1). |
| [Finding](#finding) | [C147 v258 odd parts](../../claims/Yin_C_G0147_v258.md#proof) | I checked how the common cancellation, summation over distinct odd parts and degree cost give the normalization used here. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm convention. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable sum including the leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center after monomial removal and the treatment of boundary zeros. |
| [Finding](#finding) | [Smy71 via C933 v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on the multiplicative measure of the irreducible unit. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the conversion from squared unordered differences to absolute ordered differences. |
| [Finding](#finding) | [Mat96 Lemma 4](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the attribution and the factorial normalization of the rows. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | I checked the cited edition and the role of the fundamental cell in the proof of Theorem 1.3.1. |
| [Finding](#finding) | [JT26 conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root product for monic first argument and the coefficient sum. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked independent coverage of strict records and preservation of degree at every positive power. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked independent coverage of the uniform discriminant bound without a factor count restriction. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | I checked the self-review scope for the normalized determinant. |
| [Finding](#finding) | [R2908](Yin_R_G2908_v1.md#finding) | I checked independent coverage of the separate radial inequality and its diagonal correction. |
| [Finding](#finding) | [R2082](Yin_R_G2082_v1.md#finding) | I checked independent coverage of Theorem 1 with all odd parts and unrestricted degree. |
