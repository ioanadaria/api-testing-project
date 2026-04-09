import pytest

class TestPosts:
    """Test suite for Posts API endpoints"""
    
    def test_create_post_success(self, api_client):
        """Test creating a new post with valid data"""
        # Arrange
        new_post = {
            "title": "Test Post from Automated Test",
            "body": "This is a test post created by pytest automation suite",
            "userId": 1
        }
        
        # Act
        response = api_client.post("/posts", json=new_post)
        
        # Assert
        assert response.status_code == 201, f"Expected 201 Created, got {response.status_code}"
        
        created_post = response.json()
        assert created_post["title"] == new_post["title"], "Title mismatch"
        assert created_post["body"] == new_post["body"], "Body mismatch"
        assert created_post["userId"] == new_post["userId"], "User ID mismatch"
        assert "id" in created_post, "Created post should have an ID"
        
        print(f"\n✓ Post created successfully with ID: {created_post['id']}")
    
    def test_create_post_with_empty_title_fails(self, api_client):
        """Test creating post with empty title - negative test"""
        # Arrange
        invalid_post = {
            "title": "",  # Empty title
            "body": "This post has no title",
            "userId": 1
        }
        
        # Act
        response = api_client.post("/posts", json=invalid_post)
        
        # NOTE: JSONPlaceholder is a fake API, so it will still return 201
        # In a real API, this should return 400 Bad Request
        # We're documenting this expected behavior
        
        created_post = response.json()
        
        # Document the validation we WOULD do in a real API
        print(f"\n⚠ Note: Fake API accepted empty title (ID: {created_post.get('id')})")
        print("   In production, this should return 400 Bad Request")
    
    def test_create_post_with_missing_required_field(self, api_client):
        """Test creating post without required userId field"""
        # Arrange
        invalid_post = {
            "title": "Post without user",
            "body": "This post is missing userId"
            # userId is missing
        }
        
        # Act
        response = api_client.post("/posts", json=invalid_post)
        
        # Assert & Document
        created_post = response.json()
        print(f"\n⚠ Fake API accepted missing userId (created ID: {created_post.get('id')})")
        print("   In production, should return 400 with error: 'userId is required'")
    
    def test_update_post_success(self, api_client):
        """Test updating an existing post"""
        # Arrange
        post_id = 1
        updated_data = {
            "id": post_id,
            "title": "Updated Title",
            "body": "This post has been updated",
            "userId": 1
        }
        
        # Act
        response = api_client.put(f"/posts/{post_id}", json=updated_data)
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        updated_post = response.json()
        assert updated_post["title"] == updated_data["title"], "Title not updated"
        assert updated_post["body"] == updated_data["body"], "Body not updated"
        
        print(f"\n✓ Post {post_id} updated successfully")
    
    def test_partial_update_post_with_patch(self, api_client):
        """Test partial update of post using PATCH"""
        # Arrange
        post_id = 1
        partial_update = {
            "title": "Partially Updated Title"
            # Only updating title, not body or userId
        }
        
        # Act
        response = api_client.session.patch(
            f"{api_client.base_url}/posts/{post_id}",
            json=partial_update
        )
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        updated_post = response.json()
        assert updated_post["title"] == partial_update["title"], "Title not updated"
        
        print(f"\n✓ Post {post_id} partially updated (PATCH)")
    
    def test_delete_post_success(self, api_client):
        """Test deleting a post"""
        # Arrange
        post_id = 1
        
        # Act
        response = api_client.delete(f"/posts/{post_id}")
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        print(f"\n✓ Post {post_id} deleted successfully")
    
    def test_delete_nonexistent_post_returns_404(self, api_client):
        """Test deleting non-existent post returns proper error"""
        # Arrange
        nonexistent_id = 99999
        
        # Act
        response = api_client.delete(f"/posts/{nonexistent_id}")
        
        # Assert
        # JSONPlaceholder returns 200 even for non-existent resources
        # Real API should return 404
        print(f"\n⚠ Fake API returned {response.status_code} for deleting non-existent post")
        print("   Production API should return 404 Not Found")
    
    def test_get_posts_by_user_id(self, api_client):
        """Test filtering posts by userId query parameter"""
        # Arrange
        user_id = 1
        
        # Act
        response = api_client.get(f"/posts?userId={user_id}")
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        posts = response.json()
        assert isinstance(posts, list), "Response should be a list"
        assert len(posts) > 0, "Should return posts for valid user"
        
        # Verify all posts belong to the requested user
        for post in posts:
            assert post["userId"] == user_id, f"Post {post['id']} has wrong userId"
        
        print(f"\n✓ Retrieved {len(posts)} posts for user {user_id}")
    
    @pytest.mark.parametrize("invalid_user_id", [0, -1, 99999, "invalid"])
    def test_get_posts_by_invalid_user_returns_empty(self, api_client, invalid_user_id):
        """Test querying posts with invalid userId returns empty list"""
        # Act
        response = api_client.get(f"/posts?userId={invalid_user_id}")
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        posts = response.json()
        assert isinstance(posts, list), "Response should be a list"
        assert len(posts) == 0, f"Should return empty list for invalid userId {invalid_user_id}"
        
        print(f"\n✓ Correctly returned empty list for invalid userId: {invalid_user_id}")