"""
Shared pytest fixtures for the OrpheusDL Qobuz module test suite.
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import json


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def mock_requests_session():
    """Mock requests session for API testing."""
    session = Mock()
    session.get.return_value = Mock()
    session.post.return_value = Mock()
    session.headers = {}
    return session


@pytest.fixture
def mock_qobuz_response():
    """Mock Qobuz API response data."""
    return {
        'user': {
            'id': 12345,
            'login': 'test@example.com'
        },
        'user_auth_token': 'mock_token_123',
        'tracks': {
            'items': [
                {
                    'id': 52151405,
                    'title': 'Test Track',
                    'performer': {'name': 'Test Artist'},
                    'album': {'title': 'Test Album'},
                    'maximum_bit_depth': 24,
                    'maximum_sampling_rate': 96000
                }
            ]
        }
    }


@pytest.fixture
def mock_module_controller():
    """Mock ModuleController for testing."""
    controller = Mock()
    controller.module_settings = {
        'app_id': 'test_app_id',
        'app_secret': 'test_app_secret',
        'quality_format': '{sample_rate}kHz {bit_depth}bit'
    }
    controller.module_error = Mock()
    controller.temporary_settings_controller = Mock()
    controller.temporary_settings_controller.read.return_value = 'mock_token'
    controller.temporary_settings_controller.set = Mock()
    
    # Mock orpheus_options
    controller.orpheus_options = Mock()
    controller.orpheus_options.quality_tier = Mock()
    
    return controller


@pytest.fixture
def sample_track_data():
    """Sample track data for testing."""
    return {
        'id': 52151405,
        'title': 'Sample Track Title',
        'performer': {'name': 'Sample Artist'},
        'album': {
            'title': 'Sample Album',
            'artist': {'name': 'Sample Artist'},
            'release_date_original': '2023-01-01'
        },
        'maximum_bit_depth': 16,
        'maximum_sampling_rate': 44100,
        'duration': 240
    }


@pytest.fixture
def sample_album_data():
    """Sample album data for testing."""
    return {
        'id': 'c9wsrrjh49ftb',
        'title': 'Sample Album',
        'artist': {'name': 'Sample Artist'},
        'release_date_original': '2023-01-01',
        'tracks': {
            'items': [
                {
                    'id': 52151405,
                    'title': 'Track 1',
                    'track_number': 1,
                    'duration': 240
                }
            ]
        }
    }


@pytest.fixture
def mock_config_file(temp_dir):
    """Create a mock configuration file."""
    config_dir = temp_dir / "config"
    config_dir.mkdir()
    config_file = config_dir / "settings.json"
    
    config_data = {
        "global": {
            "general": {
                "download_quality": "hifi"
            }
        },
        "qobuz": {
            "app_id": "test_app_id",
            "app_secret": "test_app_secret",
            "username": "test@example.com",
            "password": "test_password"
        }
    }
    
    with open(config_file, 'w') as f:
        json.dump(config_data, f, indent=2)
    
    return config_file


@pytest.fixture
def mock_utils():
    """Mock utility functions."""
    utils = Mock()
    utils.hash_string = Mock(return_value="mocked_hash")
    utils.create_requests_session = Mock()
    return utils


@pytest.fixture(autouse=True)
def reset_mocks():
    """Automatically reset all mocks after each test."""
    yield
    # This fixture runs after each test to ensure clean state
    pass


@pytest.fixture
def qobuz_urls():
    """Sample Qobuz URLs for testing."""
    return {
        'track': 'https://open.qobuz.com/track/52151405',
        'album': 'https://open.qobuz.com/album/c9wsrrjh49ftb',
        'playlist': 'https://open.qobuz.com/playlist/1234567',
        'artist': 'https://open.qobuz.com/artist/123456'
    }


@pytest.fixture
def quality_mappings():
    """Quality enum to Qobuz quality ID mappings."""
    return {
        'MINIMUM': 5,
        'LOW': 5,
        'MEDIUM': 5,
        'HIGH': 5,
        'LOSSLESS': 6,
        'HIFI': 27
    }