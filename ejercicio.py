def requiere_auth(func):
    def wrapper(user):
        if user.lower() == "admin":
            return func(user)
        else:
             return "acceso denegado"
    return wrapper

def admin_dashboard(user):
    return f"bienvenido al panel, {user}"

@requiere_auth
def admin_dashboard(user):
    return f"bienvenido al panel, {user}"
print(admin_dashboard("admin"))

    