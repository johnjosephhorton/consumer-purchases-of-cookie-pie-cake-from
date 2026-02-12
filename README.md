# Conjoint Analysis Report: Grocery Store Bakery Cookie Preferences

*Generated: 2026-02-12*

## Executive Summary

This study used Choice-Based Conjoint (CBC) analysis to understand how consumers trade off key attributes when purchasing cookies from the bakery section of a grocery store. Five LLM-simulated consumer segments each evaluated 8 choice tasks across 4 design versions, yielding 158 choice observations. Production method was the most important attribute overall (28.9%), followed closely by price (27.1%), ingredient quality (21.0%), appearance (17.5%), and packaging (5.5%). Consumers strongly preferred hand-crafted cookies (+0.356 utility), lower prices ($4.99: +0.381), and cookies without artificial colors or preservatives (+0.259). Segment-level analysis revealed dramatic heterogeneity: budget shoppers weighted price at 68.7% importance while foodies weighted production method at 67.3%, and occasion buyers weighted appearance at 54.3%.

**Optimal product configuration:** Hand-crafted in small batches, $4.99, no artificial colors/preservatives, elaborately decorated, in a branded or premium gift-style box.

## Study Design

### Attributes and Levels

| Attribute | Levels |
|-----------|--------|
| Price | $4.99, $8.99, $14.99 |
| Appearance | Plain/simple, Decorated, Elaborately decorated |
| Production Method | Mass-produced, Hand-crafted in small batches |
| Ingredients | Contains artificial colors/preservatives, No artificial colors/preservatives |
| Packaging | Basic clear wrap, Branded box, Premium gift-style box |

### Design Parameters

| Parameter | Value |
|-----------|-------|
| Method | Choice-Based Conjoint (CBC) |
| Tasks per respondent | 8 |
| Profiles per task | 3 |
| Design versions | 4 |
| Include "None" option | No |
| Total unique profiles | 108 |
| Total choice observations | 158 |

### Example Choice Tasks

> **Choice Task 1 (Version 1):**
>
> | Attribute | Option A | Option B | Option C |
> |-----------|----------|----------|----------|
> | Price | $14.99 | $8.99 | $4.99 |
> | Appearance | Decorated | Elaborately decorated | Elaborately decorated |
> | Production Method | Hand-crafted in small batches | Mass-produced | Mass-produced |
> | Ingredients | No artificial colors/preservatives | No artificial colors/preservatives | Contains artificial colors/preservatives |
> | Packaging | Premium gift-style box | Premium gift-style box | Premium gift-style box |
>
> *Which option would you choose?*

> **Choice Task 4 (Version 2):**
>
> | Attribute | Option A | Option B | Option C |
> |-----------|----------|----------|----------|
> | Price | $4.99 | $8.99 | $14.99 |
> | Appearance | Plain/simple | Elaborately decorated | Decorated |
> | Production Method | Hand-crafted in small batches | Hand-crafted in small batches | Mass-produced |
> | Ingredients | No artificial colors/preservatives | No artificial colors/preservatives | No artificial colors/preservatives |
> | Packaging | Branded box | Branded box | Premium gift-style box |
>
> *Which option would you choose?*

### Respondent Segments

| Segment | Persona Description |
|---------|-------------------|
| Budget Family | You are a budget-conscious family shopper. You are price-sensitive, buying groceries for a family of 4. You shop weekly and value getting the most quantity for your money. |
| Health Conscious | You are a health-conscious shopper. You read labels carefully and avoid artificial ingredients. You are willing to pay a premium for 'clean' products with natural ingredients. |
| Convenience | You are a convenience shopper. You tend to grab items quickly without spending too much time deliberating. You are influenced by attractive packaging and appearance. You have a moderate budget. |
| Foodie | You are a foodie and quality seeker. You value artisan and hand-crafted products. You are willing to pay a premium for superior taste and craftsmanship. You appreciate attention to detail. |
| Occasion | You are an occasion buyer. You are purchasing cookies for an event or party. You care a lot about presentation and how the cookies will look. You are less price-sensitive since this is a special occasion. |

**Total respondents:** 5 segments x 4 design versions = 20 response sets (158 choice observations after excluding failed runs)

## Methodology

### Choice-Based Conjoint Analysis

Choice-Based Conjoint (CBC) is a stated-preference methodology where respondents evaluate sets of product profiles defined by multiple attributes and choose their preferred option. By observing which attribute combinations are chosen, we estimate the relative value (part-worth utility) each attribute level contributes to overall preference.

