import struct


class RelocationTable:
    def __init__(self, data):
        self.relocation_table = data
        self.relocation_table_format = '<2I'
        self.unpacked_relocation_table = struct.unpack(
            self.relocation_table_format, self.relocation_table)
        self.page_rva = self.unpacked_relocation_table[0]
        self.block_size = self.unpacked_relocation_table[1]

    def __str__(self):
        result = '\nRELOCATION TABLE:\n\n'
        result += f'The page RVA: {self.page_rva}\n'
        result += (f'The total number of bytes in the base relocation '
                   f'block: {self.block_size}\n')

        return result
