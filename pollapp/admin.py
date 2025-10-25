from django.contrib import admin
from .models import PollModel, VoteRecord

# Register your models here.
admin.site.register(PollModel)
admin.site.register(VoteRecord)