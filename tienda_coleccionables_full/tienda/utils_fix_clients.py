from django.contrib.auth.models import User
from tienda.models import Cliente

def crear_clientes_faltantes():
    usuarios = User.objects.all()

    creados = 0
    for user in usuarios:
        if not hasattr(user, "cliente"):
            Cliente.objects.create(
                usuario=user,
                nombre=user.username,
                email=user.email if user.email else "",
                telefono="",
                direccion=""
            )
            creados += 1

    print(f"Clientes creados: {creados}")
