# Generated manually for the initial U.V.A. publication model.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="Post",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120, verbose_name="título")),
                ("content", models.TextField(max_length=5000, verbose_name="contenido")),
                ("career", models.CharField(max_length=100, verbose_name="carrera")),
                ("topic", models.CharField(max_length=80, verbose_name="tema")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="fecha de creación")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="última modificación")),
                ("author", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="publicaciones", to=settings.AUTH_USER_MODEL, verbose_name="autora")),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
