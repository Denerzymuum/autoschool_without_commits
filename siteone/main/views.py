from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from .models import Application
from .forms import ApplicationForm, MyRegisterForm, MyLoginForm
from django.http import HttpResponse
from django.views.generic import DetailView, UpdateView, DeleteView, ListView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import logout, login
# Create your views here.





from django.db.models import Count


menu = [{'title': "О сайте", 'url_name': 'about'},
        {'title': "Добавить статью", 'url_name': 'add_page'},
        {'title': "Обратная связь", 'url_name': 'contact'},
]

class DataMixin:
    paginate_by = 2

    def get_user_context(self, **kwargs):
        context = kwargs

        # user_menu = menu.copy()
        # if not self.request.user.is_authenticated:
        #     user_menu.pop(1)
        #
        # context['menu'] = user_menu
        #
        # if 'cat_selected' not in context:
        #     context['cat_selected'] = 0
        return context






# def index(request):
#     data = {
#         'title': 'Главная аница',
#         'values': ['gff', 'fdf', 'fgfd'],
#         'dict': {
#             'aa': 123,
#             'bb': 432
#         }
#     }
#     return render(request, 'main/index.html', data)


def about(request):
    return render(request, 'main/about.html')


def zayava(request):
    return render(request, 'main/zayava.html')


# def login(request):
#     return render(request, 'main/zayava.html')




# def application_view(request):
#     if request.method == 'POST':
#         form = ApplicationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             # Обработка успешной отправки формы
#     else:
#         form = ApplicationForm()
#
#     return render(request, 'main/index.html', {'form': form})

def index(request): # функция принимающая форму новостей
    error = ''
    if request.method == 'POST': # то есть если пользователь нажал кнопку публикации
        form2 = ApplicationForm(request.POST)

        if form2.is_valid():
            form2.save()
        else:
            # error = 'Номер телефона должен начинаться с +7 и содержать 11 цифр'
            first_error = next(iter(form2.errors.values()))[0]
            error = first_error


    if 'error' not in locals():
        error = ''

    form2 = ApplicationForm()

    data = {
        'form2': form2,
        'error': error,
    }

    return render(request,'main/index.html', data)


# def index(request):
#     error = ''
#     if request.method == 'POST':
#         form2 = ApplicationForm(request.POST)
#         if form2.is_valid():
#             form2.save()
#         else:
#             # Получаем первую ошибку из словаря ошибок формы
#             first_error = next(iter(form2.errors.values()))[0]
#             error = first_error
#     else:
#         form2 = ApplicationForm()
#
#     data = {
#         'form2': form2,
#         'error': error,
#     }
#
#     return render(request, 'main/index.html', data)

class RegisterUser(CreateView):
    form_class = MyRegisterForm
    template_name = "main/register.html"
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.save()
        print(user)
        login(self.request, user)
        return redirect(self.success_url)


# def get_context_data(self, *, object_list=None, **kwargs):  а хуй эта поебота с 3 курса мне не нужна крч для регистрации. Он меня тоже бесить начал тем, что куча вот такой
    # сложной, но малозначимой хуйни. походу у него эта вся дичь ток для особого статуса выбранной страницы в меню и нужна. я просто этого не знал ибо многое забывал или даже пропускал
    #     context = super().get_context_data(**kwargs)
    #     c_def = self.get_user_context(title="Регистрация")
    #     return dict(list(context.items()) + list(c_def.items()))



class LoginUser(LoginView):
    form_class = MyLoginForm
    template_name = "main/login.html"

    def get_success_url(self):
        return reverse_lazy('home')


def logout_user(request):
    logout(request)
    return redirect ('login')
