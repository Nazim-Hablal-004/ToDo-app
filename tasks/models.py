from django.db import models

# Create your models here.


class Task(models.Model): 
    title = models.CharField(max_length= 255) #titre de la tache
    description = models.TextField(blank=True, null=True) #description de la tache
    due_date = models.DateField(blank=True, null=True) #Date de la tache 
    completed = models.BooleanField(default=False) #Etat termine ou pas 

    def __str__ (self) : 
        return self.title



class SubTask(models.Model): 
    task = models.ForeignKey(Task, related_name="subtasks", on_delete= models.CASCADE)
    title = models.CharField(max_length =255)
    completed = models.BooleanField(default=False)


    def __str__ (self):
        return f"{self.title} (de {self.task.title})"
