def validate_nutrition_input(input_data):
    if not isinstance(input_data, dict):
        raise ValueError("Input data must be a dictionary.")
    
    required_keys = ['calories', 'protein', 'carbohydrates', 'fats']
    for key in required_keys:
        if key not in input_data:
            raise ValueError(f"Missing required key: {key}")
    
    if not all(isinstance(input_data[key], (int, float)) for key in required_keys):
        raise ValueError("All values must be numeric.")

def validate_danger_signs_input(input_data):
    if not isinstance(input_data, list):
        raise ValueError("Input data must be a list.")
    
    valid_signs = {'bleeding', 'severe_headache', 'vision_changes', 'severe_abdominal_pain', 'swelling'}
    for sign in input_data:
        if sign not in valid_signs:
            raise ValueError(f"Invalid danger sign: {sign}")

def validate_user_query(query):
    if not isinstance(query, str):
        raise ValueError("Query must be a string.")
    
    if len(query) == 0:
        raise ValueError("Query cannot be empty.")