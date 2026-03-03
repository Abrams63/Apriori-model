import pandas as pd
from apyori import apriori
import os

# Market_Basket_Optimisation.csv has no header, so header=None
df = pd.read_csv('data/Market_Basket_Optimisation.csv', header=None)

transactions = []
for i in range(len(df)):
    transactions.append([str(df.values[i, j]) for j in range(len(df.columns)) if str(df.values[i, j]) != 'nan'])

rules = apriori(transactions, min_support=0.003, min_confidence=0.2, min_lift=3, min_length=2)

results = list(rules)

# Create results directory if it doesn't exist
os.makedirs('results', exist_ok=True)
output_path = os.path.join('results', 'market_basket_rules.txt')

with open(output_path, 'w', encoding='utf-8') as f:
    msg = f"Number of rules found: {len(results)}"
    print(msg)
    f.write(msg + '\n')
    
    for result in results:
        items = [x for x in result.items]
        line = f"Rule: {items} -> Support: {result.support:.4f}"
        print(line)
        f.write(line + '\n')
        for rule in result.ordered_statistics:
            sub_line = f"  {list(rule.items_base)} -> {list(rule.items_add)} (Conf: {rule.confidence:.4f}, Lift: {rule.lift:.4f})"
            print(sub_line)
            f.write(sub_line + '\n')

print(f"\nRules have been saved to {output_path}")
