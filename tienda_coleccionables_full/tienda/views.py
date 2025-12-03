from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Producto, Categoria, Cliente, Pedido, DetallePedido
from .forms import RegistroForm

from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin

class PedidoListView(LoginRequiredMixin, ListView):
    model = Pedido
    template_name = "tienda/pedido_list.html"
    context_object_name = "pedidos"
    login_url = "login"

    def get_queryset(self):
        """Mostrar solo los pedidos del cliente actual."""
        try:
            cliente = Cliente.objects.get(usuario=self.request.user)
            return Pedido.objects.filter(cliente=cliente).order_by("-fecha_pedido")
        except Cliente.DoesNotExist:
            return Pedido.objects.none()



# ============================================================
#   FUNCIONES AUXILIARES DEL CARRITO
# ============================================================
def _get_cart(request):
    """Obtiene el carrito desde sesión."""
    return request.session.get("cart", {})


def _save_cart(request, cart):
    """Guarda el carrito en sesión."""
    request.session["cart"] = cart
    request.session.modified = True


# ============================================================
#   VISTAS DEL CARRITO
# ============================================================
def add_to_cart(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if producto.stock <= 0:
        messages.error(request, "No hay stock disponible.")
        return redirect("producto_list")

    cart = _get_cart(request)
    key = str(producto.id)

    if key in cart:
        if cart[key]["cantidad"] < producto.stock:
            cart[key]["cantidad"] += 1
        else:
            messages.warning(request, "Stock máximo alcanzado.")
            return redirect("view_cart")
    else:
        cart[key] = {
            "nombre": producto.nombre,
            "precio": float(producto.precio),
            "cantidad": 1,
        }

    _save_cart(request, cart)
    messages.success(request, "Producto agregado al carrito.")
    return redirect("view_cart")


def view_cart(request):
    cart = _get_cart(request)
    total = sum(item["precio"] * item["cantidad"] for item in cart.values())

    # Limpiar mensajes después de mostrarlos
    storage = messages.get_messages(request)
    storage.used = True

    return render(request, "carrito/view_cart.html", {"cart": cart, "total": total})


def increase_quantity(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    cart = _get_cart(request)
    key = str(producto_id)

    if cart[key]["cantidad"] < producto.stock:
        cart[key]["cantidad"] += 1
        _save_cart(request, cart)
    else:
        messages.warning(request, "No puedes agregar más unidades.")

    return redirect("view_cart")


def decrease_quantity(request, producto_id):
    cart = _get_cart(request)
    key = str(producto_id)

    if cart[key]["cantidad"] > 1:
        cart[key]["cantidad"] -= 1
    else:
        del cart[key]

    _save_cart(request, cart)
    return redirect("view_cart")


def remove_from_cart(request, producto_id):
    cart = _get_cart(request)
    key = str(producto_id)

    if key in cart:
        del cart[key]

    _save_cart(request, cart)
    return redirect("view_cart")


def clear_cart(request):
    request.session["cart"] = {}
    request.session.modified = True
    return redirect("view_cart")


# ============================================================
#   CHECKOUT
# ============================================================
@login_required
def checkout(request):
    cart = _get_cart(request)

    if not cart:
        messages.error(request, "El carrito está vacío.")
        return redirect("view_cart")

    # Verificar cliente asociado al usuario
    try:
        cliente = Cliente.objects.get(usuario=request.user)
    except Cliente.DoesNotExist:
        messages.error(request, "No existe un Cliente asociado a tu usuario.")
        return redirect("view_cart")

    # Validar stock
    for producto_id, item in cart.items():
        producto = Producto.objects.get(id=int(producto_id))
        if item["cantidad"] > producto.stock:
            messages.error(request, f"Stock insuficiente para {producto.nombre}.")
            return redirect("view_cart")

    # Crear pedido
    pedido = Pedido.objects.create(cliente=cliente)

    # Crear detalles del pedido
    for producto_id, item in cart.items():
        producto = Producto.objects.get(id=int(producto_id))

        DetallePedido.objects.create(
            pedido=pedido,
            producto=producto,
            cantidad=item["cantidad"],
            precio_unitario=producto.precio,
            subtotal=producto.precio * item["cantidad"],
        )

        # Descontar stock real
        producto.stock -= item["cantidad"]
        producto.save()

    # Vaciar carrito
    request.session["cart"] = {}
    request.session.modified = True

    messages.success(request, "Tu compra fue realizada correctamente.")
    return redirect("thank_you", pedido_id=pedido.id)


# ============================================================
#   PÁGINA DE AGRADECIMIENTO
# ============================================================
@login_required
def thank_you(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, cliente__usuario=request.user)
    return render(request, "tienda/thank_you.html", {"pedido": pedido})


# ============================================================
#   LANDING PAGE
# ============================================================
def landing_page(request):
    categorias = Categoria.objects.all()[:3]
    productos = Producto.objects.all()[:4]
    return render(request, "landing.html", {"categorias": categorias, "productos": productos})


# ============================================================
#   REGISTRO DE USUARIO + CLIENTE
# ============================================================
def register(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()

            Cliente.objects.create(
                usuario=user,
                nombre=user.username,
                email=user.email,
            )

            login(request, user)
            messages.success(request, "Registro exitoso. Bienvenido.")
            return redirect("producto_list")
    else:
        form = RegistroForm()

    return render(request, "registration/register.html", {"form": form})


# ============================================================
#   PRODUCTOS (CRUD - SOLO ADMIN)
# ============================================================
class ProductoListView(ListView):
    model = Producto
    template_name = "tienda/producto_list.html"
    context_object_name = "productos"


class ProductoCreateView(UserPassesTestMixin, CreateView):
    model = Producto
    fields = ["nombre", "descripcion", "categoria", "precio", "stock"]
    template_name = "tienda/producto_form.html"
    success_url = reverse_lazy("producto_list")

    def test_func(self):
        return self.request.user.is_staff


class ProductoUpdateView(UserPassesTestMixin, UpdateView):
    model = Producto
    fields = ["nombre", "descripcion", "categoria", "precio", "stock"]
    template_name = "tienda/producto_form.html"
    success_url = reverse_lazy("producto_list")

    def test_func(self):
        return self.request.user.is_staff


class ProductoDeleteView(UserPassesTestMixin, DeleteView):
    model = Producto
    template_name = "tienda/confirm_delete.html"
    success_url = reverse_lazy("producto_list")

    def test_func(self):
        return self.request.user.is_staff


# ============================================================
#   CATEGORÍAS (CRUD SOLO ADMIN)
# ============================================================
class CategoriaListView(UserPassesTestMixin, ListView):
    model = Categoria
    template_name = "tienda/categoria_list.html"
    context_object_name = "categorias"

    def test_func(self):
        return self.request.user.is_staff


class CategoriaCreateView(UserPassesTestMixin, CreateView):
    model = Categoria
    fields = ["nombre", "descripcion"]
    template_name = "tienda/categoria_form.html"
    success_url = reverse_lazy("categoria_list")

    def test_func(self):
        return self.request.user.is_staff


class CategoriaUpdateView(UserPassesTestMixin, UpdateView):
    model = Categoria
    fields = ["nombre", "descripcion"]
    template_name = "tienda/categoria_form.html"
    success_url = reverse_lazy("categoria_list")

    def test_func(self):
        return self.request.user.is_staff


class CategoriaDeleteView(UserPassesTestMixin, DeleteView):
    model = Categoria
    template_name = "tienda/confirm_delete.html"
    success_url = reverse_lazy("categoria_list")

    def test_func(self):
        return self.request.user.is_staff


# ============================================================
#   CLIENTES (SOLO ADMIN)
# ============================================================
class ClienteListView(UserPassesTestMixin, ListView):
    model = Cliente
    template_name = "tienda/cliente_list.html"
    context_object_name = "clientes"

    def test_func(self):
        return self.request.user.is_staff


class ClienteCreateView(UserPassesTestMixin, CreateView):
    model = Cliente
    fields = ["nombre", "email", "telefono", "direccion"]
    template_name = "tienda/cliente_form.html"
    success_url = reverse_lazy("cliente_list")

    def test_func(self):
        return self.request.user.is_staff


class ClienteUpdateView(UserPassesTestMixin, UpdateView):
    model = Cliente
    fields = ["nombre", "email", "telefono", "direccion"]
    template_name = "tienda/cliente_form.html"
    success_url = reverse_lazy("cliente_list")

    def test_func(self):
        return self.request.user.is_staff


class ClienteDeleteView(UserPassesTestMixin, DeleteView):
    model = Cliente
    template_name = "tienda/confirm_delete.html"
    success_url = reverse_lazy("cliente_list")

    def test_func(self):
        return self.request.user.is_staff


# ============================================================
#   DETALLE DE PEDIDO
# ============================================================
@login_required
def pedido_detalle(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    detalles = DetallePedido.objects.filter(pedido=pedido)
    return render(request, "tienda/pedido_detalle.html", {"pedido": pedido, "detalles": detalles})
