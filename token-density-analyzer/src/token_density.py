import pandas as pd

print("Program started")

# Load file
df = pd.read_csv("../data/sample_tokens.csv")
print("File loaded")

# Process data
result = df.groupby("file_name").agg(
    total_tokens=("token", "count"),
    total_lines=("line_number", "nunique")
).reset_index()

# Calculate density
result["token_density"] = result["total_tokens"] / result["total_lines"]

# Apply condition
THRESHOLD = 3
result["Is_Token_Heavy"] = result["token_density"] > THRESHOLD

# Print output
print("Final Output:")
print(result)
result.to_csv("../data/output.csv", index=False)
print("Output saved to data/output.csv")