import sys
from dos_header import DosHeader
from coff_header import CoffHeader
from optional_header import OptionalHeader
from section_table import SectionTable
from import_table import ImportTable
from export_directory import ExportDirectory
from export_table import ExportTable

DOS_HEADER_SIZE = 64
COFF_HEADER_SIZE = 24
SECTION_TABLE_SIZE = 40
EXPORT_DIRECTORY_SIZE = 40


def get_extension(file_path):
    len_file = len(file_path.split('.'))

    return '.' + file_path.split('.')[len_file - 1]


def check_extension(file_path):
    if get_extension(file_path) != '.exe':
        print("Error: invalid file format")
        return False

    return True


def getting_table_offset(section_table, type_of_table):
    offset = None

    for virtual_address, virtual_size, pointer_to_raw_data, size_of_raw_data \
            in section_table.parameters:
        if virtual_address <= type_of_table < virtual_address + virtual_size:
            offset = pointer_to_raw_data + (type_of_table - virtual_address)
            break

    return offset


def reading_dos_header(file):
    dos_header_data = file.read(DOS_HEADER_SIZE)
    dos_header = DosHeader(dos_header_data)
    print(dos_header)
    return dos_header


def reading_coff_header(file, offset):
    file.seek(offset)
    coff_header_data = file.read(COFF_HEADER_SIZE)
    coff_header = CoffHeader(coff_header_data)
    print(coff_header)
    return coff_header


def reading_opt_header(file, size):
    opt_header_data = file.read(size)
    opt_header = OptionalHeader(opt_header_data)
    opt_header.reading_optional_header()
    print(opt_header)
    return opt_header


def reading_section_table(file, number_of_sections):
    section_table_data = file.read(SECTION_TABLE_SIZE * number_of_sections)
    section_table = SectionTable(section_table_data, number_of_sections)
    section_table.reading_section_table()
    return section_table


def reading_import_table(file, offset, section_table):
    file.seek(offset)
    import_table = ImportTable(section_table.getting_parameters(), file)
    import_table.reading_dll_names()
    print(import_table)


def reading_export_table(file, offset, opt_header):
    file.seek(offset)
    data = file.read(EXPORT_DIRECTORY_SIZE)
    export_directory = ExportDirectory(data)
    number = export_directory.getting_number_of_name_pointers()
    pointer = export_directory.getting_name_pointer_rva()
    file.seek(offset + pointer - opt_header.export_table[0])
    virtual_address = opt_header.export_table[0]
    export = file.read(number * 4)
    export_table = ExportTable(export, number, file, offset, virtual_address)
    export_table.reading_dll_names()
    print(export_table)


def reading_exe_file(filepath):
    with open(filepath, 'rb') as file:
        dos_header = reading_dos_header(file)
        coff_header = reading_coff_header(file, dos_header.
                                          getting_pe_offset())
        opt_header = reading_opt_header(file, coff_header.
                                        getting_opt_size())
        section_table = reading_section_table(
            file, coff_header.getting_number_of_sections())
        import_table_offset = getting_table_offset(
            section_table, opt_header.import_table[0])

        if import_table_offset is not None:
            reading_import_table(file, import_table_offset,
                                 section_table)
        else:
            print('No import table in any sections')

        export_table_offset = getting_table_offset(
            section_table, opt_header.export_table[0])

        if export_table_offset is not None:
            reading_export_table(file, export_table_offset,
                                 opt_header)
        else:
            print('No export table in any sections')


def main():
    if len(sys.argv) < 2:
        filepath = input('Enter the path to .exe file: ')
    else:
        filepath = sys.argv[0]

    if check_extension(filepath):
        try:
            reading_exe_file(filepath)
        except FileNotFoundError:
            print("Error: no such file or directory")
            sys.exit()
    else:
        sys.exit()


if __name__ == '__main__':
    main()
