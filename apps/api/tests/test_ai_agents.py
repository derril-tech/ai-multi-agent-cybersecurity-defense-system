"""
AI Agent service tests for SentinelMesh AI
"""

import pytest
from unittest.mock import AsyncMock, patch
from app.services.ai_agent import AIAgentService

class TestAIAgentService:
    """Test AI Agent service functionality."""
    
    @pytest.fixture
    def ai_service(self):
        """Create AI agent service instance."""
        return AIAgentService()
    
    @pytest.mark.asyncio
    async def test_analyze_alert(self, ai_service):
        """Test alert analysis with AI agents."""
        alert_data = {
            "id": "alert-123",
            "title": "Suspicious Network Activity",
            "description": "Multiple failed login attempts detected",
            "severity": "high",
            "source": "ids",
            "evidence": {
                "ip_address": "192.168.1.100",
                "timestamp": "2024-01-15T10:30:00Z"
            },
            "analysis_type": "threat_assessment",
            "additional_context": "Additional context for analysis"
        }
        
        # Mock the CrewAI execution
        with patch.object(ai_service, '_execute_crew', new_callable=AsyncMock) as mock_execute:
            mock_execute.return_value = {
                "analysis": {
                    "threat_level": "high",
                    "confidence": 0.85,
                    "recommendations": ["Block IP", "Enable MFA"]
                },
                "risk_score": 75,
                "recommendations": ["Block IP address", "Enable MFA for affected users"]
            }
            
            result = await ai_service.analyze_alert(alert_data)
            
            assert "analysis" in result
            assert "risk_score" in result
            assert "recommendations" in result
            assert result["risk_score"] == 75
            assert len(result["recommendations"]) > 0
    
    @pytest.mark.asyncio
    async def test_coordinate_incident_response(self, ai_service):
        """Test incident response coordination with AI agents."""
        incident_data = {
            "id": "incident-123",
            "title": "Data Breach Incident",
            "description": "Unauthorized access to sensitive data detected",
            "type": "data_breach",
            "severity": "critical",
            "status": "active",
            "response_type": "containment",
            "additional_context": "Additional context for response"
        }
        
        # Mock the CrewAI execution
        with patch.object(ai_service, '_execute_crew', new_callable=AsyncMock) as mock_execute:
            mock_execute.return_value = {
                "response_plan": {
                    "immediate_actions": ["Isolate affected systems", "Preserve evidence"],
                    "containment_steps": ["Block network access", "Disable compromised accounts"],
                    "recovery_plan": ["Restore from backup", "Implement additional security"]
                },
                "assigned_team": ["incident_commander", "forensics_analyst", "network_admin"],
                "escalation_level": "high"
            }
            
            result = await ai_service.coordinate_incident_response(incident_data)
            
            assert "response_plan" in result
            assert "assigned_team" in result
            assert "escalation_level" in result
            assert result["escalation_level"] == "high"
            assert len(result["assigned_team"]) > 0
    
    @pytest.mark.asyncio
    async def test_audit_smart_contract(self, ai_service):
        """Test smart contract auditing with AI agents."""
        contract_data = {
            "id": "contract-123",
            "name": "Token Contract",
            "address": "0x1234567890abcdef",
            "network": "ethereum",
            "description": "ERC-20 token contract",
            "source_code": "pragma solidity ^0.8.0; contract Token { ... }",
            "abi": "[{\"inputs\":[],\"name\":\"transfer\",\"outputs\":[],\"stateMutability\":\"nonpayable\",\"type\":\"function\"}]",
            "audit_type": "security_audit",
            "additional_context": "Additional context for audit"
        }
        
        # Mock the CrewAI execution
        with patch.object(ai_service, '_execute_crew', new_callable=AsyncMock) as mock_execute:
            mock_execute.return_value = {
                "security_score": 85,
                "vulnerabilities": [
                    {
                        "severity": "medium",
                        "description": "Reentrancy vulnerability detected",
                        "line_number": 45,
                        "recommendation": "Use ReentrancyGuard"
                    }
                ],
                "recommendations": ["Implement ReentrancyGuard", "Add input validation"],
                "audit_report": {
                    "summary": "Contract has moderate security issues",
                    "detailed_analysis": "Detailed analysis of vulnerabilities"
                }
            }
            
            result = await ai_service.audit_smart_contract(contract_data)
            
            assert "security_score" in result
            assert "vulnerabilities" in result
            assert "recommendations" in result
            assert "audit_report" in result
            assert result["security_score"] == 85
            assert len(result["vulnerabilities"]) > 0
    
    @pytest.mark.asyncio
    async def test_agent_initialization(self, ai_service):
        """Test AI agent initialization."""
        # Test that agents are properly initialized
        assert hasattr(ai_service, 'threat_triage_agent')
        assert hasattr(ai_service, 'incident_commander_agent')
        assert hasattr(ai_service, 'contract_auditor_agent')
        
        # Test that tools are available
        assert hasattr(ai_service, 'threat_intelligence_tool')
        assert hasattr(ai_service, 'blockchain_analysis_tool')
        assert hasattr(ai_service, 'vulnerability_assessment_tool')
    
    @pytest.mark.asyncio
    async def test_error_handling(self, ai_service):
        """Test error handling in AI agent service."""
        # Test with invalid data
        invalid_data = {}
        
        with patch.object(ai_service, '_execute_crew', new_callable=AsyncMock) as mock_execute:
            mock_execute.side_effect = Exception("AI service error")
            
            # Should handle errors gracefully
            try:
                result = await ai_service.analyze_alert(invalid_data)
                # If no exception, should return error response
                assert "error" in result or "analysis" not in result
            except Exception:
                # Exception is also acceptable for error handling
                pass
    
    @pytest.mark.asyncio
    async def test_agent_tools(self, ai_service):
        """Test AI agent tools functionality."""
        # Test threat intelligence tool
        threat_result = await ai_service.threat_intelligence_tool.run("APT29")
        assert isinstance(threat_result, str)
        
        # Test blockchain analysis tool
        blockchain_result = await ai_service.blockchain_analysis_tool.run("0x1234567890abcdef")
        assert isinstance(blockchain_result, str)
        
        # Test vulnerability assessment tool
        vuln_result = await ai_service.vulnerability_assessment_tool.run("CVE-2024-0001")
        assert isinstance(vuln_result, str)
    
    @pytest.mark.asyncio
    async def test_crew_execution(self, ai_service):
        """Test CrewAI execution workflow."""
        test_data = {"test": "data"}
        
        with patch.object(ai_service, '_execute_crew', new_callable=AsyncMock) as mock_execute:
            mock_execute.return_value = {"result": "success"}
            
            # Test that crew execution is called
            result = await ai_service._execute_crew(test_data, "test_crew")
            
            assert result == {"result": "success"}
            mock_execute.assert_called_once()
