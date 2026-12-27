
import numpy as np
import torch

from PIL import Image
from transformers import CLIPProcessor, CLIPModel


# --------------------------------------------------
# STEP 1: Load the pretrained CLIP model
# --------------------------------------------------

MODEL_NAME = "openai/clip-vit-base-patch32"

model = CLIPModel.from_pretrained(MODEL_NAME)
processor = CLIPProcessor.from_pretrained(MODEL_NAME)

model.eval()


# --------------------------------------------------
# STEP 2: Load and convert image into NumPy array
# --------------------------------------------------

def load_image(image_path):

    image = Image.open(image_path).convert("RGB")

    # Convert image into NumPy array
    image_array = np.array(image)

    print("Image shape:", image_array.shape)
    print("Image data type:", image_array.dtype)

    return image


# --------------------------------------------------
# STEP 3: Convert image into semantic embedding
# --------------------------------------------------

def generate_image_embedding(image):

    # Preprocess image for CLIP
    inputs = processor(
        images=image,
        return_tensors="pt"
    )

    # Extract visual features
    with torch.no_grad():

        vision_outputs = model.vision_model(
            pixel_values=inputs["pixel_values"]
        )

        # Extract pooled features
        pooled_output = vision_outputs.pooler_output

        # Project features into CLIP embedding space
        image_features = model.visual_projection(
            pooled_output
        )

    # Convert PyTorch tensor into NumPy array
    embedding = image_features.detach().cpu().numpy()

    # Normalize embedding
    embedding = embedding / np.linalg.norm(
        embedding,
        axis=1,
        keepdims=True
    )

    return embedding[0]


# --------------------------------------------------
# STEP 4: Calculate cosine similarity using NumPy
# --------------------------------------------------

def cosine_similarity(vector1, vector2):

    dot_product = np.dot(vector1, vector2)

    norm1 = np.linalg.norm(vector1)
    norm2 = np.linalg.norm(vector2)

    similarity = dot_product / (norm1 * norm2)

    return similarity


# --------------------------------------------------
# STEP 5: Load two images
# --------------------------------------------------

image1 = load_image("images/dog3.jpeg")

image2 = load_image("images/cat2.jpeg")


# --------------------------------------------------
# STEP 6: Generate embeddings
# --------------------------------------------------

embedding1 = generate_image_embedding(image1)

embedding2 = generate_image_embedding(image2)


print("\nEmbedding 1 shape:", embedding1.shape)
print("Embedding 2 shape:", embedding2.shape)


# --------------------------------------------------
# STEP 7: Calculate semantic similarity
# --------------------------------------------------

similarity_score = cosine_similarity(
    embedding1,
    embedding2
)

print("\nCosine Similarity:", similarity_score)


# --------------------------------------------------
# STEP 8: Interpret the result
# --------------------------------------------------

print("\nSimilarity Result:")

if similarity_score > 0.90:

    print("Very High Semantic Similarity")

elif similarity_score > 0.75:

    print("medium to High Semantic Similarity")

elif similarity_score > 0.50:

    print("Moderate Semantic Similarity")

else:

    print("Low Semantic Similarity")
