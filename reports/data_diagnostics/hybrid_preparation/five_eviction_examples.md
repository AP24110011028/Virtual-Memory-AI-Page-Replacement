# Five recency-related eviction examples

Each example was selected from archived post-decision diagnostics where LRU's causal recency choice had a farther actual reuse than the GRU choice. Actual reuse and OPT are shown only for offline explanation.

## Example 1: GCC at 16 frames

At source step **850080**, page **251689** caused a replacement. GRU evicted **206768** (predicted distance 471.95, actual reuse 204). LRU would evict **213103** (actual reuse 12691). OPT chose **104591** (actual reuse 149921). This is evidence that the GRU overestimated a nearer-use page; it is not an online use of future data.

## Example 2: GCC at 32 frames

At source step **850287**, page **201792** caused a replacement. GRU evicted **204206** (predicted distance 726.56, actual reuse 35). LRU would evict **213103** (actual reuse 12484). OPT chose **213358** (actual reuse 149714). This is evidence that the GRU overestimated a nearer-use page; it is not an online use of future data.

## Example 3: GCC at 64 frames

At source step **850639**, page **199772** caused a replacement. GRU evicted **196988** (predicted distance 5126.51, actual reuse 5). LRU would evict **213103** (actual reuse 12132). OPT chose **104591** (actual reuse 149362). This is evidence that the GRU overestimated a nearer-use page; it is not an online use of future data.

## Example 4: SWIM at 16 frames

At source step **850804**, page **139741** caused a replacement. GRU evicted **81298** (predicted distance 155.56, actual reuse 11). LRU would evict **194621** (actual reuse 263). OPT chose **168031** (actual reuse 149197). This is evidence that the GRU overestimated a nearer-use page; it is not an online use of future data.

## Example 5: SWIM at 4 frames

At source step **850846**, page **102591** caused a replacement. GRU evicted **65711** (predicted distance 179.38, actual reuse 4). LRU would evict **102575** (actual reuse 8). OPT chose **113739** (actual reuse 149155). This is evidence that the GRU overestimated a nearer-use page; it is not an online use of future data.

