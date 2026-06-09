import struct
import values


class OptionalHeader:
    def __init__(self, data):
        self.opt_header = data
        self.unpacked_opt_header = tuple
        self.opt_format = str
        self.pe_32 = False
        self.pe_32_plus = False
        self.magic = hex
        self.major_linker_version = int
        self.minor_linker_version = int
        self.size_of_code = int
        self.size_of_initialized_data = int
        self.size_of_uninitialized_data = int
        self.address_of_entry_point = int
        self.base_of_code = int
        self.base_of_data = int
        self.image_base = int
        self.section_alignment = int
        self.file_alignment = int
        self.major_os_version = int
        self.minor_os_version = int
        self.major_image_version = int
        self.minor_image_version = int
        self.major_subsystem_version = int
        self.minor_subsystem_version = int
        self.win32_version_value = int
        self.size_of_image = int
        self.size_of_headers = int
        self.check_sum = int
        self.subsystem = int
        self.dll_characteristics = []
        self.size_of_stack_reserve = int
        self.size_of_stack_commit = int
        self.size_of_heap_reverse = int
        self.size_of_heap_commit = int
        self.loader_flags = int
        self.number_of_rva_and_sizes = int
        self.export_table = []
        self.import_table = []
        self.resource_table = []
        self.exception_table = []
        self.certificate_table = []
        self.base_relocation_table = []
        self.debug_directory = []
        self.architecture_data = []
        self.global_pointer = []
        self.thread_local_table = []
        self.load_config_table = []
        self.bound_import_directory = []
        self.import_address_table = []
        self.delay_import_descriptor = []
        self.clr_runtime_header = []
        self.reserved_field = int
        self.data_directory_virtual_address = []
        self.data_directory_size = []

    def reading_optional_header(self):
        magic = hex(int.from_bytes(self.opt_header[:2], byteorder='little'))

        if str(magic) == '0x10b':
            self.pe_32 = True
            self.opt_format = '<H2B9I6H4I2H38I'
        elif str(magic) == '0x20b':
            self.pe_32_plus = True
            self.opt_format = '<H2B5IQ2I6H4I2H4Q34I'

        self.unpacked_opt_header = struct.unpack(self.opt_format,
                                                 self.opt_header)
        self.magic = hex(self.unpacked_opt_header[0])
        self.major_linker_version = self.unpacked_opt_header[1]
        self.minor_linker_version = self.unpacked_opt_header[2]
        self.size_of_code = self.unpacked_opt_header[3]
        self.size_of_initialized_data = self.unpacked_opt_header[4]
        self.size_of_uninitialized_data = self.unpacked_opt_header[5]
        self.address_of_entry_point = self.unpacked_opt_header[6]
        self.base_of_code = self.unpacked_opt_header[7]

        offset = 0

        if self.pe_32:
            offset = 0
            self.base_of_data = self.unpacked_opt_header[8]
            self.image_base = self.unpacked_opt_header[9]
        elif self.pe_32_plus:
            offset = -1
            self.image_base = self.unpacked_opt_header[8]

        self.section_alignment = self.unpacked_opt_header[10 + offset]
        self.file_alignment = self.unpacked_opt_header[11 + offset]
        self.major_os_version = self.unpacked_opt_header[12 + offset]
        self.minor_os_version = self.unpacked_opt_header[13 + offset]
        self.major_image_version = self.unpacked_opt_header[14 + offset]
        self.minor_image_version = self.unpacked_opt_header[15 + offset]
        self.major_subsystem_version = self.unpacked_opt_header[16 + offset]
        self.minor_subsystem_version = self.unpacked_opt_header[17 + offset]
        self.win32_version_value = self.unpacked_opt_header[18 + offset]
        self.size_of_image = self.unpacked_opt_header[19 + offset]
        self.size_of_headers = self.unpacked_opt_header[20 + offset]
        self.check_sum = self.unpacked_opt_header[21 + offset]
        self.subsystem = self.unpacked_opt_header[22 + offset]
        dll_characteristics_data = self.unpacked_opt_header[23 + offset]

        for i in range(16):
            bit = (dll_characteristics_data >> i) & 1
            if i != 4:
                self.dll_characteristics.append(bit)

        self.size_of_stack_reserve = self.unpacked_opt_header[24 + offset]
        self.size_of_stack_commit = self.unpacked_opt_header[25 + offset]
        self.size_of_heap_reverse = self.unpacked_opt_header[26 + offset]
        self.size_of_heap_commit = self.unpacked_opt_header[27 + offset]
        self.loader_flags = self.unpacked_opt_header[28 + offset]
        self.number_of_rva_and_sizes = self.unpacked_opt_header[29 + offset]
        self.data_directory_virtual_address, self.data_directory_size = (
            self.reading_data_directory(offset))

    def reading_data_directory(self, offset):
        virtual_address = []
        size = []

        self.export_table = [self.unpacked_opt_header[30 + offset],
                             self.unpacked_opt_header[31 + offset]]
        virtual_address.append(self.export_table[0])
        size.append(self.export_table[1])
        self.import_table = [self.unpacked_opt_header[32 + offset],
                             self.unpacked_opt_header[33 + offset]]
        virtual_address.append(self.import_table[0])
        size.append(self.import_table[1])
        self.resource_table = [self.unpacked_opt_header[34 + offset],
                               self.unpacked_opt_header[35 + offset]]
        virtual_address.append(self.resource_table[0])
        size.append(self.resource_table[1])
        self.exception_table = [self.unpacked_opt_header[36 + offset],
                                self.unpacked_opt_header[37 + offset]]
        virtual_address.append(self.exception_table[0])
        size.append(self.exception_table[1])
        self.certificate_table = [self.unpacked_opt_header[38 + offset],
                                  self.unpacked_opt_header[39 + offset]]
        virtual_address.append(self.certificate_table[0])
        size.append(self.certificate_table[1])
        self.base_relocation_table = [self.unpacked_opt_header[40 + offset],
                                      self.unpacked_opt_header[41 + offset]]
        virtual_address.append(self.base_relocation_table[0])
        size.append(self.base_relocation_table[1])
        self.debug_directory = [self.unpacked_opt_header[42 + offset],
                                self.unpacked_opt_header[43 + offset]]
        virtual_address.append(self.debug_directory[0])
        size.append(self.debug_directory[1])
        self.architecture_data = [self.unpacked_opt_header[44 + offset],
                                  self.unpacked_opt_header[45 + offset]]
        virtual_address.append(self.architecture_data[0])
        size.append(self.architecture_data[1])
        self.global_pointer = [self.unpacked_opt_header[46 + offset],
                               self.unpacked_opt_header[47 + offset]]
        virtual_address.append(self.global_pointer[0])
        size.append(self.global_pointer[1])
        self.thread_local_table = [self.unpacked_opt_header[48 + offset],
                                   self.unpacked_opt_header[49 + offset]]
        virtual_address.append(self.thread_local_table[0])
        size.append(self.thread_local_table[1])
        self.load_config_table = [self.unpacked_opt_header[50 + offset],
                                  self.unpacked_opt_header[51 + offset]]
        virtual_address.append(self.load_config_table[0])
        size.append(self.load_config_table[1])
        self.bound_import_directory = [self.unpacked_opt_header[52 + offset],
                                       self.unpacked_opt_header[53 + offset]]
        virtual_address.append(self.bound_import_directory[0])
        size.append(self.bound_import_directory[1])
        self.import_address_table = [self.unpacked_opt_header[54 + offset],
                                     self.unpacked_opt_header[55 + offset]]
        virtual_address.append(self.import_address_table[0])
        size.append(self.import_address_table[1])
        self.delay_import_descriptor = [self.unpacked_opt_header[56 + offset],
                                        self.unpacked_opt_header[57 + offset]]
        virtual_address.append(self.delay_import_descriptor[0])
        size.append(self.delay_import_descriptor[1])
        self.clr_runtime_header = [self.unpacked_opt_header[58 + offset],
                                   self.unpacked_opt_header[59 + offset]]
        virtual_address.append(self.clr_runtime_header[0])
        size.append(self.clr_runtime_header[1])
        self.reserved_field = self.unpacked_opt_header[60 + offset]

        return virtual_address, size

    def __str__(self):
        result = '\nOPTIONAL HEADER:\n\n'
        result += (f'The bit rate of the program: '
                   f'{values.magic[str(self.magic)]}\n')
        result += (f'The linker major version number: '
                   f'{self.major_linker_version}\n')
        result += (f'The linker minor version number: '
                   f'{self.minor_linker_version}\n')
        result += f'The size of the code section: {self.size_of_code}\n'
        result += (f'The size of the initialized data section: '
                   f'{self.size_of_initialized_data}\n')
        result += (f'The size of the uninitialized data section: '
                   f'{self.size_of_uninitialized_data}\n')
        result += (f'The pointer to the entry point function: '
                   f'{self.address_of_entry_point}\n')
        result += (f'The pointer to the beginning of the code section: '
                   f'{self.base_of_code}\n')

        if self.pe_32:
            result += (f'The pointer to the beginning of the data section: '
                       f'{self.base_of_data}\n')

        result += (f'The preferred address of the first byte of the image '
                   f'when it is loaded in memory: {self.image_base}\n')
        result += (f'The alignment of sections loaded in memory: '
                   f'{self.section_alignment}\n')
        result += (f'The alignment of the raw data of sections in the image '
                   f'file: {self.file_alignment}\n')
        result += (f'The major version number of the required operating '
                   f'system: {self.major_os_version}\n')
        result += (f'The minor version number of the required operating '
                   f'system: {self.minor_os_version}\n')
        result += (f'The major version number of the image: '
                   f'{self.major_image_version}\n')
        result += (f'The minor version number of the image: '
                   f'{self.minor_image_version}\n')
        result += (f'The major version number of the subsystem: '
                   f'{self.major_subsystem_version}\n')
        result += (f'The minor version number of the subsystem: '
                   f'{self.minor_subsystem_version}\n')
        result += (f'This member is reserved and must be '
                   f'{self.win32_version_value}\n')
        result += (f'The size of the image, in bytes, including all headers:'
                   f' {self.size_of_image}\n')
        result += (f'The combined size of an MS-DOS stub, PE header, and '
                   f'section headers rounded up to a multiple of '
                   f'FileAlignment: {self.size_of_headers}\n')
        result += f'The image file checksum: {self.check_sum}\n'
        result += (f'The Subsystem that will be invoked to run the '
                   f'executable: {values.subsystem[str(self.subsystem)]}\n')
        result += '\nDLL Characteristics:\n'

        for i in range(15):
            result += (f'{values.dll_characteristics[str(i)]}: '
                       f'{self.dll_characteristics[i]}\n')

        result += (f'\nThe size of the stack to reserve: '
                   f'{self.size_of_stack_reserve}\n')
        result += (f'The size of the stack to commit: '
                   f'{self.size_of_stack_commit}\n')
        result += (f'The size of the local heap space to reserve: '
                   f'{self.size_of_heap_reverse}\n')
        result += (f'The size of the local heap space to commit: '
                   f'{self.size_of_heap_commit}\n')
        result += f'This member is reserved and must be {self.loader_flags}\n'
        result += (f'The number of data-directory entries in the remainder of'
                   f' the optional header: {self.number_of_rva_and_sizes}\n')
        result += '\nVirtual addresses and sizes of data directories:\n'

        for i in range(15):
            result += (f'{values.data_directory[str(i)]}: '
                       f'{self.data_directory_virtual_address[i]}, '
                       f'{self.data_directory_size[i]}\n')

        result += (f'This member is reserved and must be: '
                   f'{self.reserved_field}')

        return result
