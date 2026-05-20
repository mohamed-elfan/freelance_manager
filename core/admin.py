from django.contrib import admin
from .models import Client, Project, Task, Invoice, Payment

admin.site.register(Client)
admin.site.register(Project)
admin.site.register(Task)
admin.site.register(Invoice)
admin.site.register(Payment)
