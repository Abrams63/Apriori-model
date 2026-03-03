import pandas as pd
from apyori import apriori
import os

# Load the dataset

df = pd.read_csv('data/bread basket.csv')

transactions = df.groupby('Transaction')['Item'].apply(list).tolist()

rules = apriori(transactions, min_support=0.01, min_confidence=0.2, min_lift=3, min_length=2)

results = list(rules)

# Create results directory if it doesn't exist
os.makedirs('results', exist_ok=True)
output_path = os.path.join('results', 'rules.txt')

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
