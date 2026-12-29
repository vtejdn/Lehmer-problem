---
author: Yin
---

# Independent review of joint height with integral coefficients at both ends

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-29T07:13 UTC I found the full statement and argument of [C345 v1025](../../claims/Yin_C_G0345_v1025.md#statement) valid for every fixed prime \(p\) and every integer \(K\ge1\).
The construction allows an arbitrary lower bound on \(\log q\) together with \(q\le L^{1/K}\), a proportion at most \(1/K\) of exceptional indices and height greater than \(K\).
The conclusion concerns \(\mathbb Z[1/p]\) and leaves the integer question open.
This review makes no assessment or Task decision.

I worked for Yin as a separate Codex reviewer outside proof development.
I reviewed the candidate with SHA-256 `6FFE011D71E264769D97912B7CEAEDB45A0AB9B12B90529A9468A88AA89A0D6B`.
I formed and reported my initial findings from this text and the necessary mathematical passages before consulting prior assessments, reviews or source inspection conclusions.
I received no proposer discussion or defenses.

### The model and the lift

In v913 (3) the two rows after substitution have constant one and integral coefficients.
The product factors are nonzero with locally summable deviations from one.
Splitting (4) into indices \(2j,1-2j\) gives the two rows with multipliers \(1,-\zeta z\), and the product has no zero for \(0<|z|<1\).
Thus \(F=V/U\) omits all four fourth roots of unity and has a simple zero at zero.
With \(Q=12\) and \(s=-\log r\), the lower bound in v1024 (2) tends to infinity and \(m_s(U)=0\).
This gives precisely the mean of \(\log^+|F|\) in (2) of v1025.
At \(x=r^m\) the expansion of \(-\log(F(r)/r)\) has numerator \(x+x^{11}-x^5-x^7=x(1-x^4)(1-x^6)\).
Cancellation and comparison with \(\sum_{m\ge1}(r^m-r^{5m})/m=\log R_r\) give (3), whose endpoint bounds tend to \(1/5\) and \(1/\sqrt5\).

The vertices \(\infty,0,1\) have the required cyclic order.
The two vertical side reflections compose to translation by two and act twice by conjugation on the image.
Above height one, the two open strips in a period lie in adjacent triangles and have disjoint half-plane images.
The sides at real parts zero and one map injectively into \((0,1)\) and \((-\infty,0)\), respectively.
The common cusp limit therefore gives a removable and simple zero of \(J\), since a higher order would contradict injectivity on a punctured neighborhood.
As the point on the imaginary axis descends, its disk coordinate and image both increase from zero to one, so \(J'(0)>0\).

The inverse germ applied to \(F^4\) has leading term \(z^4/J'(0)\).
On the simply connected upper half-plane the composed map omits zero and one, so a lift exists through any prescribed preimage at one point.
Write \(E(w)=e^{\pi i w}\) and choose the lift \(\lambda\) so that \(E(\lambda(w))\) agrees with \(g(E(w))\) at one sufficiently high point.
Local inversion gives agreement nearby and the identity theorem gives agreement throughout the high half-plane.
Hence \(E\circ\lambda\) has period two there and by continuation on the whole half-plane.
This proves descent and extension at zero, with symmetry from the real germ and no other zero.
On the positive radius \(g(r)\) stays positive by continuity, and the interval inverse of \(J\) and (3) keep it away from both endpoints near one.
Repeated Schwarz division bounds \(g/z^4\) by one.
Equality anywhere would force a unimodular constant and violate the radial bound.
The real branch of \(T\) on this radius thus stays bounded above and away from zero near one, giving the required compact restriction of \(S\).

### Interpolation and arithmetic

The real Schur parameters remain interior because reversing from a first unimodular constant would give a function continuous through the circle with modulus one there, impossible at \(1\).
Each earlier inverse has nonvanishing denominator on the closed disk since \(|a_j|<1\).
Starting instead from zero gives a strict bound there at every inverse step.
The \(n+1\) factors of \(z\) in the successive differences give the stated order, and repeated application of Schwarz's lemma to \((S^{(n)}-S)/2\) gives local uniform convergence.
The branch of \(\psi\) exists on the disk because \(J(w)/w\) is nonvanishing there.
The positive normalizations give \(e^{-T(0)/4}\psi(0)=1\), fixing the fourth root.
Composition preserves agreement through degree \(n\), and the outer \(z\) gives \(F^{(n)}-F=O(z^{n+2})\).
Strict positivity of \(\Re T^{(n)}\) gives the neighborhood needed for absolute convergence on the closed disk and positive minima in (5).

After fixing the smaller radius and taking \(n\ge K\), the coefficient at \(K+1\) is still integral, including when \(K=1\).
One can first make the Taylor tail small, then take \(a\) arbitrarily large and approximate the finitely many later real coefficients using the grids \(p^{-j}\mathbb Z\).
The constant term stays zero, so the same sum of errors controls division by \(z\).
This proves (5) with exact denominator \(p^a\) at the changed coefficient.

### Reflection and height

Fix \(P\) before choosing \(L\).
The two coefficient ranges are disjoint, giving the fixed initial series \(1-F,F\) for \(A,B\) and their reflected coefficients at the other end.
The forms \(C,A+2B\) use \(1,1+F\) there.
The common denominator equals that of \(P\) and is at least \(p^a\).
The exceptional fraction is at most \(2(\deg P+1)/(2L+1)\), and \(L\ge q^K\) imposes only another lower bound.

Dividing \(B\) by \(z\) gives the reflected expression with \(D=L-1\) and \(R=P/z\).
In all three expressions \(d<D\), the constant is one and every root of \(R\) has modulus greater than one.
Conjugation permutes these roots, so the ratio factors as stated.
Each fraction has positive argument derivative equal to the disk Poisson kernel of total integral \(2\pi\).
The monomial contributes \(2D-d\) turns and the fractions contribute \(d\), giving exactly \(2D\) distinct roots of the monic sum.
Thus \(B\) is monic of degree \(2L-1\) with one additional simple zero at zero.
The roots of \(C\) are simple and all have exact order \(4L\) since \(L\) is a power of two.
The fixed Laurent difference has a nonzero positive-degree term and only finitely many nonzero roots.
Avoiding those roots makes \(B,C\) coprime, and the four coefficient vectors relative to \(C,B\) are pairwise independent.
The zero locations and monicity give all four vanishing measures, with an additive cost \(\log q\) for each scaled polynomial.

The reflected tail tends uniformly to zero on the fixed smaller disk since its lowest possible exponent is \(2L-\deg P\).
For \(|F|\le1\) the bound \(|C|>3/4\) suffices, and for \(|F|>1\) we have \(|B|>|F|-1/2\).
The continuous subharmonic log maximum for \(C,B\) is bounded above inside by the Poisson extension of its boundary values, so averaging gives the required comparison of means.
Passing from \(C,B\) to \(A,B\) loses at most another \(\log2\), and \(3>2\log2\).
Finally v1024 (1) applies to \((C,B)\) with forms \(X,Y,X-Y\), \(M=0\) and \(b=k=u=\sigma=1\).
Since \(U(0)=1\) and \(2L>K+1\), the order of \(CV-BU\) is \(K+1\) with coefficient \(-p^{-a}\).
Thus \(\log(K+1)\ll1+a\log p\), forcing growth of \(q\).

### Source evidence and limits

I used [R2603](Yin_R_G2603_v1.md#finding) for the established radial and discrepancy estimates after checking the argument and its specialization here.
I did not repeat the underlying general area estimates.
The texts before assessment of v1024, C965 v4 and C965 v12 with one final newline match the digests in R2603, [R2577](Yin_R_G2577_v1.md#finding) and [R2586](Yin_R_G2586_v1.md#finding).
Omitting only the standalone “Definition.” label in v913 reproduces the digest in [R1529](Yin_R_G1529_v1.md#finding).
I used the source checks in R1529 for Nat26 17.8.1 and 17.2.4–6 at nonzero interior arguments and LS19 §2, pp. 2–3, for attribution of the disk recursion.
The substitutions at zero and the approximation by reversing the recursion are justified locally.
I accept the recorded KRS11 arXiv v1 §2.3 triangle covering and the Hat02 §1.3 lifting and uniqueness statements at Propositions 1.33–1.34.
ABR01 p. 123 applies to the holomorphic disk contractions and 1.15, 1.20–1.21 give the disk kernel and reproduction with probability arclength.
Den09 §1 and Hay59 (1.2) give the logarithmic convention and the zero contributions, including circle zeros after removing the initial monomial.
I found no unresolved source reliance at these uses.
I did not re-audit the original source proofs, the unrelated stationary or quadratic classifications, their finite computations or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1025.md#statement) | Every prime, every positive integer cutoff, all four polynomials, simultaneous height and arithmetic conditions, fixed series and scaling. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0345_v1025.md#model) | Integral series, omissions, radial divergence and both positive-axis bounds. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0345_v1025.md#lift) | Triangle, period, simple cusp, descent, branches and strict disk contraction. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0345_v1025.md#interpolation) | All Schur steps, convergence, fourth root, exact coefficient range and simultaneous closed-disk exclusions. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v1025.md#reflection) | Choice of the power of two, degrees, root counts, coprimality, denominators, both means and first discrepancy. |
| [Finding](#finding) | [Theta quotient](../../claims/Yin_C_G0345_v913.md#theta) | Products and (3)–(4) at the one-variable specialization, including zero. |
| [Finding](#finding) | [Discrepancy bound](../../claims/Yin_C_G0345_v1024.md#statement) | Complex polynomial hypothesis and (1) for the three forms at the reflected pair. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0345_v1024.md#height) | Normalization, exponent scale twelve and the lower bound in (2). |
| [Finding](#finding) | [Rational arcs](../../claims/Yin_C_G0345_v1024.md#arcs) | Logarithmic growth at the fixed model parameters. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v1024.md#comparison) | Leading coefficient penalty and order estimate at zero measure. |
| [Finding](#finding) | [Triangle normalization](../../claims/Yin_C_G0965_v4.md#four) | Vertex order and vertical side correspondence only. |
| [Finding](#finding) | [Schur recursion](../../claims/Yin_C_G0965_v12.md#schur) | Formula (4), real parameters and terminal case only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure and monic root formula. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [Ideal triangle](../literature/KRS11/Yin_U001.md#cover) | Universal covering by reflection and the three side intervals. |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition, acceptance of the covering and inspection limits. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 lifting and uniqueness and ABR01 Schwarz lemma, means and disk Poisson formula. |
| [Finding](#finding) | [Product and recursion sources](Yin_R_G1529_v1.md#evidence-sources-and-limits) | Nat26 triple product conventions and LS19 attribution for strict parameters. |
| [Finding](#finding) | [Theta review](Yin_R_G1529_v1.md#finding) | Identity (4), integrality and nonvanishing at the present substitution. |
| [Finding](#finding) | [Height review](Yin_R_G2603_v1.md#finding) | Coverage of v1024 (1)–(2) with the complex coefficient penalty. |
| [Finding](#finding) | [Covering review](Yin_R_G2577_v1.md#finding) | Orientation and applicability of the lifting and Schwarz inputs. |
| [Finding](#finding) | [Recursion review](Yin_R_G2586_v1.md#finding) | Real recursion and terminal case in C965 v12. |
