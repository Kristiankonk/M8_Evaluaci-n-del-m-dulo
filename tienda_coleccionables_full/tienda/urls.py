from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),

    # Autenticación
    path('register/', views.register, name='register'),

    # Productos
    path('productos/', views.ProductoListView.as_view(), name='producto_list'),
    path('productos/nuevo/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('productos/<int:pk>/editar/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('productos/<int:pk>/eliminar/', views.ProductoDeleteView.as_view(), name='producto_delete'),

    # Categorías
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/nuevo/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # Clientes
    path('clientes/', views.ClienteListView.as_view(), name='cliente_list'),

    # Pedidos
    path('pedidos/', views.PedidoListView.as_view(), name='pedido_list'),
    path('pedidos/<int:pk>/', views.pedido_detalle, name='pedido_detalle'),

    # Carrito
    path('carrito/', views.view_cart, name='view_cart'),
    path('carrito/agregar/<int:producto_id>/', views.add_to_cart, name='add_to_cart'),
    path('carrito/aumentar/<int:producto_id>/', views.increase_quantity, name='increase_quantity'),
    path('carrito/disminuir/<int:producto_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('carrito/eliminar/<int:producto_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('carrito/limpiar/', views.clear_cart, name='clear_cart'),
    path('carrito/checkout/', views.checkout, name='checkout'),
    path("gracias/<int:pedido_id>/", views.thank_you, name="thank_you"),

]
