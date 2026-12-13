---
author: Yin
---

# Normalization and approximation at a fixed place

<a id="normalization"></a>
## Local and global height

The main research agent for Yin inspected §§3–4 of the [preprint](readme.md#edition) on 2026-12-12 UTC.
Use the statements and conventions of Robin de Jong and J. Steffen Müller at application depth.
They are stated for abelian varieties over local or number fields.
No full proof audit of Néron's results, Faltings's theorem or the paper's separate division-polynomial construction is asserted.

For an abelian variety over \(\mathbb Q\) take a symmetric effective ample divisor \(\Theta\).
Fix a rational function \(\phi\) with divisor \([2]^*\Theta-4\Theta\).
For a rational prime \(p\) use \(|p|_p=\exp(-1)\), so the coefficient of the local height in the global sum is \(\log p\).
At infinity use ordinary absolute value with coefficient one.
The normalization in [§3, pp. 4–5, following Definition 3.1 and Proposition 3.3](../../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) is
\[
  \lambda_v(2Z)-4\lambda_v(Z)=-\log|\phi(Z)|_v,\qquad
  \widehat h_\Theta(Z)=\lambda_\infty(Z)+\sum_p\lambda_p(Z)\log p .
\]
The functional equation requires both arguments off the support, and the sum requires \(Z\) off the support.
In Proposition 3.3 the divisor in the hypothesis is named \(D\) and its support condition is printed with \(\Theta\).
Here the same symmetric divisor is used in both places.
The choice of \(\phi\) fixes all the additive constants together.
When \(0\notin\Theta\), the choice \(\phi(0)=1\) gives \(\lambda_v(0)=0\) at every place.

[Proposition 3.2, p. 4](../../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) gives the ordinary local intersection with the closure of the divisor, up to a constant on each component of the special fibre of the Néron model.
For connected special fibre the intersection is the valuation of a local equation pulled back by the point, in the normalization above.
A point of local height zero disjoint from the closure on reduction then shows that the constant is zero on this fibre.

<a id="approximation"></a>
## Fixed places along multiples

[Theorem 4.1, p. 5](../../../literature/pdf/dJM14--arxiv-v1.pdf#page=5) gives the form of Faltings's [Diophantine approximation theorem](https://annals.math.princeton.edu/1991/133-3/p04) needed here.
For a fixed place \(v\), a local canonical height for an ample divisor, an ample Weil height \(h\) and any \(\epsilon>0\), only finitely many rational points off the divisor satisfy \(\lambda_v(Z)>\epsilon h(Z)\).
We use this established statement as given by de Jong and Müller.
The proof of Theorem 4.2 on pp. 5–6 uses quadraticity and positivity of the canonical height for a symmetric ample divisor at a nontorsion point, and the lower bound for the local function of an effective divisor.
These facts permit the same limiting argument along any infinite set of multiples outside the divisor, including when the starting point lies on it.
In that case Theorem 4.2 as stated, with the starting point outside the divisor, does not directly apply.
Neither Theorem 4.1 nor that limiting argument supplies a rate uniform in the abelian variety.
