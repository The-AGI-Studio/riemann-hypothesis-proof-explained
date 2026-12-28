# Matched finite data through a square of theta lifts

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The same finite test can be read along two routes between a pair of unitary groups.
The comparison is a weighted sum of the two composites. Its scalar is $`\kappa/c`$.
Here $`c`$ comes from theta exchange and is nonzero, and $`\kappa`$ comes from testing
the real vector against the chosen edges. The triangle and the turns use this distinction
in different ways. This chapter derives audit rows 21–22 from the inputs listed below.
The [source map](milestone-18-matched-grid-map.md) gives exact declarations and page references.

## The exchange used in the square

Write $`A,A'`$ for the two intermediate hermitian spaces and $`U_1,U_2`$ for
the endpoints. Put $`W=U_1\oplus U_2`$ and write $`a,b,N`$ for the ranks of $`A,A',W`$.
All matrices at the finite level are over $`R=\mathcal O_E/\mathfrak m`$, where
$`\mathfrak m`$ is a nonzero split modulus with nonempty support and coprime to its
conjugate. The splitting $`\sigma:b\sqcup a\to N`$ assigns the complementary blocks
of the two intermediate spaces to the coordinates of $`W`$. An edge includes the
real polynomial and the input and output types of forms.

| Data | Condition and role |
| --- | --- |
| Ranks and signs | $`N=a+b`$, $`a=b+2t`$, $`t\ge0`$, $`q=\operatorname{neg}(W)=\operatorname{neg}(A)+\operatorname{neg}(A')`$. Exchange needs $`2q+2\le N\le 2\mu_\tau+2q`$ at every infinite place. |
| Four oriented edges | Above, $`(U_1,A)`$ has types $`e_1\to e`$ and $`(U_2,A)`$ has $`\bar e_2\to\bar e`$. Below, $`(A',U_1)`$ has $`\bar e'\to\bar e_1`$ and $`(A',U_2)`$ has $`e'\to e_2`$. This makes each composite a map of type $`e_1\to e_2`$. |
| Adelic characters | Write the upper pairs as $`(a_i,b_i)`$ and lower pairs as $`(b_i',a_i')`$, $`i=1,2`$. The two products of space characters along the $`U`$-ranks, and the two along the $`A,A'`$-ranks, all equal $`(\nu^{\rm bc})^{-1}`$. For a rank $`d`$, the space character of $`\alpha`$ is $`\alpha^{\rm bc}\upsilon^{-d}`$. |
| Finite characters | $`\nu`$ has the fixed weight $`\mu`$ and is tame exactly on the support $`S`$ of $`\mathfrak m`$. Its tame factors give $`\chi`$ on $`R^\times`$. Extend $`\chi`$ and its inverse by zero at nonunits. |
| Analytic inputs | Use the real-period, Fourier, normalized-line and common-vector chapters for the standard-data exchange, and [Step 27](c-standard-data-exchange.md) for its extension. Use polynomial growth with the primitive support, rapid decay of the two forms of cusp types, and the real edge averaging and Schwartz approximation cited in the map. The triangle also uses the injective Rallis lift on the base. |

Let $`x_k`$ be the last $`a`$ rows of $`k^{-1}`$ and $`y_k`$ the leading $`b`$
columns of $`k`$, for $`k\in\mathrm{GL}_N(R)`$ in the order of $`\sigma`$.
The exchange tests $`\Phi`$ on the $`x_k`$ and $`\Psi`$ on the $`y_k`$.
Their supports are the split-surjective rows and split-injective columns respectively
in the sense of matrices admitting a right or left inverse. Their values obey
$`\Phi(x_k)=\chi(\det k)\Psi(y_k)`$.

Here is a cut that enforces these two conditions with a single matrix $`B`$ of
size $`a\times b`$. Write $`x=(x_1,x_2)`$ and $`y=(y_1;y_2)`$ with $`x_2,y_1`$
square. For a function $`f`$ on the $`a\times b`$ matrices use

```math
\Phi(x)=\chi^{-1}(\det x_2) f(x_2^{-1}x_1),\qquad
 \Psi(y)=\chi^{-1}(\det y_1) f(-y_2y_1^{-1}),
 \tag{1}
```

