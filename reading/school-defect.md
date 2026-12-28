# Why the loss is small on any chosen set of axes

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Back to the counting argument](school-independent.md). This is an additional author calculation behind its second numerical input. It uses the genuine larger scale $`b\ge1000`$. The later conditional count only needed $`b\ge20`$.

## When does an average tell you one answer?

Four nonnegative numbers total at most 20. Does that mean the first is at most 5? The list $`20,0,0,0`$ says no. Suppose the first three must be equal. If the first is t, then $`3t\le20`$. Equality between selected entries is extra information.

Let $`P_g=P^*U_gP`$. At the identity move this is $`P^*P`$. We compare these tables with model tables $`B_g`$ called Bessel translates. On a subgroup H of moves we import two facts. Each $`B_h`$ is unitary and $`P_h=(P^*P)B_h`$. On a larger set C containing H we import an aggregate estimate

```math
\sum_{g\in C}\|P_g-B_g\|_2^2\le |H|u/b^{12}.
```

Here u counts source axes. In the actual calculation C contains all moves agreeing with some element of H at the other level prime. Every element of H can use itself as the witness. This is a specific partial sum. It is not the full overlap average of the counting argument.

Write $`D_0=P^*P-I`$. For each h in H the difference is $`D_0B_h`$. Its squared size equals $`\operatorname{tr}(B_h^*D_0^*D_0B_h)`$. Move the last factor to the front. The two B factors cancel and leave $`\|D_0\|_2^2`$. Thus we have exactly the repetition needed in the puzzle. Discard all other nonnegative terms. Then

```math
|H|\|D_0\|_2^2\le |H|u/b^{12}.
```

The subgroup contains the identity, so division by its size is legitimate.

## Why one prime discards so little

Fix one of the two level primes. For now each t is a local move at this prime and acts as identity at the other. Write $`U_t`$ and $`B_t`$ for the corresponding full tables. The bad part is selected by a perpendicular projection $`J=\sum_t c_t U_t`$. The coefficients are unchanged when t is relabelled by $`t\mapsto hth^{-1}`$. They come from a self-adjoint idempotent in the group algebra. These words mean that reversing each move and conjugating its coefficient gives the original formal sum, and multiplying the sum by itself gives it back even before letting the moves act on arrows.

Consider the identity coefficient in that square. Only pairs t and its inverse contribute. Thus

```math
\sum_t |c_t|^2=\sum_t c_t c_{t^{-1}}=c_1\le 1/(2b^8).
```

The last inequality is an imported rarity estimate. It does not follow from the preceding equalities.

The model trace is $`u\psi(t)`$ for a certain function $`\psi`$, by a separate counting theorem. In the sum $`\sum_t c_t\psi(t)`$ replace t by $`hth^{-1}`$. Each index occurs once since reversing this change uses the inverse of h. The coefficients stay fixed, hence the sum is unchanged. Average over h. The resulting function is the average of $`\psi`$ over these relabellings, denoted $`\psi_{\rm av}`$. The full group is a product of the two local groups. Conjugating a move at just one prime only changes that component, so the other component contributes equally many copies of each relabelling.

A deeper estimate gives $`\sum_t|\psi_{\rm av}(t)|^2\le2`$. It holds on the full group, so restricting to this subgroup is allowed. Apply the inner product bound to the conjugated coefficient list and the averaged function. The absolute value of the model trace sum is at most

```math
u\sqrt{1/(2b^8)}\sqrt2=u/b^4.
```

Write $`V=\sum_t c_t(P_t-B_t)`$. The separate weighted error theorem gives $`\|V\|_2^2\le u/b^{12}`$. It would be wrong to deduce that simply by dropping the coefficients or the factor $`|H|`$ from the first sum. Pair V with the identity matrix. The identity has u ones and every other entry zero, hence

```math
|\operatorname{tr}V|\le\sqrt u\sqrt{u/b^{12}}=u/b^6.
```

Now expand $`\|JP\|_2^2=\operatorname{tr}(P^*J^*JP)`$. Since $`J^*J=J`$, substitution of the sum defining J gives $`\sum_t c_t\operatorname{tr}P_t`$. Add and subtract the model tables. The two bounds we just proved give at most $`u/b^4+u/b^6\le2u/b^4`$.

## Why the two losses add

Call the two good projections A and B. They commute because they act at distinct factors. For any arrow v,

```math
v-ABv=(I-A)v+A(I-B)v .
```

The first part lies perpendicular to the space kept by A and the second lies in it. Thus squared lengths add. Dropping A from the second part can only increase its length. Sum this argument over the columns of P, applying the one-prime bound twice.

```math
\|(I-AB)P\|_2^2\le 2u/b^4+2u/b^4=4u/b^4.
```

Let K keep any chosen input axes in any perpendicular unit basis. Pair $`D_0`$ with K. Its trace contribution has magnitude at most $`\sqrt{u/b^{12}}\sqrt u=u/b^6`$. Consequently $`\|PK\|_2^2\ge\operatorname{tr}K-u/b^6`$. The projection $`E=AB`$ keeps the good part. The discarded squared length on these columns cannot exceed the discarded total. Subtracting at most $`4u/b^4`$ leaves

```math
\|EPK\|_2^2\ge\operatorname{tr}K-5u/b^4 .
```

This works even for axes selected after seeing a move, because we never required a special K.

## What remains between this calculation and a full proof?

The model tables, exact subgroup relation, unweighted and weighted error estimates, trace formula, rarity estimate and squared average bound must still be justified in the actual arithmetic setting. See [the amplitude calculation](b-amplitude-identity-defect.md) and [the source guide](forms-bridge-20261228.md). For exact correspondence use [Moments, lines 446–507](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L446-L507), lines 607, 682, 751, 1033–1074 and 1107–1249 of that same file. The separate all-moves overlap bound remains a further task.
