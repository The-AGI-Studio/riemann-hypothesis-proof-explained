# First-order inertia and the trace exponent

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

A trace calculation that clears denominators needs a polynomial relation at each
tame generator it tests. At a place above either chosen level prime, the relation
comes from one integer: the order of a product of finite general linear groups.
The cost of using that integer is its $`\ell`$-adic valuation. This chapter derives
that cost and follows it into the exponent of the first-order trace calculation.

## Fix one datum and one coefficient prime

Fix the parameters $`P`$ of [milestone 02](milestone-02-field-places-levels.md).
For instance, set $`\varepsilon=1/200`$. The existence theorem supplies a
threshold on the integer $`x`$. Fix one $`x`$ at or above that threshold and one of
the data $`D`$ it supplies there. This selects a single admissible datum by
existence. Its field and primes are left in terms of $`D`$, because the source
provides no evaluated tuple at that threshold. The finite arithmetic example
below tests the calculation on small integers.

Write $`E=D.E`$, $`f=[E:\mathbb Q]/2`$, $`r=D.r`$, $`T=D.t=5r`$, and $`n=rT`$.
Let $`p_0,p_1`$ be the distinct rational level primes, with $`M=p_0p_1`$. Each
prime splits completely in $`E`$. There are $`f`$ conjugate pairs above each
prime, with one chosen place in each pair. A place $`w`$ above $`p_i`$ has
residue field $`\mathbb F_{p_i}`$, of degree one over the prime field.

Work with a coefficient prime $`\ell`$. The case $`\ell=p_0`$ on this same
datum makes the restriction particularly clear. The places above $`p_1`$ are
away from $`\ell`$ and those above $`p_0`$ are excluded from the tame-generator
family at level $`M`$. The group order below still uses both primes. The
representation of the required type, the integral lattice, the auxiliary twist,
and the trace-ideal and triangle inputs are the named premises of the caller.

## From a label root to a factor of the group order

A scaled type polynomial at $`w`$ is a label of degree $`r_0\le r`$. Its
constant term is nonzero. If $`\alpha`$ is one of its roots, the minimal
polynomial of $`\alpha`$ over $`\mathbb F_{p_i}`$ has some degree
$`1\le d\le r_0`$, because it divides the label. Thus
$`\alpha\in\mathbb F_{p_i^d}^{\times}`$ and
$`\alpha^{p_i^d-1}=1`$. The extra factors $`X-1`$ in the representation type
supply roots of order one, for which $`d=1`$ suffices. The tame power and
multiplicative character that transport these roots to the coefficient field
preserve this power identity. Conjugate self-duality supplies the corresponding
annihilating polynomial at the inverse conjugate when the place is the other
member of its pair.

There are two degrees here. The place has residue degree one. A root of the
label can require a residue-field extension of degree $`d`$. The argument uses
the bound $`d\le r\le n`$. The rank $`n=rT`$ belongs to the fixed group order
shared with the stabilizer and later denominator arguments.

Define

```math
G=|\mathrm{GL}_{n}(\mathbb F_{p_0})|^f\,
   |\mathrm{GL}_{n}(\mathbb F_{p_1})|^f .
```

This is the chosen group order. The rational prime used elsewhere for the
mirabolic level has a different role. To count $`\mathrm{GL}_d(\mathbb F_q)`$,
choose its independent columns in order. After $`j`$ columns, their span has
$`q^j`$ elements, so the next column has $`q^d-q^j`$ choices. The first factor
is $`q^d-1`$. The block inclusion $`A\mapsto\operatorname{diag}(A,I_{n-d})`$
then gives

```math
p_i^d-1\mid |\mathrm{GL}_d(\mathbb F_{p_i})|
 \mid |\mathrm{GL}_n(\mathbb F_{p_i})|\mid G.
```

The chain uses each root's individual extension degree and works separately
for each $`i`$. It also handles labels whose full splitting fields have
larger degrees.

