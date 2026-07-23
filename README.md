# A Counterexample to WOWII Conjecture 85

This repository gives a concrete counterexample to **Conjecture 85** from E. DeLaViña's *Written on the Wall II* collection.

The conjecture states that every finite simple connected graph $G$ satisfies

$$
\mathrm{tree}(G)
\ge
\left\lceil
\sqrt{1+2\min_{v\in V(G)}\mathrm{distEven}(v)}
\right\rceil,
$$

where:

- $\mathrm{tree}(G)$ is the maximum number of vertices in an induced tree of $G$;
- $\mathrm{distEven}(v)$ is the number of vertices at even distance from $v$;
- distance $0$ is even, so $v$ itself is included in $\mathrm{distEven}(v)$.

The graph

$$
G=C_4[K_4]
$$

violates the inequality. In fact,

$$
\mathrm{tree}(G)=3,
\qquad
\min_v\mathrm{distEven}(v)=5,
$$

while the proposed lower bound is

$$
\left\lceil\sqrt{1+2\cdot5}\right\rceil
=
\left\lceil\sqrt{11}\right\rceil
=4.
$$

Thus

$$
3=\mathrm{tree}(G)<4,
$$

and Conjecture 85 is false.

## Repository contents

| File | Description |
|---|---|
| [`conjecture85_counterexample.tex`](conjecture85_counterexample.tex) | Self-contained LaTeX proof note |
| [`conjecture85_counterexample.pdf`](conjecture85_counterexample.pdf) | Compiled PDF version of the proof |
| [`wowii_conjecture85_counterexample.py`](wowii_conjecture85_counterexample.py) | Exhaustive computational verifier for the 16-vertex graph |
| [`Makefile`](Makefile) | Convenience targets for verification, PDF building, and cleanup |

## The graph

Partition the vertex set into four clusters of size four:

$$
A_0=\lbrace 0,1,2,3\rbrace,\quad
A_1=\lbrace 4,5,6,7\rbrace,\quad
A_2=\lbrace 8,9,10,11\rbrace,\quad
A_3=\lbrace 12,13,14,15\rbrace.
$$

Construct $G$ by the following rules, with indices modulo $4$:

1. Each $A_i$ induces a clique $K_4$.
2. Every vertex of $A_i$ is adjacent to every vertex of $A_{i+1}$.
3. There are no edges between the opposite pairs $A_0,A_2$ and $A_1,A_3$.

Equivalently, replace each vertex of a four-cycle by a copy of $K_4$, replacing each cycle edge by a complete join. This is the lexicographic product $C_4[K_4]$.

The graph has $16$ vertices, $88$ edges, and degree $11$ at every vertex.

## Why the even-distance invariant equals 5

Fix a vertex $v\in A_i$. Its distances are:

- distance $0$: $v$ itself;
- distance $1$: the other three vertices of $A_i$, together with all eight vertices in $A_{i-1}\cup A_{i+1}$;
- distance $2$: the four vertices in the opposite cluster $A_{i+2}$.

The even-distance vertices are therefore exactly

$$
\lbrace v\rbrace\cup A_{i+2},
$$

so every vertex satisfies

$$
\mathrm{distEven}(v)=1+4=5.
$$

## Why the largest induced tree has order 3

Choosing one vertex from each of three consecutive clusters produces an induced path $P_3$, so $\mathrm{tree}(G)\ge3$.

For the reverse inequality, consider an induced tree with at least three vertices. It cannot contain two vertices $x,y$ from the same cluster:

- $x$ and $y$ are adjacent because that cluster is a clique;
- every vertex in either neighboring cluster is adjacent to both $x$ and $y$, and would create a triangle;
- vertices in the opposite cluster are adjacent to neither $x$ nor $y$, and connecting them to $x,y$ requires a vertex from a neighboring cluster, again creating a triangle.

Hence such an induced tree uses at most one vertex from each cluster. An induced subgraph using one vertex from all four clusters is exactly a $C_4$, not a tree. Therefore no induced tree has four vertices, and

$$
\mathrm{tree}(G)=3.
$$

## Infinite family

The same argument works for

$$
G_q=C_4[K_q]
\qquad(q\ge4).
$$

For every such $q$,

$$
\mathrm{tree}(G_q)=3,
\qquad
\min_v\mathrm{distEven}(v)=q+1,
$$

but

$$
\left\lceil\sqrt{1+2(q+1)}\right\rceil
=
\left\lceil\sqrt{2q+3}\right\rceil
\ge4.
$$

Thus $C_4[K_q]$ is a counterexample for every $q\ge4$.

## Computational verification

The Python script constructs $C_4[K_4]$, computes all-pairs shortest-path distances, and exhaustively checks every vertex subset to find the maximum induced-tree order.

Run it with:

```bash
python3 wowii_conjecture85_counterexample.py
```

Expected output:

```text
vertices: 16
edges: 88
clusters: [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11), (12, 13, 14, 15)]
distEven values: [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
minimum distEven: 5
largest induced tree size: 3
induced-tree witness: (0, 4, 8)
Conjecture 85 lower bound: 4
counterexample verified: True
```

## Building the PDF

Run the verifier and compile the paper together with:

```bash
make
```

Or compile only the PDF with `latexmk`:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error conjecture85_counterexample.tex
```

Or using `pdflatex` directly:

```bash
pdflatex -interaction=nonstopmode -halt-on-error conjecture85_counterexample.tex
pdflatex -interaction=nonstopmode -halt-on-error conjecture85_counterexample.tex
```

## Source

- E. DeLaViña, *Written on the Wall II: Conjectures of Graffiti.pc*, Conjecture 85: <http://cms.dt.uh.edu/faculty/delavinae/research/wowII/all.html#conj85>
- Formal Conjectures transcription: <https://github.com/google-deepmind/formal-conjectures/pull/3796>

## Scope note

This disproof uses the convention in the WOWII formalization that distance $0$ is even and that $v$ itself is counted by $\mathrm{distEven}(v)$. Under that convention, the displayed graph gives a strict numerical violation. Under a convention that excludes $v$ itself, the same construction with $C_4[K_5]$ still gives $\mathrm{tree}(G)=3<4$.
