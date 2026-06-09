import struct


class ImportDescriptor:
    def __init__(self, data):
        self.import_descriptor = data
        self.import_format = '<5I'
        self.unpacked_import_descriptor = struct.unpack(
            self.import_format, self.import_descriptor)
        self.import_lookup_table = self.unpacked_import_descriptor[0]
        self.time_stamp = self.unpacked_import_descriptor[1]
        self.forwarder_chain = self.unpacked_import_descriptor[2]
        self.name_rva = self.unpacked_import_descriptor[3]
        self.import_address_table_rva = self.unpacked_import_descriptor[4]

    def __str__(self):
        result = '\nIMPORT DESCRIPTOR:\n\n'
        result += (f'The RVA of the import lookup table: '
                   f'{self.import_lookup_table}\n')
        result += (f'The field is set to the time/data stamp of the DLL '
                   f'after the image is bound: {self.time_stamp}\n')
        result += (f'The index of the first forwarder reference: '
                   f'{self.forwarder_chain}\n')
        result += (f'The address of an ASCII string that contains the name '
                   f'of the DLL: {self.name_rva}\n')
        result += (f'The RVA of the import address table: '
                   f'{self.import_address_table_rva}\n')

        return result

    def getting_name_rva(self):
        return self.name_rva

    def getting_import_lookup_table(self):
        return self.import_lookup_table
