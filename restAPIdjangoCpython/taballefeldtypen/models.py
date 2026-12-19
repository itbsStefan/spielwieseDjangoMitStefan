from django.db import models

"""
entstanden durch
python manage.py startapp taballefeldtypen

verbose_name and verbose_name_plural
class Taballefeldtypen
    done=BooleanField(default=False) default value of BooleanField is None
    ID:'django.db.models.BigAutoField'
    models.PositiveIntegerField()
   -/+Int        models.BigIntegerField()
 bytes, bytearray, memoryview = models.BinaryField(editable = True,max_length=255) default non-editable
    text          models.CharField(max_length = 200)
    models.TextField()
    models.GenericIPAddressField())
    models.URLField(max_length = 200)
    models.SlugField(max_length = 200)
field_name = models.SlugField(max_length=200, allow_unicode=True)
    updated_at  = models.DateField(auto_now=True) only the date (year, month, day)
    models.TimeField()),
from django.utils import timezone _field=timezone.now()
        models.FloatField()
field = models.DecimalField(
        max_digits = 5,
        decimal_places = 2
    )
    models.FileField(upload_to ='uploads/')
              upload_to ='uploads/% Y/% m/% d/'
 created_on
 release_date = models.DateField(readonly=True, auto_now_add=True),
pub_date = models.DateTimeField(db_default=Now(),
    db_comment="Date and time when the article was published",)
options
Field.primary_key, exist it won’t add the automatic id column.
                primary_key = True,
                serialize = False, 
                unique=True,
                max_length
                default="nix", 
                null=true, 
                blank=true,
                editable = False,
                validators
                db_column
                help_text
                verbose_name ='ID'
error_messages ={"msg":"is not for edit.")}
"- Select an option -".                    
MedalType = models.TextChoices("MedalType", "GOLD SILVER BRONZE")               
choices=MedalType,

Relational fields                       on_delete = models.SET_NULL,
album = models.ForeignKey(AndereKlasse, on_delete = models.CASCADE)
authors = models.ManyToManyField(Author)
vehicle = models.OneToOneField(Vehicle,on_delete = models.CASCADE, primary_key = True)
on_delete=models.PROTECT
blank=true,
"""
# Plural Ordner erste Teiel von taballefeldtypen_taballefeldtypen
# Singularform zweite Teiel des Tabellennams
class Taballefeldtypen(models.Model):
    """
    "description": ...
    """
    # es gibt immer ein autonum id Feld
    text16 = models.CharField(null=True, max_length = 16,verbose_name ='16ZeichenText',)

#    content=models.CharField(max_length=400)
#    priority=models.CharField(max_length=10,choices=PRIORITIES)
#    done=models.BooleanField(default=False)

    def __str__(self):
        return self.content
    #def save(self, **kwargs):
    #    do_something()
    #    super().save(**kwargs)  # Call the "real" save() method.
    #    do_something_else()        
    
    class Meta:
        ordering = ['text16']
        def __unicode__(self):
            return self.title
