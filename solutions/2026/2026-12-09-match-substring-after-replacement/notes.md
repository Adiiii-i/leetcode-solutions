# 2301. Match Substring After Replacement

- **Difficulty:** Hard
- **Topics:** Array, Hash Table, String, String Matching
- **Link:** https://leetcode.com/problems/match-substring-after-replacement/
- **Solved:** 2026-12-09

### LeetCode #2301: Match Substring After Replacement (Hard)

- **Approach**: Represent the positions of each character in `s` as an `n`-bit bitmask (`pos_mask`), then build `match_mask[ch]` by OR-ing `pos_mask[ch]` with `pos_mask[new]` for every `ch -> new` rule in `mappings`. Reading from `pos_mask` (rather than `match_mask`) guarantees single-step replacements without transitive chaining. Maintain a bitmask `valid` of all candidate start indices `0 .. n - m`, and for each index `j` of `sub`, intersect `valid` with `match_mask[sub[j]] >> j` so bit `k` stays set iff `s[k + j]` can match `sub[j]`; returning early if `valid` becomes `0`.

- **Time Complexity**: $O\left((n + m + k) \cdot \lceil n / w \rceil\right)$, where $n = |s|$, $m = |\text{sub}|$, $k = |\text{mappings}|$, and $w$ is the machine word size (64 bits). Each of the $n$ characters in `s`, $k$ mappings, and $m$ characters in `sub` performs $O(\lceil n / w \rceil)$ word-level bitwise operations on Python arbitrary-precision integers.

- **Space Complexity**: $O(|\Sigma| \cdot \lceil n / w \rceil)$ words (or $O(|\Sigma| \cdot n)$ bits), where $|\Sigma|$ is the number of distinct characters appearing in `s` and `mappings`, to store `pos_mask`, `match_mask`, and `valid`.

- **Edge Cases**:
  - **Character in `sub` absent from `s` and `mappings`**: Because `pos_mask.copy()` preserves the `defaultdict(int)` factory, `match_mask[ch]` defaults to `0`, causing `valid` to become `0` and immediately return `False`.
  - **Exact length match (`n == m`)**: `valid` initializes to `(1 << 1) - 1 == 1`, correctly testing only the single alignment starting at index `0`.
  - **Chained or duplicate mappings (e.g., `a -> b` and `b -> c`)**: Duplicate mappings are idempotent under `|=`, and updating `match_mask[old]` using `pos_mask[new]` prevents invalid multi-step replacements (`a -> b -> c`). (Note: assumes `m <= n` per problem constraints, otherwise `1 << (n - m + 1)` would raise a negative shift count `ValueError`.)
