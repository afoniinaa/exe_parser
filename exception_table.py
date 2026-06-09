import struct


class ExceptionTable:
    def __init__(self, data):
        self.exception_table = data
        self.exception_format = '<5I'
        self.unpacked_exception_table = tuple
        self.begin_address = int
        self.end_address = int
        self.exception_handler = int
        self.handler_data = int
        self.prolog_end_address = int

    def reading_exception_table(self):
        self.unpacked_exception_table = struct.unpack(
            self.exception_format, self.exception_table)
        self.begin_address = self.unpacked_exception_table[0]
        self.end_address = self.unpacked_exception_table[1]
        self.exception_handler = self.unpacked_exception_table[2]
        self.handler_data = self.unpacked_exception_table[3]
        self.prolog_end_address = self.unpacked_exception_table[4]

    def __str__(self):
        result = '\nEXCEPTION TABLE:\n\n'
        result += (f'The virtual address of the corresponding function: '
                   f'{self.begin_address}\n')
        result += (f'The virtual address of the end of the function: '
                   f'{self.end_address}\n')
        result += (f'The pointer to the exception handler to be executed: '
                   f'{self.exception_handler}\n')
        result += (f'The pointer to additional information to be passed to '
                   f'the handler: {self.handler_data}\n')
        result += (f'The virtual address of the end of the prolog of the '
                   f'function: {self.prolog_end_address}\n')

        return result
