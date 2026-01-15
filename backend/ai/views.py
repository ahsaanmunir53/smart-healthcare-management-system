from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import joblib
import os
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')

class PredictAPIView(APIView):
    """Accepts JSON with keys: age, fever, cough, short_breath, lab_marker"""
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        data = request.data
        try:
            age = float(data.get('age'))
            fever = int(data.get('fever', 0))
            cough = int(data.get('cough', 0))
            short_breath = int(data.get('short_breath', 0))
            lab_marker = float(data.get('lab_marker', 0.0))
        except Exception as e:
            return Response({'error': 'Invalid input format', 'details': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        if not os.path.exists(MODEL_PATH):
            return Response({'error': 'Model not trained yet. Run ai/train.py'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        model = joblib.load(MODEL_PATH)
        X = np.array([[age, fever, cough, short_breath, lab_marker]])
        pred_prob = model.predict_proba(X)[0, 1]
        pred = int(model.predict(X)[0])
        return Response({'prediction': pred, 'probability': float(pred_prob)})
