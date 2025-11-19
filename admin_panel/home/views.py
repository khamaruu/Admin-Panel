from django.shortcuts import render,redirect
from .models import CustomUser
from django.contrib import messages
from .models import adminLogin
from django.contrib.auth.hashers import make_password , check_password
from django.views.decorators.cache import never_cache

# Create your views here.

def findpath(request):    
    return render(request,'findpath.html')

@never_cache
def login(request):
    if 'user_id' in request.session:
        return redirect('dashboard')


    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        try:
            user =  CustomUser.objects.get(username=username)
        except CustomUser.DoesNotExist:
            return render(request,'login.html',{'error':'Invalid username'})
        
        if not check_password(password, user.password):
            return render(request,'login.html',{'error':'incorrect password'})
        
        
        request.session['user_id']=user.id
        request.session['username']=user.username
        request.session.set_expiry(0)

        return redirect('dashboard')
    

   

    return render(request,'login.html')

def signup_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        # print(request.POST)
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if not username or not email or not password:
            messages.error(request,"fill all data.")
            return render(request,'signup.html')
        
        if username.isdigit():
            messages.error(request, "Username cannot be only numbers.")
            return render(request, 'signup.html')
        
        if password != confirm_password:
            messages.error(request,"passwword is no match")
            return render(request,'signup.html')
        
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "username already exists.")
            return render(request,'signup.html')
        
        hashedpassword = make_password(password) 

        new_user = CustomUser(username=username, email=email,password=hashedpassword)
        new_user.save()

        messages.success(request,"Account created successfully! please login.")
        return redirect('login')
    return render(request,'signup.html')
        



def logout(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    try:
        del request.session['user_id']
        del request.session['username']
    except KeyError:
        pass
    return redirect('login')    
@never_cache
def dashboard(request):

    # if 'user_id' in request.session:
    #     return redirect('findpath')
    
    
    if 'user_id' not in request.session:
        return redirect('login')
    
    username = request.session.get('username')
    return render(request,'dashboard.html', {'username':username})
@never_cache
def superadmin(request):
    
    if 'adminuser_id' not in request.session:
        return redirect('adminlogin')
    
    name=CustomUser.objects.all()
    print(name)
    # if 'user_id' not in request.session:
    #     return redirect('adminlogin')
    return render(request,'superadmin.html',{'key':name})    

@never_cache
def adminlogin(request):
    if 'adminuser_id' in request.session:
        return redirect('superadmin')
    
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        try:
            user = adminLogin.objects.get(username=username)
        except adminLogin.DoesNotExist:
            return render(request,'adminlogin.html',{'error':'Invalid username'})
        
        if user.password != password:
            return render(request,'adminlogin.html',{'error':'incorrect password'})
        
        request.session['adminuser_id']=user.id
        request.session['adminusername']=user.username
        request.session.set_expiry(0)

        return redirect('superadmin')
   

    return render(request,'adminlogin.html')
    


def adminsignup(request):
    if request.method=='POST':
        username=request.POST.get('username')
       
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if not username or not password:
            messages.error(request,"fill all data.")
            return render(request,'adminsignup.html')
        
        if password != confirm_password:
            messages.error(request,"passwword is no match")
            return render(request,'adminsignup.html')
        
        if adminLogin.objects.filter(username=username).exists():
            messages.error(request, "username already exists.")
            return render(request,'adminsignup.html')
        
        new_user = adminLogin(username=username,password=password)
        new_user.save()

        messages.success(request,"Account created successfully! please login.")
        return redirect('adminlogin')
    return render(request,'adminsignup.html')


def delete(request,pk):
    if 'adminuser_id' not in request.session:
        return redirect('adminlogin')
    deletecheyuka=CustomUser.objects.get(pk=pk)
    deletecheyuka.delete()
    name=CustomUser.objects.all()
    print(name)
    return render(request,'superadmin.html',{'key':name})    

    
def edit(request,pk):
    if 'adminuser_id' not in request.session:
        return redirect('adminlogin')
    user=CustomUser.objects.get(pk=pk)

    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        # password=request.POST.get('password')

        user.username=username
        user.email=email
        # user.password=password
        user.save()
        messages.success(request,"success updations")
        return redirect(superadmin)


    return render(request, 'edit.html', {'user': user})

def adduser(request):
    if 'adminuser_id' not in request.session:
        return redirect('adminlogin')
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if not username or not email or not password:
            messages.error(request,"fill all data.")
            return render(request,'adduser.html')
        
        if password != confirm_password:
            messages.error(request,"passwword is no match")
            return render(request,'adduser.html')
        
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "username already exists.")
            return render(request,'adduser.html')
        
        hashed_password = make_password(password)
        
        new_user = CustomUser(username=username, email=email,password=hashed_password)
        new_user.save()

        messages.success(request,"Account created successfully! please login.")
        return redirect('superadmin')

    return render(request,'adduser.html')        
