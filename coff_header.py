import struct
import values


class CoffHeader:
    def __init__(self, data):
        self.coff_header = data
        self.coff_format = '<I2H3I2H'
        self.unpacked_coff_header = struct.unpack(self.coff_format,
                                                  self.coff_header)
        self.signature = hex(self.unpacked_coff_header[0])
        self.machine = hex(self.unpacked_coff_header[1])
        self.number_of_sections = self.unpacked_coff_header[2]
        self.time_date_stamp = self.unpacked_coff_header[3]
        self.pointer_to_symbol_table = self.unpacked_coff_header[4]
        self.number_of_symbols = self.unpacked_coff_header[5]
        self.size_of_optional_header = self.unpacked_coff_header[6]
        self.characteristics = self.reading_characteristics()

    def reading_characteristics(self):
        characteristics_data = self.unpacked_coff_header[7]
        characteristics = []

        for i in range(16):
            bit = (characteristics_data >> i) & 1
            characteristics.append(bit)

        return characteristics

    def __str__(self):
        result = '\nCOFF HEADER:\n\n'
        result += (f'Signature (indicates that this file is a legitimate PE '
                   f'file and the byte order of the file): {self.signature}')
        result += (f'\nMachine: the file was compiled for '
                   f'{values.machine[str(self.machine)]}\n')
        result += (f'The number of sections that are described at the end of '
                   f'the PE headers: {self.number_of_sections}\n')
        result += (f'Time at which this header was generated: '
                   f'{self.time_date_stamp}\n')
        result += f'Pointer to symbol table: {self.pointer_to_symbol_table}\n'
        result += (f'Number of symbols at the table: '
                   f'{self.number_of_symbols}\n')
        result += (f'The length of the "PE Optional Header" that follows the '
                   f'COFF header: {self.size_of_optional_header}\n')
        result += '\nCharacteristics:\n'

        for i in range(16):
            result += (f'{values.coff_characteristics[str(i)]}: '
                       f'{self.characteristics[i]}\n')

        return result

    def getting_opt_size(self):
        return self.size_of_optional_header

    def getting_number_of_sections(self):
        return self.number_of_sections
