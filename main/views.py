from django.http import HttpResponse


# Create your views here.
def index(request):
    return HttpResponse('Main page')


def about(request):
    return HttpResponse('About page')


def contact(request):
    return HttpResponse('Contact page')
