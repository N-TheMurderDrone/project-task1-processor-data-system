#Qualcomm IoT Reference Processor - Data System Prototype
#Name: Kenny Huynh
#Course: Computer Architecture
#Task 1: Data Systems

MIN_INT32 = -2**31
MAX_INT32 = 2**31 - 1


class Processor32Bit:
    def __init__(self):
        self.overflow = 0
        self.saturated = 0
        self.internal_value = 0  #Stored as signed int
        self.binary_32 = ""      #32-bit two's complement string

    def parse_input(self, x):
        """
        Parse decimal input and apply saturation if needed.
        """
        self.overflow = 0
        self.saturated = 0

        if x > MAX_INT32:
            self.overflow = 1
            self.saturated = 1
            self.internal_value = MAX_INT32

        elif x < MIN_INT32:
            self.overflow = 1
            self.saturated = 1
            self.internal_value = MIN_INT32

        else:
            self.internal_value = x

        self._convert_to_binary()

    def _convert_to_binary(self): #Convert internal signed integer to 32-bit two's complement binary.
        masked_value = self.internal_value & 0xFFFFFFFF
        self.binary_32 = format(masked_value, '032b')

    def get_output(self, fmt): #Return value in requested format along with flags.
        fmt = fmt.upper()

        if fmt == "DEC":
            value_out = str(self.internal_value)

        elif fmt == "BIN":
            value_out = self.binary_32

        elif fmt == "HEX":
            hex_value = format(self.internal_value & 0xFFFFFFFF, '08X')
            value_out = "0x" + hex_value

        else:
            raise ValueError("Invalid format selector. Use DEC, BIN, or HEX.")

        return {
            "value_out": value_out,
            "overflow": self.overflow,
            "saturated": self.saturated
        }

#CLI Interface

def main():
    processor = Processor32Bit()

    try:
        x = int(input("Enter signed decimal integer: "))
        fmt = input("Select output format (DEC, BIN, HEX): ")

        processor.parse_input(x)
        result = processor.get_output(fmt)

        print("\n=== RESULT ===")
        print("Value:", result["value_out"])
        print("Overflow:", result["overflow"])
        print("Saturated:", result["saturated"])

    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
