# Before the two error proofs

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Page 38](school-defect.md) asks for two different estimates. [First we add the squared errors](school-pairs.md). [Then we mix the errors and square the result](school-weighted.md). Each proof starts from earlier mathematical facts. This page tells you what to keep fixed, what the letters mean and how to check the entry requirements for the counting theorem.

## One experiment, the same data

Imagine recording two readings for each object. You must use the same objects, units and calibration on both sides. Here the choices that have to agree are more elaborate.

1. Use **one admissible filling datum**. This is the source's list of compatible choices and conditions on the field, ranks, weights, levels, places and size estimates. In particular we need the same two level primes and the same prescribed set of local readings throughout. See [how the choices fit](school-datum.md).
2. The numbers come from a CM field. In brief it is a number field obtained by a quadratic extension of a totally real field, with no real embeddings of the larger field. A number field contains the fractions and has a finite basis over them. An embedding is a way to represent its numbers preserving addition, multiplication and 1. The field must contain an element whose 5040th power is 1 and whose smaller positive powers are never 1. Those field properties are assumptions for this lesson.
3. The actual tables must satisfy the source's amplitude formula. An amplitude is the contribution from an integral in the construction. Each block collects the indicated contributions and uses the same positive divisor $`\nu`$. The same cutoff, fixed prime and class labels are used in each comparison. An integer label alone does not establish this formula.
4. For the weighted estimate, moving the output must preserve inner products. This is the meaning of a unitary action. The weights must form a central idempotent. [The second lesson](school-weighted.md) gives both coefficient rules and proves their consequence.

## A translation key

| In these two lessons | Meaning here | Earlier use to put aside |
|---|---|---|
| I | The reference number $`\vert H\vert u`$ | The identity table in the earlier linear algebra lesson |
| $`\Omega`$ | All moves passing the fixed-prime test | The region called C on page 38 |
| C | Sum of squared sizes after the cutoff, normalized by $`\nu^2`$ | The region on page 38 |
| $`G_1,G_2`$ in the pair inequality | Positive gauge numbers for the first and second terms | G without a subscript in the move count denotes the whole group |
| J | The main allowance in the size estimates | The bad projection on page 38 |
| $`k,f,m=kf`$ | Source rank, number of infinite places and their product | Earlier k counted moves and m counted lifts |
| Y | The weighted error table | The same table was called V on page 38 |
| $`E_s`$ | Actual table minus model for move s | E in the field discussion was a number field |

## Why the counting theorem applies to these pairs

Return here when you reach the pair inequality. A representative is a chosen term from a collection of equivalent terms. The source bounds one block by representatives satisfying a closeness test, which it calls near. Two such representatives from the same block share a move and the required agreement test. They are therefore a near pair over an agreeing block. These facts enter before we do any counting.

The theorem has two numerical eligibility tests. Here n is a positive integer from the shape of the data. It does not count the forms selected in the volume argument.

* The deficiency l must satisfy $`l\le n^3`$. Deficiency means k minus the dimension of the pair's common linear space. This dimension is at most k because that space lies inside a space of dimension k.
* The positive pair discriminant $`\Delta`$ must be at most $`B=b^{n^3 f}`$. The discriminant is an arithmetic measure attached to the common lattice. Its lower bound is 1.

To check both, let h count the lost directions when the two links intersect, the quantity called link corank. The earlier geometric estimates give $`l\le h+1`$, $`G_1,G_2\le B`$ and

```math
\Delta^2\le(2/M)^{2hf}G_1G_2.
```

These estimates are still inputs. Since $`M\ge b^{19}`$ and $`2\le b`$, divide by the positive M to obtain $`2/M\le b^{-18}`$. Therefore $`\Delta^2\le b^{-36hf}B^2`$. Both sides are nonnegative, so take square roots and multiply by $`b^{18hf}`$.

```math
b^{18hf}\Delta\le B.
```

The power multiplying $`\Delta`$ is at least 1. This proves the discriminant test. Now use $`\Delta\ge1`$ in the same comparison to obtain $`b^{18hf}\le b^{n^3f}`$. Since $`b>1`$, the exponent on the left cannot exceed that on the right. Divide by $`f>0`$ to get $`18h\le n^3`$.

When $`h=0`$, $`l\le1\le n^3`$. When $`h\ge1`$, $`l\le h+1\le2h\le18h\le n^3`$. This proves the other test. The condition $`l\le k`$ alone would not establish the theorem's range. It is used separately to count how many groups of pairs could occur.

The counting theorem itself and the starting gauge and rank estimates are still owed as earlier lessons. Compare [the actual eligibility proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L76-L147) and [the counting theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Count.lean#L187-L211).
