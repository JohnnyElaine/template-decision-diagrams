To keep the input and output distinct, let us label the nodes of the **read-only input Decision Tree** with letters (`A`–`G`), and the newly constructed nodes in **`tdd.node_store`** with numbers (`Node 0`, `Node 1`, ...). Solid lines (`0`) represent the `true` branch, and dashed lines (`1`) represent the `false` branch.

### Initial State (Before `dt2dd` Starts)

The original 7-node Decision Tree sits untouched in memory, while the new `TDD` starts completely empty:

```text
INPUT DECISION TREE (Read-Only)          NEW TDD (tdd.node_store)
                                         
         [A] x[1] <= 20                  (empty)
           0/        \1
           /          \                  tdd.root = None
    [B] x[2] <= 40   [E] x[2] <= 40
      0/      \1       0/      \1
    [C]      [D]     [F]      [G]
   [mist]   [off]   [mist]   [off]

```

---

### Step 1: Post-Order Descent to Leaf `C` (`[mist]`)

`build_rec` starts at `A`, pauses to visit `B`, and pauses again to visit `C`. Since `C` is a leaf, it calls `find_or_add("['mist']", {})`. The cache is empty, so **`Node 0`** is created.

```text
INPUT DT (Cursor at C)                   NEW TDD (tdd.node_store)

         [A] x[1] <= 20                  Cache: { 0: ['mist'] }
           0/        \1
           /          \                  (Node 0: ['mist'])
    [B] x[2] <= 40   [E] x[2] <= 40
      0/      \1       0/      \1
  ->[C]      [D]     [F]      [G]
   [mist]   [off]   [mist]   [off]

```

---

### Step 2: Visit Leaf `D` (`[off]`)

Control returns to `B`, which now recurses into its `false` child `D`. `D` calls `find_or_add("['off']", {})`. Not in cache, so **`Node 1`** is created.

```text
INPUT DT (Cursor at D)                   NEW TDD (tdd.node_store)

         [A] x[1] <= 20                  Cache: { 0: ['mist'],
           0/        \1                           1: ['off'] }
           /          \
    [B] x[2] <= 40   [E] x[2] <= 40      (Node 0: ['mist'])   (Node 1: ['off'])
      0/      \1       0/      \1
    [C]    ->[D]     [F]      [G]
   [mist]   [off]   [mist]   [off]

```

---

### Step 3: Step Back Up to `B` (`x[2] <= 40`)

Both children of `B` have returned their canonical pointers (`n0 = Node 0`, `n1 = Node 1`). `B` calls `find_or_add("x[2] <= 40", {0: Node 0, 1: Node 1})`:

1. **Cache check:** No existing node has `"x[2] <= 40"` with `{0: Node 0, 1: Node 1}`.
2. **Essentiality check:** `set([Node 0, Node 1])` has **2** distinct children, so the test matters.
3. **Result:** Creates **`Node 2`** and returns it up to `A`.

```text
INPUT DT (Cursor at B)                   NEW TDD (tdd.node_store)

         [A] x[1] <= 20                  Cache: { 0: ['mist'],
           0/        \1                           1: ['off'],
           /          \                           2: x[2]<=40 -> {0:0, 1:1} }
  ->[B] x[2] <= 40   [E] x[2] <= 40
      0/      \1       0/      \1              (Node 2: x[2] <= 40)
    [C]      [D]     [F]      [G]                 0/            \1
   [mist]   [off]   [mist]   [off]                v              v
                                           (Node 0: [mist])  (Node 1: [off])

```

---

### Step 4: Descend Into `A`'s Right Subtree (`F` and `G`) — Leaf Cache Hits

`build_rec(A)` now recurses right into `E`, which visits `F` and `G`:

* At `F` (`['mist']`): `find_or_add` scans `node_store` $\to$ **Cache Hit!** Returns existing **`Node 0`**.
* At `G` (`['off']`): `find_or_add` scans `node_store` $\to$ **Cache Hit!** Returns existing **`Node 1`**.

```text
INPUT DT (Visited F, then G)             NEW TDD (tdd.node_store unchanged)

         [A] x[1] <= 20                  Cache: { 0: ['mist'],
           0/        \1                           1: ['off'],
           /          \                           2: x[2]<=40 -> {0:0, 1:1} }
    [B] x[2] <= 40   [E] x[2] <= 40
      0/      \1       0/      \1              (Node 2: x[2] <= 40)
    [C]      [D]   ->[F]    ->[G]                 0/            \1
   [mist]   [off]   [mist]   [off]                v              v
                                           (Node 0: [mist])  (Node 1: [off])

```

---

### Step 5: Step Back Up to `E` (`x[2] <= 40`) — Subtree Merging

Both children of `E` have returned (`n0 = Node 0`, `n1 = Node 1`). `E` calls `find_or_add("x[2] <= 40", {0: Node 0, 1: Node 1})`:

* **Cache check:** Scans `node_store` and finds **`Node 2`**, which already has the exact same label (`"x[2] <= 40"`) and identical child pointers (`{0: Node 0, 1: Node 1}`).
* **Result:** No new node is allocated; **`Node 2`** is returned directly to `A` (merging `B` and `E` into one shared subgraph).



```text
INPUT DT (Cursor at E)                   NEW TDD (Both B and E map to Node 2)

         [A] x[1] <= 20                  Cache: { 0: ['mist'],
           0/        \1                           1: ['off'],
           /          \                           2: x[2]<=40 -> {0:0, 1:1} }
    [B] x[2] <= 40 ->[E] x[2] <= 40
      0/      \1       0/      \1              (Node 2: x[2] <= 40)
    [C]      [D]     [F]      [G]                 0/            \1
   [mist]   [off]   [mist]   [off]                v              v
                                           (Node 0: [mist])  (Node 1: [off])

```

---

### Step 6: Step Back Up to Root `A` (`x[1] <= 20`) — Redundant Test Elimination

Both branches of `A` have now returned the **exact same node pointer**: `n0 = Node 2` and `n1 = Node 2`. `A` calls `find_or_add("x[1] <= 20", {0: Node 2, 1: Node 2})`:

1. **Cache check:** `"x[1] <= 20"` is not in `node_store`.
2. **Essentiality check:** `cs = set({0: Node 2, 1: Node 2}.values()) = {Node 2}` $\to$ `len(cs) == 1`.
3. **Result:** Because `true` and `false` both lead to `Node 2`, the predicate `x[1] <= 20` is irrelevant. `find_or_add` skips creating a node for `A` and returns **`Node 2`** directly as `tdd.root`.



```text
ORIGINAL DT (7 Nodes)                    FINAL REDUCED DD (3 Nodes)

         [A] x[1] <= 20                  tdd.root
           0/        \1                     |
           /          \                     v
    [B] x[2] <= 40   [E] x[2] <= 40      (Node 2: x[2] <= 40)
      0/      \1       0/      \1           0/            \1
    [C]      [D]     [F]      [G]           v              v
   [mist]   [off]   [mist]   [off]   (Node 0: [mist])  (Node 1: [off])

```

Because every child was already reduced before its parent was evaluated, the entire 7-node tree collapsed into a 3-node reduced DD in one single bottom-up pass.

Would you like to see a similar step-by-step visual trace for **Phase 2 (`iso2template`)**, showing what happens when two subtrees *cannot* merge in Phase 1 because their leaves differ?
