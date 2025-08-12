# from django.contrib.auth.decorators import login_required, user_passes_test
# from django.shortcuts import redirect, render

# def admin_required(view_func):
#     # @login_required
#     def wrapper(request, *args, **kwargs):
#         if not request.user.is_superuser:
#             return render(request, 'account/403.html', status=403)
#         return view_func(request, *args, **kwargs)
#     return wrapper

from django.shortcuts import redirect

def login_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_superuser:
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper