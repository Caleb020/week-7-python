# Additional advanced visualizations using seaborn
print("\n🎨 Additional Advanced Visualizations using Seaborn")

# Create a boxplot to show distribution by species
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
sns.boxplot(data=df, x='species', y='petal length (cm)')
plt.title('Petal Length Distribution by Species')
plt.xticks(rotation=45)

plt.subplot(2, 2, 2)
sns.violinplot(data=df, x='species', y='sepal width (cm)')
plt.title('Sepal Width Distribution by Species')
plt.xticks(rotation=45)

plt.subplot(2, 2, 3)
# Correlation heatmap
numeric_df = df.select_dtypes(include=[np.number])
correlation_matrix = numeric_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap of Numerical Features')

plt.subplot(2, 2, 4)
# Pairplot to show relationships between all variables
sns.scatterplot(data=df, x='sepal length (cm)', y='petal width (cm)', hue='species', s=80)
plt.title('Sepal Length vs Petal Width by Species')

plt.tight_layout()
plt.show()

# Final summary
print("\n" + "="*60)
print("📊 ANALYSIS SUMMARY")
print("="*60)
print(f"Dataset: Iris Flower Dataset")
print(f"Total samples: {len(df)}")
print(f"Number of species: {df['species'].nunique()}")
print(f"Species distribution:")
print(df['species'].value_counts())
print(f"\nKey Insights:")
print("- Setosa species are clearly distinguishable by their small petals")
print("- Virginica has the largest floral measurements")
print("- Strong correlation exists between petal length and width")
print("- Species show distinct clustering in multivariate space")
