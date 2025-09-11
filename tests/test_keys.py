import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestCerrajeria:
    """Tests del dominio Cerrajería - Entidad: Trabajo"""

    def test_create_trabajo_success(self):
        """✅ Crear un trabajo exitoso"""
        data = {
            "id": 0,
            "tipo": "Duplicado de llave",
            "direccion": "Calle 123 #45-67",
            "fecha": "2025-09-15T10:00:00",
            "estado": "pendiente"
        }
        response = client.post("/trabajos/", json=data)
        assert response.status_code == 201
        body = response.json()
        assert body["tipo"] == data["tipo"]
        assert body["estado"] == "pendiente"

    def test_create_trabajo_missing_field(self):
        """❌ Error al crear trabajo sin dirección"""
        data = {
            "id": 0,
            "tipo": "Cambio de cerradura",
            "fecha": "2025-09-15T11:00:00"
        }
        response = client.post("/trabajos/", json=data)
        assert response.status_code == 422  # validación de FastAPI

    def test_get_trabajo_by_id(self):
        """✅ Obtener trabajo por ID"""
        data = {
            "id": 0,
            "tipo": "Instalación cerradura",
            "direccion": "Carrera 50 #10-20",
            "fecha": "2025-09-20T09:00:00",
            "estado": "pendiente"
        }
        created = client.post("/trabajos/", json=data).json()
        trabajo_id = created["id"]

        response = client.get(f"/trabajos/{trabajo_id}")
        assert response.status_code == 200
        assert response.json()["id"] == trabajo_id

    def test_cancel_trabajo(self):
        """🔍 Cancelar un trabajo"""
        data = {
            "id": 0,
            "tipo": "Apertura de puerta",
            "direccion": "Av Siempre Viva 742",
            "fecha": "2025-09-18T14:00:00",
            "estado": "pendiente"
        }
        created = client.post("/trabajos/", json=data).json()
        trabajo_id = created["id"]

        response = client.put(f"/trabajos/{trabajo_id}/cancelar")
        assert response.status_code == 200
        assert response.json()["estado"] == "cancelado"