### Experimental Design

The experimental design was generated using a randomized search algorithm that optimizes for:
- **Level balance:** Each attribute level appears approximately equally often
- **Minimum attribute differences:** Profiles within each choice task differ on at least 2 attributes
- **Position debiasing:** Profile presentation order is shuffled across design versions

### Utility Estimation

Part-worth utilities are computed using a counting-based approach:

```
utility(level) = log(choice_share / expected_share)
```

Where `choice_share` is the proportion of times a level was present in the chosen profile, and `expected_share` is 1/(number of levels). Utilities are zero-centered within each attribute.

**Attribute importance** is computed as the range of utilities within an attribute divided by the sum of all ranges:

```
importance(attr) = range(attr_utilities) / sum(all_ranges) x 100
```

### LLM Agent Simulation

Respondents in this study are simulated using large language model (LLM) agents, each assigned a distinct persona. Each agent independently evaluates the choice tasks based on its persona characteristics. This approach enables rapid, cost-effective preference estimation, though results should be validated against human respondent data for high-stakes decisions.

## Design Quality

### Position Bias

![Position Bias Check](images/position_bias_chart.png)

Option A was chosen 36.1% of the time, Option B 31.0%, and Option C 32.9%. There is a mild positional bias toward Option A (the first-listed option), which is common in LLM-based conjoint studies. The deviation from the expected 33.3% is modest (within ~3 percentage points) and unlikely to materially distort the utility estimates.

### Design Balance

| Version | Balance Score |
|---------|--------------|
| 1 | 0.750 |
| 2 | 0.500 |
| 3 | 0.833 |
| 4 | 0.917 |

Balance scores measure how evenly attribute levels are distributed across choice tasks within each version (higher is better, 1.0 is perfect). Versions 3 and 4 achieved strong balance (>0.83), while Version 2 had the weakest balance at 0.50. Across all four versions combined, the overall design provides adequate level coverage.

## Overall Results

### Attribute Importance

![Attribute Importance](images/importance_chart.png)

| Attribute | Importance (%) |
|-----------|---------------|
| Production Method | 28.9 |
| Price | 27.1 |
| Ingredients | 21.0 |
| Appearance | 17.5 |
| Packaging | 5.5 |

Production method and price together account for 56% of overall preference, making them the two dominant drivers of bakery cookie choice. Ingredient quality (natural vs. artificial) is the third most important factor at 21%. Appearance matters moderately (17.5%), while packaging style has relatively little influence on choice (5.5%), suggesting that how cookies are packaged matters far less than how they are made and what they cost.

### Part-Worth Utilities

![Part-Worth Utilities](images/utilities_chart.png)

#### Production Method (28.9%)

| Level | Utility |
|-------|---------|
| Hand-crafted in small batches | +0.356 |
| Mass-produced | -0.356 |

Hand-crafted cookies carry a strong positive utility, while mass-produced cookies carry an equally strong negative utility. The total utility swing of 0.712 between these two levels is the largest of any attribute, indicating that the "hand-crafted" signal is a powerful differentiator in the bakery aisle.

#### Price (27.1%)

| Level | Utility |
|-------|---------|
| $4.99 | +0.381 |
| $8.99 | -0.095 |
| $14.99 | -0.286 |

Lower prices are strongly preferred, with $4.99 yielding the highest utility of any single attribute level in the study. The drop from $4.99 to $8.99 (0.476 utility difference) is much steeper than from $8.99 to $14.99 (0.191 difference), suggesting diminishing price sensitivity at higher price points.

#### Ingredients (21.0%)

| Level | Utility |
|-------|---------|
| No artificial colors/preservatives | +0.259 |
| Contains artificial colors/preservatives | -0.259 |

Consumers clearly prefer cookies without artificial colors or preservatives. The utility swing of 0.518 is substantial, though smaller than for production method or price.

#### Appearance (17.5%)

| Level | Utility |
|-------|---------|
| Elaborately decorated | +0.149 |
| Decorated | +0.132 |
| Plain/simple | -0.282 |

Plain cookies are strongly penalized, while both decorated and elaborately decorated options carry similar positive utilities. Interestingly, the marginal benefit of going from "decorated" to "elaborately decorated" is small (+0.017), suggesting that any level of decoration substantially outperforms plain, but incremental elaboration adds little.

#### Packaging (5.5%)

