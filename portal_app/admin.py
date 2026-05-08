from django.contrib import admin
import portal_app.models as models
# Register your models here.

admin.site.register(models.Organization)
admin.site.register(models.CustomUser)
admin.site.register(models.Manual)
admin.site.register(models.SoftwareDownload)
admin.site.register(models.DataDownload)
admin.site.register(models.Ticket)
