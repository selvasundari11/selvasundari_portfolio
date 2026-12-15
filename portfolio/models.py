from django.db import models


class SkillGroup(models.Model):
    """A row in the Skills section, e.g. Backend -> Python, Django, MySQL."""

    name = models.CharField(max_length=60)
    skills = models.CharField(max_length=300, help_text="Separate skills with commas.")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name

    @property
    def skill_list(self):
        return [s.strip() for s in self.skills.split(",") if s.strip()]


class Experience(models.Model):
    """A work, internship or training entry in the timeline."""

    role = models.CharField(max_length=100)
    organisation = models.CharField(max_length=120)
    place = models.CharField(max_length=80, blank=True)
    period = models.CharField(max_length=60, help_text="Example: Feb 2014 - Jul 2018")
    points = models.TextField(help_text="One bullet point per line.")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.role} - {self.organisation}"

    @property
    def point_list(self):
        return [p.strip() for p in self.points.splitlines() if p.strip()]


class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    stack = models.CharField(max_length=200, help_text="Separate technologies with commas.")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title

    @property
    def stack_list(self):
        return [s.strip() for s in self.stack.split(",") if s.strip()]


class ContactMessage(models.Model):
    """Messages sent from the contact form. Read them in /admin/."""

    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField(max_length=2000)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.created:%d %b %Y})"
