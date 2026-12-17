
from datasets import load_dataset

dataset = load_dataset(
    "bitext/Bitext-retail-ecommerce-llm-chatbot-training-dataset"
)

print(dataset)
print(dataset["train"].column_names)

df = dataset["train"].to_pandas()

print(df.head())
print(df.shape)

df.to_csv(
    "data/raw/customer_support.csv",
    index=False
)

print("Dataset downloaded successfully!")