each zero off its invertible square block. For $`x=x_k,y=y_k`$, the
complementary-minor identity says $`\det y_1=\det x_2\det k`$, so the two
unit cuts are equivalent. The relation $`xy=0`$ says the two arguments of
$`f`$ coincide. The character of the minor identity gives the matching
relation. In particular, for $`R=\mathbb F_5`$ and $`B=2`$, the
complement matrix $`k=\left(\begin{smallmatrix}1&0\\-2&1\end{smallmatrix}\right) \operatorname{diag}(2,3^{-1})`$ gives $`y=(2;-4)`$, $`x=3(2,1)`$ and
$`\det k=4`$. With $`\chi(2)=i`$, the two weights are $`i`$ and $`-i`$;
multiplying the column weight by $`\chi(4)=-1`$ gives the row weight.

Reduction from the semilocal integers at $`S`$ transports both cuts.
An invertible residue complement lifts to an integral matrix with unit determinant
in every local factor. Conversely, a nonzero lifted row value has primitive transpose,
and a nonzero lifted column value has an integral left inverse. A residue inverse lifts
to a one-sided inverse by correcting the product by an invertible matrix congruent
to the identity. This also handles a modulus with prime powers. There is one
idele output point for a given split component $`g_S`$ supported on $`S\cup\bar S`$:
its conjugate component is prescribed by the inverse transpose in the chosen frames.

| Character | Domain and use |
| --- | --- |
| $`\chi(t)`$ | Residue unit $`t`$ in (1) and the point-data covariance. |
| $`\chi_\nu(t)=\nu(t/\bar t)`$ | Semilocal field units viewed as ideles with value $`1`$ outside $`S`$. It reduces to $`\chi`$ on integral units. |
| $`\lambda(t)=\chi_\nu(t)\prod_{w\in S}\vert t_w\vert _w^{N/2}`$ | Semilocal section weight. The factor is present before restriction to units. The action is $`(\lambda(\det g_S)\Phi(\cdot g_S),\Psi(g_S^{-1}\cdot))`$. Both translated integrals read at $`g g_S`$ in split coordinates have the common covariance factor $`(\upsilon(\det g_S)\vert \det g_S\vert ^{1/2})^{-b}`$. |
| $`\gamma=\nu^{-1}\upsilon^{N/2}`$ | Norm-one adelic character on $`W`$. The product of the two splitting characters on the other spaces is $`\gamma`$, by the space-character condition. |
| $`\alpha(\det g)^{-1}`$ | Common multiplier on both kernels at the adelic $`W`$-point $`g`$ under the change $`(1,\gamma)\to(\alpha,\gamma\alpha^{-1})`$ on the two integrated groups. |

For example, with $`N=4`$ and a local uniformizer at residue order $`5`$, the
module factor in $`\lambda`$ is $`1/25`$; on a residue unit it is $`1`$.
In the semilocal problem the large integral factors through the column
member by integrated-group invariance. Subtract the small integral
times its standard-data scalar. The result is an equivariant linear map,
and its kernel contains the standard column associated to $`k=1`$ and an
integral left inverse. Stable generation fills the kernel with all matched
columns. The adjoint comparison flips the signs of $`A'`$, transposes
the finite datum between $`S`$ and $`\bar S`$, and scales it by the integral
norm-minus-one unit. The determinant factor $`\gamma(\det g)`$ cancels in
returning to $`(A',W)`$, and the unit-modulus factor is absorbed into $`c`$.
The two determinant twists in the last row of the table leave $`c`$ fixed.

The common-vector result supplies $`C_0>0`$ at rank $`N+2`$ since
$`1\le N/2-q\le\mu_\tau`$. Thus the standard exchange coefficient satisfies
$`C_1|c|^2=C_0 L_*(t)`$, where

```math
L_*(t)=\left(\prod_{w\in S}q_w\right)^{t^2}
          \prod_{j=1}^t |L^S(j,\nu)|^2.
```

The cited input gives $`L_*(t)>0`$ and $`L_*(0)=1`$.
For a nonempty tame family this forces $`C_1>0`$, $`c\ne0`$, and
$`|c|^2=C L_*(t)`$ with $`C=C_0/C_1`$. The real vector and $`C>0`$ are
chosen before the modulus and character. Each character and modulus has
its own $`c`$ for every admissible splitting character and matched datum.
An empty family makes that assertion vacuous.

## Compare the two composites

