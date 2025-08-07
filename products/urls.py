from django.urls import path
from .views import  *

urlpatterns = [
    path('', bag_list),
    # path('', BagListAPIView.as_view()),
    # path('', BagListGenericAPIView.as_view()),
]
