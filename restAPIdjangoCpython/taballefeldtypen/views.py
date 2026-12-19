from django.shortcuts import render
from . import tftserializers
from .models import Taballefeldtypen
from rest_framework import generics,status
from django.http import HttpRequest
from rest_framework.response import Response

# Create your views here.
class TaballefeldtypenView(generics.GenericAPIView):
    serializer_class=tftserializers.TftSerializer
    queryset=Taballefeldtypen.objects.all()

    def get(self,request:HttpRequest):
        """get all taballefeldtypen """
        taballefeldtypen_liste=Taballefeldtypen.objects.all()
        serializer=self.serializer_class(instance=taballefeldtypen_liste,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)

    def post(self,request:HttpRequest):
        """Create a tftliste send POST """
        data=request.data
        serializer=self.serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                status=status.HTTP_201_CREATED,
                data=serializer.data
            )

        return Response(
            status=status.HTTP_400_BAD_REQUEST,
            #status=status.HHTTP_200_OK,
            data={"postform": data, "errors": serializer.errors}
        )


class TabftdatensatzView(generics.GenericAPIView):
    serializer_class=tftserializers.TftSerializer

    def get(self,request:HttpRequest,id):
        """Get a Datensatz by id """
        tft=Taballefeldtypen.objects.get(pk=id)
        serializer=self.serializer_class(instance=tft)
        return Response(status=status.HTTP_200_OK,data=serializer.data)

    def put(self,request:HttpRequest,id):
        """Update a Datensatz by id"""
        tft=Taballefeldtypen.objects.get(pk=id)
        if tft is not None:
            serializer=self.serializer_class(instance=tft,data=request.data)

            if serializer.is_valid():
                serializer.save()
                return Response(status=status.HTTP_200_OK,data=serializer.data)
            else:
                return Response(status=status.HTTP_404_NOT_FOUND,data={"message":"Resource Not Found"})
        return Response(status=status.HTTP_404_NOT_FOUND, data=serializer.errors)    
        #return Response(status=status.HTTP_400_BAD_REQUEST,data=serializer.errors)

    def delete(self,request:HttpRequest,id):
        """Delete a table item by id"""
        satz_to_delete=Taballefeldtypen.objects.get(pk=id)
        satz_to_delete.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def patch(self,request:HttpRequest,id):
        """Update a Datensatz by id"""
        tft=Taballefeldtypen.objects.get(pk=id)
        if tft is not None:
            serializer=self.serializer_class(instance=tft,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(status=status.HTTP_200_OK,data=serializer.data)
            else:
                return Response(status=status.HTTP_400_BAD_REQUEST,data={"message":"serializer.is_valid false","error":serializer.errors})
        return Response(status=status.HTTP_404_NOT_FOUND, data={"message":"Datensatz nicht in DB"})
