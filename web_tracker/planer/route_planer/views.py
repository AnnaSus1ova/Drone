from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required


import route_planer.forms as forma



# @login_required(redirect_field_name="gg", login_url="login")
def index(request):
    context = {
        'statuscode': 200,
        'status': 'success',
        'message': 'Hello World!'
    }
    return render(request, 'index.html', context)

# @login_required(redirect_field_name="gg", login_url="login")
def multiroute(request):
    context = {
        'page': {
            'name': 'Карта'
        },
        'statuscode': 200,
        'status': 'success',
        'message': 'Hello World!'
    }
    return render(request, 'multiroute_view_access.html', context)


def login(request):
    context = {
        "page": {
            "name": 'Добро пожаловать',
        },
    }
    if request.method == 'POST':
        f = forma.Login(request.POST)
        context["form"] = f
        if f.is_valid():
            log = f.data["login"]
            context["errors"] = []
            context["ec"] = 0
            pw = f.data["password"]
            # if User.objects.filter(username=log).exists():
            #     user = authenticate(username=log, password=pw, request=request)
            #     if user is not None:
            #         lin(request, user=user)
            #     else:
            #         context["errors"].append("LogInv")
            #         return render(request, 'login.html', context)
            #     return redirect('/')
            # else:
            #     context["errors"].append("LogInv")
            #     print("No such user")
            if log == "1122":
                context['errors'].append('LogInv')

    # else:
    context["form"] = forma.Login()

    return render(request, 'login.html', context)



def new_func(request):
    return render(request, 'login.html', {})
