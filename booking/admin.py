from django.contrib import admin

# Register your models here.
from .models import MeetingRoom, Equipment

class MeetingRoomAdmin(admin.ModelAdmin):
    list_display = ("name", "area", "capacity")
    search_fields = ("name",)
    list_filter = ("equipment",)
    filter_horizontal = ("equipment",)


admin.site.register(MeetingRoom, MeetingRoomAdmin)

admin.site.register(Equipment)
