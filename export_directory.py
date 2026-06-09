import struct


class ExportDirectory:
    def __init__(self, data):
        self.export_directory = data
        self.export_directory_format = '<2I2H7I'
        self.unpacked_export_directory = struct.unpack(
            self.export_directory_format, self.export_directory)
        self.export_flags = self.unpacked_export_directory[0]
        self.time_stamp = self.unpacked_export_directory[1]
        self.major_version = self.unpacked_export_directory[2]
        self.minor_version = self.unpacked_export_directory[3]
        self.name_rva = self.unpacked_export_directory[4]
        self.ordinal_base = self.unpacked_export_directory[5]
        self.address_table_entries = self.unpacked_export_directory[6]
        self.number_of_name_pointers = self.unpacked_export_directory[7]
        self.export_address_table_rva = self.unpacked_export_directory[8]
        self.name_pointer_rva = self.unpacked_export_directory[9]
        self.ordinal_table_rva = self.unpacked_export_directory[10]

    def __str__(self):
        result = '\nEXPORT DIRECTORY:\n\n'
        result += f'This field is reserved: {self.export_flags}\n'
        result += (f'The time and date that the export data was created: '
                   f'{self.time_stamp}\n')
        result += f'The major version number: {self.major_version}\n'
        result += f'The minor version number: {self.minor_version}\n'
        result += (f'The address of the ASCII string that contains the name '
                   f'of the DLL: {self.name_rva}\n')
        result += (f'The starting ordinal number for the export address '
                   f'table: {self.ordinal_base}\n')
        result += (f'The number of entries in the export address table: '
                   f'{self.address_table_entries}\n')
        result += (f'The number of entries in the name pointer table: '
                   f'{self.number_of_name_pointers}\n')
        result += (f'The address of the export address table, relative to '
                   f'the image base: {self.export_address_table_rva}\n')
        result += (f'The address of the export name pointer table, relative '
                   f'to the image base: {self.name_pointer_rva}\n')
        result += (f'The address of the ordinal table, relative to the image'
                   f' base: {self.ordinal_table_rva}\n')

        return result

    def getting_number_of_name_pointers(self):
        return self.number_of_name_pointers

    def getting_name_pointer_rva(self):
        return self.name_pointer_rva
