from django.contrib import admin
from .models import Student, Subject, Attendance, Marks
from django.utils.html import format_html

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'roll_no', 'department', 'semester')
    search_fields = ('name', 'email', 'roll_no')
    list_filter = ('department', 'semester')
    filter_horizontal = ('subjects',)
    readonly_fields=('photo_display',)
    
    def photo_display(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;" />',
                obj.photo.url
            )
        return "No Photo"

    photo_display.short_description = "Photo"





class SubjectAdmin(admin.ModelAdmin):
    list_display = ('subject_name', 'subject_code', 'department', 'semester')
    search_fields = ('subject_name', 'subject_code')
    list_filter = ('department', 'semester')


class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'date', 'status')
    list_filter = ('subject', 'status', 'date')
    search_fields = ('student__name', 'student__roll_no')


class MarksAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'exam_type', 'marks')
    list_filter = ('exam_type', 'subject')
    search_fields = ('student__name',)


admin.site.register(Student, StudentAdmin)
admin.site.register(Subject, SubjectAdmin)
admin.site.register(Attendance, AttendanceAdmin)
admin.site.register(Marks, MarksAdmin)
