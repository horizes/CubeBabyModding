.syntax unified
.thumb
.cpu cortex-m4
.fpu fpv4-sp-d16
.section .copy,"ax",%progbits
.global ram_prepare_new
.thumb_func
ram_prepare_new:
 push {r4-r6,lr}
 ldr r2,[r0,#20]
 ldr r3,=0x44444000
 cmp r2,r3
 bhi .Lzero
 vmov s0,r2
 vcvt.u32.f32 s0,s0
 vmov r2,s0
 b .Lcheck
.Lzero:
 movs r2,#0
.Lcheck:
 movw r3,#785
 subs r4,r3,r2
 beq .Ldone
 cmp r1,r4
 it lo
 addlo r3,r2,r1
 ldr r4,=0xc43360
 ldr r5,=0xc502a4
 ldr r6,=0x814800
 movw lr,#714
.Lloop:
 cmp r2,r3
 bhs .Lfinish
 cmp r2,lr
 ite lo
 ldrlo.w r12,[r4,r2,lsl #2]
 ldrhs.w r12,[r5,r2,lsl #2]
 str.w r12,[r6,r2,lsl #2]
 adds r2,#1
 b .Lloop
.Lfinish:
 vmov s0,r2
 vcvt.f32.u32 s0,s0
 vstr s0,[r0,#20]
 movw r3,#785
 cmp r2,r3
 bne .Ldone
 dsb sy
 isb sy
.Ldone:
 pop {r4-r6,pc}
.ltorg
.section .jump,"ax",%progbits
 b.w ram_mixer
