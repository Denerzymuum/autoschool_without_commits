from .models import Instructors, Category, Group, Question, Cars, Office, Reviews
from django.views.generic import DetailView, ListView, CreateView, FormView

from django.shortcuts import render, redirect
from .forms import ReviewsForm, QuestionForm


from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Group
from django.contrib.auth.models import User  # Импорт модели User
from django.urls import reverse_lazy

def update_instructors_rating(): # костыль. обновляет рейтинг инструкторов при переходе на их страницу.
    # Неоптимизированно, ибо если будет много инструкторов и пользователей, то и много вычислений. Но пока пох
    instructors = Instructors.objects.all()
    for instructor in instructors:
        instructor.update_rating()


def twokurs(request): # по сути уже не нужная функция, вызывающая не нужную страницу
    dataa = {
        'title': 'Сайт в сайте',
        'values': ['gff', 'fdf', 'fgfd'],
        'dict': {
            'aa': 11111111111,
            'bb': 432222222222222222
        }
    }
    return render(request, 'twokurs/twokurs_home.html', dataa)


# def create_review(request): # взято из нейросети. По сути вроде обычная обработка формы и передача данных в шаблон
#     if request.method == 'POST':
#         form = ReviewsForm(request.POST)
#         if form.is_valid():
#             review = form.save(commit=False)
#             print(request)
#             print(request.method)
#             print(request.user)
#
#             # Эта хрень взята из нейросети. save_user добавляет пользователя, оставившего отзыв в модель Rewiews
#             # и приравнивает его к request.user (имени авторизованного пользователя)
#             review.save_user(request)  # Передаем request в метод save модели.
#             return redirect('home')  # Перенаправляем на страницу успеха
#     else:
#         form = ReviewsForm()
#     return render(request, 'twokurs/create_review.html', {'form': form})


# def categories(request): # устаревшая малость, но работающая хрень для отображения всех обьектов из модели
#     categs = Category.objects.order_by('title')[:10]
#     return render(request, 'twokurs/categories.html', {'categs' : categs})



# def instructors(request): # устаревшая малость, но работающая хрень для отображения всех обьектов из модели Instructors
#     update_instructors_rating()
#     instrs = Instructors.objects.order_by('age')[:10]
#     return render(request, 'twokurs/instructors.html', {'instrs' : instrs})

class CategoryHomeView(ListView):
    model = Category
    template_name = 'twokurs/categories.html'
    context_object_name = 'categories'
    ordering = ['title']
    paginate_by = 3


class InstructorsHomeView(ListView):
    model = Instructors
    template_name = 'twokurs/instructors.html'
    context_object_name = 'instrs'
    ordering = ['-rating']
    paginate_by = 3


class CarsHomeView(ListView):
    model = Cars
    template_name = 'twokurs/autopark.html'
    context_object_name = 'autos'
    # ordering = ['rating']
    paginate_by = 3



def home_view(request):
    categs = CategoryHomeView.as_view()(request).context_data['categs']
    instrs = InstructorsHomeView.as_view()(request).context_data['instrs']
    autos = CarsHomeView.as_view()(request).context_data['autos']
    paginate_by = 1
    context = {
        'categs': categs,
        'instrs': instrs,
        'autos': autos,
    }

    return render(request, 'twokurs/twokurs_home.html', context)


class InstructorsDetailView(DetailView): # позволяет просматривать детально каждый обьект модели на отдельных страницах
    model = Instructors
    template_name = 'twokurs/instructor_details.html'
    context_object_name = 'instr'


class CarsDetailView(DetailView): # позволяет просматривать детально каждый обьект модели на отдельных страницах
    model = Cars
    template_name = 'twokurs/auto-details.html'
    context_object_name = 'auto'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'twokurs/category-details.html'
    context_object_name = 'category'


@login_required
def schedule_view(request):
    # Получаем текущего пользователя
    user = request.user
    # Получаем группу, в которой состоит пользователь
    group = get_object_or_404(Group, user=user)

    # Выводим расписание уроков
    return render(request, 'twokurs/schedule.html', {'lesson_schedule': group.list_of_lessons})



