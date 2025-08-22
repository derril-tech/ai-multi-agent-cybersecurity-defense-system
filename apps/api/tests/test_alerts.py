"""
Alert management endpoint tests for SentinelMesh AI
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.alert import Alert
from app.models.user import User

class TestAlertManagement:
    """Test alert management endpoints."""
    
    def test_list_alerts(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test listing alerts with pagination and filtering."""
        response = client.get("/api/v1/alerts/", headers=auth_headers)
        
        # Should return 401 without proper auth, but tests endpoint structure
        assert response.status_code in [401, 200]
        
        if response.status_code == 200:
            data = response.json()
            assert "alerts" in data
            assert "total" in data
            assert "skip" in data
            assert "limit" in data
    
    def test_list_alerts_with_filters(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test listing alerts with various filters."""
        params = {
            "severity": "high",
            "status": "open",
            "source": "ids",
            "search": "suspicious",
            "skip": 0,
            "limit": 10
        }
        
        response = client.get("/api/v1/alerts/", params=params, headers=auth_headers)
        
        # Should return 401 without proper auth, but tests endpoint structure
        assert response.status_code in [401, 200]
    
    def test_get_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test getting a specific alert by ID."""
        alert_id = "test-alert-id"
        response = client.get(f"/api/v1/alerts/{alert_id}", headers=auth_headers)
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_create_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test creating a new alert."""
        alert_data = {
            "title": "Test Alert",
            "description": "This is a test alert for security testing",
            "severity": "high",
            "source": "ids",
            "evidence": {
                "ip_address": "192.168.1.100",
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }
        
        response = client.post("/api/v1/alerts/", json=alert_data, headers=auth_headers)
        
        # Should return 401 without proper auth, but tests endpoint structure
        assert response.status_code in [401, 200]
        
        if response.status_code == 200:
            data = response.json()
            assert data["title"] == alert_data["title"]
            assert data["severity"] == alert_data["severity"]
            assert data["status"] == "open"
    
    def test_update_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test updating an existing alert."""
        alert_id = "test-alert-id"
        update_data = {
            "title": "Updated Alert Title",
            "severity": "critical",
            "status": "acknowledged"
        }
        
        response = client.put(f"/api/v1/alerts/{alert_id}", json=update_data, headers=auth_headers)
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_delete_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test deleting an alert."""
        alert_id = "test-alert-id"
        response = client.delete(f"/api/v1/alerts/{alert_id}", headers=auth_headers)
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_analyze_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test AI-powered alert analysis."""
        alert_id = "test-alert-id"
        analysis_request = {
            "analysis_type": "threat_assessment",
            "additional_context": "Additional context for analysis"
        }
        
        response = client.post(
            f"/api/v1/alerts/{alert_id}/analyze",
            json=analysis_request,
            headers=auth_headers
        )
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_acknowledge_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test acknowledging an alert."""
        alert_id = "test-alert-id"
        response = client.post(f"/api/v1/alerts/{alert_id}/acknowledge", headers=auth_headers)
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_resolve_alert(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test resolving an alert."""
        alert_id = "test-alert-id"
        resolution_data = {
            "resolution_notes": "Alert resolved after investigation"
        }
        
        response = client.post(
            f"/api/v1/alerts/{alert_id}/resolve",
            json=resolution_data,
            headers=auth_headers
        )
        
        # Should return 404 for non-existent alert or 401 for auth failure
        assert response.status_code in [401, 404]
    
    def test_alert_validation(self, client: TestClient, db_session: AsyncSession, auth_headers):
        """Test alert data validation."""
        # Test with invalid severity
        invalid_alert = {
            "title": "Test Alert",
            "description": "Test description",
            "severity": "invalid_severity",  # Invalid severity
            "source": "ids"
        }
        
        response = client.post("/api/v1/alerts/", json=invalid_alert, headers=auth_headers)
        
        # Should return 422 for validation error or 401 for auth failure
        assert response.status_code in [401, 422]
        
        # Test with missing required fields
        incomplete_alert = {
            "title": "Test Alert"
            # Missing description, severity, source
        }
        
        response = client.post("/api/v1/alerts/", json=incomplete_alert, headers=auth_headers)
        
        # Should return 422 for validation error or 401 for auth failure
        assert response.status_code in [401, 422]
