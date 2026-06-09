import struct
import values


class ImageSectionHeader:
    def __init__(self, data):
        self.section_header = data
        self.section_format = '<Q6I2HI'
        self.unpacked_section_header = struct.unpack(self.section_format,
                                                     self.section_header)
        self.name = self.reading_name()
        self.virtual_size = self.unpacked_section_header[1]
        self.virtual_address = self.unpacked_section_header[2]
        self.size_of_raw_data = self.unpacked_section_header[3]
        self.pointer_to_raw_data = self.unpacked_section_header[4]
        self.pointer_to_relocations = self.unpacked_section_header[5]
        self.pointer_to_linenumbers = self.unpacked_section_header[6]
        self.number_of_relocations = self.unpacked_section_header[7]
        self.number_of_linenumbers = self.unpacked_section_header[8]
        self.characteristics = self.reading_characteristics()

    def reading_name(self):
        name_data = self.section_header[:8]

        while name_data.endswith(b'\x00'):
            name_data = name_data[:-1]

        return name_data.decode()

    def reading_characteristics(self):
        characteristics_data = self.unpacked_section_header[9]
        characteristics = []

        for i in range(32):
            bit = (characteristics_data >> i) & 1
            characteristics.append(bit)

        return characteristics

    def __str__(self):
        result = f'Name: {self.name}\n'
        result += (f'The total size of the section when loaded into memory: '
                   f'{self.virtual_size}\n')
        result += (f'The address of the first byte of the section when '
                   f'loaded into memory: {self.virtual_address}\n')
        result += (f'The size of the initialized data on disk: '
                   f'{self.size_of_raw_data}\n')
        result += (f'The file pointer to the first page of the section within'
                   f' the COFF file: {self.pointer_to_raw_data}\n')
        result += (f'The file pointer to the beginning of relocation entries'
                   f' for the section: {self.pointer_to_relocations}\n')
        result += (f'The file pointer to the beginning of line-number entries'
                   f' for the section: {self.pointer_to_linenumbers}\n')
        result += (f'The number of relocation entries for the section: '
                   f'{self.number_of_relocations}\n')
        result += (f'The number of line-number entries for the section: '
                   f'{self.number_of_linenumbers}\n')
        result += 'Characteristics:\n'

        for i in range(32):
            result += (f'{values.section_characteristics[str(i)]}: '
                       f'{self.characteristics[i]}\n')

        return result

    def getting_parameters(self):
        parameters = (self.virtual_address, self.virtual_size,
                      self.pointer_to_raw_data, self.size_of_raw_data)
        return parameters
