from django.shortcuts import render

# The below was added

from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Customization was completed, Doug Webb Rocks! I didnt Even need to restart the server!")

def home(request):
    return render(request, 'main/homeFirst.html', {
        'name': 'Captain Douglas Webb',
        'item' : 'fanoosh'
    })

def mainForm(request):
    return render(request, 'main/mainForm.html', {
        'name': 'Captain Douglas Webb',
        'item' : 'fanoosh'
    })
   


# Create your views here.

def another(request):
	return HttpResponse("This is a another view called another!")

def claude(request):
    return HttpResponse("This Page was created with Claude Code.")