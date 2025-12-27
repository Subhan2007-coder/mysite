from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.models import User

def login_request(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']
        user = authenticate(request, username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return render(request, "account/login.html", {'error':'username ya da parol sefdir'})
        

    
    return render(request, 'account/login.html')

# def register_request(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         firstname = request.POST['firstname']
#         lastname = request.POST['lastname']
#         password = request.POST['password']
#         repassword = request.POST['repassword']

#         if password == repassword:
#             if User.objects.filter(username=username).exists():
#                 return render(request, 'account/register.html', 
#                 {
#                     'error':'Username istifade edilib.!',
#                     # 'username':username,
#                     # 'email':email,
#                     # 'firstname':firstname,
#                     # 'lastname':lastname
#                 })
#             else:
#                 if User.objects.filter(email=email).exists():
#                     return render(request, 'account/register.html', 
#                     {
#                         'error':'Email istifade edilib.!',
#                         # 'username':username,
#                         # 'email':email,
#                         # 'firstname':firstname,
#                         # 'lastname':lastname                        
#                     })
#                 else:
#                     user=User.objects.create_user(email=email,username=username,password=password,last_name=lastname,first_name=firstname)
#                     user.save()
#                     return redirect('login')



#         else:
#             return render(request, 'account/register.html', {'parol uyğun deyil.!'})


    
#     return render(request, 'account/register.html')
def register_request(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        password = request.POST.get('password')
        repassword = request.POST.get('repassword')

        
        if password != repassword:
            return render(request, 'account/register.html', {
                'error': 'Parol uyğun deyil!'
            })

        
        if User.objects.filter(username=username).exists():
            return render(request, 'account/register.html', {
                'error': 'Username istifade edilib!'
            })

       
        if User.objects.filter(email=email).exists():
            return render(request, 'account/register.html', {
                'error': 'Email istifade edilib!'
            })

        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=firstname,
            last_name=lastname
        )
        user.save()

        return redirect('login')

    return render(request, 'account/register.html')


def logout_request(request):
    logout(request)
    return redirect('home')