| Level | Utility |
|-------|---------|
| Branded box | +0.045 |
| Premium gift-style box | +0.045 |
| Basic clear wrap | -0.091 |

Packaging has the smallest influence on choice. Both branded boxes and premium gift-style boxes are equally preferred over basic clear wrap, but the magnitude of the effect is small.

### Optimal Product Configuration

Based on the highest part-worth utility for each attribute:

| Attribute | Optimal Level | Utility |
|-----------|--------------|---------|
| Price | $4.99 | +0.381 |
| Production Method | Hand-crafted in small batches | +0.356 |
| Ingredients | No artificial colors/preservatives | +0.259 |
| Appearance | Elaborately decorated | +0.149 |
| Packaging | Branded box (or Premium gift-style box) | +0.045 |

**Total utility of optimal configuration:** +1.190

## Price Sensitivity

![Price Sensitivity](images/price_sensitivity_chart.png)

The price-utility curve shows a monotonically decreasing relationship: as price increases, utility falls. However, the relationship is notably non-linear. The utility drop from $4.99 to $8.99 is 0.476 — more than twice the drop from $8.99 to $14.99 (0.191). This suggests that crossing from the "value" to "mid" price tier has a much larger impact on choice than moving from "mid" to "premium." For a bakery manager, this implies that pricing at $8.99 vs. $14.99 is a less consequential decision than the jump from $4.99 to $8.99.

## Segment Analysis

### Importance Comparison Across Segments

![Segment Importance Heatmap](images/segment_heatmap.png)

The heatmap reveals striking heterogeneity across consumer segments. Budget family shoppers are dominated almost entirely by price (68.7%), while foodies care overwhelmingly about production method (67.3%). Health-conscious shoppers weight ingredients at 57.3%, and occasion buyers weight appearance at 54.3%. Convenience shoppers show the most balanced profile, with price (41.5%) and appearance (37.9%) both being major drivers. Notably, ingredients have zero importance for both convenience and occasion shoppers.

### Per-Segment Utilities

#### Budget Family: You are a budget-conscious family shopper. You are price-sensitive, buying groceries for a family of 4. You shop weekly and value getting the most quantity for your money.

**Top priorities:** Price (68.7%), Packaging (10.6%), Ingredients (9.9%)

| Attribute | Importance (%) |
|-----------|---------------|
| Price | 68.7 |
| Packaging | 10.6 |
| Ingredients | 9.9 |
| Appearance | 7.5 |
| Production Method | 3.3 |

**Optimal product for this segment:**

| Attribute | Preferred Level | Utility |
|-----------|----------------|---------|
| Price | $4.99 | +1.046 |
| Appearance | Decorated | +0.125 |
| Ingredients | No artificial colors/preservatives | +0.190 |
| Packaging | Basic clear wrap (or Branded box) | +0.135 |
| Production Method | Hand-crafted in small batches | +0.063 |

Budget family shoppers are price-dominant to an extreme degree — price alone accounts for nearly 69% of their decision. They actually prefer basic or branded packaging over premium gift boxes, consistent with a value orientation where fancy packaging may signal "expensive."

#### Health Conscious: You are a health-conscious shopper. You read labels carefully and avoid artificial ingredients. You are willing to pay a premium for 'clean' products with natural ingredients.

**Top priorities:** Ingredients (57.3%), Packaging (14.4%), Production Method (11.8%)

| Attribute | Importance (%) |
|-----------|---------------|
| Ingredients | 57.3 |
| Packaging | 14.4 |
| Production Method | 11.8 |
| Appearance | 9.5 |
| Price | 6.9 |

**Optimal product for this segment:**

| Attribute | Preferred Level | Utility |
|-----------|----------------|---------|
| Ingredients | No artificial colors/preservatives | +1.684 |
| Packaging | Branded box | +0.395 |
| Production Method | Hand-crafted in small batches | +0.347 |
| Appearance | Plain/simple | +0.373 |
| Price | $4.99 | +0.196 |

Health-conscious shoppers show the strongest single-attribute preference in the entire study: "no artificial colors/preservatives" has a utility of +1.684, dwarfing all other effects. Remarkably, they prefer plain/simple appearance over decorated options, possibly associating decoration with artificial additives. Price is nearly irrelevant to this segment (6.9%).

#### Convenience: You are a convenience shopper. You tend to grab items quickly without spending too much time deliberating. You are influenced by attractive packaging and appearance. You have a moderate budget.

