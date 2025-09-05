import streamlit as st
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model

# Load model
model = load_model("model_rcat_dog.h5")

# Preprocess uploaded image
def preprocess_image(img_file):
    img = image.load_img(img_file, target_size=(64, 64))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Predict and return label + confidence
def predict_image(img_file):
    processed_img = preprocess_image(img_file)
    prediction = model.predict(processed_img)[0][0]
    label = "Dog" if prediction >= 0.5 else "Cat"
    confidence = prediction if prediction >= 0.5 else 1 - prediction
    return label, confidence

# Streamlit UI
st.set_page_config(page_title="Cat vs Dog Classifier", page_icon="🐾") 
st.title("🐶🐱 Cat vs Dog Classifier")
st.markdown("Upload an image of a cat or dog, and let the model do the guessing!")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True, width="stretch")
    label, confidence = predict_image(uploaded_file)

    st.success(f"### Prediction: **{label}**")
    st.info(f"Confidence: **{confidence * 100:.2f}%**")
    
    if confidence < 0.65:
        st.warning("⚠️ Low confidence — the model may be unsure about this prediction.")

    # Footer
    st.markdown("---")
    st.markdown("Made with Streamlit by Romeena")