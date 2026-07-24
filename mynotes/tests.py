from django.test import TestCase
from django.utils import timezone
from .models import Note

class NoteTestCase(TestCase):
    def test_creacion_nueva_nota(self):
        response = self.client.post('/mynotes/new/', {'title': 'Nota a crear', 'content': 'Contenido a crear'})

        # Obtener la fecha actual en el formato 'YYYY-MM-DD'
        current_date = timezone.now().strftime('%Y-%m-%d')

        # Verificar que la nueva nota se muestra en la lista
        response = self.client.get('/mynotes/')
        self.assertContains(response, 'Nota a crear')
        self.assertContains(response, current_date)

    def test_actualizacion_nota_existente(self):
        # Crear una nota de ejemplo
        note = Note.objects.create(title='Nota a actualizar', content='Contenido a actualizar')

        # Actualización
        response = self.client.post(f'/mynotes/{note.pk}/edit/', {'title': 'Nuevo título', 'content': 'Nuevo contenido'})

        # Verificar que los cambios se reflejan en la información de detalle de la nota
        response = self.client.get(f'/mynotes/{note.pk}/')
        self.assertContains(response, 'Nuevo título')
        self.assertContains(response, 'Nuevo contenido')

    def test_visualizacion_detalles_nota(self):
        # Crear una nota de ejemplo
        note = Note.objects.create(title='Nota a detallar', content='Contenido a detallar')

        response = self.client.get(f'/mynotes/{note.pk}/')
        self.assertEqual(response.status_code, 200)  # Verificar que la página se cargue correctamente
        self.assertContains(response, 'Nota a detallar')
        self.assertContains(response, 'Contenido a detallar')

    def test_eliminacion_nota(self):
        # Crear una nota de ejemplo
        note = Note.objects.create(title='Nota a eliminar', content='Contenido a eliminar')

        response = self.client.post(f'/mynotes/{note.pk}/delete/')

        # Verificar que la nota eliminada ya no está en la lista
        response = self.client.get('/mynotes/')
        self.assertNotContains(response, 'Nota a eliminar')
        self.assertNotContains(response, 'Contenido a eliminar')

    def test_carga_lista_notas(self):
        # Crear varias notas de ejemplo
        Note.objects.create(title='Nota 1', content='Contenido 1')
        Note.objects.create(title='Nota 2', content='Contenido 2')
        Note.objects.create(title='Nota 3', content='Contenido 3')

        response = self.client.get('/mynotes/')
        self.assertEqual(response.status_code, 200)  # Verificar que la página se cargue correctamente

        # Verificar que se muestran todas las notas
        self.assertContains(response, 'Nota 1')
        self.assertContains(response, 'Nota 2')
        self.assertContains(response, 'Nota 3')