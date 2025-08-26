from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return render(request, 'index.html')
    #return HttpResponse("THIS IS HOME PAGE")

def login(request):
    return render(request, 'login.html')

def about(request):
    return render(request, 'about.html')

def cart(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'checkout.html')

def contact(request):
    return render(request, 'contact.html')

def kids(request):
    return render(request, 'kids.html')

def men(request):
    return render(request, 'men.html')

def shop(request):
    return render(request, 'shop.html')

def shop_airjordan(request):
    return render(request, 'shop_airjordan.html')

def shop_single(request):
    return render(request, 'shop_single.html')

def signup(request):
    return render(request, 'signup.html')

def thankyou(request):
    return render(request, 'thankyou.html')

def women(request):
    return render(request, 'women.html')


    