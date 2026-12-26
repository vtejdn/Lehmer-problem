---
author: Yin
---

# Independent review of the signed cyclic word construction in C937 v1

## Finding

At 2026-12-26T08:21 UTC I found the full proposition, bound (2) and growing-length exclusion correct for the working copy of C937 v1, SHA-256 `AF7B33A5C5ED87ADF6A3C7472D92F7889CF6A2BDFDD53E439175C44E49FC9FF6`.
I reviewed for Sheng Yin as a separate Codex agent with no role in proof development.
I formed my findings from the candidate and the mathematical passages of its inputs before consulting the selected decisions, source inspection evidence and R2047.
I received no proposer discussion or defense.

The \(N\) distinct roots of \(z^N-1\) form an abelian group whose exponent is attained by combining coprime prime-power orders.
Root counting forces that exponent to be \(N\).
Since \(2^n\equiv-1\bmod N\) and \(2n\) is a power of two, the Frobenius orbit has length \(2n\) and is closed under inversion.
If the binary linear coefficient vanishes, setting both symmetric coefficients to two preserves the reduction and the bounds.
For \(0\le j<n\) we have \(2^j\ne3\) and \(N-2^j\ge2^{n-1}+1\ge9\).
Thus \(Q(\xi^3)\ne0\), including at \(n=4\) where C147 v230's size condition fails.

An orbit of size \(h\) contributes \(h(b/h)=b\) copies of its signed weight.
Every cycle length \(d\) is odd, so summing the letters on a cycle gives \(A(z^d)\), even with negative coefficients and a constant letter.
The rotation counts sum to \(b\), preserving both unit endpoints and reciprocity at degree \(2nb\).

Modulo two the output is \(Q^b\).
In \(bF_b\bmod(4,A)\) the identity term vanishes and only \(d=3\) survives, since every other nonidentity order has totient divisible by four.
In the free module \(\mathbb Z[z]/(A)\), the class of \(A(z^3)^{5^k}\) is nonzero modulo two by the field calculation above, so its double is nonzero modulo four.
A nontrivial rational factorization can be made monic and integral since products of primitive polynomials stay primitive by reduction at every prime.
Both degrees survive modulo two, forcing both factors into \((2,A)\) and their product into \((4,A)\), contradicting (4).
The same obstruction excludes \(A^b+2^{b-2}C\) for integral \(C\).

On \([-r,r]\) we have \(A\ge61/63\), and the tail after the linear term at \(s\) has modulus at most \(1/2016<r/2\).
Thus \(A(s)>1+r/2\) gives the first bound in (5) from the identity rotation, while the order-\(b\) rotations give \(F_b(-s)>(8/15)(1/2)=4/15\).
At radius \(R=1/2\), all alphabet values have modulus at most three, hence \(g\le b\log3\).
Jensen at \(R\) and one gives \(0\le\int g\,d\omega\le m(F_b)\) by monotonicity of each zero contribution.
The disk substitution has no pole on the closed disk, and the inverse boundary map has angular derivative \((1-u^2)/|1-ue^{i\theta}|^2\).
Jensen therefore gives the stated majorant when \(F_b(Ru)\ne0\), and the inequality holds trivially at a zero.
For \(t=1/32\) the averaged kernel has minimum \(1023/1025\) at \(\cos(2\theta)=-1\).
Subtracting this constant leaves a nonnegative kernel of mass \(2/1025<8r^2\), so the upper bound on \(g\) suffices even where it changes sign.
Taking half the logarithm of the product in (5) gives exactly the loss \(\frac12\log(4b)\) in (2), with linear coefficient greater than \(1/258-3/1024>0\).

Thus the total measure diverges uniformly as \(k\to\infty\), and irreducibility prevents extracting a proper factor of smaller positive measure.
For \(b=15\) the right side of (2) is negative, so this estimate gives no general exclusion for bounded lengths with varying \(n\).
This review gives no Task verdict.

**Source scope.**
I accept the cited U evidence for the total measure and centered Jensen formula with integrable boundary zeros, excluding Den09's questioned height sentence and Hay59's malformed general display.
I did not recheck the original source proofs.
C248 supplies only a comparison with primitive words.
C937 proves the weighted orbit count, primitivity of products and the irreducibility test directly.
Precise attribution for these steps remains to be verified beyond the supplied references, with Burnside's lemma, Gauss's lemma and Schönemann's criterion as respective leads.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0937_v1.md#origin) | Construction objective only. Historical route notes supply no premise. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0937_v1.md#statement) | All choices varying with \(k\), total measure, algebraic conclusions and (1)–(2). |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_G0937_v1.md#orbit) | Existence, inversion, lift and cube exclusion (3). |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0937_v1.md#averaging) | Stabilizers, odd cycles, integrality, endpoints and symmetry. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0937_v1.md#irreducibility) | Nonvanishing in (4) and descent of rational factors. |
| [Finding](#finding) | [Values](../../claims/Yin_C_G0937_v1.md#values) | Both signs, geometric tails and totient fraction in (5). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0937_v1.md#measure) | Jensen (6), Poisson substitution, kernel mass, loss and positivity. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0937_v1.md#scope) | Perturbation obstruction, \(2(k+1)\) divisors, uniform divergence and limits. |
| [Finding](#finding) | [C857 v1](../../claims/Yin_C_G0857_v1.md#large-period-full-mask) | Initial finite-field orbit only. |
| [Finding](#finding) | [C147 v230 family](../../claims/Yin_C_G0147_v230.md#statement) | The extra \(\varphi(N)>(2nb)^2\) hypothesis and perturbation form. |
| [Finding](#finding) | [C147 v230 orbit](../../claims/Yin_C_G0147_v230.md#orbit) | Exponent and inverse-closed orbit independent of that hypothesis. |
| [Finding](#finding) | [C147 v230 powers](../../claims/Yin_C_G0147_v230.md#pure-powers) | \(C=B^b\) comparison only. |
| [Finding](#finding) | [C248 v1](../../claims/Yin_C_G0248_v1.md#family-repair) | Nonnegative graded alphabet with zero constant term and primitive periods. |
| [Finding](#finding) | [C147 v199 setting](../../claims/Yin_C_G0147_v199.md#height) | Integer pair and circle probability convention. |
| [Finding](#finding) | [C147 v199 majorization](../../claims/Yin_C_G0147_v199.md#separation) | Polynomial Poisson inequality only, derived here for \(F_b(Rz)\). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, pp. 1–2, natural logarithm, Haar probability and root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2), multiplicities and circle zeros. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | Monic trace composition comparison only. |
| [Finding](#finding) | [C345 v953 trace](../../claims/Yin_C_G0345_v953.md#trace) | Rational trace setting only. |
| [Finding](#finding) | [C345 v953 rotations](../../claims/Yin_C_G0345_v953.md#rotations) | \(m(XY)=4m(P)\) by rotation invariance, for comparison. |
| [Finding](#finding) | [R2047](Yin_R_G2047_v1.md#finding) | Prior coverage of the C147 v230 orbit and power comparison only. |
