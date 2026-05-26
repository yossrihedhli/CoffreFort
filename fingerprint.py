import cv2
import numpy as np
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def load_fingerprint(image_path):
    """Load fingerprint image in grayscale"""
    img = cv2.imread(image_path, 0)
    if img is None:
        raise ValueError("Fingerprint image not found")
    return img


def extract_features(image):
    """Extract ORB features from fingerprint image"""
    orb = cv2.ORB_create()
    keypoints, descriptors = orb.detectAndCompute(image, None)

    if descriptors is None:
        raise ValueError("No fingerprint features detected")

    return descriptors.tobytes()


def generate_salt():
    """Generate random salt"""
    return np.random.bytes(16)


def fingerprint_to_key(image_path, salt):
    """Convert fingerprint image to encryption key"""
    image = load_fingerprint(image_path)
    features = extract_features(image)

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )

    key = kdf.derive(features)
    return key