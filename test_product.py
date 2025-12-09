from product import product_info

def test_product_info():
    result = product_info(101, "Pen", 10, 5.50)
    expected = (
        "Product ID: 101\n"
        "Product Name: Pen\n"
        "Quantity: 10\n"
        "Price: ₹5.5"
    )
    assert result == expected