| Route | Finite datum | Composite |
| --- | --- | --- |
| Through $`A`$ | $`x`$ is $`a\times N`$, cut into columns $`x_1,x_2`$ in the order of $`U_1,U_2`$ | $`\Theta(x)`$ is lift with $`1_{x_1}`$, then transposed lift with $`1_{x_2}`$. |
| Through $`A'`$ | $`y`$ is $`N\times b`$, cut into rows $`y_1,y_2`$ in the same endpoint order | $`\Theta'(y)`$ is transposed lift with $`1_{y_1}`$, then lift with $`1_{y_2}`$. |

The two cuts in this table split the endpoint coordinates. The cuts in (1)
pick complementary intermediate blocks. They fit together because the
indicator of the whole $`x`$ or $`y`$ is the product of the two block
indicators, and the finite exchange compares the whole matrices, with exactly
the order $`\sigma`$. Away from the modulus each side uses its vacuum.
The same product holds for polynomials embedded in disjoint real coordinates.

Convert the four space-character products to products of norm-one characters.
Then $`a_1a_2=a_1'a_2'=\gamma`$ and $`b_1b_1'=b_2b_2'=\gamma`$.
Put $`\eta=b_1/b_2`$; then $`b_2\eta=b_1`$ and $`b_1'\eta=b_2'`$.
On the upper route the twist in passing from $`b_2`$ to $`b_1`$ divides the
second kernel by $`\eta(\det g_2)`$. On the lower route the change from
$`b_1'`$ to $`b_2'`$ multiplies the second kernel by that same factor.
Consequently on **each** route the product kernel is the combined kernel
times $`\eta(\det g_2)`$. For instance $`b_1=i,b_2=1,b_1'=-i,b_2'=1`$ at
one determinant gives $`\eta=i`$ in both equations. The inverse on the
target-character slot and the direct factor on the source-character slot
are what let the two products use the same test.

Fix a form $`f_1`$ on $`U_1`$ and pair the output with $`z`$ on $`U_2`$;
the inner product is conjugate-linear in $`z`$, so use $`f_2=\bar z`$
under the integral. The lower real vector is the polynomial product in the
two row blocks. Apply exchange with the upper real vector $`w`$ supplied
for that polynomial product. Evaluate at $`g_1\oplus g_2`$, multiply both
sides by $`f_1(g_1)f_2(g_2)\eta(\det g_2)`$, and integrate over
$`[U_1]\times[U_2]`$. The finite sum and the quotient integrations can
be interchanged. Where a coefficient of $`\Phi`$ is nonzero, $`x^{\mathsf T}`$
has a left inverse. Where a coefficient of $`\Psi`$ is nonzero, $`y`$
has one. The kernel bounds on precisely these supports, with rapid decay
of $`f_1,f_2`$ and the fixed Schwartz moments, yield absolute integrability.

The lower integral is the pairing of $`\Theta'(y)f_1`$ with $`z`$, with
the same quotient Haar as in the definition of the lifts. For the upper
integral, a polynomial real vector is a sum of products of polynomials in
the two column blocks. Each product gives two real averages of the
prescribed edges. Pairing them over $`[A]`$ yields one scalar multiple of
the prescribed pairing because averaging is in the real representations of
the fixed edge types. The multiplier for a polynomial is common to every
finite datum, twist and pair of forms. To pass to $`w`$, take polynomial
vectors approaching it in the required weighted moments. If one prescribed
pairing is nonzero, use that case to read the multiplier and take its limit.
The moment bound gives convergence in each other case, yielding the same
$`\kappa`$. If every prescribed pairing vanishes, the bounded functionals
vanish on every polynomial and hence on $`w`$; take $`\kappa=0`$.
The argument uses no division by $`\kappa`$.

The resulting equality for all $`f_1,z`$ is

```math
\sum_y\Psi(y)\Theta'(y)
       =\frac{\kappa}{c}\sum_x\Phi(x)\Theta(x).
 \tag{2}
```

For a change $`g_A x`$ of the upper datum the lifted finite point at $`A`$
translates the intermediate form and its inverse translation removes that
change in the composite. The two remaining phases give
$`(a_1a_2)^{-1}(\det \widetilde g_A)=\chi(\det g_A)`$ at the prescribed
integral lift. For $`y g_{A'}`$ the two translated maps use the matching
right action and the product $`(a_1'a_2')^{-1}`$, with the same residual
phase $`\chi(\det g_{A'})`$. This gives both transformation laws even
before taking the sum in (2). In particular, the lower action multiplies
on the right. With $`c=2i,\kappa=0`$, (2) forces the weighted lower sum to
vanish and still allows a nonzero upper sum.