class OfficesHomeView(ListView):
    model = Office
    template_name = 'twokurs/offices.html'
    context_object_name = 'offices'
    # ordering = ['rating']
    # paginate_by = 1


# class OfficesDetailView(DetailView): # позволяет просматривать детально каждый обьект модели на отдельных страницах
#     model = Instructors
#     template_name = 'twokurs/instructor_details.html'
#     context_object_name = 'instructor'


# def create_question(request): # взято из нейросети. По сути вроде обычная обработка формы и передача данных в шаблон
#     if request.method == 'POST':
#         form = QuestionForm(request.POST)
#         if form.is_valid():
#             question = form.save(commit=False)
#
#             # Эта хрень взята из нейросети. save_user добавляет пользователя, оставившего отзыв в модель Rewiews
#             # и приравнивает его к request.user (имени авторизованного пользователя)
#             question.save_user_q(request)  # Передаем request в метод save модели.
#             return redirect('home')  # Перенаправляем на страницу успеха
#     else:
#         form = QuestionForm()
#     return render(request, 'twokurs/question-answer.html', {'form': form})
#
#
#
#
# class QuestionsView(ListView):
#     model = Question
#     template_name = 'twokurs/question-answer.html'
#     context_object_name = 'quests'
#     ordering = ['question_time']
#     paginate_by = 3










class QuestionListAndCreateView(ListView, FormView):
    model = Question
    template_name = 'twokurs/question-answer.html'
    context_object_name = 'quests'
    form_class = QuestionForm
    success_url = reverse_lazy('question-answer')
    paginate_by = 3

    def get_queryset(self):
        return Question.objects.order_by('-question_time')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()
        return context

    def form_valid(self, form):
        question = form.save(commit=False)
        question.save_user_q(self.request)  # Передаем request в метод save модели.
        return super().form_valid(form)

    def post(self, request, *args, **kwargs):
        self.object = None
        form_class = self.get_form_class()
        form = self.get_form(form_class)
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)




class ReviewListAndCreateView(ListView, FormView):
    model = Reviews
    template_name = 'twokurs/create_review.html'
    context_object_name = 'reviews'
    form_class = ReviewsForm
    success_url = reverse_lazy('home')


    def get_queryset(self):
        return Reviews.objects.order_by('-creation_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()
        return context

    def form_valid(self, form):
        review = form.save(commit=False)
        review.user = self.request.user  # Устанавливаем пользователя, если он авторизован
        review.save()
        return super().form_valid(form)

    def post(self, request, *args, **kwargs):
        self.object = None
        form_class = self.get_form_class()
        form = self.get_form(form_class)
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)









# сегодня уже 08/06 после мутотени с реализацией автоподсчетов я начал задумываться о том, что всетаки работа сайта еще посложнее.
# Начинается всё конечно с urls. Если 1 параметр (это запрашиваемый адрес) совпадает с данными с сервера, то вызывается указанная
# во втором функция или класс. В этом обьекте должен быть указан путь к какому-либо HTML шаблону, который должен открыться.
# Здесь же, если такой есть, указывается класс формы, и он я уже не особо понимаю как работает. В случае, если есть класс формы,
# то он ссылается на определенную модель и берет данные оттуда, чтобы нормально работать самому и плюсом, чтобы потом отдать данные из модели в views.
# В случае, если класса формы нет, то views берет модель напрямую из models.
#
# Apps и admin при этом работают тоже с моделями, но влияют пока у меня лишь на отображение админки.
#
# Итого, получается сейчас:
# urls вызывает views
# views вызывает либо forms, либо models
# forms вызывает models. В конечном счете в views обрабатываются данные из models и forms
# views отдаёт данные html шаблону.
# И в итоге схема передачи данных (которую я ранее расписал) то верна:
# # urls > views
# # models > forms > views
# # views > html-file
# Но она такая себе, путает. Вчера я из-за этого начал думать, что где-то в forms сохраняется инфа о моделях, обходя views

# А эту схему сейчас
# models > views > forms > views > html-file
# Я бы написал как-то так
# browser > ..... > urls > views > forms > models > forms > views > HTML file > browser