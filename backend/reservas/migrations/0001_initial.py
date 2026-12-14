from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Laboratorio', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('nome', models.CharField(max_length=100, unique=True)), ('bloco', models.CharField(max_length=20)), ('capacidade', models.PositiveIntegerField())], options={'ordering':['nome'], 'verbose_name':'laboratório','verbose_name_plural':'laboratórios'}),
        migrations.CreateModel(name='Reserva', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('responsavel', models.CharField(max_length=100)), ('finalidade', models.CharField(max_length=200)), ('data', models.DateField()), ('hora_inicio', models.TimeField()), ('hora_fim', models.TimeField()), ('criado_em', models.DateTimeField(auto_now_add=True)), ('laboratorio', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='reservas', to='reservas.laboratorio'))], options={'ordering':['data','hora_inicio']})
    ]
