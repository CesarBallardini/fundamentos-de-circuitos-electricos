function problema_de_practica_13_7()
  % Problema de práctica 13.7 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): datos de placa de un ideal.
  % n = V2/V1, S = V1 I1, I2 = I1/n.
  % Respuesta del libro: a) n = 1/30, b) 9.9 kVA, c) 90 A.
  V1 = 3300; V2 = 110; I1 = 3;
  n = V2 / V1;
  S = V1 * I1;
  I2 = I1 / n;
  printf('n = %.6g\n', n);
  printf('N1/N2 = %.6g\n', 1 / n);
  printf('S = %.6g kVA\n', S / 1000);
  printf('I2 = %.6g A\n', I2);
  printf('S con el secundario = %.6g kVA\n', V2 * I2 / 1000);
end
