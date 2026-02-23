from django.contrib.gis.geoip2 import GeoIP2
from django.shortcuts import render
from rest_framework import views, status
from rest_framework.response import Response
from streamlit.runtime.state.common import GENERATED_ELEMENT_ID_PREFIX

from .serializers import GripSerializers
import joblib
import os
from django.conf import settings

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (4).pkl')
model_path = os.path.join(settings.BASE_DIR, 'rf_model.pkl')

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

cap_shapes = ['c', 'f', 'k', 's', 'x']
cap_surfaces = ['g', 's', 'y']
cap_color = ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
odor = ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y']
gill_color = ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']
stalk_root = ['c', 'e', 'r']
stalk_surface_above_ring = ['k', 's', 'y']
stalk_surface_below_ring = ['k', 's', 'y']
stalk_color_above_ring = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
stalk_color_below_ring = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
veil_color = ['o', 'w', 'y']
ring_number = ['o', 't']
ring_type = ['f', 'l', 'n', 'p']
spore_print_color = ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']
population = ['c', 'n', 's', 'v', 'y']
habitat = ['g', 'l', 'm', 'p', 'u', 'w']

class GripPredict(views.APIView):
    def post(self, request):
        serializer = GripSerializers(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            new_cap_shape = data.get('cap_shape')
            cap_shape1or_0 = [1 if new_cap_shape == i else 0 for i in cap_shapes]

            new_cap_surface = data.get('cap_surface')
            cap_surface1or_0 = [1 if new_cap_surface == i else 0 for i in cap_surfaces]

            new_cap_color = data.get('cap_color')
            cap_color1or_0 = [1 if new_cap_color == i else 0 for i in cap_color]

            new_bruises = data.get('bruises')
            bruises1or_0 = [1 if new_bruises == 't' else 0]

            new_odor = data.get('odor')
            odor1or_0 = [1 if new_odor == i else 0 for i in odor]

            new_gill_attachment = data.get('gill_attachment')
            gill_attachment1or_0 = [1 if new_gill_attachment == 'f' else 0]

            new_gill_spacing = data.get('gill_spacing')
            gill_spacing1or_0 = [1 if new_gill_spacing == 'w' else 0]

            new_gill_size = data.get('gill_size')
            gill_size1or_0 = [1 if new_gill_size == 'n' else 0]

            new_gill_color = data.get('gill_color')
            gill_color1or_0 = [1 if new_gill_color == i else 0 for i in gill_color]

            new_stalk_shape = data.get('stalk_shape')
            stalk_shape1or_0 = [1 if new_stalk_shape == 't' else 0]

            new_stalk_root = data.get('stalk_root')
            stalk_root1or_0 = [1 if new_stalk_root == i else 0 for i in stalk_root]

            new_stalk_surface_above_ring = data.get('stalk_surface_above_ring')
            stalk_surface_above_ring1or_0 = [1 if new_stalk_surface_above_ring == i else 0 for i in stalk_surface_above_ring]

            new_stalk_surface_below_ring = data.get('stalk_surface_below_ring')
            stalk_surface_below_ring1or_0 = [1 if new_stalk_surface_below_ring == i else 0 for i in stalk_surface_below_ring]

            new_stalk_color_above_ring = data.get('stalk_color_above_ring')
            stalk_color_above_ring1or_0 = [1 if new_stalk_color_above_ring == i else 0 for i in stalk_color_above_ring]

            new_stalk_color_below_ring = data.get('stalk_color_below_ring')
            stalk_color_below_ring1or_0 = [1 if new_stalk_color_below_ring == i else 0 for i in stalk_color_below_ring]

            new_veil_color = data.get('veil_color')
            veil_color1or_0 = [1 if new_veil_color == i else 0 for i in veil_color]

            new_ring_number = data.get('ring_number')
            ring_number1or_0 = [1 if new_ring_number == i else 0 for i in ring_number]

            new_ring_type = data.get('ring_type')
            ring_type1or_0 = [1 if new_ring_type == i else 0 for i in ring_type]

            new_spore_print_color = data.get('spore_print_color')
            spore_print_color1or_0 = [1 if new_spore_print_color == i else 0 for i in spore_print_color]

            new_population = data.get('population')
            population1or_0 = [1 if new_population == i else 0 for i in population]

            new_habitat = data.get('habitat')
            habitat1or_0 = [1 if new_habitat == i else 0 for i in habitat]

            features = ([] + cap_shape1or_0 + cap_surface1or_0 + cap_color1or_0 + bruises1or_0
                        + odor1or_0 + gill_attachment1or_0 + gill_spacing1or_0 + gill_size1or_0
                        + gill_color1or_0 + stalk_shape1or_0 + stalk_root1or_0 + stalk_surface_above_ring1or_0
                        + stalk_surface_below_ring1or_0 + stalk_color_above_ring1or_0 + stalk_color_below_ring1or_0
                        + veil_color1or_0 + ring_number1or_0 + ring_type1or_0 + spore_print_color1or_0
                        + population1or_0 + habitat1or_0)
            scaled_data = scaler.transform([features])
            proba = model.predict_proba(scaled_data)[0]
            probability = float(proba[1])
            if probability > 0.5:
                grip_label = 'Yes'
            else:
                grip_label = 'No'
            return Response({'Poisonous': grip_label, 'Probability': round(probability, 2)}, status.HTTP_200_OK)
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)