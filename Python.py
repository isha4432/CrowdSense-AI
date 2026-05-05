area = frame.shape[0] * frame.shape[1]
density = count / area

if density > 0.0005:
    print("⚠️ High Crowd Density Alert!")