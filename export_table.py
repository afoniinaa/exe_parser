import struct


class ExportTable:
    def __init__(self, data, number, file, pointer_to_raw_data,
                 virtual_address):
        self.file = file
        self.pointer_to_raw_data = pointer_to_raw_data
        self.virtual_address = virtual_address
        self.dll_offsets = []
        self.dll_names = []

        for i in range(number):
            pointer = struct.unpack('I', data[4 * i: 4 * (i + 1)])[0]
            self.dll_offsets.append(pointer)

    def reading_dll_names(self):
        for offset in self.dll_offsets:
            self.file.seek(self.pointer_to_raw_data + offset -
                           self.virtual_address)
            dll_name = b''
            byte = b''

            while byte != b'\x00':
                byte = self.file.read(1)
                dll_name += byte

            self.dll_names.append(dll_name[:-1].decode())

    def __str__(self):
        result = '\nEXPORT TABLE:\n\n'

        for dll_name in self.dll_names:
            result += f'{dll_name}\n'

        return result
