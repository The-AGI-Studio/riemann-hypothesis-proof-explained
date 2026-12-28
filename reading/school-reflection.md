# Where the symmetry comes from

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Read alongside the separation proof](school-separation.md). This supplement explains part of needed fact 5. It is an additional author calculation. The review of the separation chapter did not cover this supplement.

Reflecting an arrow twice brings it back. Reflecting an arbitrary function does **not** give it all the properties of the special functions in the circle average. We must show why the function in that argument is special.

## A smaller problem you can solve by hand

Suppose a rule L sends two numbers $`(a,b)`$ to three numbers $`(a,b,a+b)`$. You can read off the original two numbers from the first two slots. Different inputs have different outputs. Mathematicians call this property *injectivity*.

We want a return rule. Start by multiplying matching coordinates of two lists and adding, called the dot product. Take any three numbers $`(p,q,r)`$. The dot product with our output is

```math
ap+bq+(a+b)r=ap+bq+ar+br=a(p+r)+b(q+r).
```

That last expression is the dot product of our original pair with $`(p+r,q+r)`$. We call the rule that sends the triple to this new pair the *adjoint* of L and write it as $`L^*`$. The star does not mean it reverses L. Sending a pair out and bringing it back gives

```math
(a,b)\ \longrightarrow\ (a,b,a+b)\ \longrightarrow\ (2a+b,a+2b).
```

For the pair $`(2,1)`$ this gives $`(5,4)`$, which differs from where we started.

Can we get any desired answer $`(u,v)`$ after the two moves? Put $`2a+b=u`$ and $`a+2b=v`$. Double the first equation, then subtract the second. This gives $`4a+2b-a-2b=2u-v`$, or $`a=(2u-v)/3`$. Double the second and subtract the first to get $`b=(2v-u)/3`$. For $`(u,v)=(5,4)`$, the formulas give $`a=2,b=1`$. The output comes back exactly as requested.

## Why this works in any finite number of coordinates

The proof works with a finite-dimensional space of functions. A basis is a list of building blocks such that every function in the space can be written **in exactly one way** as a sum of multiples of those blocks. Its length is the dimension. Once a basis has been chosen we can describe a function by a finite list of numbers.

The dot product becomes an inner product. With complex coordinates one list is conjugated so that a vector paired with itself gives the sum of squared sizes. That sum is zero exactly when every coordinate is zero. The adjoint is defined by the rule

```math
\langle La,w\rangle=\langle a,L^*w\rangle.
```

Here L is linear, meaning that it respects sums and multiplication by numbers. Suppose that $`L^*La=0`$. Put $`w=La`$ in the rule. Then

```math
\langle La,La\rangle=\langle a,L^*La\rangle=\langle a,0\rangle=0 .
```

So $`La=0`$. If L is injective, the only input producing zero is zero, since L also sends zero to zero. Thus $`a=0`$. If two inputs give the same output under the combined rule, subtracting them gives an input producing zero, so those inputs were equal.

Now take a basis of n elements. Their n images under the combined rule are independent. Otherwise a nonzero combination of the original blocks would go to zero. They also fill the original space. If something lay outside their span, we could add it as an extra independent element, contradicting dimension n. Here we use the finite-dimensional basis theorem that n coordinates allow at most n independent vectors. Consequently every desired y has the form $`L^*La=y`$ for some a.

Try dropping injectivity. Let $`L(a,b)=(a,0)`$. The return rule is the same projection, so the combined rule still gives $`(a,0)`$. It can never produce $`(0,1)`$. We really do need a reason that our particular lift loses no information.

## Which results connect this to the actual function?

1. The source uses the single lift with the trivial twist, at the same stage j as y. The [injectivity argument](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Norms/AdjointThetaLift.lean#L912-L929) applies a special inner-product formula of Rallis with a verified choice of local data. It says that an input in this space with zero lift is zero. The formula and the required conditions still need their own derivations.
2. Include the good form y in the larger principal space where this lift acts. The argument above supplies a with $`L^*La=y`$. The [adjoint identity used in the source](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L735-L764) expresses this return trip as a particular formula called a descent.
3. After conjugation, this descent is a finite sum of special functions called theta kernels. The source uses a distinguished polynomial and a symmetry-preserving map to establish the required complex differentiability and weight for each summand. This is an imported theorem. A finite sum of functions satisfying the same linear transformation law satisfies that law too. For example, if each term picks up the same factor c under a move, their sum changes from $`a+b`$ to $`ca+cb=c(a+b)`$. Differentiation also respects finite sums.
4. This gives the required property of $`\overline y`$, conditional on those identities. It still takes a [separate circle-mean theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/HighestVectorExtension.lean#L676-L706) to compute the average. The four clock arrows in the earlier lesson explain the idea of cancellation. They do not establish that theorem.

[Return to the common test](school-separation.md) · [Read the full conditional deduction](c23-separation-20261228.md)
