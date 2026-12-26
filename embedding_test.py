
import ollama

text = "How to protect my computer?"

result = ollama.embed(
    model="nomic-embed-text",
    input=text
)

vector = result.embeddings[0]

print("Original Text:")
print(text)

print("\nEmbedding Dimensions:")
print(len(vector))

print("\nFirst Five Numbers:")
print(vector[:5])
