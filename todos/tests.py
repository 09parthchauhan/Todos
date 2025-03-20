from django.test import TestCase
from .models import Todo

class TodoModelTest(TestCase):

    def setUp(self):
        self.todo = Todo.objects.create(title='Test Todo', completed=False)

    def test_todo_creation(self):
        self.assertEqual(self.todo.title, 'Test Todo')
        self.assertFalse(self.todo.completed)

    def test_todo_str(self):
        self.assertEqual(str(self.todo), 'Test Todo')