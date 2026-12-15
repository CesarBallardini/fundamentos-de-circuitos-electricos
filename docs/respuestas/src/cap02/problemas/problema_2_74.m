function problema_2_74()
  % Problema 2.74 (Alexander y Sadiku, 3.ª ed., sección 2.8): un selector de tres velocidades.
  % Alta: sólo R3; media: R2 + R3; baja: R1 + R2 + R3. R total = 6 V/I menos fusible y motor.
  r_fijo = 0.01 + 0.02;   % fusible y motor, Ω
  R3 = 6 / 5 - r_fijo;
  R2 = 6 / 3 - r_fijo - R3;
  R1 = 6 / 1 - r_fijo - R3 - R2;
  printf('R1 = %.6g Ω\n', R1);
  printf('R2 = %.6g Ω\n', R2);
  printf('R3 = %.6g Ω\n', R3);
end
