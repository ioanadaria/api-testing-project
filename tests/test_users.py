import pytest

class TestUsers:
    """Test suite for User API endpoints"""
    
    def test_get_user_by_id_success(self, api_client):
        """Test retrieving a valid user by ID"""
        # Arrange
        user_id = 1
        
        # Act
        response = api_client.get(f"/users/{user_id}")
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        user_data = response.json()
        assert user_data["id"] == user_id, "User ID mismatch"
        assert "name" in user_data, "Missing 'name' field"
        assert "email" in user_data, "Missing 'email' field"
        assert "@" in user_data["email"], "Invalid email format"
        assert user_data["name"] != "", "User name should not be empty"
        
        print(f"\n✓ User retrieved: {user_data['name']} ({user_data['email']})")
    
    def test_get_user_invalid_id_returns_404(self, api_client):
        """Test requesting a non-existent user ID returns 404"""
        # Arrange
        invalid_user_id = 99999
        
        # Act
        response = api_client.get(f"/users/{invalid_user_id}")
        
        # Assert
        assert response.status_code == 404, f"Expected 404 for invalid user, got {response.status_code}"
        print(f"\n✓ Correctly returned 404 for non-existent user ID {invalid_user_id}")
    
    def test_get_user_with_string_id_returns_404(self, api_client):
        """Test requesting user with string ID instead of integer"""
        # Arrange
        invalid_user_id = "invalid_string"
        
        # Act
        response = api_client.get(f"/users/{invalid_user_id}")
        
        # Assert
        assert response.status_code == 404, f"Expected 404 for string user ID, got {response.status_code}"
        print(f"\n✓ API correctly rejected string user ID: '{invalid_user_id}'")
    
    def test_get_all_users_returns_list(self, api_client):
        """Test retrieving all users returns a list of user objects"""
        # Act
        response = api_client.get("/users")
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        users = response.json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) > 0, "Users list should not be empty"
        
        # Validate structure of first user
        first_user = users[0]
        required_fields = ["id", "name", "username", "email", "address", "phone", "website", "company"]
        for field in required_fields:
            assert field in first_user, f"Missing required field: {field}"
        
        print(f"\n✓ Retrieved {len(users)} users successfully")
    
    def test_get_user_response_time_acceptable(self, api_client):
        """Test API response time is under 2 seconds (performance validation)"""
        # Arrange
        user_id = 1
        max_response_time = 2.0  # seconds
        
        # Act
        import time
        start_time = time.time()
        response = api_client.get(f"/users/{user_id}")
        elapsed_time = time.time() - start_time
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert elapsed_time < max_response_time, f"Response time {elapsed_time:.2f}s exceeded {max_response_time}s threshold"
        
        print(f"\n✓ Response time: {elapsed_time:.3f}s (within acceptable range)")
    
    def test_get_user_email_validation(self, api_client):
        """Test all users have valid email formats"""
        # Act
        response = api_client.get("/users")
        
        # Assert
        assert response.status_code == 200
        users = response.json()
        
        invalid_emails = []
        for user in users:
            email = user.get("email", "")
            # Basic email validation
            if "@" not in email or "." not in email:
                invalid_emails.append(f"User {user['id']}: {email}")
        
        assert len(invalid_emails) == 0, f"Found invalid email formats: {invalid_emails}"
        print(f"\n✓ All {len(users)} users have valid email formats")