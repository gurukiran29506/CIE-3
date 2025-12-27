def vehicle_details(v_id, v_name, price, yop):
    result = (
        f"Vehicle ID: {v_id}\n"
        f"Vehicle Name: {v_name}\n"
        f"Price: {price}\n"
        f"Year of Production: {yop}"
    )
    return result

if __name__ == "__main__":
    v_id="V001"
    v_name="Toyota Camry"
    price=95000
    yop=2009
    print(vehicle_details(v_id, v_name, price, yop))