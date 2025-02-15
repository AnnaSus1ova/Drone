from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as lin
from django.contrib.auth import logout as lout
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.shortcuts import redirect


import route_planer.forms as forma



@login_required(redirect_field_name="asked_page", login_url="login")
def index(request):
    context = {
        'statuscode': 200,
        'status': 'success',
        'message': 'Hello World!'
    }
    return render(request, 'index.html', context)

@login_required(redirect_field_name="asked_page", login_url="login")
def multiroute(request):
    context = {
        'page': {
            'name': 'Карта'
        },
        'map' : {
            'drone_coords': [55.750625, 37.626],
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
            if User.objects.filter(username=log).exists():
                user = authenticate(username=log, password=pw, request=request)
                if user is not None:
                    lin(request, user=user)
                else:
                    context["errors"].append("LogInv")
                    return render(request, 'login.html', context)
                return redirect(request.GET.get('asked_page', '/map'))
            else:
                context["errors"].append("LogInv")
                print("No such user")


    else:
        context["form"] = forma.Login()

    return render(request, 'login.html', context)


@login_required(redirect_field_name="asked_page", login_url="login")

def logout(request):
    context = {}
    lout(request)
    # print(request.user.is_authenticated) #Проверка, зареган ли пользователь
    context["form"] = forma.Login()
    return render(request, 'login.html', context)


def new_func(request):
    return render(request, 'login.html', {})


def error_404_view(request, exception):
    # we add the path to the 404.html file
    # here. The name of our HTML file is 404.html
    return render(request, 'error.html')
