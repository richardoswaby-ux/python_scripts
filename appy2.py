
# Q1) Lookup with a fallback

from pydantic import BaseModel, Field, ValidationError


def print_item_price(price_map, item_name):
    if item_name in price_map:
        print(f"{item_name} costs {price_map[item_name]}")
    else:
        print(f"{item_name} not found")

# Test
print_item_price({"bread": 280, "milk": 220}, "bread")
print_item_price({"bread": 280, "milk": 220}, "cheese")


# Q2) Update a dict (add or overwrite)

def set_student_score(scores, name, score):
    # Adds or overwrites the score for the given name
    scores[name] = score 
    print(scores)

# Test
scores = {"Kai": 64, "Zara": 91}
set_student_score(scores, "Kai", 70)
set_student_score(scores, "Mia", 88)

# Q3) Frequency counter



def count_codes(codes):
    code_counts = {}
    # Iterate through the list of status codes
    for code in codes:
        if code in code_counts:
            code_counts[code] += 1
        else:
            code_counts[code] = 1
    print(code_counts)

# Test
codes = ["OK", "OK", "FAIL", "OK", "WARN", "FAIL"]
count_codes(codes)



# Q4.1: Create the model
class Reading(BaseModel):
    device_id: str
    temperature: float
    humidity: float
    # Validates that battery level reflects physical hardware limits (0-100%)
    battery: int = Field(ge=0, le=100) 

# Q4.2: Validation function
def validate_reading(data):
    try:
        # Attempt to ingest the raw dictionary into the structured model
        reading = Reading(**data)
        print("VALID")
        print(reading)
    except ValidationError as e:
        # Captures errors if data types mismatch or hardware constraints are violated
        print("INVALID")
        print(e)

# Test Data
valid_data = {
    "device_id": "esp32-1",
    "temperature": 28.7,
    "humidity": 61.2,
    "battery": 88
}

invalid_data = {
    "device_id": "esp32-1",
    "temperature": "hot", # Invalid type
    "humidity": 61.2,
    "battery": 180        # Violated hardware constraint (>100)
}

# Run Tests
print("--- Testing Valid Data ---")
validate_reading(valid_data)
print("\n--- Testing Invalid Data ---")
validate_reading(invalid_data)

