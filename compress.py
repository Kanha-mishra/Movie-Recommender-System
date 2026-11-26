
import pickle
import gzip
import os

print("Loading similarity matrix...")

with open("similarity.pkl", "rb") as f:
    similarity = pickle.load(f)

print("Compressing file...")

with gzip.open("similarity.pkl.gz", "wb") as f:
    pickle.dump(similarity, f)

print("Compression completed!")

print("Original:", round(os.path.getsize("similarity.pkl") / 1048576, 2), "MB")
print("Compressed:", round(os.path.getsize("similarity.pkl.gz") / 1048576, 2), "MB")
