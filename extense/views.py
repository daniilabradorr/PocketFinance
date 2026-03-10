from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Extense, CategoryExtense
from .serializers import ExpenseSerializer, CategoryExpenseSerializer

# --- VISTAS PARA CATEGORÍAS ---

class CategoryListCreateAPI(generics.ListCreateAPIView):
    """Listar SOLO mis categorías y crear nuevas vinculadas a mí."""
    serializer_class = CategoryExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Filtramos para que el listado sea privado por usuario
        return CategoryExtense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Al crear una categoría, se le asigna automáticamente el dueño
        serializer.save(user=self.request.user)

class CategoryDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    """Ver, editar o borrar SOLO una categoría que me pertenezca."""
    serializer_class = CategoryExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # FILTRO DE SEGURIDAD: 
        # Si Daniel intenta editar la categoría ID 5 y no es suya, 
        # Django devolverá 404 aunque la categoría exista en la DB.
        return CategoryExtense.objects.filter(user=self.request.user)


# --- VISTAS PARA GASTOS (EXPENSES) ---

class ExpenseListCreateAPI(generics.ListCreateAPIView):
    """Listar gastos del usuario y crear uno nuevo."""
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Filtramos para que Daniel solo vea sus propios gastos
        return Extense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Asignamos automáticamente el usuario del Token al nuevo gasto
        serializer.save(user=self.request.user)

class ExpenseDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    """Ver, editar (PUT) o borrar un gasto específico."""
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Importante: Daniel solo puede editar sus propios gastos
        return Extense.objects.filter(user=self.request.user)