**Top priorities:** Price (41.5%), Appearance (37.9%), Packaging (15.1%)

| Attribute | Importance (%) |
|-----------|---------------|
| Price | 41.5 |
| Appearance | 37.9 |
| Production Method | 5.5 |
| Ingredients | 0.0 |
| Packaging | 15.1 |

**Optimal product for this segment:**

| Attribute | Preferred Level | Utility |
|-----------|----------------|---------|
| Price | $4.99 | +0.899 |
| Appearance | Decorated | +0.694 |
| Packaging | Premium gift-style box | +0.462 |
| Production Method | Hand-crafted in small batches | +0.126 |
| Ingredients | (no preference) | 0.000 |

Convenience shoppers make decisions based on visual appeal and price. Ingredients have literally zero importance to this segment — whether cookies contain artificial colors and preservatives has no effect on their choice. They are drawn to decorated cookies in premium packaging, making them the segment most responsive to visual merchandising.

#### Foodie: You are a foodie and quality seeker. You value artisan and hand-crafted products. You are willing to pay a premium for superior taste and craftsmanship. You appreciate attention to detail.

**Top priorities:** Production Method (67.3%), Ingredients (16.1%), Price/Packaging (7.1% each)

| Attribute | Importance (%) |
|-----------|---------------|
| Production Method | 67.3 |
| Ingredients | 16.1 |
| Price | 7.1 |
| Packaging | 7.1 |
| Appearance | 2.4 |

**Optimal product for this segment:**

| Attribute | Preferred Level | Utility |
|-----------|----------------|---------|
| Production Method | Hand-crafted in small batches | +1.354 |
| Ingredients | No artificial colors/preservatives | +0.323 |
| Price | $14.99 | +0.125 |
| Packaging | Branded box | +0.125 |
| Appearance | Plain/simple (or Elaborately decorated) | +0.032 |

Foodies overwhelmingly value the artisan signal — "hand-crafted in small batches" has a utility of +1.354, the second-highest single-level utility in the study. Strikingly, foodies have a slight preference for the highest price ($14.99), suggesting a premium-price-as-quality-signal effect. Appearance barely matters (2.4%) — foodies judge by provenance, not decoration.

#### Occasion: You are an occasion buyer. You are purchasing cookies for an event or party. You care a lot about presentation and how the cookies will look. You are less price-sensitive since this is a special occasion.

**Top priorities:** Appearance (54.3%), Packaging (17.1%), Production Method (13.4%)

| Attribute | Importance (%) |
|-----------|---------------|
| Appearance | 54.3 |
| Packaging | 17.1 |
| Production Method | 13.4 |
| Price | 10.0 |
| Ingredients | 5.2 |

**Optimal product for this segment:**

| Attribute | Preferred Level | Utility |
|-----------|----------------|---------|
| Appearance | Elaborately decorated | +1.046 |
| Packaging | Premium gift-style box | +0.467 |
| Production Method | Hand-crafted in small batches | +0.323 |
| Price | $14.99 | +0.218 |
| Ingredients | Contains artificial colors/preservatives | +0.126 |

Occasion buyers care most about how cookies look (54.3%) and how they are packaged (17.1%). Like foodies, they slightly prefer higher prices, likely because premium pricing signals quality for gift-giving contexts. Notably, this is the only segment that slightly prefers cookies *with* artificial colors/preservatives (+0.126), perhaps because artificial colors enable more vivid, visually striking decorations for parties.

## Key Findings

**1. Production method is the single most important attribute, but the story is nuanced.** Across all segments, whether cookies are "hand-crafted in small batches" or "mass-produced" is the top driver of preference at 28.9% importance. However, this aggregate finding masks dramatic heterogeneity: foodies weight it at 67.3% while budget shoppers weight it at only 3.3%. The "hand-crafted" label functions as a quality heuristic that resonates powerfully with quality-oriented consumers but barely registers with price-sensitive ones.

**2. Price sensitivity is steep but non-linear.** Price is the second most important attribute overall (27.1%), and $4.99 cookies have the highest single-level utility in the study (+0.381). The utility drop from $4.99 to $8.99 is 2.5 times larger than from $8.99 to $14.99, indicating a psychological "value threshold" near the $5 mark. For grocery bakery managers, this suggests that pricing below $5 is a powerful lever, while the difference between $9 and $15 is less consequential.

