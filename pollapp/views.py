from django.shortcuts import render, redirect
from .models import PollModel, VoteRecord
from .forms import Pollform
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate


# Create your views here.
def home(request):
    if request.user.is_authenticated:
        data = PollModel.objects.all()
        return render(request, "home.html",{"data":data})
    else:
        return redirect("ulogin")
    
def ulogin(request):
    if request.user.is_authenticated:
        return redirect("home")
    elif request.method == "POST":
        un = request.POST.get("un")
        pw = request.POST.get("pw")
        usr = authenticate(username=un, password = pw)
        if usr is not None:
            login(request, usr)
            return redirect("home")
        else:
            msg = "Invalid login"
            return render(request, "ulogin.html",{"msg":msg})
    else:
        return render(request, "ulogin.html")
    
def usignup(request):
    if request.user.is_authenticated:
        return redirect("home")
    elif request.method == "POST":
        un = request.POST.get("un")
        pw = request.POST.get("pw")
        cpw = request.POST.get("cpw")
        if pw == cpw :
            try:
                usr = User.objects.get(username=un)
                msg = str(un)+" already exists"
                return render(request, "usignup.html",{"msg":msg})        
            except User.DoesNotExist:
                usr = User.objects.create_user(username=un,password=pw)
                usr.save()
                return redirect("ulogin")
        else:
            msg = "Passwords did not match"
            return render(request, "usignup.html",{"msg":msg})
    else:
        return render(request, "usignup.html")
    

def ulogout(request):
    logout(request)
    return redirect("ulogin")

def view(request, i):
    data = PollModel.objects.get(id=i)
    user = request.user
    try:
        ut = VoteRecord.objects.get(user=user, poll=data)
        msg = "u have already voted"
        return render(request, "view.html", {"data":data, "msg":msg})
    except VoteRecord.DoesNotExist:
        if request.method == "POST":
            choice = request.POST.get("choice")
            if choice == "op1":
                data.op1c+=1
            elif choice == "op2":
                data.op2c+=1
            else:
                data.op3c+=1
            data.save()
            VoteRecord.objects.create(user=user, poll=data)
            return redirect("home")
    return render(request, "view.html", {"data":data})
        
def result(request, i):
    data = PollModel.objects.get(id = i)
    return render(request, "result.html", {"data":data})

def create(request):
    if request.user.is_superuser:
        fm = Pollform()
        if request.method == "POST":
            data = Pollform(request.POST)
            if data.is_valid():
                data.save()
                msg = "Poll created"
                return render(request, "create.html",{"fm":data,"msg":msg})
            else:
                msg = "check issue"
                return render(request, "create.html",{"fm":data, "msg":msg})
        else:
            return render(request, "create.html",{"fm":fm})
    else:
        return redirect("home")    
    