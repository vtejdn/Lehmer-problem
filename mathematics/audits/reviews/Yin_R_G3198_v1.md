---
author: Yin
---

# Bounded representatives at dyadic levels

## Finding

I found no mathematical gap in (1) through (4) or in the limiting assertion of [the fixed claim](../../claims/Yin_C_G0931_v13.md#statement).
I conducted this initial independent review for Sheng Yin at 2027-01-01T06:26 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0931_v13.md` with SHA-256 `3AB27CE83E005F90E7AB72BA846B832C1E89815366C2694C228FB6CF5628BC45`.
I formed my initial findings from the proof and the cited mathematical statements with assessment histories withheld.
I then checked the retained norm argument following its assessment history and the precise source evidence for the formula.
I used no prior project proof verdict, development discussion or author defense.

### Choice of levels

For a fixed conjugate the normalized base has modulus at most one, and a vanishing denominator would force a conjugate and hence \(\alpha\) to be a root of unity.
If the next positive term is \(r\) steps later, the later power lies at distance less than one from \(-1\), hence at distance greater than one from \(1\).
In the factorization of \(1-z^{2^r}\), removing \(1+z\) leaves \(1-z\) and \(r-1\) successive plus factors, each bounded by two in modulus.
Thus the earlier loss is strictly less than \(r\log 2\), including for \(r=1\).
Deleting the union of the last positive positions removes at most \(d\) indices.
For each conjugate the remaining losses are bounded by the sum over all consecutive gaps in its original list, at most \((L-1)\log 2\), also for an empty list or a singleton.
The total is at most \(d(L-1)\log 2\), so the cutoff \(4d\log 2\) leaves at least \(L-d-(L-1)/4\ge (L+1)/4\) indices.
This selection is independent of \(U,n,E\).

The integral basis of the order \(A\) consists of the first \(d\) powers starting at exponent zero.
Evaluation at the distinct conjugates diagonalizes the multiplication map even when some \(x_i^N\) coincide.
Its nonzero absolute determinant gives the index of the principal ideal, including index one.
Factoring out \(\max(1,|x_i|)^N\) leaves a modulus between \(e^{-\lambda_i(s)}\) and two, proving (1).

### Division and counting

For two representatives in one fiber the coefficient differences have modulus at most \(U\).
Division in the order is exact by the definition of the kernel, and distinct values give distinct quotients for fixed \(v_0\).
At embedding \(i\) the upper bound after division is \(UN e^{\lambda_i(s)}/\max(1,|x_i|)\le R_i\).
Each \(R_i\ge1\), so \(\lceil4R_i\rceil\le5R_i\) even at \(U=N=1\).
Assigning interval endpoints consistently gives within-cell distances at most \(1/2\) at real places and \(\sqrt{2}/2\) at complex places.
Both members of a conjugate pair have the same radius and account for two real coordinates.
A nonzero difference would have absolute integral norm strictly between zero and one.
Consequently the fiber size is at most \((5UN)^d e^{\Lambda(s)}\le(5\cdot16UN)^d\).
Summing over the occupied fibers bounds \(|E|\) between \(|\pi_N(E)|\) and \((80UN)^d|\pi_N(E)|\), giving (4) for every nonempty \(E\).

For a collision of distinct length-\(n\) values, multiplicativity of the absolute norm and integrality of the nonzero quotient give
\[
  16^{-d}e^{N\mu}\le |Q_N|\le
  |\operatorname{Norm}_{\mathbb Q(\alpha)/\mathbb Q}(v-v_0)|
  \le (Un)^d e^{(n-1)\mu}.
\]
Taking logarithms forces \((N-n+1)\mu\le d\log(16Un)\), exactly excluded by (3).
This covers both endpoints \(n=1,N\) and makes no assertion of injectivity at equality.

### Source use and scope

The cited local source evidence suffices for the normalization.
Den09, preprint v1, Section 1, supplies the Haar probability convention.
The root sum follows in the cited audit by applying Hay59, Part I, Section 1.2, formula (1.2), at radius one after removing any monomial at zero.
The remaining polynomial is analytic across the closed disk and nonzero at its center.
Interior corrections cancel the negative logarithms of root moduli, and boundary zeros have integrable logarithms and zero correction.
The leading coefficient contributes zero for this monic polynomial, giving the total natural logarithmic measure with no division by \(d\).
I used the two local source inspections at these passages and did not re-audit the original proofs.

The earlier grid argument supplies the norm separation principle, which the candidate proves again with smaller cells.
The joint image calculation motivates the question about bounded coefficients.
The proof uses neither its unit and power-degree assumptions nor its surjectivity conclusion.
For fixed \(U\), the ratio \(\log(80UN)/\log(2N)\) stays bounded for \(N\ge1\).
Thus the loss tends uniformly to zero under the stated growth condition, and for each fixed \(d\) the quantity \(N/(d\log(2N))\) exceeds any fixed threshold at every sufficiently late dyadic level.
The estimate counts distinct values and gives no lower bound for their initial growth.
The two Task references serve only as context.
This finding covers the intermediate claim alone and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v13.md#statement) | I checked the domain, simultaneous quantifiers, normalization and all four displays. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0931_v13.md#levels) | I checked the gap sum, strict count, determinant and two quotient bounds. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0931_v13.md#division) | I checked division in the order, norm separation, constants, injectivity and subset loss. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0931_v13.md#scope) | I checked the fixed alphabet limit, choice of starting level and limitation on growth. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0931_v13.md#origin) | I checked the roles of the cited arguments and the contextual links. |
| [Finding](#finding) | [Grid argument](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the use of integer norms to separate points in real and complex coordinates. |
| [Finding](#finding) | [Earlier setup](../../claims/Yin_C_G0931_v12.md#statement) | I compared the quotient for a single index equal to one and the earlier hypotheses. |
| [Finding](#finding) | [Joint image](../../claims/Yin_C_G0931_v12.md#image) | I checked the role of the unrestricted additive image calculation as motivation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum and the monic specialization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula, correction signs and treatment of boundary zeros. |
