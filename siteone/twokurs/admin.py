from django.contrib import admin

from django.contrib.auth.admin import GroupAdmin # ? работает - не трогай, но бесит что непонятна эта часть из дипсика
from django.contrib.auth.models import Group as BaseGroup # видимо импортируется базовый класс групп с названием бэйс групп.

from .models import Instructors, Cars, Reviews, Category, Group, Office, Question # импортируются мои классы


class CategoryAdmin(admin.ModelAdmin): # Понятного типа класс для доп настройки панели администратора из 3 курса
    list_display = ('title', 'price')


class InstructorsAdmin(admin.ModelAdmin): # Понятного типа класс для доп настройки панели администратора из 3 курса
    list_display = ('id', 'name', 'age', 'experience', 'image', 'smokes') # какие поля отображаются в общем обзоре элементов
    list_display_links = ('id', 'age') # какие поля отображаются в общем обзоре элементов в виде ссылок (на хуя?)
    search_fields = ('name', 'age', 'experience') # какие поля котируются при поиске
    list_editable = ('smokes',) # какие поля будут изменяемы при общем обзоре
    list_filter = ('rating', 'smokes') # По каким параметрам будет возможность фильтрования в админке


class MyGroupAdmin(GroupAdmin): # Похож на класс из 3 курса, но все-таки не то. Ладно что работает
    list_display = ('name', 'category', 'list_of_lessons', 'creation_date')

    def get_form(self, request, obj=None, **kwargs): # эта хрень из нейросети взята и удаляет поле разрешений. Правда работает оно крайне странно и я плохо понимаю это
        form = super().get_form(request, obj, **kwargs)
        # print(form.base_fields.keys())  # Выводим ключи базовых полей формы
        try:
            form.base_fields.pop("permissions")  # Удаляем поле permissions из формы
        except KeyError:
            pass  # Если поле не найдено, ничего не делаем
        return form


# Регистрация всех моих классов (3 курс вроде)
admin.site.register(Instructors, InstructorsAdmin)
admin.site.register(Cars)
admin.site.register(Reviews)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Question)
admin.site.register(Office)

# Из дипсика для перезадачи базового класса групп
admin.site.unregister(BaseGroup) # класс групп с названием бэйс групп удаляется из панели администратора
admin.site.register(Group, MyGroupAdmin)


