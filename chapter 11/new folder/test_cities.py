import city_functions as city

def test_city():
    """Test the city function with various inputs."""
    # Test basic functionality
    assert city("paris", "france") == "Paris, France"
    assert city("new york", "usa") == "New York, Usa"
    # Test with already capitalized input
    assert city("London", "England") == "London, England"
    # Test with mixed case
    assert city("ToKyO", "jApAn") == "Tokyo, Japan"
    # Test with multi-word city names
    assert city("san francisco", "usa") == "San Francisco, Usa"
    print("All tests passed!")

test_city()