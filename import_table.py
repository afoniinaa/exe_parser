from import_descriptor import ImportDescriptor


class ImportTable:
    def __init__(self, sections, file):
        self.file = file
        self.dll_offsets = []
        self.dll_names = []
        self.sections = sections

        import_lookup_table = 'import_lookup_table'

        while import_lookup_table != 0:
            import_descriptor = ImportDescriptor(file.read(20))
            import_lookup_table = (import_descriptor.
                                   getting_import_lookup_table())
            name_rva = import_descriptor.getting_name_rva()

            for (virtual_address, virtual_size, pointer_to_raw_data,
                 size_of_raw_data) in self.sections:
                if (virtual_address <= name_rva < virtual_address +
                        virtual_size):
                    name_offset = pointer_to_raw_data + (name_rva -
                                                         virtual_address)
                    self.dll_offsets.append(name_offset)
                    break

    def reading_dll_names(self):
        for offset in self.dll_offsets:
            self.file.seek(offset)
            dll_name = b''
            byte = b''

            while byte != b'\x00':
                byte = self.file.read(1)
                dll_name += byte

            self.dll_names.append(dll_name[:-1].decode())

    def __str__(self):
        result = '\nIMPORT TABLE:\n\n'

        for dll_name in self.dll_names:
            result += f'{dll_name}\n'

        return result
