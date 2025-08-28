from django.test import TestCase
import requests
# Create your tests here.


request = requests.get("http://localhost:8000")
# ceci veut dire que nous faisons une requête GET à l'URL spécifiée
print(request.json())