## The triangle and its level weights

Use (1) with $`f=1_B`$ in (2) and apply a linear form to the operators.
Writing $`L`$ for the upper evaluation and $`L'`$ for the lower one, each
value on a graph frame occurs once for each of its ordered bases. In the
upper sum the factor $`\chi^{-1}(\det x_2)`$ cancels the covariance
$`\chi(\det x_2)`$, and both column factors cancel the same way. Thus

```math
|\mathrm{GL}_b(R)|\,L'\binom{1}{-B}
   =(\kappa/c)\,|\mathrm{GL}_a(R)|\,L(B,1).
 \tag{3}
```

The number of bases in rank $`d`$ over a field of order $`q_w`$ is
$`\prod_{h=0}^{d-1}(q_w^d-q_w^h)`$, by choosing independent columns in order.
Multiply these numbers over the local factors of $`R`$. For a factor of
length $`\ell_w`$ include the kernel of reduction, of order
$`q_w^{(\ell_w-1)d^2}`$. In rank zero the group has one element.

In the triangle square the kept nodes are $`(i,n+1)`$ and $`(i+1,n+1)`$,
and $`A=(i,n+2)`$, $`A'=(i+1,n)`$. The rank increases by one block of
size $`t-z`$ in each column, where $`z=0`$ is the twisted triangle and
$`z=1`$ is the untwisted triangle. The grid signs give equal total negative
counts on the two diagonals and $`2q+2\le N`$; the weight bound for the
quotient pair of index $`n+1`$ gives $`N\le2\mu_\tau+2q`$. On both
horizontal edges the lift character is the one of index $`i+n+1`$.
Together with the complementary edge character it gives the rank twist
of $`(\nu\vartheta^{\,n+1})^{-1}`$ where $`\nu`$ is that quotient-pair
character. For $`z=1`$ the twist in this formula is $`1`$.

Use the block permutation that puts the middle $`n+1`$ node before the
two outer blocks. In the notation of the finite calculation, let
$`p`$ be a datum on $`N_0\times M_0`$ matrices, and $`T`$ be the new block.
Define the next datum at $`\left(\begin{smallmatrix}u&s\\0&1_T\end{smallmatrix}\right)`$
as $`p(-u)/|R|^{|N_0||T|}`$, with zero elsewhere. In (3) take
$`B=(-y;0)`$ after the block permutation. On the upper side a unipotent
row operation of determinant $`1`$ removes $`s`$ from the graph frame.
The sum over $`s`$ cancels the denominator exactly, and $`u=-y`$.
The lower order is $`w_n=|\mathrm{GL}_{\operatorname{rk}(i+1,n)}(R)|`$;
the upper order is $`w_{n+2}=|\mathrm{GL}_{\operatorname{rk}(i,n+2)}(R)|`$.
For example the orders in ranks $`1,3`$ over $`\mathbb F_2`$ are $`1,168`$.
These are the relative principal-level indices, since reduction is onto
and the principal level is its kernel. The commutation in the formal
triangle uses $`1/\bar\beta=\kappa/c`$ with
$`\beta=\overline{c/\kappa}`$, and uses scalar zero when $`\kappa=0`$.

In the twisted triangle the reversed pairs use the two equal-rank
intermediate nodes, so the exchange product has $`t=0`$ there and
$`|c|^2=C`$. The rank $`t`$ of the inserted block still enters the Fourier
factor. For the unnormalized trace Fourier transform the free block
forces the opposite block of the transform variable to be zero. At the
remaining corner, if $`\psi`$ and $`\chi`$ are primitive, the matrix Gauss
sum has squared norm $`|R|^{|T|^2}`$. The free block contributes
$`|R|^{|N_0||T|}`$ to the amplitude. The square thus uses

```math
\gamma_F=\bigl(|R|^{|N_0||T|}\sum_d\chi(\det d)\psi(\operatorname{tr}d)\bigr)^{-1},
 \qquad |\gamma_F|^{-2}=|R|^{|T|(|T|+2|N_0|)}.
```