**3. "No artificial" is a hygiene factor for some segments and irrelevant for others.** Ingredient naturalness accounts for 21% of overall preference, but its importance ranges from 57.3% (health-conscious) to 0% (convenience). Health-conscious shoppers exhibit the strongest single-level preference in the entire study: "no artificial colors/preservatives" has a utility of +1.684, far exceeding any other attribute-level combination. This suggests that for health-conscious consumers, artificial ingredients are a near-disqualifying defect.

**4. Decoration provides diminishing returns.** While plain cookies are strongly penalized (-0.282), the difference between "decorated" (+0.132) and "elaborately decorated" (+0.149) is negligible. The practical implication is that any level of decoration substantially improves appeal, but investing in elaborate decoration yields minimal incremental benefit for most consumers. The exception is occasion buyers, for whom elaborate decoration is the single most valued feature (+1.046).

**5. Each segment has a dramatically different "ideal cookie."** The optimal product varies radically by segment: budget shoppers want cheap, decorated cookies in basic packaging; health-conscious shoppers want natural, hand-crafted, plain cookies regardless of price; foodies want hand-crafted cookies at premium prices; and occasion buyers want elaborately decorated cookies in premium gift boxes. No single product configuration optimally serves all segments, suggesting a multi-SKU strategy is needed.

**6. Packaging is the least important attribute overall but matters for specific use cases.** At 5.5% overall importance, packaging has minimal influence on the average purchase decision. However, for occasion buyers (17.1%) and convenience shoppers (15.1%), packaging plays a more meaningful role. Premium gift-style packaging resonates with occasion buyers, while convenience shoppers respond to visual cues that make the product "grab-and-go" attractive.

## Limitations

1. **LLM agent simulation:** Respondents are AI agents, not human consumers. Preferences may not perfectly reflect real-world purchase behavior. Results should be validated with human respondent studies before making high-stakes business decisions.

2. **Sample size:** With 4 design versions and 5 agent segments, the effective sample size is 20 response sets (158 choice observations after excluding 2 failed runs). Larger samples would increase confidence in utility estimates, particularly for segment-level analysis where each segment has only 30-32 observations.

3. **Ecological validity:** Choice tasks present simplified attribute descriptions. Real purchase decisions involve additional factors (brand loyalty, shelf placement, availability, flavor, freshness perception) not captured here.

4. **Counting-based utilities:** The utility estimation uses a simple counting method rather than hierarchical Bayes or mixed logit. This may underestimate heterogeneity within segments.

5. **Attribute independence:** The model assumes attributes contribute independently to utility. Interaction effects (e.g., hand-crafted cookies being expected to cost more, or decorated cookies being associated with artificial colors) are not estimated but may be meaningful in practice.

## Files Generated

| File | Description |
|------|-------------|
| [report.md](report.md) | This report in Markdown format |
| [report.html](report.html) | Styled HTML version of this report |
| [utilities.json](utilities.json) | Part-worth utilities and importance weights |
| [utilities.csv](utilities.csv) | Utilities in tabular format |
| [segment_analysis.json](segment_analysis.json) | Per-segment utility estimates |
| [importance_chart.png](importance_chart.png) | Attribute importance bar chart |
| [utilities_chart.png](utilities_chart.png) | Part-worth utilities by attribute |
| [position_bias_chart.png](position_bias_chart.png) | Position bias check |
| [price_sensitivity_chart.png](price_sensitivity_chart.png) | Price-utility curve |
| [segment_heatmap.png](segment_heatmap.png) | Cross-segment importance comparison |


---

## Reproducibility

This study was conducted using [Expected Parrot EDSL](https://docs.expectedparrot.com/).

### Results on Expected Parrot

The full results object is available on Expected Parrot:

- **URL:** [https://www.expectedparrot.com/content/28acd63a-423c-4f4b-8122-7980ec16687a](https://www.expectedparrot.com/content/28acd63a-423c-4f4b-8122-7980ec16687a)
- **UUID:** `28acd63a-423c-4f4b-8122-7980ec16687a`

### Pull the Results

```python
from edsl import Results

results = Results.pull("28acd63a-423c-4f4b-8122-7980ec16687a")
df = results.to_pandas()
```

### Study Code

The full study code is available in the [`study/`](study/) directory, including:
- EDSL component definitions (survey, agents, models, scenarios)
- Results runner script
- Makefile for reproducibility
- Experimental design specification

### License

This study and its artifacts are released under the [MIT License](LICENSE).

---

*Generated with [Expected Parrot EDSL](https://docs.expectedparrot.com/)*
