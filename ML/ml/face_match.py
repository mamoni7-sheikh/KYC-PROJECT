from deepface import DeepFace

def compare_faces(img1_path, img2_path):
    try:
        result = DeepFace.verify(
            img1_path=img1_path,
            img2_path=img2_path,
            model_name="Facenet512",
            detector_backend="opencv",
            distance_metric="cosine",
            enforce_detection=False
        )

        # Convert DeepFace distance to confidence (0 to 1)
        if "verified" in result and result["verified"]:
            confidence = max(0.0, 1 - result["distance"])
        else:
            confidence = 0.0

        return float(confidence)

    except Exception as e:
        print("Face match error:", e)
        return 0.0
