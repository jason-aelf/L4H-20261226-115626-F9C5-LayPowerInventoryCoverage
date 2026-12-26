# Does every positive integer occur in Damon Lay’s inventory of powers

## Original statement

Does every positive integer $k$ occur at some index $n\ge0$ in Damon Lay’s sequence that counts powers of successive bases and restarts without writing a zero?

## Source or original work

Damon Lay raised the question in his original entry. Michael S. Branicky contributed a program and extended the table.

## Definitions and assumptions

Begin with $a(0)=1$ and base $b=1$. For the entire list $x_0,\ldots,x_n$ already written, count the indices $i$ such that $x_i=b^e$ for some integer $e\ge1$. Each position counts once, including each occurrence of $1$ when $b=1$. If the count is positive, append it and move to $b+1$. If it is zero, append nothing and restart at base $1$ with the list unchanged. Each new entry is available at the very next count.

[Portal preparation and Lean input](lean/preparation/portal-publication/README.md)

## Original paper

Damon Lay on the inventory of powers

https://raw.githubusercontent.com/oeis/oeisdata/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A362/A362372.seq

Paper 6b2f1cddfe0c2a492dda9e93 / 5 / root

SHA-256: a4bd29375f5ab6c33ab7bad0ee9867e85ff64d8ebdc7e40ee5b4b8e585c87e3c

Damon Lay, OEIS A362372, revision forty two, lines five through nine, inventory rule and final question in the comments.

%N A362372 Inventory of powers. Initialize the sequence with '1'. Then record the number of powers of 1 thus far, then do the same for powers of 2 (2, 4, 8, ...), powers of 3, etc. When the count is zero, do not record a zero; rather start the inventory again with the powers of 1.
%C A362372 A variant of the inventory sequence, A342585.
%C A362372 The graph exhibits sharp jumps followed by a rapid decline forming a periodic hockey stick pattern. Larger-scale, near-linear structures also appear.
%C A362372 Periodic patterns in the relative frequency of any given number also are present. For example, perform a rolling count of the number of times 2 appears in the previous 40 entries.
%C A362372 Open question: will all positive integers appear in the sequence?
