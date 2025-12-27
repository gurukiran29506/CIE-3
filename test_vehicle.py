from vehicle import vehicle_details

def test_vehicle_details():
    v_id = "V001"
    v_name = "Toyota Camry"
    price = 95000
    yop = 2009
    salary = 75000
    expected_output = (
        "Vehicle ID: V001\n"
        "Vehicle Name: Toyota Camry\n"
        "Price: 95000\n"
        "Year of Production: 2009"
    )
    assert vehicle_details(v_id, v_name, price, yop) == expected_output