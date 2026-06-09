import struct


class DosHeader:
    def __init__(self, data):
        self.dos_header = data
        self.e_magic = str(self.dos_header[:2])[2:4]
        self.e_lfanew = struct.unpack('<I', self.dos_header[60:])[0]

    def __str__(self):
        result = '\nDOS HEADER:\n\n'

        if self.e_magic == 'MZ':
            result += (f'Signature (indicates that this file is executable)'
                       f': {self.e_magic}\n')
        else:
            result += ('This file is not executable. The following data is '
                       'not reliable.\n')

        result += f'Offset to PE Header: {self.e_lfanew}'

        return result

    def getting_pe_offset(self):
        return self.e_lfanew
