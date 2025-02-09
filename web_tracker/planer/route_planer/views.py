from django.shortcuts import render

def index(request):
    context = {
        'statuscode': 200,
        'status': 'success',
        'message': 'Hello World!'
    }
    return render(request, 'index.html', context)


def multiroute(request):
    context = {
        'statuscode': 200,
        'status': 'success',
        'message': 'Hello World!'
    }
    return render(request, 'multiroute_view_access.html', context)
# Create your views here.
