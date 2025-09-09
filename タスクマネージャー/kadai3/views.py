from django.shortcuts import render, get_object_or_404,redirect
from .models import Member
from .forms import MemberForm
from .forms import FindForm

def index(request):
    if request.method == 'POST':
        form = FindForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            data = Member.objects.filter(name__icontains=name)
    else:
        form = FindForm()
        data = Member.objects.all()

    params = {
        'title': 'メンバー一覧',
        'form': form,
        'data': data,
    }
    return render(request, 'kadai3/index.html', params)
def detail(request,id):
    data = get_object_or_404(Member, pk=id)
    params={
        'title':'メンバー詳細',
        'item': data,
    }
    return render (request,'kadai3/detail.html',params)

def edit(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('/kadai3')
    else:
        form = MemberForm(instance=member)

    return render(request, 'kadai3/edit.html', {
        'title': 'メンバー更新',
        'id': id,
        'form': form
    })

def delete(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        member.delete()
        return redirect('/kadai3')

    return render(request, 'kadai3/delete.html', {
        'title': 'メンバー削除',
        'id': id,
        'member': member
    })

def create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/kadai3')  # 一覧ページにリダイレクト
    else:
        form = MemberForm()

    params = {
        'title': 'メンバー登録',
        'form': form
    }
    return render(request, 'kadai3/create.html', params)



# Create your views here.
