import subprocess
import time
import requests
import os

from dotenv import load_dotenv
load_dotenv()   # ✅ ahora lee el archivo .env

# Obtener URL base desde variable de entorno o usar un valor por defecto
BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:5000")

def test_system_add_operation():
    # Iniciar el servidor Flask
    process = subprocess.Popen(["flask", "run"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # Esperar a que arranque
    time.sleep(1.5)

    try:
        response = requests.get(f"{BASE_URL}/calc/add/20/30")

        assert response.status_code == 200
        assert response.text == "50"

    finally:
        # Finalizar el servidor Flask
        process.terminate()

def test_system_multiply_operation():
    process = subprocess.Popen(["flask", "run"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(1.5)

    try:
        response = requests.get(f"{BASE_URL}/calc/multiply/4/5")

        assert response.status_code == 200
        assert response.text == "20"
    finally:
        process.terminate()
def test_system_multiply_operation():
    process = subprocess.Popen(["flask", "run"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(1.5)

    try:
        response = requests.get(f"{BASE_URL}/calc/multiply/4/5")

        # Cambiar el código esperado de 200 a 400
        assert response.status_code == 400 
        
        # Opcional: Verifica el mensaje de error también, como en tu test de integración
        assert "no permissions" in response.text.lower() 

    finally:
        process.terminate()


def test_system_sqrt_negative():
    process = subprocess.Popen(["flask", "run"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(1.5)

    try:
        response = requests.get(f"{BASE_URL}/calc/sqrt/-16")

        assert response.status_code == 400
        assert "numeros negaticos" in response.text
    finally:
        process.terminate()
