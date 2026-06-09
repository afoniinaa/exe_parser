import struct


class ResourceDirectory:
    def __init__(self, data):
        self.resource_directory = data
        self.resource_directory_format = '<2I4H'
        self.unpacked_resource_directory = struct.unpack(
            self.resource_directory_format, self.resource_directory)
        self.characteristics = self.unpacked_resource_directory[0]
        self.time_stamp = self.unpacked_resource_directory[1]
        self.major_version = self.unpacked_resource_directory[2]
        self.minor_version = self.unpacked_resource_directory[3]
        self.number_of_name_entries = self.unpacked_resource_directory[4]
        self.number_of_id_entries = self.unpacked_resource_directory[5]

    def __str__(self):
        result = '\nRESOURCE DIRECTORY:\n\n'
        result += f'This field is reserved: {self.characteristics}\n'
        result += (f'The time that the resource data was created by the '
                   f'resource compiler: {self.time_stamp}\n')
        result += (f'The major version number, set by the user: '
                   f'{self.major_version}\n')
        result += (f'The minor version number, set by the user: '
                   f'{self.minor_version}\n')
        result += (f'The number of directory entries immediately following '
                   f'the table that use strings to identify Type, Name, or '
                   f'Language entries: {self.number_of_name_entries}\n')
        result += (f'The number of directory entries immediately following '
                   f'the Name entries that use numeric IDs for Type, Name,'
                   f' or Language entries: {self.number_of_id_entries}\n')

        return result
