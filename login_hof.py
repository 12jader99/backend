def requiere_auth(func):
    def wrapper(user):
        if user.lower() == "admi":
            return func(user)
        elif user.lower() == "supervisor":
           return func(user)
        else:
             return "acceso denegado"
    return wrapper
    
    
def admin_dashboard(user):
    return f"bienvenido al panel, {user}"

auth_view_dahboard= requiere_auth("admin_dashboard")
print (auth_view_dahboard("admin"))
print (auth_view_dahboard("invitado"))
print (auth_view_dahboard("supervisor"))