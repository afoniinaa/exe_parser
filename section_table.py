from image_section_header import ImageSectionHeader


class SectionTable:
    def __init__(self, data, number_of_sections):
        self.section_table = data
        self.number_of_sections = number_of_sections
        self.image_section_headers = []
        self.offset_to_import_table = int
        self.parameters = []

    def reading_section_table(self):
        offset = 0
        print('\nSECTION TABLE:\n')
        for section in range(0, self.number_of_sections):
            image_section_header = ImageSectionHeader(self.section_table
                                                      [0 + offset:40+offset])
            self.parameters.append(image_section_header.getting_parameters())
            self.image_section_headers.append(image_section_header.name)
            print(image_section_header)
            offset += 40

    def getting_parameters(self):
        return self.parameters
