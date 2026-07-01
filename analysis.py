import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency

# ── Load data ──────────────────────────────────────────────
df = pd.read_csv("data/marketing_AB.csv")

# ── Clean: drop useless column ─────────────────────────────
df = df.drop(columns=['Unnamed: 0'])

# ══════════════════════════════════════════════════════════
# STEP 4 — CONVERSION RATE PER GROUP
# ══════════════════════════════════════════════════════════
conversion = df.groupby('test group')['converted'].agg(['sum', 'count'])
conversion.columns = ['converted', 'total']
conversion['conversion_rate'] = (conversion['converted'] / conversion['total'] * 100).round(2)
print("═" * 45)
print("CONVERSION RATE BY GROUP")
print("═" * 45)
print(conversion)

# ══════════════════════════════════════════════════════════
# STEP 5 — VISUALIZATIONS
# ══════════════════════════════════════════════════════════

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Marketing A/B Test Analysis', fontsize=16, fontweight='bold')

# Chart 1: Conversion Rate Bar Chart
axes[0].bar(conversion.index, conversion['conversion_rate'],
            color=['#2196F3', '#FF9800'], edgecolor='black', width=0.5)
axes[0].set_title('Conversion Rate by Group')
axes[0].set_xlabel('Test Group')
axes[0].set_ylabel('Conversion Rate (%)')
for i, v in enumerate(conversion['conversion_rate']):
    axes[0].text(i, v + 0.05, f'{v}%', ha='center', fontweight='bold')

# Chart 2: Group Size Comparison
axes[1].bar(conversion.index, conversion['total'],
            color=['#2196F3', '#FF9800'], edgecolor='black', width=0.5)
axes[1].set_title('Group Size Comparison')
axes[1].set_xlabel('Test Group')
axes[1].set_ylabel('Number of Users')
for i, v in enumerate(conversion['total']):
    axes[1].text(i, v + 1000, f'{v:,}', ha='center', fontweight='bold')

# Chart 3: Conversion by Day of Week
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_conv = df.groupby('most ads day')['converted'].mean() * 100
day_conv = day_conv.reindex(day_order)
axes[2].bar(day_conv.index, day_conv.values, color='#4CAF50', edgecolor='black')
axes[2].set_title('Conversion Rate by Day of Week')
axes[2].set_xlabel('Day')
axes[2].set_ylabel('Conversion Rate (%)')
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('conversion_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("\n✅ Chart saved as conversion_analysis.png")

# ══════════════════════════════════════════════════════════
# STEP 6 — CHI-SQUARE STATISTICAL TEST
# ══════════════════════════════════════════════════════════

# Build contingency table
ad_converted     = conversion.loc['ad', 'converted']
ad_not           = conversion.loc['ad', 'total'] - ad_converted
psa_converted    = conversion.loc['psa', 'converted']
psa_not          = conversion.loc['psa', 'total'] - psa_converted

contingency_table = [
    [ad_converted, ad_not],
    [psa_converted, psa_not]
]

chi2, p_value, dof, expected = chi2_contingency(contingency_table)

print("\n" + "═" * 45)
print("CHI-SQUARE TEST RESULTS")
print("═" * 45)
print(f"Chi-square statistic : {chi2:.4f}")
print(f"P-value              : {p_value:.6f}")
print(f"Degrees of freedom   : {dof}")

# ══════════════════════════════════════════════════════════
# STEP 7 — CONCLUSION
# ══════════════════════════════════════════════════════════
print("\n" + "═" * 45)
print("CONCLUSION")
print("═" * 45)
if p_value < 0.05:
    print(f"✅ Result is STATISTICALLY SIGNIFICANT (p = {p_value:.6f})")
    print("   The ad group converts at a different rate than the psa group.")
    print("   This difference is NOT due to random chance.")
else:
    print(f"❌ Result is NOT significant (p = {p_value:.6f})")
    print("   No meaningful difference found between groups.")

ad_rate  = conversion.loc['ad', 'conversion_rate']
psa_rate = conversion.loc['psa', 'conversion_rate']
lift     = ((ad_rate - psa_rate) / psa_rate * 100).round(2)
print(f"\n   Ad group conversion rate  : {ad_rate}%")
print(f"   PSA group conversion rate : {psa_rate}%")
print(f"   Lift from showing ads     : {lift}%")