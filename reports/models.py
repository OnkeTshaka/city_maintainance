from django.contrib.gis.db import models as gis_models
from django.db import models
from django.utils import timezone


# Create your models here.
class Report(models.Model):

	PRIORITY_CHOICES =[
		('Low','Low'),
		('Medium','Medium'),
		('High','High')
	]

	STATUS_CHOICES=[
		('Pending','Pending'),
		('Reviewed','Reviewed'),
		('Scheduled','Scheduled'),
		('In Progress','In Progress'),
		('Completed','Completed'),
	]

	TYPE_CHOICES =[
		('Pothole','Pothole'),
		('Street Light Out','Street Light Out'),
		('Graffiti','Graffiti'),
		('Broken Sidewalk','Broken Sidewalk'),
		('Trash/Debris','Trash/Debris'),
		('Damaged Sign','Damaged Sign'),
		('Other','Other'),
	]

	type = models.CharField(max_length=100, choices=TYPE_CHOICES)
	location = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='Medium')
	status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
	photo = models.ImageField(upload_to='reports/%Y/%m/%d/', blank=True, null=True)
	votes = models.IntegerField()
	location_point = gis_models.PointField(geography=True, null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-created_at']
		indexes = [
			models.Index(fields=['status']),
			models.Index(fields=['priority']),
			models.Index(fields=['-created_at']),
		]
	def __str__(self):
		return f"{self.type} - {self.location}"

	def vote(self):
		self.votes += 1
		self.save(update_fields=['votes'])

class StatusTimeLine(models.Model):
	report = models.ForeignKey(Report, on_delete=models.CASCADE, related_name='timeline')
	status= models.CharField(max_length=50)
	notes = models.TextField(blank=True)
	timestamp= models.DateTimeField(auto_add_now=True)

	class Meta:
		ordering= ['timestamp']

	def __str__(self):
		return f"{self.report.id}"