At an inertia element $`g`$ over $`w\nmid\ell`$, the actual matrix $`R(g)`$
has finite order by the local finite-type premise. Over the characteristic-zero
coefficient field, its minimal polynomial divides a separable polynomial
$`X^m-1`$ for some $`m\ge 1`$. Every one of its eigenvalues lies among the
labelled roots just discussed, so $`X^G-1`$ vanishes at each eigenvalue. The
minimal polynomial is squarefree, hence

```math
R(g)^G=I .
```

The restriction $`w\nmid\ell`$ is what makes the local premise an assertion
about the actual inertia matrix. Above $`\ell`$, the source instead formulates
the polynomial assertion for the Weil–Deligne action. Root information without
the finite-order premise would allow the matrix
$`\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)`$, whose $`G`$-th
power has upper-right entry $`G`$.

The global group order can have positive $`\ell`$-adic valuation even at a
place $`w\nmid\ell`$. For the fixed case $`\ell=p_0`$, the column count rewrites as

```math
|\mathrm{GL}_n(\mathbb F_p)|=p^{n(n-1)/2}\prod_{j=1}^{n}(p^j-1),
 \qquad
 v_{p_0}(G)
 =f\left(\frac{n(n-1)}2+\sum_{j=1}^{n}v_{p_0}(p_1^j-1)\right).
```

The $`p_0`$-factor remains in $`G`$ after places above $`p_0`$ have left the
tame family. If an upper bound for the size of this integer is needed,
$`G\le M^{fn^2}`$ by counting all matrices, and milestone 02 supplies
$`\log G\le x^{32}`$. The trace calculation below uses the valuation itself.

## The cost of the tame relations

Let $`Q`$ be the auxiliary twist modulus and $`\psi`$ its character. The
auxiliary-place premise puts $`Q`$ and its conjugate away from the bad places,
including those above $`\ell`$ and $`p_0p_1`$. Define

```math
M_\ell=\{w:w\mid p_0p_1,\ w\nmid\ell\}.
```

Choose the supplied tame generator at each member of $`Q`$ and the local tame
generator at each member of $`M_\ell`$. Test each generator and the inverse
of its conjugate. Both members of a conjugate pair lie over the same rational
prime, so exclusion above $`\ell`$ holds for both tests.

For a test element $`\delta`$ and a matrix $`U(\delta)`$ on the integral model,
the relation is $`o(U(\delta))(U(\delta)-I)=0`$. At a place of $`Q`$ take
$`o(X)=\psi(\delta)-X`$, using the auxiliary quadratic premise. At a place of
$`M_\ell`$ take $`o(X)=1+X+\cdots+X^{G-1}`$. Multiplication by $`X-1`$ gives
$`X^G-1`$, so the power identity proves the relation. An injective map from the
integral matrix algebra into the coefficient-field matrix algebra transfers
both relations back to the lattice.

At $`X=1`$, the auxiliary polynomial gives $`\psi(\delta)-1`$, and the
level polynomial gives exactly $`G`$. Inverse conjugation preserves the
auxiliary character value by the norm-one twist premise. Set $`v=v_\ell(G)`$
and normalize lengths so that the length of $`O/\ell O`$ is one. If
$`\mathrm{ram}`$ bounds the sum at the original auxiliary generators, the
total normalized contribution $`C_{\mathrm{tame}}`$ satisfies

```math
\begin{aligned}
 C_{\mathrm{tame}}
 &=2\sum_{w\in Q}v_\ell(\psi(\delta_w)-1)+2|M_\ell|\,v\\
 &\le 2\,\mathrm{ram}+8fv .
 \end{aligned}
```

There are at most $`4f`$ places above the two level primes, counting both
conjugate places. The factor two in the formula counts the two tests at
each listed place. When $`\ell=p_0`$, $`|M_\ell|=2f`$, giving the sharper
$`2\,\mathrm{ram}+4fv`$ on this branch. The caller uses the uniform bound.

## Where the valuation enters the trace exponent

