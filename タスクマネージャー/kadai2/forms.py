from django import forms

class Kadai2Form(forms.Form):
    name = forms.CharField(label="名前", max_length=100)
    email = forms.EmailField(label="メールアドレス")
    age = forms.IntegerField(label="年齢")
    student = forms.BooleanField(label="学生", required=False)
    seminar = forms.ChoiceField(
        label="申込セミナー",
        choices=[('seminar1', 'seminar1'), ('seminar2', 'seminar2'), ('seminar3', 'seminar3')]
    )
