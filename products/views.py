from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin
from .models import Bag
from .serializers import BagSerializer

@api_view(['GET'])
def bag_list(request):
    search = request.GET.get('search', '')
    bags = Bag.objects.filter(name__icontains=search)

    paginator = PageNumberPagination()
    paginator.page_size = 2
    result_page = paginator.paginate_queryset(bags, request)
    serializer = BagSerializer(result_page, many=True)

    return paginator.get_paginated_response(serializer.data)

# class BagListAPIView(APIView):
#     def get(self, request):
#         search = request.GET.get('search', '')
#         bags = Bag.objects.filter(name__icontains=search)
#
#         paginator = PageNumberPagination()
#         paginator.page_size = 2
#         result_page = paginator.paginate_queryset(bags, request)
#         serializer = BagSerializer(result_page, many=True)
#
#         return paginator.get_paginated_response(serializer.data)


# class BagListGenericAPIView(GenericAPIView, ListModelMixin):
#     serializer_class = BagSerializer
#     pagination_class = PageNumberPagination
#
#     def get_queryset(self):
#         search = self.request.GET.get('search', '')
#         return Bag.objects.filter(name__icontains=search)
#
#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)
