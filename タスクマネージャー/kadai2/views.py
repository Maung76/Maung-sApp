from django.shortcuts import render
from .forms import Kadai2Form

def register(request):
    title = "登録画面"
    message = "登録情報を入力してください。"
    
    if request.method == 'POST':
        form = Kadai2Form(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            student_status = '適用' if data.get('student') else '非適用'
            message = (
                "登録しました。<br>"
                f"名前：{data['name']}<br>"
                f"メールアドレス：{data['email']}<br>"
                f"年齢：{data['age']}<br>"
                f"学生料金：{student_status}<br>"
                f"申込セミナー：{data['seminar']}"
            )
    else:
        form = Kadai2Form()

    return render(request, 'kadai2/register.html', {
        'title': title,
        'message': message,
        'form': form
    })
