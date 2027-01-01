---
author: Yin
---

# Cyclic resultants

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I checked the [author's manuscript](https://qualiaphile.com/files/hillarcyclicresultantserrata.pdf) of Christopher Hillar's [2005 article](https://www.sciencedirect.com/science/article/pii/S0747717105000374).
The [retained 16-page version](../../../literature/pdf/Hil05--author.pdf) has SHA-256 `091bbf95573b76eb709a773d92f27745293e688c09b88b38c1d6e5690f7225ff`.
I compared the parity and sign in Theorem 1.1 on p. 1 with [the author's errata](https://qualiaphile.com/files/hillarcyclicerrata.pdf#page=1).
The manuscript includes the correction allowing different parities for the two multiplicities at zero with the specified compensating conditions.
I inspected this comparison, the reciprocal statement and the group algebra arguments identified below.
I did not check the complete proof of Theorem 1.1.

<a id="factors"></a>
## The distinction between signs in the factors

The paper works with cyclic resultants for \(X^m-1\), excluding zeros that are roots of unity.
[Corollary 1.12, p. 4](../../../literature/pdf/Hil05--author.pdf#page=4) concerns uniqueness for reciprocal polynomials in that setting.
[The group algebra comparison, pp. 6–8](../../../literature/pdf/Hil05--author.pdf#page=6), uses a grading nonzero on prescribed elements of infinite order.
In particular Lemmas 2.6 and 2.7 permit a choice by avoiding finitely many integer hyperplanes.
Lemma 2.8 addresses products of binomials \(1-[g]\) with \(g\) of infinite order, allowing an overall scalar times a group element.
The positive factors \(1+[g]\) with odd-order torsion in a product of local determinants require a separate argument.
I use the method as attribution and make no application of the original uniqueness theorem beyond its hypotheses.
