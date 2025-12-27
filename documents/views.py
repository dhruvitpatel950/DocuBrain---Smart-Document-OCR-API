from rest_framework import status,viewsets
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer
from .tasks import process_document
from .parser import extract_info
from rest_framework.decorators import action

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().order_by('-uploaded_at')
    serializer_class = DocumentSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data =request.data)
        serializer.is_valid(raise_exception = True)
        self.perform_create(serializer)

        process_document.delay(serializer.instance.id)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @action(detail=True, methods=['get'])
    def status(self, request, pk=None):
        """
        GET /api/documents/{id}/status/
        Lightweight endpoint for frontend polling.
        """
        doc = self.get_object()
        return Response({
            "id": doc.id,
            "status": doc.status,
            "is_ready": doc.status in ['completed', 'failed']
        })

    @action(detail=True, methods=['get'])
    def result(self, request, pk=None):
        """
        GET /api/documents/{id}/result/
        Returns the final extracted data.
        """
        doc = self.get_object()
        
        if doc.status != 'completed':
            return Response(
                {"error": "Document is not ready yet. Current status: " + doc.status},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response({
            "id": doc.id,
            "status": doc.status,
            "structured_data": doc.structured_data,  # The JSON brain
            "raw_text": doc.raw_text                 # The raw OCR
        })    


