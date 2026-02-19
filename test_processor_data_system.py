#Unit Tests - Processor32Bit
#Name: Kenny Huynh

from processor_data_system import Processor32Bit, MIN_INT32, MAX_INT32


def run_tests():
    processor = Processor32Bit()

    test_cases = [
        123,                     #Positive
        0,                       #Zero
        -123,                    #Negative
        MAX_INT32,               #Boundary max
        MIN_INT32,               #Boundary min
        MAX_INT32 + 1,           #Overflow positive
        MIN_INT32 - 1            #Overflow negative
    ]

    for value in test_cases:
        processor.parse_input(value)
        result = processor.get_output("DEC")

        print("\nInput:", value)
        print("Output:", result["value_out"])
        print("Overflow:", result["overflow"])
        print("Saturated:", result["saturated"])
        print("Binary:", processor.binary_32)
        print("Hex:", processor.get_output("HEX")["value_out"])


if __name__ == "__main__":
    run_tests()
