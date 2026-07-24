from django.views import generic
from .models import Note
from django.urls import reverse, reverse_lazy

# Create your views here.
class NoteListView(generic.ListView): # El tipo de vista ya infiere los métodos HTTP. Por ejemplo, un GET para consulta.
    template_name = "note_list.html"
    context_object_name = "note_list"

    def get_queryset(self):
        return Note.objects.order_by("-creation_date")[:5]

class NoteDetailView(generic.DetailView): # GET.
    model = Note
    template_name = "note_detail.html"
  
class NoteCreateView(generic.CreateView): # POST.
    model = Note
    template_name = "note_edit.html"
    fields = ['title', 'content']

    # Redirecciona a la vista de lista de todas las notas, si la creación fue exitosa.
    def get_success_url(self):
        return reverse('mynotes:note_list')
    
class NoteEditView(generic.UpdateView): # PUT.
    model = Note
    template_name = "note_edit.html"
    fields = ['title', 'content']
    context_object_name = "note"

    # Redirecciona a la vista de lista de todas las notas (con el patrón de url, especificando el id de la nota modificada), si la edición fue exitosa.
    def get_success_url(self):
        return reverse('mynotes:note_detail', kwargs={'pk': self.object.pk})

class NoteDeleteView(generic.DeleteView): # DELETE.
    model = Note
    template_name = "note_detail.html"
    context_object_name = "note"

    # Redirecciona a la vista de lista de todas las notas, si la edición fue exitosa.
    def get_success_url(self):
        return reverse('mynotes:note_list')