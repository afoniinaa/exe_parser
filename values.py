machine = {'0x14c': 'Intel 386',
           '0x8664': 'x64'}

magic = {'0x10b': '32 bit executable image',
         '0x20b': '64 bit executable image',
         '0x107': 'ROM image'}

coff_characteristics = {'15': 'IMAGE_FILE_BYTES_REVERSED_HI',
                        '14': 'IMAGE_FILE_UP_SYSTEM_ONLY',
                        '13': 'IMAGE_FILE_DLL',
                        '12': 'IMAGE_FILE_SYSTEM',
                        '11': 'IMAGE_FILE_NET_RUN_FROM_SWAP',
                        '10': 'IMAGE_FILE_REMOVABLE_RUN_FROM_SWAP',
                        '9': 'IMAGE_FILE_DEBUG_STRIPPED',
                        '8': 'IMAGE_FILE_32BIT_MACHINE',
                        '7': 'IMAGE_FILE_BYTES_REVERSED_LO',
                        '6': 'RESERVED',
                        '5': 'IMAGE_FILE_LARGE_ADDRESS_AWARE',
                        '4': 'IMAGE_FILE_AGGRESIVE_WS_TRIM',
                        '3': 'IMAGE_FILE_LOCAL_SYMS_STRIPPED',
                        '2': 'IMAGE_FILE_LINE_NUMS_STRIPPED',
                        '1': 'IMAGE_FILE_EXECUTABLE_IMAGE',
                        '0': 'IMAGE_FILE_RELOCS_STRIPPED'}

dll_characteristics = {'14': 'IMAGE_DLLCHARACTERISTICS_TERMINAL_SERVER_AWARE',
                       '13': 'IMAGE_DLLCHARACTERISTICS_GUARD_CF',
                       '12': 'IMAGE_DLLCHARACTERISTICS_ WDM_DRIVER',
                       '11': 'IMAGE_DLLCHARACTERISTICS_APPCONTAINER',
                       '10': 'IMAGE_DLLCHARACTERISTICS_ NO_BIND',
                       '9': 'IMAGE_DLLCHARACTERISTICS_ NO_SEH',
                       '8': 'IMAGE_DLLCHARACTERISTICS_ NO_ISOLATION',
                       '7': 'IMAGE_DLLCHARACTERISTICS_NX_COMPAT',
                       '6': 'IMAGE_DLLCHARACTERISTICS_FORCE_INTEGRITY',
                       '5': 'IMAGE_DLLCHARACTERISTICS_DYNAMIC_BASE',
                       '4': 'IMAGE_DLLCHARACTERISTICS_HIGH_ENTROPY_VA',
                       '3': 'This member is reserved and must be',
                       '2': 'This member is reserved and must be',
                       '1': 'This member is reserved and must be',
                       '0': 'This member is reserved and must be'}

subsystem = {'0': 'Unknown subsystem',
             '1': 'No subsystem required',
             '2': 'Windows graphical user interface (GUI) subsystem',
             '3': 'Windows character-mode user interface (CUI) subsystem',
             '5': 'OS/2 CUI subsystem',
             '7': 'POSIX CUI subsystem',
             '9': 'Windows CE system',
             '10': 'Extensible Firmware Interface (EFI) application',
             '11': 'EFI driver with boot services',
             '12': 'EFI driver with run-time services',
             '13': 'EFI ROM image',
             '14': 'Xbox system',
             '16': 'Boot application'}

data_directory = {'0': 'IMAGE_DIRECTORY_ENTRY_EXPORT',
                  '1': 'IMAGE_DIRECTORY_ENTRY_IMPORT',
                  '2': 'IMAGE_DIRECTORY_ENTRY_RESOURCE',
                  '3': 'IMAGE_DIRECTORY_ENTRY_EXCEPTION',
                  '4': 'IMAGE_DIRECTORY_ENTRY_SECURITY',
                  '5': 'IMAGE_DIRECTORY_ENTRY_BASERELOC',
                  '6': 'IMAGE_DIRECTORY_ENTRY_DEBUG',
                  '7': 'IMAGE_DIRECTORY_ENTRY_ARCHITECTURE',
                  '8': 'IMAGE_DIRECTORY_ENTRY_GLOBALPTR',
                  '9': 'IMAGE_DIRECTORY_ENTRY_TLS',
                  '10': 'IMAGE_DIRECTORY_ENTRY_LOAD_CONFIG',
                  '11': 'IMAGE_DIRECTORY_ENTRY_BOUND_IMPORT',
                  '12': 'IMAGE_DIRECTORY_ENTRY_IAT',
                  '13': 'IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT',
                  '14': 'IMAGE_DIRECTORY_ENTRY_COM_DESCRIPTOR'}

section_characteristics = \
    {'32': 'IMAGE_SCN_MEM_WRITE (The section can be written to)',
     '31': 'IMAGE_SCN_MEM_READ (The section can be read)',
     '30': 'IMAGE_SCN_MEM_EXECUTE (The section can be executed as code)',
     '29': 'IMAGE_SCN_MEM_SHARED (The section can be shared in memory)',
     '28': 'IMAGE_SCN_MEM_NOT_PAGED (The section cannot be paged)',
     '27': 'IMAGE_SCN_MEM_NOT_CACHED (The section cannot be cached)',
     '26': 'IMAGE_SCN_MEM_DISCARDABLE (The section can be discarded as '
           'needed)',
     '25': 'IMAGE_SCN_LNK_NRELOC_OVFL (The section contains extended '
           'relocations)',
     '24': 'IMAGE_SCN_ALIGN_128BYTES (Align data on a 128-byte boundary)',
     '23': 'IMAGE_SCN_ALIGN_8BYTES (Align data on a 8-byte boundary)',
     '22': 'IMAGE_SCN_ALIGN_2BYTES (Align data on a 2-byte boundary',
     '21': 'IMAGE_SCN_ALIGN_1BYTES (Align data on a 1-byte boundary)',
     '20': 'IMAGE_SCN_MEM_PRELOAD (Reserved)',
     '19': 'IMAGE_SCN_MEM_LOCKED (Reserved)',
     '18': 'IMAGE_SCN_MEM_PURGEABLE (Reserved)',
     '17': 'This member is reserved',
     '16': 'IMAGE_SCN_GPREL (The section contains data referenced through'
           ' the global pointer)',
     '15': 'IMAGE_SCN_NO_DEFER_SPEC_EXC (Reset speculative exceptions '
           'handling bits in the TLB entries for this section)',
     '14': 'This member is reserved',
     '13': 'IMAGE_SCN_LNK_COMDAT (The section contains COMDAT data)',
     '12': 'IMAGE_SCN_LNK_REMOVE (The section will not become part of the'
           ' image)',
     '11': 'This member is reserved',
     '10': 'IMAGE_SCN_LNK_INFO (The section contains comments or other '
           'information)',
     '9': 'IMAGE_SCN_LNK_OTHER (Reserved)',
     '8': 'IMAGE_SCN_CNT_UNINITIALIZED_DATA (The section contains '
          'uninitialized data)',
     '7': 'IMAGE_SCN_CNT_INITIALIZED_DATA (The section contains initialized'
          ' data)',
     '6': 'IMAGE_SCN_CNT_CODE (The section contains executable code)',
     '5': 'This member is reserved',
     '4': 'IMAGE_SCN_TYPE_NO_PAD (The section should not be padded to the '
          'next boundary)',
     '3': 'This member is reserved',
     '2': 'This member is reserved',
     '1': 'This member is reserved',
     '0': 'This member is reserved'}
