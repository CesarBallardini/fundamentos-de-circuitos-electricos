function propio_2_5()
  % Ejemplo propio 2.5 (apuntes del capítulo 2, sección 2.6): una red en escalera.
  % Fuente de 30 V; R1 = 4 Ω (1-a), R2 = 12 Ω (a-tierra), R3 = 2 Ω (a-b), R4 = 4 Ω (b-tierra).
  % Resultado de los apuntes: Req = 8 Ω, i = 3.75 A, va = 15 V, vb = 10 V, iR2 = 1.25 A, iR3 = 2.5 A.
  vs = 30; r1 = 4; r2 = 12; r3 = 2; r4 = 4;
  r_a = 1 / (1/r2 + 1/(r3 + r4));
  req = r1 + r_a;
  i = vs / req;
  va = vs * r_a / req;
  printf('Req = %.6g Ω\n', req);
  printf('i = %.6g A\n', i);
  printf('va = %.6g V\n', va);
  printf('vb = %.6g V\n', va * r4 / (r3 + r4));
  printf('iR2 = %.6g A\n', i * (r3 + r4) / (r2 + r3 + r4));
  printf('iR3 = %.6g A\n', i * r2 / (r2 + r3 + r4));
end
