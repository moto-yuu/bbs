# formで使える便利な機能をインポート
from django import forms
from .models import Article

# 検索する用のクラスを作成

class SearchForm(forms.Form):
    keyword = forms.CharField(label='検索', max_length=100)

# データを保存、編集したい場合はModelFormを使用
# Meta はDjangoフォームの特別なクラスで、フォームの情報を定義するために使用。フォームのバリデーションやデータベースへのデータ保存などが簡単にできる
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ('content', 'user_name')