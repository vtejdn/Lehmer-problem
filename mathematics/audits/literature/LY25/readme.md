# Lagarias and Yangjit on orderings for general ideals

<a id="overview"></a>
## Unaudited discovery overview

The paper extends orderings at prime ideals to other ideals and develops associated factorials and binomial coefficients.
The [opening roadmap](../../../literature/pdf/LY25.pdf#page=3) places the ordering definitions in Section 3 and the proofs of the results in Sections 4 through 7.
I used [arXiv:2502.19072v1](https://arxiv.org/abs/2502.19072v1), dated 26 February 2025.
The complete [public preprint](https://arxiv.org/pdf/2502.19072v1) acquired on 1 January 2027 UTC has 28 pages and SHA-256 `8db4c4ed8b20a34499fefbe35031e34545c7a25fd98c442d9e4ba34383e326af`.
I checked the title, authors and version on [page 1](../../../literature/pdf/LY25.pdf#page=1).
The general invariance and factorial results have not been audited here.

<a id="order"></a>
## Comparison with ordering points for a determinant

On [page 7, Definition 3.1](../../../literature/pdf/LY25.pdf#page=7), an infinite test sequence takes values in a nonempty subset of a commutative ring and can repeat elements.
I checked the rendered [page 8, Definition 3.2 and (3.2) through (3.4)](../../../literature/pdf/LY25.pdf#page=8).
For a nonzero proper ideal in a commutative ring with unit, the rule chooses the next point to minimize the sum of orders of its differences from earlier points.
The order of an element is the supremum of the powers for which the corresponding ideal power contains the principal ideal of that element.
For a prime ideal of a Dedekind domain, additivity identifies the sum with the order of the product.
The passage following (3.3) explains the distinction for a composite ideal.

This comparison describes the local incremental cost of adding a row to a determinant of powers.
It supplies neither an identification of the integer index of simultaneous polynomial remainders with that of point evaluations nor a bound for the contribution of the discarded rows.
Those comparisons require separate arguments.
