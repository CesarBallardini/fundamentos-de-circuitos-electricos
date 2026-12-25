function problema_de_practica_13_11()
  % Problema de práctica 13.11 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 584): un autotransformador reductor.
  % I1 = S/V1, I2 = S/V2, Io = I2 - I1; 450 I1 = 800 Io.
  % Respuesta del libro: I1 = 12.8 A, I2 = 20 A, Io = 7.2 A.
  V1 = 1250; V2 = 800; S = 16e3;
  I1 = S / V1; I2 = S / V2;
  Io = I2 - I1;
  printf('I1 = %.6g A\n', I1);
  printf('I2 = %.6g A\n', I2);
  printf('Io = %.6g A\n', Io);
  printf('amperes-vuelta por volt, parte serie = %.6g A\n', (V1 - V2) * I1 / 1000);
  printf('amperes-vuelta por volt, parte común = %.6g A\n', V2 * Io / 1000);
end
