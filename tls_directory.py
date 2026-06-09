import struct


class TLSDirectory:
    def __init__(self, data, pe_32, pe_32_plus):
        self.tls_directory = data
        self.pe_32 = pe_32
        self.pe_32_plus = pe_32_plus

        if self.pe_32:
            self.tls_directory_format = '<6I'
        elif self.pe_32_plus:
            self.tls_directory_format = '<4Q2I'

        self.unpacked_tls_directory = struct.unpack(
            self.tls_directory_format, self.tls_directory)
        self.start_address_raw_data = self.unpacked_tls_directory[0]
        self.end_address_raw_data = self.unpacked_tls_directory[1]
        self.address_of_index = self.unpacked_tls_directory[2]
        self.address_of_callbacks = self.unpacked_tls_directory[3]
        self.size_of_zero_fill = self.unpacked_tls_directory[4]
        self.characteristics = self.reading_characteristics()

    def reading_characteristics(self):
        characteristics_data = self.unpacked_tls_directory[5]
        characteristics = []

        for i in range(32):
            bit = (characteristics_data >> i) & 1
            characteristics.append(bit)

        return characteristics

    def __str__(self):
        result = '\nTLS DIRECTORY:\n\n'
        result += (f'The starting address of the TLS template: '
                   f'{self.start_address_raw_data}\n')
        result += (f'The address of the last byte of the TLS, except for '
                   f'the zero fill: {self.end_address_raw_data}\n')
        result += (f'The location to receive the TLS index, which the loader'
                   f' assigns: {self.address_of_index}\n')
        result += (f'The pointer to an array of TLS callback functions: '
                   f'{self.address_of_callbacks}\n')
        result += (f'The size in bytes of the template, beyond the '
                   f'initialized data delimited by the Raw Data Start VA and'
                   f' Raw Data End VA fields: {self.size_of_zero_fill}\n')

        for i in range(32):
            result += f'{self.characteristics[i]}\n'

        return result
