from django.shortcuts import render, redirect
from .models import Articles
from .forms import ArticlesForm
# классы представлений
from django.views.generic import DetailView, UpdateView, DeleteView, ListView, CreateView # для того чтобы новость отобр на странице отдельной
from django.urls import reverse_lazy


# def news_home(request): # вместо этого миспользуется NewsHomeView
#     # news = Articles.objects.all()
#     news = Articles.objects.order_by('date')[:10]
#     return render(request,'news/news_home.html', {'news' : news})


class NewsHomeView(ListView):
    model = Articles
    template_name = 'news/news_home.html'
    context_object_name = 'news'
    ordering = ['date']
    paginate_by = 3


class NewsDetailView(DetailView):
    model = Articles
    template_name = 'news/details_view.html'
    context_object_name = 'article'


class NewsUpdateView(UpdateView):
    model = Articles
    template_name = 'news/create.html'

    form_class = ArticlesForm


class NewsDeleteView(DeleteView):
    model = Articles
    success_url = '/news/'
    template_name = 'news/news-delete.html'


class ArticleCreateView(CreateView): # замена функции create (созданной на 1 курсе)
    model = Articles
    form_class = ArticlesForm
    template_name = 'news/create.html'
    success_url = reverse_lazy('home')  # URL-адрес, на который будет перенаправлен пользователь после успешного создания новости

    def form_valid(self, form):
        # Если форма валидна, сохраняем новость и перенаправляем пользователя на success_url
        self.object = form.save()
        return super().form_valid(form)

    def form_invalid(self, form):
        # Если форма не валидна, возвращаем ошибку
        return self.render_to_response(self.get_context_data(form=form, error='форма неверна'))

    def get_context_data(self, **kwargs): # все выше я переделал вроде бы на основе 3 курса. Это докинула нейросеть
        # Добавляем ошибку в контекст данных
        context = super().get_context_data(**kwargs)
        if 'error' not in context:
            context['error'] = ''
        return context


# def create(request): # функция принимающая форму новостей
#     if request.method == 'POST': # то есть если пользователь нажал кнопку публикации
#         form = ArticlesForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#         else:
#             error = 'форма неверна'
#
#     if 'error' not in locals():
#         error = ''
#
#     form = ArticlesForm()
#
#     data = {
#         'form': form,
#         'error': error,
#     }
#
#     return render(request,'news/create.html', data) # template name - имя той страницы, которая откроется. при этом она в любом случае будет
# по адресу news/create.  .........................
# Получается, что теперь у меня такая парадигма
# urls > views
# models > forms > views
# views > html-file
#
# До этого у меня в голове выходит было какоето несварение. я считал както так:
# models > views > forms > views > html-file
# Ну и конечно них не получалось понять, че ваще происходит
