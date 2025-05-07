<<<<<<< HEAD
addi, $t0, $zero, 5000
addi, $t1, $zero, 5004
addi, $t2, $zero, 5008
addi $t3, $zero, 7
sw $t3, 0($t0)
addi $t4, $zero, 18
sw $t4, 0($t1)
addi $t5, $zero, 37
sw $t5, 0($t2)
sw $t6, 0($t0)

=======
chargeBeam P1, P0, 150
chargeBeam P2, P0, 1
spitUp P2, 0(P1)
LOOP_START_0:
chargeBeam P3, P0, 3
metronome P4, P1, P3
chargeBeam P5, P0, 0
shadowSneak P4, P5, ELSE_2
chargeBeam P6, P0, 5
metronome P7, P1, P6
chargeBeam P8, P0, 0
shadowSneak P7, P8, ELSE_2
hypervoice "FizzBuzz\n"
teleport ENDIF_3
ELSE_2:
chargeBeam P9, P0, 3
metronome P10, P1, P9
chargeBeam P11, P0, 0
shadowSneak P10, P11, ELSE_4
hypervoice "Fizz\n"
teleport ENDIF_3
ELSE_4:
chargeBeam P12, P0, 5
metronome P13, P1, P12
chargeBeam P14, P0, 0
shadowSneak P13, P14, ELSE_5
hypervoice "Buzz\n"
teleport ENDIF_3
ELSE_5:
hypervoice "%d\n", i"
ENDIF_3:
LOOP_END_1:
>>>>>>> 69ed584... WIP: work to move to main
