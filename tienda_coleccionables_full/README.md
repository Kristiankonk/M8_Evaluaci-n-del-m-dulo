# Tienda de Coleccionables (Django)

Proyecto Django de ejemplo con:
- Catálogo de productos
- Carrito de compras en sesión
- Checkout que crea Pedido y DetallePedido
- Control de stock
- CRUD de productos, categorías y clientes (solo staff)
- Registro y autenticación de usuarios

## Cómo ejecutar

1. Crear entorno virtual e instalar dependencias:

   ```bash
   pip install django
   ```

2. Aplicar migraciones:

   ```bash
   python manage.py migrate
   ```

3. Crear superusuario (opcional):

   ```bash
   python manage.py createsuperuser
   ```

4. Ejecutar servidor:

   ```bash
   python manage.py runserver
   ```

5. Abrir en el navegador:

   - `http://127.0.0.1:8000/` → Landing
   - `http://127.0.0.1:8000/admin/` → admin de Django
