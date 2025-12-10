import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh

def check_liveness(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print("❌ Could not load image:", image_path)
        return 0.0

    h, w = img.shape[:2]
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    with mp_face_mesh.FaceMesh(static_image_mode=True) as face_mesh:
        results = face_mesh.process(img_rgb)

        if not results.multi_face_landmarks:
            return 0.0

        face = results.multi_face_landmarks[0]

        # ----------- EAR (Eye Aspect Ratio) ----------
        def eye_aspect_ratio(indices):
            pts = np.array([
                [face.landmark[i].x * w, face.landmark[i].y * h]
                for i in indices
            ])

            p2_p6 = np.linalg.norm(pts[1] - pts[5])
            p3_p5 = np.linalg.norm(pts[2] - pts[4])
            p1_p4 = np.linalg.norm(pts[0] - pts[3])

            return (p2_p6 + p3_p5) / (2.0 * p1_p4)

        # Mediapipe eye landmark indices
        left_eye = [33, 160, 158, 133, 153, 144]
        right_eye = [263, 387, 385, 362, 380, 373]

        ear_left = eye_aspect_ratio(left_eye)
        ear_right = eye_aspect_ratio(right_eye)

        avg_ear = (ear_left + ear_right) / 2

        # EAR thresholds:  
        # - < 0.18 → flat/printed fake  
        # - 0.18–0.28 → normal  
        if avg_ear < 0.17:
            return 0.15  # fake-looking print

        # ----------- FACE GEOMETRY CHECK ----------
        nose = face.landmark[1]
        forehead = face.landmark[10]

        vertical_ratio = abs(nose.y - forehead.y)

        if vertical_ratio < 0.01:  
            return 0.25  # too flat → picture

        # ----------- BLUR CHECK (extra reliability) ----------
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.Laplacian(gray, cv2.CV_64F).var()

        if blur < 25:
            return 0.30  # low detail → printed

        # ----------- FINAL DYNAMIC CONFIDENCE ----------
        score = 0.40

        # EAR contribution
        score += min(0.3, (avg_ear - 0.17) * 2)

        # Blur contribution
        score += min(0.3, blur / 200)

        return round(min(score, 0.95), 2)
