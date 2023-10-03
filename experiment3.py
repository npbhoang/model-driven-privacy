import matplotlib.pyplot as plt
import pandas as pd

# List of CSV files
csv_files = ["jacqueline_hipaa", "flask_hipaa"]

# Read data from CSV files
for f in csv_files:
    df = pd.read_csv(f'case_studies/output/{f}/report.csv')
    df = df.groupby(['sc', 'u', 'n'])['t'].mean().reset_index()
    plt.plot(df['n'], df['t'], label=f)

plt.xlabel("Number of patients")
plt.ylabel("Performance (s)")

plt.legend()

# Show the graph
plt.savefig('experiment3b.pdf')