Put $`H=r^8`$ and let $`t'\le T`$ be the actual number of character summands.
Let $`k`$ count triangle places, $`n_{\rm test}`$ count the further test points
together with $`g_0`$, and $`n_{\rm det}`$ count the detecting set. The triangle
gives $`h\le v`$, $`\mathrm{sep}=Hh`$,
$`(k+n_{\rm test})\mathrm{sep}\le H^{22}h`$, and
$`n_{\rm det}\le2(k+n_{\rm test})`$. Write $`a_{\rm odd}`$ for the valuation of
the odd-class bound $`X_{\mathrm{odd}}`$ and $`\mathrm{loc}`$ for the normalized
local loss of the family at the lift. These are supplied to the trace calculation.

The Ribet element has top coefficient $`d_{\rm top}`$ at the lift. The
trace-ideal lemma bounds $`v_\ell(d_{\rm top})`$ by

```math
\mathrm{sel}+\mathrm{loc}
 +t'\left(a_{\rm odd}+C_{\mathrm{tame}}+2n_{\rm det}\mathrm{sep}\right)
 +(k+1)\mathrm{sep}.
```

To pass to $`G^2d_{\rm top}`$, add $`2v`$. The separation terms cost at most

```math
t'(2n_{\rm det}\mathrm{sep})+(k+1)\mathrm{sep}
 \le (4T+1)(k+n_{\rm test})\mathrm{sep}+\mathrm{sep}
 \le ((4T+1)H^{22}+H)v.
```

Using $`t'\le T`$ on the uniform odd and level costs gives the exact exponent
bound in the caller:

```math
\begin{aligned}
 e_\ell &= T a_{\rm odd}+8fT v+2v+((4T+1)H^{22}+H)v,\\
 v_\ell(G^2d_{\rm top})
 &\le \mathrm{sel}+2t'\mathrm{ram}+\mathrm{loc}+e_\ell .
 \end{aligned}
```

Here the local term for the lift is
$`\mathrm{loc}=r_0\,\mathrm{localDefectBound}(D,\ell)`$. The term $`8fTv`$
pays for the level inertia relations, $`2v`$ pays for $`G^2`$, and the final
$`v`$-multiple uses the triangle separately. The same exponent bounds the
top coefficient in the trace ideal of the normalised Galois representations.
The trace ideal also takes the parameter $`\ell^\nu`$.

## Worked arithmetic

Take the finite arithmetic model $`p_0=3`$, $`p_1=7`$, $`n=4`$, $`f=2`$
and $`\ell=3`$. A degree-three root above $`7`$ contributes the divisor
$`7^3-1=342=2\cdot3^2\cdot19`$, which occurs in the group over $`7`$.
The group over $`3`$ has order $`24{,}261{,}120`$, which is not divisible
by $`19`$. For a degree-three root above $`3`$ the divisor is $`26`$,
which contains $`13`$. The group over $`7`$ has order $`27{,}811{,}094{,}169{,}600`$,
which is not divisible by $`13`$. The groups have respective $`3`$-valuations
six and five, so $`v_3(G)=2(6+5)=22`$.

Excluding the places over $`3`$ leaves four model places. Their eight tests
contribute $`8\cdot22=176`$. An auxiliary sum of four contributes eight
more, giving 184. The uniform bound is $`2\cdot4+8\cdot2\cdot22=360`$.
For a separate illustration of the exponent arithmetic, set $`t'=2`$, $`T=5`$,
$`H=2`$, $`h=1`$, $`k=3`$, $`n_{\rm test}=2`$, $`n_{\rm det}=10`$, and
$`a_{\rm odd}=3`$. After including $`G^2`$, the odd, tame and separation
contribution is $`2(3+184+40)+8+44=506`$. The uniform error is
$`e_\ell=1{,}937{,}770{,}311`$. With $`\mathrm{sel}=6`$ and $`\mathrm{loc}=9`$,
the stated upper bound is $`1{,}937{,}770{,}342`$.

The [source map](milestone-02-first-order-inertia-map.md) gives the exact
declarations and premises for each step. The local-global type assertion,
the auxiliary quadratic relation and the trace-ideal lemma are inputs to
this derivation. This calculation records their numerical handoff.
