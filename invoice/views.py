from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def showinvoices(request):
    return HttpResponse("here are your invoices")


def profile(request):
    data = {
        'name' : 'nihal',
        'age' :21
    }
    return render(request,'profile.html', data)


def contact(request):
    data={
        'email':'nihala@nihal.com',
        'phone':'9798675422',
        'insta':'_nihalnagar',
    }
    return render(request,'contactus.html',data)


def custprof(request):
    data={
        'all_invoices':[
            {'number' : 1 ,'customer' : 'rahul' , 'amount': 10000},
            {'number' : 2 ,'customer' : 'mehul' , 'amount': 1020},
            {'number' : 3 ,'customer' : 'mridhul' , 'amount': 1100},
        ]
    }
    return render(request,'profile.html',data)


