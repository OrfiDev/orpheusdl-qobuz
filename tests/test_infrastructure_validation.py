"""
Infrastructure validation tests to verify testing setup is working correctly.
These tests ensure that pytest, fixtures, and coverage reporting work as expected.
"""

import pytest
import sys
from pathlib import Path


class TestInfrastructure:
    """Test suite to validate testing infrastructure setup."""

    def test_pytest_working(self):
        """Verify pytest is functioning correctly."""
        assert True

    def test_python_version(self):
        """Verify Python version compatibility."""
        assert sys.version_info >= (3, 8), "Python 3.8 or higher required"

    def test_project_structure_exists(self):
        """Verify basic project structure exists."""
        project_root = Path(__file__).parent.parent
        
        # Check main module files exist
        assert (project_root / "__init__.py").exists()
        assert (project_root / "interface.py").exists()
        assert (project_root / "qobuz_api.py").exists()
        assert (project_root / "README.md").exists()
        assert (project_root / "pyproject.toml").exists()

    def test_tests_directory_structure(self):
        """Verify test directory structure is correct."""
        tests_dir = Path(__file__).parent
        
        assert tests_dir.name == "tests"
        assert (tests_dir / "__init__.py").exists()
        assert (tests_dir / "conftest.py").exists()
        assert (tests_dir / "unit" / "__init__.py").exists()
        assert (tests_dir / "integration" / "__init__.py").exists()


class TestFixtures:
    """Test suite to validate pytest fixtures are working."""

    def test_temp_dir_fixture(self, temp_dir):
        """Test temp_dir fixture provides working directory."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test we can create files in temp directory
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists()
        assert test_file.read_text() == "test content"

    def test_mock_requests_session_fixture(self, mock_requests_session):
        """Test mock_requests_session fixture is properly configured."""
        assert hasattr(mock_requests_session, 'get')
        assert hasattr(mock_requests_session, 'post')
        assert hasattr(mock_requests_session, 'headers')

    def test_mock_qobuz_response_fixture(self, mock_qobuz_response):
        """Test mock_qobuz_response fixture contains expected data."""
        assert 'user' in mock_qobuz_response
        assert 'user_auth_token' in mock_qobuz_response
        assert 'tracks' in mock_qobuz_response
        assert mock_qobuz_response['user']['id'] == 12345

    def test_mock_module_controller_fixture(self, mock_module_controller):
        """Test mock_module_controller fixture is properly configured."""
        assert hasattr(mock_module_controller, 'module_settings')
        assert 'app_id' in mock_module_controller.module_settings
        assert 'app_secret' in mock_module_controller.module_settings
        assert hasattr(mock_module_controller, 'temporary_settings_controller')

    def test_sample_data_fixtures(self, sample_track_data, sample_album_data):
        """Test sample data fixtures contain expected structure."""
        # Test track data
        assert 'id' in sample_track_data
        assert 'title' in sample_track_data
        assert 'performer' in sample_track_data
        
        # Test album data  
        assert 'id' in sample_album_data
        assert 'title' in sample_album_data
        assert 'tracks' in sample_album_data

    def test_qobuz_urls_fixture(self, qobuz_urls):
        """Test qobuz_urls fixture contains all URL types."""
        expected_types = ['track', 'album', 'playlist', 'artist']
        for url_type in expected_types:
            assert url_type in qobuz_urls
            assert qobuz_urls[url_type].startswith('https://open.qobuz.com/')

    def test_quality_mappings_fixture(self, quality_mappings):
        """Test quality_mappings fixture contains expected mappings."""
        expected_qualities = ['MINIMUM', 'LOW', 'MEDIUM', 'HIGH', 'LOSSLESS', 'HIFI']
        for quality in expected_qualities:
            assert quality in quality_mappings
            assert isinstance(quality_mappings[quality], int)


@pytest.mark.unit
class TestMarkersWork:
    """Test that pytest markers are working correctly."""

    def test_unit_marker(self):
        """Test unit marker can be used."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test slow marker can be used."""
        assert True


@pytest.mark.integration  
class TestIntegrationMarker:
    """Test integration marker works."""

    def test_integration_marker(self):
        """Test integration marker can be used."""
        assert True


class TestCoverageTracking:
    """Test that coverage tracking is working."""

    def test_function_with_coverage(self):
        """Simple function to verify coverage tracking."""
        def sample_function(x):
            if x > 0:
                return x * 2
            else:
                return 0
        
        # Test both branches to ensure coverage
        assert sample_function(5) == 10
        assert sample_function(-1) == 0
        assert sample_function(0) == 0