The two basis counts then have equal rank and cancel. This is the
transformed square with factor $`\gamma_F\kappa/c`$. Reversing a descent
uses the Fourier transform of the **conjugate** datum and the signed
transpose of the polynomial, with translation by the inverse reversal
scalar on the appropriate endpoint. Passing that translation through a
horizontal lift gives a unit-modulus character value. In the orientation
of the inner product in the source, the collected factor is
$`c_0(\gamma_F\kappa/c)\eta_{\rm shift}c_1`$, where $`c_0,c_1`$
are the descent and ascent conversion factors. Conjugating that displayed
inner-product equality conjugates the collected factor.

There is a further relative index at the last level $`J`$. Locally at
the twist places the flag subgroup has order
$`|\mathrm{GL}_r|\,|\mathrm{GL}_t|^m q_w^{\sum_{\ell=0}^{m-1}t(r+\ell t)}`$
because the blocks above the diagonal are free. Dividing the full group
order by that order, and comparing with the initial pair's Gram factor
$`\delta(\vartheta)`$, gives the last index in the form

```math
[K_0:J]=C_J(\mathrm{Nm}\,Q)^d
          \delta(\vartheta)^m\,\frac{w_m}{w_0w_1^m}.
```

The chosen-place factors enter $`C_J`$ and $`d`$ is fixed over twists.
The passage to the class inner product multiplies the chain inner product
by this index and the weight dimension. For $`r=t=1,m=2`$ over
$`\mathbb F_2`$ the flag has order $`2^{1+2}=8`$, so the local index is $`21`$.

## Turns and the nonzero cases

| Consumer | What the square supplies | Where nonzero enters |
| --- | --- | --- |
| Triangle commutation and its reversed square | Equation (3) and its Fourier version. The descent datum at $`n+1`$ is the next datum of the one at $`n`$. | Rallis injectivity for the initial lift and its base adjoint give an injective return to the next copy of the base. With a nonzero base vector, the chain commutation with $`\beta=0`$ would kill a nonzero returned vector under the injective shorter chain. This forces the ordinary commutation scalar nonzero in that branch. |
| Off-diagonal turn | Through $`A=(a+1,b+1)`$ and $`A'=(a,b)`$, the endpoints are $`(a,b+1),(a+1,b)`$ in the turn grid. The rank gap is $`2t`$; the inverse product of the two departing edge characters at $`A'`$ is the finite matching character. | The rest of both paths is fixed during the sum, so the arriving form and outgoing functional use the same preserved data. The line is empty and its Fourier sum has one term. The old period is $`(\kappa/c)`$ times the new. Only $`c`$ is a unit; $`\kappa`$ is absorbed into the proportionality at each real point and that proportionality may vanish. |
| Diagonal turn | The same square is read after the line reversal. The column transform uses $`\psi(\operatorname{tr}(v'v))`$, with $`\vert R\vert ^{\operatorname{rk}S_0}`$ possible column vectors for the kept space $`S_0`$. The line kernel gives $`c_{\rm line}`$ with $`\vert c_{\rm line}\vert ^2=\vert R\vert ^{-\operatorname{rk}S_0}`$, including the shifted finite scalar and the signed transpose of the real polynomial. | The old period is $`c_{\rm line}(\kappa/c)`$ times the transferred row period. The transferred denominator is the unit $`c/c_{\rm line}`$. The sum over the line can increase the datum bound by the column count, at most $`\vert R\vert ^{2n_m}`$ for the grid parameter $`n_m`$. The factor $`\kappa`$ again belongs to the possibly zero proportionality. |
| Determinant normalization | The assembled Gram scalar has modulus equal to the product of quotient ratios times a fixed norm power and a fixed constant. | Division by its value at the trivial twist uses a nonzero value there. If that value is zero, positivity of the Gram norm and injectivity of the trivial-twist chain force the target form space to be zero. The operator identity is then vacuous, and one may choose the scalar given by the nonnegative ratio product. |

As a turn check, take $`c=2i`$, $`c_{\rm line}=1/3`$, $`\kappa=4`$ and a new
period $`3`$. The old period is $`-2i`$, and $`4\cdot3/(c/c_{\rm line})`$
gives the same value. With $`\kappa=0`$ the old period vanishes while the
denominator remains a unit. These comparisons leave the peak and product-span
estimates for their own derivation.
