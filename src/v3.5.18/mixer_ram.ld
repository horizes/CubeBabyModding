SECTIONS { .copy 0xc43e88 : { *(.copy) } .jump 0xc50ce0 : { *(.jump) } /DISCARD/ : { *(.ARM.attributes) *(.comment) } }
ram_mixer = 0x815329;
ASSERT(SIZEOF(.copy)<=128,"copy helper reservation")
ASSERT(SIZEOF(.jump)==4,"branch")
