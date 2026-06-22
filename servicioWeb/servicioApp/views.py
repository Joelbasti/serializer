from django.http import Http404
from django.shortcuts import render

from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.

#################Views Basados en funciones
from rest_framework import status, generics, filters
from rest_framework.authentication import BasicAuthentication
from rest_framework.decorators import api_view
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissions
from rest_framework.response import Response
from rest_framework.views import APIView

from servicioApp.models import Student
from servicioApp.serializers import StudentSerializer


"""
@api_view(['GET', 'POST'])  # el decorador muestra que verbos http maneja la funcion
def student_list(request):  # Las funciones que no requieren PK
    if request.method == "GET":  # leer global
        students = Student.objects.all()  # queryset
        serializer = StudentSerializer(students, many=True)  # serializacion
        return Response(serializer.data, status=status.HTTP_200_OK)  # aqui renderizamos a JSON

    elif request.method == "POST":  # crear recurso
        serializer = StudentSerializer(data=request.data)  # "user" envia info en JSON - deserializacion
        if serializer.is_valid():  # siempre que hay deserializacion debe haber validacion
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def student_detail(request, id):  # las funciones que SI requieren PK
    try:
        student = Student.objects.get(pk=id)

    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = StudentSerializer(student)  # no necesito many=True xq es 1 solo objeto
        return Response(serializer.data, status=status.HTTP_200_OK)  # no es necesario poner el status aqui

    if request.method == "PUT":
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "DELETE":
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""


############### VIEWS BASADOS EN CLASES ####################################
"""
class StudentList(APIView):  # class que maneja lo que no usa PK

    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():  # siempre que hay deserializacion debe haber validacion
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetail(APIView):  # lo que SI usa pk

    def get_object(self, id):
        try:
            return Student.objects.get(pk=id)
        except Student.DoesNotExist:
            raise Http404

    def get(self, request, id):  # leer unitario
        student = self.get_object(id)
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        student = self.get_object(id)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        student = self.get_object(id)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""

############### VIEWS BASADOS EN CLASES: MIXINS ####################################

"""
class StudentList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class StudentDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin,
                    generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)


"""

####################### GENERIC VIEWS #############################################
class StudentPagination(PageNumberPagination):
    page_size = 2

class StudentList(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    pagination_class = StudentPagination
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['name','score','subject']
    #filter_backends =[filters.SearchFilter] # filtra un boton de busquedad
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['id']
   # filter_backends = [filters.OrderingFilter]
    ordering_fields = ['id','name','score']
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated,DjangoModelPermissions]


class StudentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer




