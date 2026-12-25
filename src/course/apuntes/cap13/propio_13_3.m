function propio_13_3()
  % Ejemplo propio 13.3 (apuntes del capítulo 13, sección 13.6): un autotransformador entre 132 y 66 kV.
  % Datos supuestos: banco en estrella, 150 MVA pasantes, ideal; S devanados = S (1 - VL/VH).
  S = 150e6; VH = 132e3; VL = 66e3;
  IH = S / (sqrt(3) * VH);
  IL = S / (sqrt(3) * VL);
  Vs = (VH - VL) / sqrt(3);
  Vc = VL / sqrt(3);
  printf('IH = %.6g A\n', IH);
  printf('IL = %.6g A\n', IL);
  printf('I devanado común = %.6g A\n', IL - IH);
  printf('V devanado serie = %.6g kV\n', Vs / 1000);
  printf('V devanado común = %.6g kV\n', Vc / 1000);
  printf('S devanado serie = %.6g MVA\n', 3 * Vs * IH / 1e6);
  printf('S devanado común = %.6g MVA\n', 3 * Vc * (IL - IH) / 1e6);
  printf('S (1 − VL/VH) = %.6g MVA\n', S * (1 - VL / VH) / 1e6);
  printf('fracción 132/66 kV = %.6g\n', 1 - VL / VH);
  printf('fracción 132/13.2 kV = %.6g\n', 1 - 13.2 / 132);
  printf('R de la carga por fase = %.6g Ω\n', VL^2 / S);
end
